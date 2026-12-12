"""Offline controls for the phase 3 controller's normal run path."""

from contextlib import contextmanager
from hashlib import sha256
import json
import tomllib

import pytest

import dependency_trial as trial


ROUTING_READY = {"method": "account/updated", "params": {
    "reason": "workspaceRoutingReady", "authMode": "chatgpt", "planType": "plus",
}}


class FakeServer:
    def __init__(self, slot, cwd, fault=None):
        self.slot, self.cwd, self.fault = slot, str(cwd), fault
        self.inbox, self.calls, self.turns = [], [], []
        self.threads = 0
        self.account_id = "fake-private-account"
        self.delivered = 0

    def send(self, message, deadline):
        method = message["method"]
        params = message.get("params", {})
        self.calls.append(method)
        if method == "initialized":
            return
        results = {
            "initialize": {"userAgent": "fake"},
            "account/read": {"requiresOpenaiAuth": True, "account": {
                "type": "apiKey" if self.fault == "auth" else "chatgpt",
                "planType": "free" if self.fault == "plan" else "plus",
                "email": "private@example.invalid",
            }},
            "account/rateLimits/read": {
                "ordinaryUsageAllowed": True,
                "rateLimits": {"primary": {"usedPercent": 29},
                               "credits": {"hasCredits": self.fault == "credits", "unlimited": False}},
            },
            "config/read": {"config": dict(trial.CONFIG)},
            "mcpServerStatus/list": {"data": []},
            "model/list": {"data": [] if self.fault == "model" else [{
                "model": trial.MODEL, "supportedReasoningEfforts": [{"reasoningEffort": "low"}],
            }]},
        }
        if method == "initialize" and self.fault == "credits":
            self.inbox.append({"method": "remoteControl/status/changed", "params": {
                "status": "disabled", "installationId": "private-installation", "serverName": "fake",
            }})
        if method == "account/read" and self.fault == "credits":
            self.inbox.append({"method": "account/updated", "params": {
                "authMode": "chatgpt", "planType": "plus",
            }})
        if method == "account/rateLimits/read":
            quota = results[method]
            delayed = {
                "delayed-ready": {},
                "delayed-wrong-reason": {"reason": "other"},
                "delayed-wrong-mode": {"authMode": "apiKey"},
                "delayed-wrong-plan": {"planType": "pro"},
                "delayed-denied": {},
            }
            if self.fault in delayed:
                self.inbox.append(dict(ROUTING_READY, params=ROUTING_READY["params"] | delayed[self.fault]))
            if self.fault == "no-permission":
                del quota["ordinaryUsageAllowed"]
            elif self.fault in {"denied-usage", "delayed-denied"}:
                quota["ordinaryUsageAllowed"] = False
            elif self.fault == "headroom":
                quota["rateLimitsByLimitId"] = {"other": {"secondary": {"usedPercent": 80}}}
            elif self.fault == "no-window":
                quota["rateLimits"]["primary"] = None
            elif self.fault == "invalid-window":
                quota["rateLimits"]["primary"]["usedPercent"] = True
            elif self.fault == "spend-limit":
                quota["rateLimits"]["spendControlReached"] = True
            elif self.fault == "individual-limit":
                quota["rateLimits"]["individualLimit"] = {
                    "remainingPercent": 0, "limit": "private-limit", "used": "private-used", "resetsAt": 1,
                }
            elif self.fault == "quota-account":
                quota["accountId"] = "different-private-account"
            elif self.fault == "quota-error":
                self.inbox.append({"id": message["id"], "error": {"message": "private provider error"}})
                return
        if method == "config/read":
            if self.fault in {"auth-change", "configWarning", "warning"}:
                event = "account/updated" if self.fault == "auth-change" else self.fault
                self.inbox.append({"method": event, "params": {"message": "private details"}})
            if self.fault == "paid-tier":
                results[method]["config"]["service_tier"] = "fast"
        if method == "thread/start":
            self.threads += 1
            results[method] = {
                "model": "other-model" if self.fault == "wrong-thread-model" else trial.MODEL,
                "modelProvider": "openai", "reasoningEffort": "low",
                "approvalPolicy": "never", "sandbox": {"type": "readOnly", "networkAccess": False},
                "cwd": self.cwd, "thread": {"id": f"private-thread-{self.threads}", "ephemeral": True,
                                            "cliVersion": trial.VERSION},
            }
        elif method == "turn/start":
            self.add_turn(message, params)
            return
        self.inbox.append({"id": message["id"], "result": results[method]})
        if method == "account/rateLimits/read" and self.fault == "late-ready":
            self.inbox.append(ROUTING_READY)

    def add_turn(self, message, params):
        self.turns.append(params)
        thread = params["threadId"]
        number = len(self.turns)
        turn = {"id": f"private-turn-{number}", "status": "inProgress", "items": []}
        text = "\n".join(part["text"] for part in params["input"])
        initial, latest = trial.REVISIONS
        current = latest if latest.digest in text else initial
        candidates = {
            "producer_field": latest.field, "signal": self.fault != "no-steer",
            "digest": current.digest, "field": current.field,
        }
        answer = {k: candidates[k] for k in params["outputSchema"]["required"]}
        editing = "field" in answer
        if self.fault == "invalid-answer" and editing:
            answer["field"] = "private-value"
        if self.fault == "unrecognized-digest" and editing:
            answer["digest"] = "0" * 64

        def event(method, **fields):
            return {"method": method, "params": {"threadId": thread, **fields}}

        if self.fault == "credits":
            self.inbox.extend([
                event("thread/name/updated", threadName="private-name"), event("thread/queue/changed"),
                event("model/safetyBuffering/updated", turnId=turn["id"], model=trial.MODEL,
                      reasons=[], showBufferingUi=False, useCases=[]),
                {"method": "account/rateLimits/updated", "params": {"rateLimits": {
                    "primary": {"usedPercent": 79}, "credits": {"hasCredits": True, "unlimited": False},
                }}},
            ])
        if self.fault == "foreign-thread":
            self.inbox.append({"method": "thread/queue/changed", "params": {"threadId": "private-foreign"}})
        if self.fault == "quota-update":
            self.inbox.append({"method": "account/rateLimits/updated", "params": {
                "rateLimits": {"primary": {"usedPercent": 80}},
            }})
        if self.fault == "dispatched-auth":
            self.inbox.append(ROUTING_READY)
        # Notifications can precede the turn/start reply; token updates are cumulative.
        count = 30 if number == (2 if self.slot.arm == "single" else 3) else 10
        complete = event("turn/completed", turn=dict(turn, status="completed"))
        usage = event("thread/tokenUsage/updated",
                      turnId="wrong" if self.fault == "identity" else turn["id"],
                      tokenUsage={"total": {"totalTokens": count}, "last": {"totalTokens": 7}})
        item = event("item/completed", turnId=turn["id"], item={
            "type": "commandExecution" if self.fault == "tool" or (
                self.fault == "reader-tool" and editing) else "agentMessage",
            "text": json.dumps(answer), "id": f"item-{number}", "phase": "final_answer",
        })
        failed = self.fault == "failed" or (self.fault == "reader-failed" and editing)
        if failed:
            complete["params"]["turn"].update(status="failed", error={"codexErrorInfo": "badRequest"})
            item = usage
        if self.fault in {"billing", "stream-quota"}:
            error = {"codexErrorInfo": "usageLimitExceeded"} if self.fault == "billing" else {
                "codexErrorInfo": {"responseStreamFailed": {"httpStatusCode": 400}},
                "message": "insufficient_quota",
            }
            complete["params"]["turn"].update(status="failed", error=error)
            item = usage
        ack = {"id": message["id"], "result": {"turn": turn}}
        if self.fault == "reader-timeout" and editing:
            self.inbox.append(ack)
            return
        self.inbox.extend([item, ack, complete] if number == 1 else [ack, item, complete])
        if (not failed and self.fault not in {"missing-tokens", "billing", "stream-quota"}
                and not (self.fault == "missing-final-usage" and editing)):
            if self.fault == "bad-usage":
                usage["params"]["tokenUsage"]["total"]["totalTokens"] = True
            self.inbox.append(usage)

    def read(self, deadline):
        if not self.inbox:
            raise trial.TrialError("timeout")
        message = self.inbox.pop(0)
        if message.get("method") == "item/completed":
            self.delivered += 1
            if self.slot.arm != "single" and self.delivered == 1:
                assert len(self.turns) == 2
        return message


