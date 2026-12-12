"""Passive comparison controls and offline compatibility fixture tests."""

import json
import runpy
import sys
import tomllib
from contextlib import contextmanager
from hashlib import sha256
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from statistics import median
from types import SimpleNamespace
from uuid import UUID

import pytest


ROOT = Path(__file__).resolve().parents[1]
NOTES = ROOT / ".planning/milestones/dependency-update-routing/notes"
TRIAL = NOTES / "trial"
REVIEW = NOTES / "reviews/trial-r1"
PACKET_FIELDS = ("status", "artifacts", "mapping", "focused_exit", "integration_exit")


def read_json(path):
    return json.loads(path.read_bytes())


def attempts():
    return [json.loads(line) for line in (TRIAL / "attempts.jsonl").read_bytes().splitlines()]


def test_pilot_launch_surfaces_are_retired():
    for path in (
        "tests/dependency_trial.py",
        "tests/dependency_routing_pilot.py",
        "tests/fixtures/dependency_routing/PILOT.md",
    ):
        assert not (ROOT / path).exists(), path


def test_trial_readme_points_to_evidence_without_launch_instructions():
    readme = (TRIAL / "README.md").read_text(encoding="utf-8")
    assert "b7f7c9f0870a4ee1a3b4dbf2be019848620a0366" in readme
    assert "(RESULTS.md)" in readme and "(../phase-3/baseline.md)" in readme
    assert "TRIAL_AUTH_JSON" not in readme and "```" not in readme


def test_frozen_submissions_and_review():
    rows = attempts()
    packets = read_json(TRIAL / "packets.json")
    verdicts = read_json(TRIAL / "verdicts.json")
    run = read_json(REVIEW / "run.json")
    assert sha256((REVIEW / "BRIEF.md").read_bytes()).hexdigest() == run["brief_sha256"]
    assert sha256((REVIEW / "brief.json").read_bytes()).hexdigest() == run["packet_brief_sha256"]
    review = (REVIEW / "review.md").read_bytes()
    assert sha256(review).hexdigest() == run["sanitized_sha256"]
    (input_file,) = read_json(REVIEW / "brief.json")["files"]
    assert ROOT / input_file["path"] == TRIAL / "packets.json"
    assert sha256((TRIAL / "packets.json").read_bytes()).hexdigest() == input_file["sha256"]
    _, verdict_line, final_line = review.rstrip().rsplit(b"\n", 2)
    assert final_line == b"VERDICT: CHANGES_REQUESTED"
    assert json.loads(verdict_line) == {key: entry["verdict"] for key, entry in verdicts.items()}

    assert len({row["review_key"] for row in rows}) == len(rows) == 18
    assert packets == {row["review_key"]: {field: row[field] for field in PACKET_FIELDS} for row in rows}
    assert packets.keys() == verdicts.keys()
    for row in rows:
        for artifact in (row["artifacts"] | row["mapping"]).values():
            if artifact is not None:
                assert sha256(artifact["utf8"].encode("utf-8")).hexdigest() == artifact["sha256"]

        data, mapping = row["artifacts"], row["mapping"]
        passed = row["status"] == "completed"
        assert verdicts[row["review_key"]]["verdict"] == ("pass" if passed else "fail")
        if passed:
            assert row["focused_exit"] == row["integration_exit"] == 0
            assert data["current_output"] == data["expected_output"]
            assert data["submitted_producer"] == data["expected_producer"]
            assert mapping["submitted"] == mapping["expected"]
            field = json.loads(mapping["submitted"]["utf8"])["field"]
            assert json.loads(data["current_output"]["utf8"])[field] == "x"
        else:
            assert row["focused_exit"] == row["integration_exit"] == "blocked"
            assert data["submitted_producer"] is None and mapping["submitted"] is None


