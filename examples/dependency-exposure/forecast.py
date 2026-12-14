"""Reproduce two synthetic shadow scores from the bookshop snapshots, offline."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
TOOL = HERE.parents[1] / "plugins/dvtp/skills/dependency-exposure/scripts/partition_forecast.py"
PLANS = ".planning/phases/01-book-import"
PAIR = ["01-01", "01-02"]
POLICY = "src/books/stops/policy.py"
OFFERS = "src/books/stops/offers.py"
TRANSLATE = "src/books/translate.py"


def digest(value):
    raw = (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()
    return hashlib.sha256(raw).hexdigest()


def content(name):
    return hashlib.sha256((HERE / name).read_bytes()).hexdigest()


def run(command, value):
    result = subprocess.run([sys.executable, "-I", "-S", "-B", TOOL, command],
                            input=json.dumps(value), capture_output=True, text=True)
    if result.returncode:
        sys.exit(result.stderr.strip())
    return json.loads(result.stdout)


def snapshot(wave):
    """Project the preview onto stable content IDs instead of temporary checkout IDs."""
    files = ({"01-01": ["src/books/stops/"], "01-02": [TRANSLATE], "01-03": ["src/books/covers.py"]}
             if wave == 1 else {"01-04": ["src/books/save_run.py"]})
    plans = []
    for name in files:
        path = f"{PLANS}/{name}-PLAN.md"
        plans.append(dict(id=name, path=path, sha256=content("before/" + path)))
    inputs = [POLICY, TRANSLATE, "src/books/covers.py", *(f"{PLANS}/01-0{i}-PLAN.md" for i in range(1, 5))]
    base = digest({name: content("before/" + name) for name in inputs})
    binding = dict(repository=digest("bookshop"), base=base, phase="01", wave=wave,
                   source_root="src", plans=plans)
    return dict(project="bookshop", source="synthetic", attempt=f"bookshop-{wave}", first_attempt=True,
                binding=binding, input_id=digest(binding), files=files)


def scripted_calls(wave):
    """These prewritten answers never enter the prediction packet."""
    if wave == 1:
        helper = dict(pair=PAIR, interface=OFFERS, role="translator", mechanism="duplicate_check",
                      reason="A local spending test will duplicate the stop decision.",
                      partition="Agree on a single helper before splitting the work.")
        constant = dict(pair=PAIR, interface=POLICY, role="translator", mechanism="missing_constant",
                        reason="The translator will import a constant the policy lacks.",
                        partition="Define the limit before translation.")
        reverse = dict(pair=PAIR[::-1], interface=TRANSLATE, role="catalog", mechanism="missing_copy",
                       reason="A missing description will stall the catalog.",
                       partition="Translate before importing.")
        return [[helper], [constant, reverse], []]
    reader = dict(pair=None, interface="run.json", role="reader", mechanism="unknown_field",
                  reason="The reader will reject the new field.", partition="Add a reader check with the writer.")
    writer = dict(pair=None, interface="run.json", role="writer", mechanism="unknown_field",
                  reason="The writer will reject its new key.", partition="Test saving first.")
    return [[reader], [dict(reader, reason="Loading the saved job will fail on an extra key."), writer], []]


def observations(wave, packet_hash):
    """Project the original preview, first integration and independently documented repairs."""
    witnesses = []
    if wave == 1:
        for kind in ("read", "import"):
            witnesses.append(dict(kind=kind, pair=PAIR, interface=POLICY, role=None, mechanism=None))
        tracks = {"01-01": content("first/" + POLICY), "01-02": content("first/" + TRANSLATE),
                  "01-03": content("first/src/books/covers.py")}
        candidate = digest(tracks)
        event = dict(pair=PAIR, interface=OFFERS, role="translator", mechanism="duplicate_check",
                     evidence=digest([content("repair/" + OFFERS), content("repair/" + TRANSLATE)]))
    else:
        candidate = digest({"limit": 5, "stop_notice": "Ask before spending"})
        tracks = {"01-04": candidate}
        event = dict(pair=None, interface="run.json", role="reader", mechanism="unknown_field",
                     evidence=digest([content("round_trip.py"), content(f"repair/{PLANS}/01-05-PLAN.md")]))
    common = dict(packet_sha256=packet_hash, coverage="complete")
    return dict(rules=dict(**common, witnesses=witnesses, overlap=[], prerequisites=[]),
                first=dict(**common, stage="first", candidate=candidate, tracks=tracks, pairs=[]),
                repairs=dict(**common, stage="repair", events=[dict(event, verdict="verified", second=None)]))


def example(wave):
    pins = json.loads((HERE / "forecast-pins.json").read_bytes())[str(wave)]
    prepared = run("packet", dict(snapshot=snapshot(wave), snapshot_sha256=pins.pop("snapshot")))
    calls = []
    for i, risks in enumerate(scripted_calls(wave), 1):
        body = dict(call=i, status="ok", risks=risks)
        sealed = run("seal", dict(prepared, submission=body))
        if sealed["sha256"] != pins["calls"][i - 1]:
            sys.exit("Scripted call changed.")
        calls.append(dict(packet_sha256=prepared["packet_sha256"], submission=body))
    return dict(packet=prepared["packet"], calls=calls, pins=pins, **observations(wave, pins["packet"]))


def main():
    waves = [example(1), example(2)]
    print("Synthetic forecasts · no model calls")
    for i, wave in enumerate(waves, 1):
        score = run("score", wave)
        union = score["methods"]["union"]
        vote = score["methods"]["forecast_vote"]
        print(f'Wave {i} · {vote["possible"]} possible pairs')
        print(f'  Rule pairs {len(union["pairs"])} · voted pairs {len(vote["pairs"])}')
        print(f'  Voted first hits {vote["hits"]} · extra alerts {vote["extra"]}')
        print(f'  Verified statements {score["verified_statements"]}/{score["statements"]}')
        print(f'  Rule repairs {score["rule_events"]} · additional voted repairs {score["incremental_events"]}')
    decision = run("decision", dict(source="synthetic", waves=waves, privacy_breach=False,
                                    budget_breach=False, packets=[w["pins"]["packet"] for w in waves]))
    print(f'Model benefit remains {decision["recommendation"]}.')


if __name__ == "__main__":
    main()
