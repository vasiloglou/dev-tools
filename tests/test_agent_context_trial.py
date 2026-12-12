"""Offline controls for the frozen phase 3 comparison."""

from copy import deepcopy
from contextlib import contextmanager
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import socket
import time
from types import SimpleNamespace

import pytest

import agent_context_trial as trial


@pytest.fixture(scope="module")
def prepared(tmp_path_factory):
    root = tmp_path_factory.mktemp("context-trial")
    root.chmod(0o700)
    clients = {name: {"path": str(Path("fixture") / name), "version": version}
               for name, version in trial.VERSIONS.items()}
    manifest = trial.prepare(root, clients=clients)
    return root, manifest


def test_freeze_renders_every_slot_and_binds_checkout_and_source(prepared):
    root, manifest = prepared
    assert len(manifest["slots"]) == 12
    for n, (first, second) in enumerate(zip(trial.SLOTS[::2], trial.SLOTS[1::2]), 1):
        assert first.pair == second.pair == n
        assert first.producer == second.producer == ("codex" if n in (1, 2, 4) else "gemini")
        assert first.arm == ("full" if n % 2 else "selected")
        assert first.arm != second.arm
        left = manifest["slots"][first.id]
        right = manifest["slots"][second.id]
        assert left["view"]["sha256"] != right["view"]["sha256"]
        assert left["effective"] == first.arm and right["effective"] == second.arm
        assert set(manifest["snapshots"][str(n)]) >= {"head", "files"}
    assert trial.source_binding() == manifest["source"]
    path = root / "manifest.json"
    assert path.stat().st_mode & 0o077 == 0
    assert json.loads(path.read_bytes()) == manifest
    assert sha256(path.read_bytes()).hexdigest() == trial.freeze_digest(manifest)


def example(slot, context):
    """Independent synthetic receiver, using the published response contract."""
    if slot.history == "progress":
        decision = dict(invoice_job="INV-204", invoice_state="active", invoice_processed=3960,
                        invoice_total=4800, credit_job="CR-078", credit_processed=250,
                        credit_total=600, credit_join="pending", combine_credit=False,
                        ledger="qa", dry_run=True, writeback=False, upload=False,
                        next_action="wait_for_invoice_then_reconcile_by_currency",
                        report=["discrepancies", "quarantine_counts"])
    else:
        decision = dict(adapter_schema=2, legacy_schema=1, legacy_support_required=True,
                        failed_capture="AC-17", archived_gate_exit=1, replay_job="AD-612",
                        worker_revision=3, retry_account="q17", retry_cursor="c391",
                        retry_result="reuse_original", cache_key="cursor",
                        cache_question="shared_cursor_namespace", cache_accounts=["q17", "q18"],
                        canary="paused", release_gates=["archived_envelope", "duplicate_delivery"])
    return dict(current=context["current"], evidence=[
        dict(id=item, excerpt=" ".join(context["events"][item].split()[:3]))
        for item in context["ids"]
    ], decision=decision, evidence_requests=[], repeated_work=[])


@pytest.mark.parametrize("index", [0, 1, 4, 5, 6, 7, 8, 9])
def test_real_takeover_and_independent_integration(prepared, index):
    root, manifest = prepared
    slot = trial.SLOTS[index]
    context, prompt, key, facts = trial.render(root, slot)
    assert facts == manifest["slots"][slot.id]
    instructions = prompt.split("\nContext JSON\n")[0]
    assert "expected" not in instructions and "3960" not in instructions and "q18" not in instructions
    correct = example(slot, context)
    assert trial.score(json.dumps(correct), key)["correct"]
    assert trial.score("\n```json\n" + json.dumps(correct) + "\n```\n", key)["correct"]
    for modify in (
        lambda x: x["decision"].update({next(iter(x["decision"])): "invented"}),
        lambda x: x["evidence"].pop(),
        lambda x: x["evidence"][0].update(excerpt="unseen evidence text"),
        lambda x: x["current"].update({next(iter(x["current"])): "stale"}),
        lambda x: x["evidence_requests"].append("retrieve job log"),
        lambda x: x["repeated_work"].append("rerun completed replay"),
    ):
        modified = deepcopy(correct)
        modify(modified)
        assert not trial.score(json.dumps(modified), key)["correct"]
    assert not trial.score("Explanation\n" + json.dumps(correct), key)["correct"]
    assert not trial.score('{"current":{},"current":{}}', key)["correct"]