def execute(tmp_path, fault_for=lambda slot: None, stop_after=None):
    servers = []
    counts = iter(range(100_000))

    @contextmanager
    def connect(slot, cwd):
        server = FakeServer(slot, cwd, fault_for(slot))
        servers.append(server)
        try:
            yield server
        finally:
            server.cleanup_at = next(counts)

    trial.run_trial(tmp_path, connect, clock=lambda: next(counts), limit=stop_after)
    return trial.load_rows(tmp_path), servers


def reviews(rows):
    return {row["review_key"]: {"verdict": "pass", "elapsed_ns": 100} for row in rows}


def test_schedule():
    slots = trial.schedule()
    assert len({s.key for s in slots}) == 18
    assert [(s.fixture, s.repeat, s.arm) for s in slots[::3]] == [
        (fixture, repeat, "single")
        for fixture in ("dependent", "independent") for repeat in (1, 2, 3)
    ]
    assert [s.arm for s in slots[1::3]] == [
        "native", "routed", "native", "routed", "native", "routed",
    ]


def test_run_keeps_threads_usage_clocks_and_mapping_separate(tmp_path):
    rows, servers = execute(tmp_path)
    assert len(rows) == 18
    for row, server in zip(rows, servers):
        assert row["total_tokens"] == (30 if row["arm"] == "single" else 40)
        assert row["focused_exit"] == row["integration_exit"] == 0
        assert row["mapping"]["submitted"] == row["mapping"]["expected"]
        assert row["elapsed_ns"] == next(e["at_ns"] for e in row["events"] if e["kind"] == "reader_reply")
        assert row["evaluation_ns"] > 0
        ids = [turn["threadId"] for turn in server.turns]
        assert ids[-1] == ids[-2]
        assert len(set(ids)) == (1 if row["arm"] == "single" else 2)
    assert "private-thread" not in json.dumps(rows)
    assert "private@example" not in json.dumps(rows)
    assert "fake-private-account" not in json.dumps(rows)