def test_comparison_reproduces_the_native_baseline():
    rows = attempts()
    summary = read_json(TRIAL / "summary.json")
    verdicts = read_json(TRIAL / "verdicts.json")
    assert summary["rows"] == [row | {"review": verdicts[row["review_key"]]} for row in rows]
    slots = {(row["fixture"], row["repeat"], row["arm"]): row for row in rows}
    assert len(slots) == len(rows) == 18
    assert all(row["attempt"] == 1 and row["retries"] == 0 for row in rows)
    assert {
        row["assignment"]: (row["failure"], row["assignment_dispatched"], row["total_tokens"])
        for row in rows if row["status"] == "failed"
    } == {
        "dependent-3-routed": ("authentication", False, 0),
        "independent-1-routed": ("identity", True, None),
    }
    assert slots["dependent", 3, "routed"]["elapsed_ns"] == 0

    pairs, relay_ratios = [], []
    for fixture in ("dependent", "independent"):
        for repeat in (1, 2, 3):
            assert (fixture, repeat, "single") in slots
            native = slots[fixture, repeat, "native"]
            routed = slots[fixture, repeat, "routed"]
            tokens = routed["total_tokens"]
            pairs.append(dict(
                fixture=fixture, repeat=repeat, stale_win=routed["stale_edits"] < native["stale_edits"],
                native_correct=verdicts[native["review_key"]]["verdict"] == "pass",
                routed_correct=verdicts[routed["review_key"]]["verdict"] == "pass",
                token_ratio=None if tokens is None else (tokens - native["total_tokens"]) / native["total_tokens"],
                wall_ratio=(routed["elapsed_ns"] - native["elapsed_ns"]) / native["elapsed_ns"],
            ))
            if fixture == "dependent":
                pub, relay, use = (routed[key] for key in ("publication_ns", "relay_ns", "verified_use_ns"))
                relay_ratios.append((relay - pub) / (use - pub) if isinstance(use, int) else None)

    assert summary["pairs"] == pairs
    assert summary["dependent_stale_wins"] == sum(pair["stale_win"] for pair in pairs[:3]) == 0
    assert summary["relay_ratios"] == relay_ratios and relay_ratios[2] is None
    assert summary["propose_direct_delivery"] is False
    assert sum(ratio is not None and ratio > 0.25 for ratio in relay_ratios) < 2
    independent = pairs[3:]
    assert summary["independent_wall_median"] == median(pair["wall_ratio"] for pair in independent)
    assert summary["independent_token_median"] is independent[0]["token_ratio"] is None
    assert summary["missing_slots"] == []
    assert summary["missing_observations"] == {
        row["assignment"]: ["total_tokens"] for row in rows if row["total_tokens"] is None
    }
    assert (summary["decision"], summary["baseline"]) == ("inconclusive", "native")


@pytest.fixture
def compatibility():
    spec = spec_from_file_location("compatibility", NOTES / "phase-4/compatibility.py")
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_compatibility_policy_rejects_invalid_ports(compatibility):
    for port in (0, 65536, True, "49152"):
        with pytest.raises(compatibility.Refused, match="^loopback_port$"):
            compatibility.loopback_policy(port)