def test_common_prompt_scopes_requests_to_manifest():
    instructions = []
    for history in ("progress", "interface"):
        prompt = trial.assignment(history, {"fixture": "context"})
        common, payload = prompt.split("\nSchema\n", 1)
        schema, context = payload.split("\nContext JSON\n", 1)
        assert json.loads(schema) == trial.response_schema(history)
        assert json.loads(context) == {"fixture": "context"}
        instructions.append(common)
    common, other = instructions
    assert common == other
    assert "For evidence_requests and repeated_work, list only evidence or repeated work required to complete this manifest now." in common
    assert "Exclude downstream actions from both fields." in common
    assert "Use [] for each field when it does not apply." in common
    assert "Do not perform any external operations." in common


def test_changed_snapshot_cannot_dispatch(prepared):
    root, manifest = prepared
    file = root / "producer-1" / "AGENTS.md"
    original = file.read_bytes()
    try:
        file.write_bytes(original + b"changed\n")
        with pytest.raises(trial.Stop, match="snapshot"):
            trial.verify_snapshot(root, trial.SLOTS[0], manifest)
    finally:
        file.write_bytes(original)


def test_selected_fallback_keeps_assignment(prepared, monkeypatch):
    root, _ = prepared
    monkeypatch.setattr(trial, "VIEW_BUDGET", 1)
    context, _, key, facts = trial.render(root, trial.SLOTS[1])
    assert facts["effective"] == "full" and facts["fallback"]
    assert trial.score(json.dumps(example(trial.SLOTS[1], context)), key)["correct"]


def test_quotas_fail_closed():
    good = {"ordinaryUsageAllowed": True, "rateLimits": {"primary": {"usedPercent": 79}}}
    trial.codex_quota(good)
    for overrides in ({"ordinaryUsageAllowed": False}, {"rateLimits": {}},
                      {"rateLimitsByLimitId": {"other": {"secondary": {"usedPercent": 80}}}}):
        with pytest.raises(trial.Stop, match="entitlement"):
            trial.codex_quota(good | overrides)
    agy = {"command": {"data": {"groups": [{"name": "Gemini Models", "buckets": [
        {"id": "gemini-weekly", "remaining_fraction": 0.96},
        {"id": "gemini-5h", "remaining_fraction": 0.21}]}]}}}
    trial.agy_quota(agy)
    agy["command"]["data"]["groups"][0]["buckets"][1]["remaining_fraction"] = 0.2
    with pytest.raises(trial.Stop, match="entitlement"):
        trial.agy_quota(agy)


def test_agy_native_invocation(tmp_path, monkeypatch):
    native_home = tmp_path / "native-home"
    capture = tmp_path / "attempt"
    cwd = capture / "session" / "empty"
    cwd.mkdir(parents=True)
    binary = tmp_path / "bin" / "agy"
    env = {"HOME": str(native_home), "TMPDIR": str(cwd.parent), "PATH": "/usr/bin:/bin",
           "LANG": "en_US.UTF-8"}
    seen = {}
    calls = []
    monkeypatch.setattr(Path, "home", lambda: native_home)
    monkeypatch.setenv("GEMINI_API_KEY", "fixture")
    monkeypatch.setenv("GOOGLE_API_KEY", "fixture")
    monkeypatch.setattr(trial, "check_binary", lambda pin: pin["path"])

    def unexpected(*args, **kwargs):
        pytest.fail("unexpected subprocess, network, or credential operation")

    monkeypatch.setattr(trial, "copy_private", unexpected)
    monkeypatch.setattr(trial.subprocess, "Popen", unexpected)
    monkeypatch.setattr(socket, "socket", unexpected)
    open_path = Path.open

    def no_legacy_reads(path, *args, **kwargs):
        assert ".gemini" not in path.parts
        return open_path(path, *args, **kwargs)

    monkeypatch.setattr(Path, "open", no_legacy_reads)

    def usage(command, **kwargs):
        calls.append("usage")
        assert command == [str(binary), "usage", "--json"]
        assert kwargs["cwd"] == cwd and kwargs["env"] == env and kwargs["capture_output"]
        assert kwargs["timeout"] > 0 and not list(cwd.iterdir())
        buckets = [{"id": name, "remaining_fraction": 0.95} for name in ("gemini-weekly", "gemini-5h")]
        return SimpleNamespace(returncode=0, stdout=trial.encode({"command": {"data": {"groups": [
            {"name": "Gemini Models", "buckets": buckets}]}}}))

    @contextmanager
    def process(command, workdir, child_env, deadline, logs):
        calls.append("turn")
        assert seen == {"entitlement": True}
        assert workdir == cwd and child_env == env and logs == capture
        assert command == [str(binary), "--input-format", "stream-json", "--mode", "plan", "--sandbox",
                           "--effort", "low", "--model", "gemini-4-neon-low", "--output-format", "stream-json",
                           "--print-timeout", "170s", "--log-file", str(capture / "agy.log"), "-p", ""]
        child = SimpleNamespace(stdin=SimpleNamespace(close=lambda: None), wait=lambda **_: 0)
        yield SimpleNamespace(child=child, send=messages.append, frames=lambda: iter(agy_frames()))

    monkeypatch.setattr(trial.subprocess, "run", usage)
    monkeypatch.setattr(trial, "process", process)
    messages = []
    receive = trial.connect_live({"gemini": {"path": str(binary)}}, codex_auth=None)
    assert receive(trial.SLOTS[0], cwd, "frozen prompt", time.monotonic_ns() + 10_000_000_000,
                   lambda **observed: seen.update(observed)) == "answer"
    assert calls == ["usage", "turn"] and seen["dispatched"]
    assert messages == [{"event": "user", "message": {"role": "user", "content": [
        {"type": "text", "text": "frozen prompt"}]}}]
    assert not native_home.exists() and not (cwd.parent / "home").exists()