def test_included_usage_with_credits_and_routine_events(tmp_path, capsys):
    rows, _ = execute(tmp_path, lambda _: "credits", stop_after=2)
    assert [(row["status"], row["total_tokens"]) for row in rows] == [("completed", 30), ("completed", 40)]
    assert all(row["focused_exit"] == row["integration_exit"] == 0 for row in rows)
    assert "private-" not in json.dumps(rows)
    assert capsys.readouterr().err == ""


def test_matching_routing_ready_before_initial_quota_response(tmp_path):
    rows, servers = execute(tmp_path, lambda _: "delayed-ready", stop_after=1)
    assert rows[0]["status"] == "completed"
    assert servers[0].calls.count("account/rateLimits/read") == 1


@pytest.mark.parametrize("fault, reason", [
    ("delayed-wrong-reason", "authentication"), ("delayed-wrong-mode", "authentication"),
    ("delayed-wrong-plan", "authentication"), ("late-ready", "authentication"),
    ("delayed-denied", "provider"),
])
def test_routing_ready_does_not_bypass_initial_qualification(tmp_path, fault, reason):
    rows, servers = execute(tmp_path, lambda _: fault)
    assert len(rows) == len(servers) == 1
    assert rows[0]["halt"] and rows[0]["failure"] == reason
    assert not servers[0].turns