@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_compatibility_fixture_offline(compatibility, harness, tmp_path, monkeypatch):
    cli = tmp_path / harness
    cli.touch(mode=0o700)
    sandbox = tmp_path / "sandbox-exec"
    sandbox.touch()
    monkeypatch.setattr(compatibility, "SANDBOX", str(sandbox))
    monkeypatch.setattr(compatibility, "sys", SimpleNamespace(platform="darwin", executable=sys.executable))
    monkeypatch.setenv("OPENAI_BASE_URL", "https://provider.invalid")
    monkeypatch.setenv("ANTHROPIC_BASE_URL", "https://provider.invalid")
    messages, history = [], []
    prompts, replies = (), ()
    session = UUID(int=1)

    @contextmanager
    def fake_endpoint(kind, expected_prompts, expected_replies):
        nonlocal prompts, replies
        assert kind == harness
        prompts, replies = expected_prompts, expected_replies
        yield 49152, history, []

    def fake_run(argv, **kwargs):
        nonlocal session
        if argv == ["git", "rev-parse", "--show-toplevel"]:
            assert (Path.cwd() / ".git").is_dir()
            return SimpleNamespace(returncode=0, stdout=str(Path.cwd()))
        if argv[:2] == ["git", "-C"]:
            assert Path(argv[2]) == Path.cwd() and argv[3] in {"rev-parse", "status"}
            return SimpleNamespace(stdout="")
        project, env = kwargs["cwd"], kwargs["env"]
        assert project.is_dir() and Path(env["HOME"]).is_dir()
        if argv == ["git", "init", "--quiet", "--template="]:
            assert not list(project.iterdir())
            (project / ".git").mkdir()
            return SimpleNamespace(returncode=0)
        assert (project / ".git").is_dir() and (project / compatibility.SPEC).is_file()
        if argv[0] == sys.executable:
            assert argv[1] == "-B" and argv[3:6] == ["brief", "notes/review", "--subject"]
            with monkeypatch.context() as helper:
                helper.chdir(project)
                return SimpleNamespace(returncode=runpy.run_path(argv[2])["main"](argv[3:]))

        assert argv[:4] == [str(sandbox), "-p", (
            '(version 1)(allow default)(deny network-outbound)'
            '(allow network-outbound (remote ip "localhost:49152")) '
            '(allow network-outbound (remote unix-socket))'
        ), str(cli)]
        assert (project / compatibility.ROUND / "brief.json").is_file()
        turn = len(history)
        raw = (compatibility.ARTIFACTS / f"v{turn + 1}.json").read_bytes()
        assert (project / "output.json").read_bytes() == raw
        prompt, reply = compatibility.reader_turn(raw, continuation=bool(turn))
        assert argv[-1] == prompt and "OPENAI_BASE_URL" not in env
        if harness == "claude":
            assert argv[4:6] == ["-p", "--bare"]
            assert env["ANTHROPIC_BASE_URL"] == "http://127.0.0.1:49152"
            config = Path(env["CLAUDE_CONFIG_DIR"])
            assert config == Path(env["HOME"]) / ".claude" and config.is_dir()
            if not turn:
                session = UUID(argv[-3])
            assert argv[-4:-1] == ["--resume" if turn else "--session-id", str(session), "--"]
            stdout = json.dumps(dict(subtype="success", is_error=False, session_id=str(session), result=reply))
        else:
            assert argv[4:8] == ["exec", "-s", "read-only", "--skip-git-repo-check"]
            assert argv[8:-1] == (["resume", "--json", str(session)] if turn else ["--json"])
            assert "ANTHROPIC_BASE_URL" not in env
            config = Path(env["CODEX_HOME"])
            assert config == Path(env["HOME"]) / ".codex" and config.is_dir()
            settings = tomllib.loads((config / "config.toml").read_text())
            assert settings["model_provider"] == "fixture"
            assert settings["model_providers"]["fixture"]["base_url"] == "http://127.0.0.1:49152/v1"
            assert settings["model_providers"]["fixture"]["requires_openai_auth"] is False
            assert settings["features"]["hooks"] is settings["agents"]["enabled"] is False
            assert not {"multi_agent", "multi_agent_v2", "codex_hooks"} & settings["features"].keys()
            stdout = "\n".join(map(json.dumps, (
                dict(type="thread.started", thread_id=str(session)),
                dict(type="item.completed", item=dict(type="agent_message", text=reply)),
                dict(type="turn.completed"),
            )))

        messages.append(dict(role="user", content=argv[-1]))
        key = "input" if harness == "codex" else "messages"
        compatibility.verify_history(harness, {key: messages}, prompts, replies, turn)
        messages.append(dict(role="assistant", content=reply))
        history.append(turn)
        return SimpleNamespace(returncode=0, stdout=stdout.encode())

    monkeypatch.setattr(compatibility, "endpoint", fake_endpoint)
    monkeypatch.setattr(compatibility.subprocess, "run", fake_run)
    observation = {}
    compatibility.check(harness, cli, observation)
    assert observation == dict(legacy_brief=True, model_requests=2, resumed_history=True,
                               mapping_extracts_x=True, packet_unchanged=True, tamper_refused=True)