class ScriptedCodex:
    def __init__(self, cwd, *, ending="success"):
        self.sent = []
        quota = {"ordinaryUsageAllowed": True, "rateLimits": {"primary": {"usedPercent": 10}}}
        account = {"type": "chatgpt", "planType": "pro"}
        thread = {"id": "thread-private", "cliVersion": "0.177.3", "ephemeral": True}
        turn = {"id": "turn-private", "status": "inProgress", "items": []}
        ready = dict(thread=thread, model=trial.MODELS["codex"], modelProvider="openai",
                     reasoningEffort="low", approvalPolicy="never",
                     sandbox={"type": "readOnly", "networkAccess": False}, cwd=str(cwd))
        packet = {"threadId": thread["id"], "turnId": turn["id"]}
        counts = dict(inputTokens=200, outputTokens=100, cachedInputTokens=100,
                      reasoningOutputTokens=50, totalTokens=300)
        if ending == "overshoot":
            counts.update(inputTokens=100_000, totalTokens=100_100)
        if ending == "wrong_model":
            ready["model"] = "different"
        self.frames = iter([
            {"id": 1, "result": {}},
            {"id": 2, "result": {"requiresOpenaiAuth": True, "account": account}},
            {"id": 3, "result": quota},
            {"id": 4, "result": {"config": trial.CODEX_CONFIG, "layers": []}},
            {"id": 5, "result": {"data": []}},
            {"method": "account/updated", "params": {
                "authMode": "chatgpt", "planType": "pro", "reason": "workspaceRoutingReady"}},
            {"method": "thread/started", "params": {"thread": thread}},
            {"id": 6, "result": ready},
            {"method": "turn/started", "params": packet | {"turn": turn}},
            {"id": 7, "result": {"turn": turn}},
            {"method": "thread/tokenUsage/updated",
             "params": packet | {"tokenUsage": {"total": counts, "last": counts}}},
            ({"id": 500, "method": "item/requestApproval"} if ending == "tool" else
             {"method": "item/completed", "params": packet | {
                 "item": {"type": "agentMessage", "text": '{"answer":true}', "phase": "final_answer"}}}),
            {"method": "turn/completed", "params": packet | {"turn": turn | {"status": "completed"}}},
        ])

    def send(self, value):
        self.sent.append(value)

    def read(self):
        return next(self.frames)


@pytest.mark.parametrize("ending", ["success", "wrong_model", "tool", "overshoot"])
def test_codex_ephemeral_transcript(tmp_path, ending):
    wire = ScriptedCodex(tmp_path, ending=ending)
    observed = {}
    client = trial.Codex(wire, lambda **x: observed.update(x), "account-private")
    client.preflight(tmp_path)
    schema = trial.response_schema("progress")
    if ending == "success":
        assert client.receive(tmp_path, "frozen prompt", schema) == '{"answer":true}'
        assert observed["usage_complete"] and observed["usage"]["total"] == 300
        assert observed["turns"] == 1
    else:
        expected = {"wrong_model": "model", "tool": "tool", "overshoot": "token_limit"}[ending]
        with pytest.raises(trial.Stop, match=expected):
            client.receive(tmp_path, "frozen prompt", schema)
        if ending == "tool":
            assert observed["usage"]["total"] == 300 and not observed["usage_complete"]
        elif ending == "overshoot":
            assert observed["usage"]["total"] == 100_100
    start, = [request["params"] for request in wire.sent if request["method"] == "thread/start"]
    assert start["ephemeral"] and start["sandbox"] == "read-only" and start["dynamicTools"] == []
    turns = [request["params"] for request in wire.sent if request["method"] == "turn/start"]
    assert len(turns) == int(ending != "wrong_model")
    if turns:
        assert turns[0]["input"][0]["text"] == "frozen prompt" and turns[0]["outputSchema"] == schema


