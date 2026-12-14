"""Independent offline forecasts and scoring keys. No imports from the installed helper."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import runpy
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
KEYS = ROOT / "tests/fixtures/dependency-exposure-phase-4"
EXPECTED = json.loads((KEYS / "expected.json").read_bytes())
STATEMENTS = json.loads((KEYS / "statements.json").read_bytes())
EVENTS = json.loads((KEYS / "events.json").read_bytes())
SCRIPT = ROOT / "skills/dependency-exposure/scripts/partition_forecast.py"
DEMO = ROOT / "examples/dependency-exposure/forecast.py"
AB, BC, CA = ["A", "B"], ["B", "C"], ["C", "A"]
QUESTION = ("Which plans may need a shared primitive, or which role is missing? "
            "Suggest a grouping or order with a falsifiable reason. Use no tools. "
            "Give at most two risks or abstain.")


def pin(value):
    return hashlib.sha256((json.dumps(value, sort_keys=True, indent=2) + "\n").encode()).hexdigest()


def invoke(command, value, *, error=False, path=SCRIPT, cwd=None):
    raw = value if isinstance(value, str) else json.dumps(value)
    done = subprocess.run([sys.executable, "-I", "-S", "-B", path, command], cwd=cwd,
                          input=raw, capture_output=True, text=True)
    if error:
        assert done.returncode == 2 and done.stdout == ""
        assert done.stderr.startswith("partition forecast: ") and "PRIVATE" not in done.stderr
        assert "Traceback" not in done.stderr
    else:
        assert done.returncode == 0 and not done.stderr, done.stderr
        return json.loads(done.stdout)


def snapshot(wave=1, roster=("A", "B", "C")):
    plans = [dict(id=p, path=f"plans/{p}.md", sha256=pin(p)) for p in roster]
    binding = dict(repository=pin("checkout"), base=pin(wave)[:40], phase="01", wave=wave,
                   source_root="src", plans=plans)
    return dict(source="synthetic", project="sample", attempt=f"run-{wave}", first_attempt=True,
                binding=binding, input_id=pin(binding), files={p: [f"src/{p}.py"] for p in roster})


def request(snap):
    return dict(snapshot=snap, snapshot_sha256=pin(snap))


def packet(snap):
    return dict(method="partition-v1", question=QUESTION, slots=[1, 2, 3], snapshot=snap)


def risk(pair=AB, interface="api.py", role="reader", mechanism="bad_type"):
    return dict(pair=pair, interface=interface, role=role, mechanism=mechanism,
                reason="PRIVATE reader expects text", partition="Agree on the type before writing")


def key(statement):
    return {k: statement[k] for k in ("pair", "interface", "role", "mechanism")}


def event(statement, verdict="verified", second=None):
    return dict(key(statement), evidence=pin(key(statement)), verdict=verdict, second=second)


def witness(statement, kind="read"):
    return dict(key(statement), kind=kind)


def case(snap=None, guesses=((), (), ()), witnesses=(), first=(), events=()):
    pkt = packet(snap or snapshot())
    digest = pin(pkt)
    calls = [dict(packet_sha256=digest, submission=dict(call=i, status="ok", risks=list(rows)))
             for i, rows in enumerate(guesses, 1)]
    rules = dict(packet_sha256=digest, coverage="complete", prerequisites=[], overlap=[],
                 witnesses=list(witnesses))
    tracks = {p: pin(p)[:40] for p in pkt["snapshot"]["files"]}
    observed = dict(packet_sha256=digest, stage="first", coverage="complete", pairs=list(first),
                    candidate=pin("first")[:40] if len(tracks) > 1 else next(iter(tracks.values())),
                    tracks=tracks)
    repairs = dict(packet_sha256=digest, stage="repair", coverage="complete", events=list(events))
    return pinned(dict(packet=pkt, calls=calls, rules=rules, first=observed, repairs=repairs))


def pinned(data):
    data["pins"] = {k: pin(data[k]) for k in ("packet", "rules", "first", "repairs")}
    data["pins"]["calls"] = list(map(pin, data["calls"]))
    return data


def decision(waves, **changes):
    return dict(source="synthetic", packets=[w["pins"]["packet"] for w in waves],
                waves=waves, privacy_breach=False, budget_breach=False) | changes


def test_forecast_packet_and_seal_offline(tmp_path):
    script = tmp_path / "standalone.py"
    script.write_bytes(SCRIPT.read_bytes())
    snap = snapshot()
    data = case(snap, [[risk()], [], []])
    assert invoke("packet", request(snap), path=script, cwd=tmp_path) == dict(
        packet=packet(snap), packet_sha256=pin(packet(snap)))
    for call in data["calls"]:
        result = invoke("seal", dict(packet=data["packet"], **call), path=script, cwd=tmp_path)
        assert result == {"sha256": pin(call)}
    assert invoke("score", data, path=script, cwd=tmp_path)["statements"] == 1
    assert list(tmp_path.iterdir()) == [script]
    # Reject reads of project data, writes, launches or network access in all four modes.
    audit = """