def test_launcher_disables_agents_without_deprecated_feature():
    config = tomllib.loads(trial.APP_SERVER_CONFIG)
    assert config["agents"]["enabled"] is False
    assert config["features"]["multi_agent_v2"] is False
    assert "multi_agent" not in config["features"]


def test_missed_steering_uses_pilot_and_preserves_stale_proposal(tmp_path):
    rows, servers = execute(tmp_path, lambda slot: "no-steer")
    native, routed = rows[1:3]
    assert (native["stale_edits"], native["missed_dependencies"]) == (1, 1)
    assert native["verified_use_ns"] == "none"
    assert native["focused_exit"] == 0 and native["integration_exit"] == 1
    assert native["mapping"]["submitted"] == native["mapping"]["initial"]
    assert routed["stale_edits"] == routed["integration_exit"] == 0
    assert routed["publication_ns"] <= routed["relay_ns"] < routed["verified_use_ns"]
    assert rows[10]["verified_use_ns"] == "inapplicable"
    assert servers[1].turns[:2] == servers[2].turns[:2]
    assert trial.summarize(rows, reviews(rows))["decision"] == "adopt"


@pytest.mark.parametrize("assignment, fault, reason, tokens, stale, decision", [
    ("independent-1-routed", "invalid-answer", "worker_output", 40, 0, "retain_native"),
    ("dependent-1-single", "invalid-answer", "worker_output", 30, 0, "adopt"),
    ("dependent-1-routed", "reader-failed", "turn_failed", 40, 0, "retain_native"),
    ("dependent-1-routed", "reader-tool", "tool", None, 0, "inconclusive"),
    ("dependent-1-routed", "reader-timeout", "timeout", None, None, "inconclusive"),
])
def test_reader_refusal_and_lost_observations(tmp_path, assignment, fault, reason, tokens, stale, decision):
    rows, _ = execute(tmp_path, lambda slot: fault if slot.key == assignment else "no-steer")
    row = next(row for row in rows if row["assignment"] == assignment)
    assert row["status"] == "failed" and row["failure"] == reason
    assert row["focused_exit"] == row["integration_exit"] == "blocked"
    assert row["mapping"]["submitted"] is None
    assert row["total_tokens"] == tokens
    assert row["stale_edits"] == stale
    if row["fixture"] == "dependent":
        assert row["missed_dependencies"] == (None if stale is None else 1)
        assert row["verified_use_ns"] == (None if stale is None else "none")
    summary = trial.summarize(rows, reviews(rows))
    assert summary["decision"] == decision


def test_unrecognized_digest_only_leaves_staleness_unknown_for_dependent_edit(tmp_path):
    rows, _ = execute(tmp_path, lambda _: "unrecognized-digest")
    for row in rows:
        assert row["mapping"]["submitted"] is not None
        assert row["reported_digest"] == "unrecognized"
        assert row["stale_edits"] == (None if row["fixture"] == "dependent" else 0)
        assert row["integration_exit"] == 1