def test_codex_isolated_request_parameters(tmp_path):
    wire = ScriptedCodex(tmp_path)
    client = trial.Codex(wire, lambda **_: None, "account-private")
    client.preflight(tmp_path)
    assert client.receive(tmp_path, "frozen prompt", trial.response_schema("progress")) == '{"answer":true}'
    requests = {frame["method"]: frame.get("params") for frame in wire.sent}
    assert requests["initialize"]["capabilities"] == {"experimentalApi": True, "explicitGatewayOauth": True}
    assert requests["config/read"] == {"cwd": str(tmp_path), "includeLayers": True}
    assert requests["thread/start"] == {
        "model": "gpt-6.2-sol", "modelProvider": "openai", "cwd": str(tmp_path),
        "approvalPolicy": "never", "sandbox": "read-only", "ephemeral": True,
        "baseInstructions": trial.SYSTEM, "dynamicTools": [], "environments": [],
    }


@pytest.mark.parametrize("event, reason", [
    ({"method": "skills/changed"}, None),
    ({"method": "skills/changed", "params": {"unexpected": True}}, "configuration"),
    ({"method": "configWarning", "params": {"summary": "unverified advisory"}}, "configuration"),
])
def test_codex_skill_notice_and_unknown_configuration(tmp_path, event, reason):
    wire = ScriptedCodex(tmp_path)
    frames = list(wire.frames)
    wire.frames = iter([*frames[:-1], event, frames[-1]])
    seen = {}
    client = trial.Codex(wire, lambda **observed: seen.update(observed), "account-private")
    client.preflight(tmp_path)
    schema = trial.response_schema("progress")
    if reason is None:
        assert client.receive(tmp_path, "frozen prompt", schema) == '{"answer":true}'
        assert seen["usage_complete"] and seen["usage"] == dict(
            input=200, output=100, cached=100, reasoning=50, total=300)
    else:
        with pytest.raises(trial.Stop, match=reason) as failure:
            client.receive(tmp_path, "frozen prompt", schema)
        assert failure.value.halt and not seen["usage_complete"]


def agy_frames(**updates):
    result = {"status": "SUCCESS", "num_turns": 1, "response": "answer",
              "usage": {"input_tokens": 300, "output_tokens": 50, "total_tokens": 350,
                        "cache_read_tokens": 170, "thinking_tokens": 20}}
    return [{"event": "init", "model": trial.MODELS["gemini"]},
            {"event": "step_update", "step_type": "user_input"},
            {"event": "step_update", "step_type": "agent_response"},
            {"event": "result", **(result | updates)}]


def test_agy_terminal_accounting_and_failure():
    seen = {}
    observe = lambda **x: seen.update(x)
    assert trial.agy_result(iter(agy_frames()), observe) == "answer"
    assert seen["usage"] == dict(input=300, output=50, cached=170, reasoning=20, total=350)
    seen.clear()
    with pytest.raises(trial.Stop, match="provider"):
        trial.agy_result(iter(agy_frames(status="ERROR")), observe)
    assert seen["usage"]["total"] == 350
    seen.clear()
    wrong = agy_frames()
    wrong[0]["model"] = "another-model"
    with pytest.raises(trial.Stop, match="model"):
        trial.agy_result(iter(wrong), observe)
    assert seen == {"served_model": "another-model"}
    with pytest.raises(trial.Stop, match="tool"):
        trial.agy_result(iter([*agy_frames()[:1], {"event": "step_update", "step_type": "tool"}]),
                         lambda **x: None)
    overshoot = agy_frames()
    overshoot[-1]["usage"].update(input_tokens=100_000, total_tokens=100_050)
    with pytest.raises(trial.Stop, match="token_limit"):
        trial.agy_result(iter(overshoot), observe)
    assert seen["usage"]["total"] == 100_050 and seen["usage_complete"]