import io, json, runpy, sys
tool = runpy.run_path(sys.argv[1])
cases = json.load(sys.stdin)
def guard(name, args):
    if name.startswith(('socket.', 'subprocess.', 'os.', 'open')):
        raise AssertionError(name)
sys.addaudithook(guard)
for command, value in cases.items():
    sys.argv[1:] = [command]
    sys.stdin = io.TextIOWrapper(io.BytesIO(json.dumps(value).encode()))
    assert tool['main']() == 0
"""
    values = dict(packet=request(snap), seal=dict(packet=data["packet"], **data["calls"][0]),
                  score=data, decision=decision([data]))
    run = subprocess.run([sys.executable, "-I", "-S", "-B", "-c", audit, script], cwd=tmp_path,
                         input=json.dumps(values), capture_output=True, text=True)
    assert run.returncode == 0 and "PRIVATE" not in run.stdout and not run.stderr, run.stderr


def test_forecast_allowlist_and_roster():
    snap = snapshot()
    value = request(snap)
    value["snapshot"]["attempt"] = "retry"
    invoke("packet", value, error=True)
    for target in ((), ("binding",), ("binding", "plans", 0), ("files",)):
        snap = snapshot()
        obj = snap
        for part in target:
            obj = obj[part]
        obj["review"] = "PRIVATE"
        invoke("packet", request(snap), error=True)
    for path in ("/tmp/key", "../outcome", "src/../answer", "C:\\key", "", ".git/config", "src/\nx"):
        snap = snapshot()
        snap["files"]["B"] = [path]
        invoke("packet", request(snap), error=True)
    for change in (dict(attempt="not an admission"), dict(project="PRIVATE review"),
                   dict(first_attempt=1), dict(source="review")):
        invoke("packet", request(snapshot() | change), error=True)
    snap = snapshot()
    snap["files"]["A"] = []
    invoke("packet", request(snap), error=True)
    for change in ("stale", "duplicate", "later", "omit", "order", "digest", "wave"):
        snap = snapshot()
        binding = snap["binding"]
        plans = binding["plans"]
        if change == "stale":
            binding["base"] = "0" * 40
        elif change == "duplicate":
            plans.append(plans[0])
        elif change == "later":
            snap["files"]["D"] = ["later.py"]
        elif change == "omit":
            plans.pop()
        elif change == "order":
            plans.reverse()
        elif change == "digest":
            plans[0]["sha256"] = "bad"
        else:
            binding["wave"] = True
        if change not in ("stale", "order"):
            snap["input_id"] = pin(binding)
        invoke("packet", request(snap), error=True)
    invoke("packet", dict(request(snapshot()), outcomes=[]), error=True)
    invoke("packet", '{"snapshot":{},"snapshot":{}}', error=True)
    invoke("packet", "PRIVATE", error=True)


def test_forecast_call_boundaries():
    data = case(guesses=[[risk()], [], []])
    call = dict(packet=data["packet"], **data["calls"][0])
    for change in (dict(call=True), dict(call=4), dict(call="1"), dict(status="missing"),
                   dict(status="failed"), dict(status="skip"), dict(risks=[risk()] * 3), dict(answer="PRIVATE")):
        invoke("seal", dict(call, submission=call["submission"] | change), error=True)
    for change in (dict(pair=["A", "D"]), dict(pair=["A", "A"]), dict(pair=[None, "B"]),
                   dict(pair=[]), dict(partition=" "), dict(reason=1), dict(role=None), dict(outcome="PRIVATE")):
        invoke("seal", dict(call, submission=call["submission"] | dict(risks=[risk() | change])), error=True)
    for change in (dict(question="PRIVATE"), dict(slots=[2, 1, 3]), dict(method="other")):
        modified = call["packet"] | change
        invoke("seal", dict(call, packet=modified, packet_sha256=pin(modified)), error=True)
    invoke("seal", dict(call, packet_sha256="0" * 64), error=True)


def test_forecast_external_pins_and_stage_identity():
    source = case(guesses=[[risk()], [], []], witnesses=[witness(risk())], first=[AB], events=[event(risk())])
    for section, field, value in (("packet", "question", "changed"), ("rules", "witnesses", []),
                                  ("first", "pairs", []), ("repairs", "events", [])):
        changed = deepcopy(source)
        changed[section][field] = value
        invoke("score", changed, error=True)
    for field, value in (("risks", [risk(BC)]), ("status", "failed"), ("call", 1)):
        changed = deepcopy(source)
        changed["calls"][1]["submission"][field] = value
        invoke("score", changed, error=True)
    for section in ("first", "rules", "repairs", "calls"):
        other = case(snapshot() | {"attempt": "restart", "first_attempt": False})
        changed = deepcopy(source)
        changed[section] = other[section]
        invoke("score", pinned(changed), error=True)
    for section, field, value in (("first", "stage", "repair"), ("repairs", "stage", "first"),
                                  ("first", "tracks", {"A": "a" * 40}), ("first", "pairs", [["A", "X"]]),
                                  ("rules", "witnesses", [witness(risk(None))]),
                                  ("rules", "overlap", [["B", "B"]]), ("first", "extra", "PRIVATE"),
                                  ("repairs", "events", [event(risk()), event(risk())])):
        changed = deepcopy(source)
        changed[section][field] = value
        invoke("score", pinned(changed), error=True)
    changed = deepcopy(source)
    tracks = changed["first"]["tracks"]
    tracks["A"], tracks["B"] = tracks["B"], tracks["A"]
    invoke("score", changed, error=True)
    for calls in ([source["calls"][0]] * 3, list(reversed(source["calls"])), source["calls"][:2]):
        invoke("score", pinned(dict(source, calls=calls)), error=True)
    changed = deepcopy(source)
    changed["calls"][0]["submission"]["risks"][0]["reason"] = "tampered"
    invoke("score", changed, error=True)


@pytest.mark.parametrize("answer", EXPECTED["bookshop"])
def test_forecast_frozen_bookshop(answer):
    wave = str(answer["wave"])
    rows = [[risk([a, b] if a else None, *fields) for a, b, *fields in call] for call in STATEMENTS[wave]]
    events = [event(risk(["01-01", "01-02"] if wave == "1" else None, *fields)) for fields in EVENTS[wave]]
    rules = [witness(rows[1][0], kind) for kind in ("read", "import")] if wave == "1" else []
    data = case(snapshot(int(wave), answer["roster"]), rows, rules, answer["first"], events)
    result = invoke("score", data)
    assert result["source"] == "synthetic" and result["complete"]
    assert result["statuses"] == ["ok"] * 3
    assert result["eligible"] is (wave == "1")
    for field in ("rule_events", "forecast_events", "verified_statements", "statements"):
        assert result[field] == answer[field]
    methods = result["methods"]
    assert set(methods) == {"prerequisites", "overlap", "read", "import", "symbol", "union",
                            "call_1", "call_2", "call_3", "forecast_vote", "forecast_and_union"}
    for name, metric in methods.items():
        assert metric["possible"] == answer["possible"]
        if name.startswith("call"):
            assert metric["pairs"] == sorted(r["pair"] for r in rows[int(name[-1])-1] if r["pair"])
        else:
            assert metric["pairs"] == answer.get(name, [])
        if metric["pairs"] and not name.startswith("call"):
            assert {k: metric[k] for k in ("hits", "misses", "extra", "precision", "recall")} == {
                k: answer[k] for k in ("hits", "misses", "extra", "precision", "recall")}
        else:
            assert metric["recall"] is None
            if not metric["pairs"]:
                assert metric["precision"] is None
    if wave == "2":
        for field in ("interface", "role", "mechanism"):
            changed = deepcopy(data)
            changed["calls"][0]["submission"]["risks"][0][field] += "_other"
            result = invoke("score", pinned(changed))
            assert result["verified_statements"] == 1 and result["forecast_events"] == 0
            for name, metric in methods.items():
                assert {k: v for k, v in metric.items() if k != "events"}.items() <= result["methods"][name].items()


def test_forecast_direction_and_vote():
    answer = EXPECTED["control"]
    data = case(guesses=[[risk(BC), risk(CA)], [risk(BC), risk(CA)], [risk(["B", "A"])]],
                first=answer["first"], witnesses=[witness(risk()), witness(risk(CA), "symbol")])
    data["rules"].update(overlap=[AB], prerequisites=[BC])
    result = invoke("score", pinned(data))
    m = result["methods"]
    assert m["overlap"]["pairs"] == [AB, ["B", "A"]] and m["prerequisites"]["pairs"] == [BC]
    assert m["read"]["pairs"] == [AB] and m["symbol"]["pairs"] == [CA]
    for name, key_name in (("forecast_vote", "vote"), ("union", "union")):
        assert m[name]["pairs"] == answer[key_name]
        assert m[name]["hits"] == m[name]["misses"] == m[name]["extra"] == 1
        assert m[name]["recall"] == m[name]["precision"] == .5
    assert answer["union_plus_vote"].items() <= m["forecast_and_union"].items()
    assert m["call_3"]["hits"] == 0 and result["verified_statements"] == 0


def test_forecast_distinct_events_and_disputes():
    a, b = risk(), risk(BC)
    events = [event(a), event(b)]
    single = invoke("score", case(guesses=[[a, b], [], []], events=events))
    assert single["verified_statements"] == 2 and single["forecast_events"] == 0
    assert single["methods"]["call_1"]["events"] == 0
    repeated = invoke("score", case(guesses=[[a, a], [], []], events=events))
    assert repeated["verified_statements"] == 2 and repeated["forecast_events"] == 0
    assert repeated["methods"]["forecast_vote"]["pairs"] == []
    for changed in (risk(BC), risk(None), risk(["B", "A"]), risk(role="writer"), risk(mechanism="other")):
        result = invoke("score", case(guesses=[[a], [changed], []], witnesses=[witness(changed)] if
                                     changed["pair"] else [], events=[event(a)]))
        assert result["verified_statements"] == 1 and result["rule_events"] == result["forecast_events"] == 0
    result = invoke("score", case(guesses=[[a, b], [a, b], []], events=events,
                                  witnesses=[witness(a), witness(a, "import")]))
    assert result["rule_events"] == 1 and result["forecast_events"] == 2 and result["incremental_events"] == 1
    assert result["methods"]["union"]["events"] == result["methods"]["import"]["events"] == 1
    assert result["methods"]["forecast_and_union"]["events"] == 2
    assert result["methods"]["call_1"]["events"] == 2
    assert result["methods"]["call_3"]["events"] == 0
    for other in (event(a) | {"pair": BC}, event(a) | {"evidence": pin("different")}):
        invoke("score", case(events=[event(a), other]), error=True)
    for second in (None, "verified", "unverified"):
        result = invoke("score", case(guesses=[[a], [a], []], events=[event(a, "disputed", second)]))
        assert result["complete"] is (second is not None)
        assert result["disputed"] == 1
        assert result["verified_statements"] == (2 if second == "verified" else 0)
        assert result["forecast_events"] == (1 if second == "verified" else 0)
        assert result["ledger"][0]["verdict"] == (second or "disputed")


def sample(*, more=False, rule_event=True, extras=2, misses=8):
    a, b, c = risk(), risk(BC), risk(None)
    witnesses = [witness(r) for r in [a, risk(CA), risk(["B", "A"])]]
    waves = []
    for i in range(10):
        guesses = [[b], [b], []] if i < extras else [[], [], []]
        if i == 0 and extras == 1:
            guesses = [[b, b], [b, b], [b]]
        if i >= 2 and misses:
            guesses[0].append(c)
            misses -= 1
        if i == 9 and misses:
            guesses[0].append(c)
        events = [event(b)] + ([event(a)] if rule_event and i == 0 else [])
        rows = witnesses + ([witness(risk(BC, role="other"))] if more and i == 0 else [])
        waves.append(case(snapshot(i + 1), guesses, rows, [BC], events))
    return waves


def test_forecast_exact_cutoffs():
    result = invoke("decision", decision(sample()))
    assert result["status"] == "measured" and result["recommendation"] == "unproven"
    assert result["rules"] == "retain" and result["model"] == "consider"
    assert [result[k] for k in ("waves", "possible", "flagged", "rule_events", "incremental_events",
                                "verified_statements", "statements")] == [10, 60, 30, 1, 2, 4, 12]
    assert invoke("decision", decision(sample(more=True)))["rules"] == "revise"
    assert invoke("decision", decision(sample(rule_event=False)))["rules"] == "revise"
    one = invoke("decision", decision(sample(extras=1)))
    assert one["verified_statements"] == 5 and one["model"] == "drop"
    assert invoke("decision", decision(sample(misses=9)))["model"] == "drop"
    abstain = invoke("decision", decision(sample(extras=0, misses=0)))
    assert abstain["statements"] == 0 and abstain["model"] == "drop"


def test_forecast_incomplete_or_ineligible():
    waves = sample()
    for field in ("privacy_breach", "budget_breach"):
        assert invoke("decision", decision([], **{field: True}))["status"] == "stop"
    for issue, replacement in (("sample_size", waves[:9]), ("repeat", waves[:9] + [waves[0]]),
                               ("repeat", waves[:9] + [case(snapshot(1) | {"attempt": "another"})]),
                               ("solo", waves[:9] + [case(snapshot(10, ["A"]))]),
                               ("restart", waves[:9] + [case(snapshot(10) | {"first_attempt": False})])):
        outcome = invoke("decision", decision(replacement))
        assert outcome["status"] == "inconclusive" and issue in outcome["issues"]
    invoke("decision", decision(waves, packets=decision(waves)["packets"][::-1]), error=True)
    invoke("decision", decision(waves, source="live"), error=True)
    for status in ("missing", "failed"):
        changed = deepcopy(waves)
        changed[0]["calls"][2]["submission"]["status"] = status
        result = invoke("score", pinned(changed[0]))
        assert not result["complete"] and result["statuses"] == ["ok", "ok", status]
        assert result["methods"]["call_3"]["pairs"] is None
        outcome = invoke("decision", decision(changed))
        assert outcome["status"] == "inconclusive" and "incomplete" in outcome["issues"]
        assert outcome["calls"] == {"ok": 29, status: 1}
    for section in ("rules", "first", "repairs"):
        changed = deepcopy(waves)
        changed[0][section]["coverage"] = "partial"
        result = invoke("score", pinned(changed[0]))
        assert not result["complete"]
        if section != "repairs":
            assert result["methods"]["union"]["extra"] is result["methods"]["union"]["misses"] is None
        assert invoke("decision", decision(changed))["status"] == "inconclusive"
    waves[0]["first"].update(coverage="unknown", candidate=None, tracks=None, pairs=None)
    result = invoke("score", pinned(waves[0]))
    assert result["methods"]["union"]["hits"] is None and not result["complete"]
    assert invoke("decision", decision(waves))["status"] == "inconclusive"
    missing = case(guesses=[[risk()], [], []])
    missing["repairs"].update(coverage="unknown", events=None)
    result = invoke("score", pinned(missing))
    assert not result["complete"] and result["ledger"][0]["verdict"] == "unknown"
    assert result["rule_events"] is result["forecast_events"] is result["incremental_events"] is None
    assert result["verified_statements"] is None
    invoke("score", pinned(dict(missing, repairs=missing["repairs"] | {"events": []})), error=True)


def test_forecast_public_inputs():
    demo = runpy.run_path(str(DEMO))
    for answer in EXPECTED["bookshop"]:
        wave = answer["wave"]
        data = demo["example"](wave)
        snap = data["packet"]["snapshot"]
        assert list(snap["files"]) == answer["roster"] and snap["binding"]["wave"] == wave
        observed = [[[*(r["pair"] or [None, None]), r["interface"], r["role"], r["mechanism"]]
                     for r in call["submission"]["risks"]] for call in data["calls"]]
        assert observed == STATEMENTS[str(wave)]
        assert [[e["interface"], e["role"], e["mechanism"]] for e in data["repairs"]["events"]] == EVENTS[str(wave)]
        assert data["first"]["pairs"] == answer["first"]
        result = invoke("score", data)
        for field in ("rule_events", "forecast_events", "statements", "verified_statements"):
            assert result[field] == answer[field]
        for name in ("prerequisites", "overlap", "read", "import", "symbol", "union", "forecast_vote",
                     "forecast_and_union"):
            assert result["methods"][name]["pairs"] == answer.get(name, [])