@pytest.mark.parametrize("fault, reason, terminal", [
    ("auth", "authentication", True), ("plan", "authentication", True),
    ("auth-change", "authentication", True), ("quota-account", "quota_account", True),
    ("model", "model", True), ("wrong-thread-model", "model", True),
    ("no-permission", "provider", True), ("denied-usage", "provider", True),
    ("headroom", "provider", True), ("no-window", "provider", True),
    ("invalid-window", "provider", True), ("spend-limit", "provider", True),
    ("individual-limit", "provider", True),
    ("quota-error", "provider", True), ("quota-update", "provider", True),
    ("configWarning", "configuration", True), ("warning", "configuration", True),
    ("paid-tier", "configuration", True), ("foreign-thread", "identity", False),
    ("bad-usage", "usage", False),
    ("billing", "provider", True), ("stream-quota", "provider", True), ("identity", "identity", False),
    ("tool", "tool", False), ("missing-tokens", "timeout", False),
    ("failed", "turn_failed", False), ("invalid-answer", "worker_output", False),
])
def test_preserves_failed_reservations(tmp_path, fault, reason, terminal):
    rows, servers = execute(tmp_path, lambda _: fault, stop_after=1)
    assert len(servers) == len(rows) == 1
    row = rows[0]
    assert row["status"] == "failed" and row["failure"] == reason
    assert row["focused_exit"] == row["integration_exit"] == "blocked"
    if fault not in {"billing", "stream-quota", "quota-update"} and terminal:
        assert servers[0].turns == []
        assert row["total_tokens"] == 0
    else:
        assert row["total_tokens"] == {
            "billing": 10, "stream-quota": 10, "failed": 10, "invalid-answer": 30,
        }.get(fault)
    assert row["retries"] == 0
    assert row["elapsed_ns"] < servers[0].cleanup_at
    assert row["halt"] == terminal
    next_rows, next_servers = execute(tmp_path, stop_after=1)
    assert next_rows[0] == row
    assert len(next_servers) == (0 if terminal else 1)
    if next_servers:
        assert next_servers[0].slot.key != row["assignment"]


@pytest.mark.parametrize("error, halt", [
    ({"codexErrorInfo": "badRequest"}, False),
    ({"codexErrorInfo": {"responseStreamFailed": {"httpStatusCode": 400}}}, False),
    ({"codexErrorInfo": {"responseStreamFailed": {"httpStatusCode": 429}}}, True),
    ({"codexErrorInfo": {"responseStreamFailed": {"httpStatusCode": "429"}}}, True),
    ({"codexErrorInfo": {"responseStreamFailed": {"httpStatusCode": []}}}, True),
    ({"codexErrorInfo": {"responseStreamFailed": {}}}, True),
    ({"codexErrorInfo": {"responseStreamFailed": {"httpStatusCode": 400}, "other": {}}}, True),
    ({"codexErrorInfo": {"unauthorized": {"httpStatusCode": 400}}}, True),
    ({"codexErrorInfo": {}}, True),
    ({"codexErrorInfo": []}, True),
    ({"codexErrorInfo": "unknown"}, True),
    (None, True),
    (["malformed"], True),
])
def test_provider_error_halts_on_limit_or_uncertain_payload(error, halt):
    with pytest.raises(trial.TrialError, match="provider" if halt else "turn_failed") as exc:
        trial.provider_error(error, "turn_failed")
    assert exc.value.halt is halt


@pytest.mark.parametrize("method, diagnostic", [
    ("thread/unexpected", "thread/unexpected\n"), ("item/completed", "item/completed\n"),
    ("thread/changed\nprivate payload", ""), ("thread/private-id-123", ""), (7, ""),
])
def test_failed_event_diagnostic_only_names_safe_methods(tmp_path, capsys, method, diagnostic):
    server = FakeServer(trial.schedule()[0], tmp_path)
    server.inbox.append({"method": method, "params": {"threadId": "private-thread"}})
    client = trial.Client(server, lambda: 0, 10, None)
    with pytest.raises(trial.TrialError):
        client.read()
    assert capsys.readouterr().err == diagnostic