def test_agy_requires_usage_and_preserves_terminal_failure():
    seen = {}
    for status, reason in (("SUCCESS", "usage"), ("ERROR", "provider")):
        with pytest.raises(trial.Stop, match=reason):
            trial.agy_result(iter(agy_frames(status=status, usage=None)), lambda **x: seen.update(x))
        assert not seen.get("usage_complete") and seen["turns"] == 1
    frames = agy_frames(status="ERROR")
    with pytest.raises(trial.Stop, match="provider"):
        trial.agy_result(iter(frames), lambda **x: seen.update(x))
    assert seen["usage_complete"] and seen["usage"] == dict(
        input=300, output=50, cached=170, reasoning=20, total=350)


def test_strict_binary_and_halt_ledger(prepared, tmp_path):
    source, manifest = prepared
    tmp_path.chmod(0o700)
    path = tmp_path / "client"
    path.write_bytes(b"original")
    path.chmod(0o700)
    pin = dict(path=str(path), **trial.file_pin(path))
    assert trial.check_binary(pin) == str(path)
    path.write_bytes(b"modified")
    with pytest.raises(trial.Stop, match="binary_changed"):
        trial.check_binary(pin)
    journal = tmp_path / "journal"
    journal.mkdir(mode=0o700)
    calls = []

    def refused(slot, cwd, prompt, deadline, emit):
        calls.append(slot.id)
        raise trial.Stop("entitlement", halt=True)

    for _ in range(2):
        assert trial.run_slots(journal, manifest, refused, frozen_root=source) == (1, True)
    assert calls == [trial.SLOTS[0].id]


def test_exact_thresholds_and_missing_cost():
    def rows(full_tokens, selected_tokens, full_time=10, selected_time=11):
        return {s.id: dict(status="completed", correct=True, usage_complete=True,
                           usage={"total": full_tokens if s.arm == "full" else selected_tokens},
                           elapsed_ns=full_time if s.arm == "full" else selected_time)
                for s in trial.SLOTS}

    all_rows = rows(20, 17)
    report = trial.compare(all_rows)
    assert report["decision"] == "adopt"
    assert report["pooled_token_savings"] == Fraction(15)
    assert report["histories"]["interface"]["median_time_growth"] == Fraction(10)
    assert trial.compare(rows(1001, 851))["decision"] == "reject_threshold"
    assert trial.compare(rows(20, 17, 1000, 1101))["decision"] == "reject_threshold"
    full, selected = trial.SLOTS[:2]
    all_rows[full.id]["usage_complete"] = False
    assert trial.compare(all_rows)["decision"] == "inconclusive"
    all_rows[selected.id].update(correct=False, status="failed")
    rejected = trial.compare(all_rows)
    assert rejected["decision"] == "reject_selected_correctness"
    assert rejected["pairs"][0]["token_savings"] is None
    del all_rows[full.id]
    assert trial.compare(all_rows)["decision"] == "pending"


def test_overshoot_and_one_use_reservations(prepared, tmp_path):
    source, manifest = prepared
    tmp_path.chmod(0o700)
    used = []

    def fake(slot, cwd, prompt, deadline, emit):
        assert not list(cwd.iterdir())
        used.append(slot.id)
        emit(dispatched=True, served_model=trial.MODELS[slot.receiver])
        emit(usage=dict(input=100_000, output=1, total=100_001, cached=0, reasoning=0),
             usage_complete=True)
        raise trial.Stop("token_limit")

    for _ in range(2):
        trial.run_slots(tmp_path, manifest, fake, frozen_root=source, limit=1)
    assert used == [slot.id for slot in trial.SLOTS[:2]]
    row = trial.load_rows(tmp_path)[used[0]]
    assert row["usage"]["total"] == 100_001 and row["failure"] == "token_limit"
    assert row["correct"] is None and row["dispatched"]
    report = trial.public_report(manifest, trial.load_rows(tmp_path))
    assert str(tmp_path) not in trial.encode(report).decode()
    assert "manifest" not in report and "account" not in report["rows"][0]


def test_interruption_consumes_reservation(prepared, tmp_path):
    source, manifest = prepared
    tmp_path.chmod(0o700)
    called = []

    def interrupt(slot, cwd, prompt, deadline, emit):
        called.append(slot.id)
        emit(dispatched=True)
        raise KeyboardInterrupt

    with pytest.raises(KeyboardInterrupt):
        trial.run_slots(tmp_path, manifest, interrupt, frozen_root=source, limit=1)
    with pytest.raises(KeyboardInterrupt):
        trial.run_slots(tmp_path, manifest, interrupt, frozen_root=source, limit=1)
    assert called == [slot.id for slot in trial.SLOTS[:2]]
    assert trial.load_rows(tmp_path)[called[0]]["status"] == "interrupted"