def test_summary_thresholds_review_and_missing_observations(tmp_path):
    rows, _ = execute(tmp_path, lambda slot: "no-steer")
    verdicts = reviews(rows)
    for row in rows:
        row["evaluation_ns"] = 10**15
        verdicts[row["review_key"]]["elapsed_ns"] = 10**16
        if row["fixture"] == "independent" and row["arm"] != "single":
            row["total_tokens"] = row["elapsed_ns"] = 100 if row["arm"] == "native" else 110
        if row["fixture"] == "dependent" and row["arm"] == "routed":
            row.update(publication_ns=10, relay_ns=16, verified_use_ns=30)
    summary = trial.summarize(rows, verdicts)
    assert summary["decision"] == "adopt" and summary["propose_direct_delivery"]
    assert len(summary["pairs"]) == 6 and summary["relay_ratios"] == [0.3] * 3
    assert trial.summarize(rows[:-1], reviews(rows[:-1]))["decision"] == "blocked"
    assert trial.summarize(rows, {})["decision"] == "inconclusive"
    verdicts[rows[2]["review_key"]]["verdict"] = "fail"
    assert trial.summarize(rows, verdicts)["decision"] == "retain_native"
    verdicts[rows[2]["review_key"]]["verdict"] = "pass"
    rows[2]["verified_use_ns"] = 10
    assert trial.summarize(rows, verdicts)["relay_ratios"] == [None, 0.3, 0.3]
    assert trial.summarize(rows, verdicts)["decision"] == "adopt"
    rows[11]["total_tokens"] = 0
    assert trial.summarize(rows, verdicts)["decision"] == "inconclusive"
    rows[11]["total_tokens"] = rows[0]["message_count"] = None
    assert trial.summarize(rows, verdicts)["decision"] == "inconclusive"


def test_packets_are_individually_keyed_and_masked(tmp_path):
    rows, _ = execute(tmp_path, stop_after=3)
    packets = trial.export_packets(rows)
    assert packets.keys() == reviews(rows).keys()
    for packet in packets.values():
        assert "mapping" in packet and "artifacts" in packet
        assert not {"arm", "assignment", "repeat", "events", "total_tokens", "review"} & packet.keys()
    with pytest.raises(trial.TrialError, match="review"):
        trial.summarize(rows, {"unissued": {"verdict": "pass", "elapsed_ns": 0}})


def test_stale_classification_agrees_with_r1_oracle(tmp_path):
    from test_dependency_routing import score_fixture

    rows, _ = execute(tmp_path, lambda _: "no-steer", stop_after=10)
    for row, replay in zip((rows[1], rows[2], rows[9]), ("dependent", "latest", "independent")):
        r1 = score_fixture(trial.FIXTURES, replay)
        assert row["stale_edits"] == sum(entry.startswith("stale-edit:") for entry in r1)


def test_final_reply_survives_missing_usage_and_no_replacement(tmp_path):
    rows, _ = execute(tmp_path, lambda slot: "missing-final-usage", stop_after=3)
    for row in rows:
        assert row["status"] == "failed" and row["failure"] == "timeout"
        assert row["total_tokens"] is None
        assert row["mapping"]["submitted"] is not None
        assert row["focused_exit"] == row["integration_exit"] == "blocked"
    continued, servers = execute(tmp_path, stop_after=1)
    assert continued[:3] == rows
    assert servers[0].slot.repeat == 2


def test_cli_packet_to_summary(tmp_path, monkeypatch, capsys):
    rows, _ = execute(tmp_path, stop_after=3)
    journal = ["--journal", str(tmp_path)]
    monkeypatch.setattr("sys.argv", ["dependency_trial.py", "packets", *journal])
    assert trial.main() == 0
    assert json.loads(capsys.readouterr().out).keys() == reviews(rows).keys()
    verdict_file = tmp_path / "verdicts.json"
    verdict_file.write_text(json.dumps(reviews(rows)))
    monkeypatch.setattr("sys.argv", ["dependency_trial.py", "summary", *journal,
                                     "--verdicts", str(verdict_file)])
    assert trial.main() == 0
    summary = json.loads(capsys.readouterr().out)
    assert summary["decision"] == "blocked"
    assert len(summary["missing_slots"]) == 15


def test_cli_limit_continues_same_journal(tmp_path, monkeypatch, capsys):
    servers = []

    @contextmanager
    def connect(slot, cwd):
        server = FakeServer(slot, cwd, "billing" if len(servers) == 2 else None)
        servers.append(server)
        yield server

    monkeypatch.setattr(trial, "live_connection", lambda *_: connect)
    argv = ["dependency_trial.py", "run", "--journal", str(tmp_path), "--auth-file", "unused", "--limit"]
    for bad_limit in ("0", "-1", "1.5"):
        monkeypatch.setattr("sys.argv", argv + [bad_limit])
        with pytest.raises(SystemExit, match="2"):
            trial.main()
    assert not servers
    capsys.readouterr()
    monkeypatch.setattr("sys.argv", argv + ["1"])
    for count, status in ((1, 0), (2, 0), (3, 1), (3, 1)):
        assert trial.main() == status
        assert json.loads(capsys.readouterr().out) == {"attempted": count, "halted": bool(status)}
        assert [server.slot for server in servers] == trial.schedule()[:count]


@pytest.mark.parametrize("new_fault", [None, "auth-change"])
def test_cli_resume_acknowledges_only_exact_historical_halt(tmp_path, monkeypatch, capsys, new_fault):
    slots = trial.schedule()
    rows, _ = execute(tmp_path, lambda slot: "auth-change" if slot == slots[8] else None)
    assert len(rows) == 9 and rows[-1]["halt"] and not rows[-1]["assignment_dispatched"]
    reserved = {path: path.read_bytes() for path in tmp_path.glob("*/result.json")}
    artifact = tmp_path / slots[8].key / "result.json"
    digest = sha256(reserved[artifact]).hexdigest()
    servers = []

    @contextmanager
    def connect(slot, cwd):
        servers.append(slot)
        yield FakeServer(slot, cwd, new_fault if slot == slots[9] else None)

    monkeypatch.setattr(trial, "live_connection", lambda *_: connect)
    argv = ["dependency_trial.py", "run", "--journal", str(tmp_path), "--auth-file", "unused"]
    monkeypatch.setattr("sys.argv", argv)
    assert trial.main() == 1
    assert json.loads(capsys.readouterr().out) == {"attempted": 9, "halted": True}
    for wrong in ("0" * 64, sha256(reserved[artifact].rstrip()).hexdigest()):
        monkeypatch.setattr("sys.argv", argv + ["--resume-auth-sha256", wrong])
        with pytest.raises(SystemExit, match="2"):
            trial.main()
        assert capsys.readouterr().err == "dependency trial: resume_auth_sha256\n"
    assert not servers
    assert {path: path.read_bytes() for path in tmp_path.glob("*/result.json")} == reserved
    monkeypatch.setattr("sys.argv", argv + ["--resume-auth-sha256", digest])
    count = 10 if new_fault else 18
    assert trial.main() == int(bool(new_fault))
    assert json.loads(capsys.readouterr().out) == {"attempted": count, "halted": bool(new_fault)}
    assert servers == slots[9:count]
    assert all(path.read_bytes() == raw for path, raw in reserved.items())
    if new_fault:
        with pytest.raises(SystemExit, match="2"):
            trial.main()
        assert servers == slots[9:count]


@pytest.mark.parametrize("fault", ["billing", "denied-usage", "quota-account", "dispatched-auth", None])
def test_cli_resume_rejects_ineligible_record(tmp_path, monkeypatch, capsys, fault):
    rows, _ = execute(tmp_path, lambda _: fault, stop_after=1)
    artifact = tmp_path / rows[0]["assignment"] / "result.json"
    raw = artifact.read_bytes()

    def unexpected_connect(*_):
        pytest.fail("ineligible continuation opened a connection")

    monkeypatch.setattr(trial, "live_connection", lambda *_: unexpected_connect)
    monkeypatch.setattr("sys.argv", [
        "dependency_trial.py", "run", "--journal", str(tmp_path), "--auth-file", "unused",
        "--resume-auth-sha256", sha256(raw).hexdigest(),
    ])
    with pytest.raises(SystemExit, match="2"):
        trial.main()
    assert capsys.readouterr().err.endswith("dependency trial: resume_auth_sha256\n")
    assert list(tmp_path.glob("*/result.json")) == [artifact]
    assert artifact.read_bytes() == raw
