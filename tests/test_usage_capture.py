"""Opt-in capture through actual hook and review command entry points."""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import os
import runpy
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
CAPTURE = ROOT / "skills/coders/scripts/usage_capture.py"
HISTORY = ROOT / "skills/coders/scripts/usage_accounting.py"
REVIEW = ROOT / "skills/milestone/process-phase/scripts/review_tool.py"
SECRET = "synthetic prompt marker must not reach retained capture"


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args], stderr=subprocess.DEVNULL)


def event_time():
    return datetime.now(timezone.utc).isoformat()


class CaptureTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory(prefix="usage-capture-")
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name).resolve()
        self.repo = self.base / "repo"
        self.repo.mkdir()
        git(self.repo, "init", "-q")
        git(self.repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "--allow-empty", "-qm", "fixture")
        self.journal = self.base / "private" / "capture.json"
        self.traces = self.base / "traces"
        self.traces.mkdir()

    def invoke(self, script, args, *, data=None, cwd=None, env=None):
        output = subprocess.run([sys.executable, str(script), *map(str, args)],
                                input=json.dumps(data) if data is not None else None,
                                text=True, capture_output=True, cwd=cwd or self.repo, env=env)
        self.assertEqual(output.returncode, 0, output.stderr + output.stdout)
        return output.stdout

    def arm(self, phase, *, repository=None, role="implementation"):
        self.invoke(CAPTURE, ["arm", "--journal", self.journal, "--repo", repository or self.repo,
                              "--milestone", "fixture", "--phase", phase, "--role", role])

    def hook(self, harness, event, *, repository=None, session="thread-a", turn="turn-a", path=None, agent=None):
        return self.invoke(CAPTURE, ["hook", "--harness", harness, "--journal", self.journal,
                                     "--trace-root", self.traces], data={
            "hook_event_name": event, "cwd": str(repository or self.repo), "session_id": session,
            "turn_id": turn if harness == "codex" else None,
            "transcript_path": str(path) if path else None, "prompt": SECRET,
            "agent_transcript_path": str(path) if path else None, "agent_id": agent,
        })

    def state(self):
        return json.loads(self.journal.read_bytes())

    def codex_trace(self, turn, identity, count, writer="0.174.0-alpha.17"):
        path = self.traces / f"{turn}.jsonl"
        events = [
            {"timestamp": event_time(), "type": "session_meta", "payload": {
                "cwd": str(self.repo), "id": "thread-a", "cli_version": writer,
                "model_provider": "openai",
            }},
            {"timestamp": event_time(), "type": "token_usage_record", "payload": {
                "thread_id": "thread-a", "turn_id": turn, "root_turn_id": turn,
                "response_id": identity, "model": "gpt-6.2-sol",
                "usage": {"input_tokens": count, "cached_input_tokens": 10,
                          "cache_write_input_tokens": 0, "output_tokens": 5,
                          "reasoning_output_tokens": 2},
                "content": SECRET,
            }},
        ]
        path.write_text("".join(json.dumps(item) + "\n" for item in events))
        return path

    def test_phase_gate_binds_the_exact_driver_turn_and_activation(self):
        home_alias = self.base / "home-link"
        home_alias.symlink_to(self.base, target_is_directory=True)
        env = {**os.environ, "HOME": str(home_alias)}
        def call(*args):
            return subprocess.run([sys.executable, str(CAPTURE), *args], cwd=self.repo,
                                  env=env, text=True, capture_output=True)
        binding = ["--milestone", "fixture", "--phase", "phase-1"]
        gate = ["check", *binding, "--harness", "codex", "--session", "thread-a"]
        self.assertNotEqual(call(*gate).returncode, 0)
        self.assertEqual(call("arm", *binding).returncode, 0)
        self.journal = self.base / ".local/state/dev-tools-usage/journal.json"
        self.assertNotEqual(call(*gate).returncode, 0)
        self.hook("codex", "UserPromptSubmit")
        entered = call(*gate)
        self.assertEqual(entered.returncode, 0, entered.stderr)
        run = entered.stdout.strip()
        self.assertRegex(run, "^[0-9a-f]{64}$")
        self.assertNotEqual(call(*gate[:-1], "thread-b").returncode, 0)
        self.assertNotEqual(call(*gate, "--completed", run).returncode, 0)
        self.hook("codex", "Stop", path=self.codex_trace("turn-a", "one", 40))
        self.assertEqual(call("arm", *binding).returncode, 0)
        self.assertEqual(call(*gate, "--completed", run).returncode, 0)
        self.assertNotEqual(call(*gate, "--completed", "0" * 64).returncode, 0)
        self.arm("phase-2")
        self.assertNotEqual(call(*gate, "--completed", run).returncode, 0)
        self.arm("phase-1")
        self.assertNotEqual(call(*gate, "--completed", run).returncode, 0)

    def test_completed_gate_refuses_unmeasured_child_only_and_interrupted_runs(self):
        self.arm("phase-1")
        self.hook("codex", "UserPromptSubmit")
        gate = [sys.executable, str(CAPTURE), "check", "--journal", str(self.journal),
                "--milestone", "fixture", "--phase", "phase-1", "--session", "thread-a",
                "--harness", "codex"]
        run = subprocess.check_output(gate, cwd=self.repo, text=True).strip()
        self.hook("codex", "Stop", path=self.codex_trace("turn-a", "one", 40, writer="unversioned"))
        done = [*gate, "--completed", run]
        result = subprocess.run(done, cwd=self.repo, text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unsupported", result.stderr)
        self.hook("codex", "UserPromptSubmit", turn="two")
        run = subprocess.check_output(gate, cwd=self.repo, text=True).strip()
        self.hook("codex", "Interrupt", turn="two", path=self.codex_trace("two", "second", 50))
        done[-1] = run
        result = subprocess.run(done, cwd=self.repo, text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("interrupted", result.stderr)
        state = self.state()
        state["runs"][-1]["status"] = "completed"
        state["runs"][-1]["observations"][0]["role"] = "subagent"
        self.journal.write_text(json.dumps(state))
        self.assertNotEqual(subprocess.run(done, cwd=self.repo, capture_output=True).returncode, 0)

    def test_phase_gate_recovery_and_coverage_on_role_switch(self):
        self.arm("phase-1")
        self.hook("codex", "UserPromptSubmit")
        self.hook("codex", "UserPromptSubmit", turn="two")
        self.hook("codex", "Stop", turn="two", path=self.codex_trace("two", "second", 50))
        check = ["check", "--journal", self.journal, "--milestone", "fixture", "--phase", "phase-1",
                 "--harness", "codex", "--session", "thread-a"]
        self.arm("phase-1", role="review")
        self.arm("phase-1")
        rows = json.loads(self.invoke(CAPTURE, [*check, "--runs"]))
        stale, finished = rows
        self.assertEqual(stale["status"], "superseded")
        self.assertEqual(finished["status"], "completed")
        report = json.loads(self.invoke(CAPTURE, [*check, "--completed", finished["id"]]))
        self.assertEqual(report["observations"], 1)
        self.assertEqual(report["tokens"]["output"]["known"], 5)
        self.assertIn("trace_issues", report)

    def test_shared_journal_report_hides_foreign_run_counts(self):
        from datetime import timedelta
        self.arm("phase-1")
        self.hook("codex", "UserPromptSubmit")
        self.hook("codex", "Stop", path=self.codex_trace("turn-a", "one", 40))
        today = datetime.now(timezone.utc).date()
        def imported(name):
            return json.loads(self.invoke(HISTORY, ["import", "--repo", self.repo,
                              "--journal", self.journal, "--start", today, "--end", today + timedelta(days=1),
                              "--snapshot", self.base / "snapshots" / name]))
        before = imported("before.json")
        other = self.base / "other"
        other.mkdir()
        git(other, "init", "-q")
        self.arm("phase-1", repository=other)
        self.hook("codex", "UserPromptSubmit", repository=other)
        after = imported("after.json")
        self.assertEqual(before["coverage"], after["coverage"])
        self.assertEqual(before["totals"], after["totals"])

    def test_unarmed_hook_leaves_no_private_state(self):
        self.hook("codex", "UserPromptSubmit")
        self.assertFalse(self.journal.exists())
        self.assertFalse(self.journal.parent.exists())

    def test_phase_crossing_capture_deduplicates_historical_rows(self):
        self.arm("phase-1")
        self.hook("codex", "UserPromptSubmit")
        first = self.codex_trace("turn-a", "response-a", 40)
        self.arm("phase-2", role="verification")
        self.hook("codex", "Stop", path=first)
        self.hook("codex", "UserPromptSubmit", turn="turn-b")
        second = self.codex_trace("turn-b", "response-b", 60, writer="0.173.0")
        self.hook("codex", "Stop", turn="turn-b", path=second)
        self.hook("codex", "Stop", turn="turn-b", path=second)
        runs = self.state()["runs"]
        self.assertEqual([(run["phase"], run["role"], run["status"]) for run in runs],
                         [("phase-1", "implementation", "completed"),
                          ("phase-2", "verification", "completed")])
        self.assertNotIn(SECRET, self.journal.read_text())
        source = self.traces / "sessions/2026/12/06/rollout-fixture.jsonl"
        source.parent.mkdir(parents=True)
        source.write_bytes(first.read_bytes())
        day = datetime.now(timezone.utc).date()
        from datetime import timedelta
        snapshot = self.base / "private-replay" / "observations.json"
        imported = self.invoke(HISTORY, ["import", "--repo", self.repo,
                               "--start", day.isoformat(), "--end", (day + timedelta(days=1)).isoformat(),
                               "--snapshot", snapshot, "--codex-root", self.traces, "--journal", self.journal])
        report = json.loads(imported)
        replayed = self.invoke(HISTORY, ["report", "--snapshot", snapshot,
                              "--sha256", report["snapshot_sha256"]])
        self.assertEqual(replayed, imported)
        self.assertEqual(report["coverage"]["observations"], 2)
        self.assertEqual(report["totals"]["fresh_input"]["known"], 80)
        self.assertEqual(report["coverage"]["assigned_by_phase"], {"phase-1": 1, "phase-2": 1})

    def test_capture_import_keeps_in_window_observations_from_earlier_runs(self):
        scenarios = (
            ("phase-1", "2026-12-05T23:50:00+00:00", "2026-12-05T23:55:00+00:00", 30),
            ("phase-2", "2026-12-05T23:59:00+00:00", "2026-12-06T00:01:00+00:00", 40),
            ("phase-3", "2026-12-06T10:00:00+00:00", "2026-12-06T10:01:00+00:00", 60),
        )
        for phase, _, _, count in scenarios:
            self.arm(phase)
            self.hook("codex", "UserPromptSubmit", turn=phase)
            trace = self.codex_trace(phase, f"response-{phase}", count)
            self.hook("codex", "Stop", turn=phase, path=trace)
        state = self.state()
        for run, (_, started, ended, _) in zip(state["runs"], scenarios, strict=True):
            run.update(started=started, ended=ended)
            run["observations"][0]["timestamp"] = ended
        self.journal.write_text(json.dumps(state))

        report = json.loads(self.invoke(HISTORY, [
            "import", "--repo", self.repo, "--start", "2026-12-06", "--end", "2026-12-07",
            "--snapshot", self.base / "private-replay" / "observations.json", "--journal", self.journal,
        ]))
        self.assertEqual(report["coverage"]["assigned_by_phase"], {"phase-2": 1, "phase-3": 1})
        self.assertEqual(report["coverage"]["capture"]["statuses"], {"completed": 2})
        self.assertEqual(report["totals"]["fresh_input"]["known"], 80)

    def test_review_usage_on_older_python_preserves_the_plain_review(self):
        from contextlib import chdir

        review = runpy.run_path(str(REVIEW))
        folder = self.repo / "legacy-round"
        folder.mkdir()
        (folder / "brief.json").write_text(json.dumps({"files": []}))
        (folder / "BRIEF.md").write_text("Plain review fixture\n")
        command = [sys.executable, "-c", "print('Plain review')"]

        # This module cannot be imported on Python 3.9. Simulate that boundary
        # without requiring a legacy interpreter on the test runner.
        with chdir(self.repo), mock.patch.object(sys, "version_info", (3, 9, 6)), mock.patch.dict(
            sys.modules, {"usage_capture": None}
        ), mock.patch.dict(
            review["main"].__globals__, preconditions=lambda name: [],
            command=lambda name, settings: (command, "review.md"),
        ):
            self.assertEqual(review["main"](["run", str(folder), "--reviewer", "claude", "--wait",
                                             "--usage-journal", str(self.journal)]), 0)
        self.assertEqual((folder / "review.md").read_text(), "Plain review\n")
        state = json.loads((folder / "run.json").read_bytes())
        self.assertEqual(state["state"], "done")
        self.assertEqual(state["usage_capture"], "setup_unavailable")
        self.assertFalse(self.journal.exists())

    def test_milestone_only_capture(self):
        self.invoke(CAPTURE, ["arm", "--journal", self.journal, "--repo", self.repo,
                              "--milestone", "fixture", "--role", "planning"])
        self.hook("codex", "UserPromptSubmit")
        trace = self.codex_trace("turn-a", "response-a", 40)
        self.hook("codex", "Stop", path=trace)
        observation = self.state()["runs"][0]["observations"][0]
        self.assertEqual((observation["scope"], observation["milestone"], observation["phase"],
                          observation["role"]), ("milestone", "fixture", None, "planning"))

    def test_conflicting_phase_bindings_remain_unassigned(self):
        self.arm("phase-1")
        self.hook("codex", "UserPromptSubmit")
        trace = self.codex_trace("turn-a", "response-a", 40)
        self.hook("codex", "Stop", path=trace)
        state = self.state()
        original = state["runs"][0]
        changed = dict(original, id="conflicting-fixture", phase="phase-2")
        changed["observations"] = [dict(item, phase="phase-2") for item in original["observations"]]
        state["runs"].append(changed)
        self.journal.write_text(json.dumps(state))
        day = datetime.now(timezone.utc).date()
        from datetime import timedelta
        report = json.loads(self.invoke(HISTORY, ["import", "--repo", self.repo,
                            "--start", day.isoformat(), "--end", (day + timedelta(days=1)).isoformat(),
                            "--snapshot", self.base/"private-replay"/"observations.json",
                            "--journal", self.journal]))
        self.assertEqual(report["coverage"]["observations"], 1)
        self.assertEqual(report["coverage"]["assigned_by_phase"], {})
        self.assertEqual(report["coverage"]["issues"]["conflicting_binding"], 1)

    def test_interruption_resume_and_concurrent_worktrees(self):
        linked = self.base / "linked"
        git(self.repo, "worktree", "add", "-q", "-b", "synthetic-linked", str(linked))
        self.arm("phase-1")
        self.arm("phase-2", repository=linked, role="repair")
        with ThreadPoolExecutor(max_workers=2) as pool:
            first = pool.submit(self.hook, "claude", "UserPromptSubmit", session="shared")
            second = pool.submit(self.hook, "claude", "UserPromptSubmit", repository=linked, session="shared")
            first.result()
            second.result()
        self.hook("claude", "StopFailure", repository=linked, session="shared")
        self.hook("claude", "Interrupt", session="shared")
        self.arm("phase-3")
        self.hook("claude", "UserPromptSubmit", session="shared")
        self.hook("claude", "Stop", session="shared")
        runs = {row["phase"]: row for row in self.state()["runs"]}
        self.assertEqual(runs["phase-1"]["status"], "interrupted")
        self.assertEqual(runs["phase-2"]["status"], "failed")
        self.assertEqual(runs["phase-3"]["status"], "completed")
        self.assertEqual(runs["phase-3"]["measurement"], "unavailable")

    def test_child_usage_keeps_parent_phase_and_separate_role(self):
        self.arm("phase-1")
        self.hook("claude", "UserPromptSubmit", session="parent")
        child = self.traces / "parent" / "subagents" / "agent-child.jsonl"
        child.parent.mkdir(parents=True)
        child.write_text(json.dumps({"timestamp": event_time(), "type": "assistant",
            "cwd": str(self.repo), "version": "2.1.334", "sessionId": "child-session",
            "requestId": "child-request", "message": {"id": "child-message", "model": "claude-opus-5-5",
                      "usage": {"input_tokens": 13}, "content": SECRET}}) + "\n")
        self.hook("claude", "SubagentStop", session="parent", path=child, agent="unrelated")
        self.assertEqual(self.state()["runs"][0]["observations"], [])
        self.hook("claude", "SubagentStop", session="parent", path=child, agent="child")
        self.arm("phase-2")
        self.hook("claude", "Stop", session="parent")
        run = self.state()["runs"][0]
        self.assertEqual(run["phase"], "phase-1")
        self.assertEqual(run["observations"][0]["role"], "subagent")
        self.assertEqual(run["observations"][0]["tokens"]["fresh_input"], 13)

    def test_parent_usage_cannot_be_relabelled_and_late_children_are_visible(self):
        self.arm("phase-1")
        self.hook("codex", "UserPromptSubmit")
        trace = self.codex_trace("turn-a", "parent-response", 60)
        self.hook("codex", "SubagentStop", path=trace, agent="thread-a")
        self.hook("codex", "Stop", path=trace)
        self.hook("codex", "SubagentStop", path=trace, agent="late-child")
        run = self.state()["runs"][0]
        self.assertEqual([item["role"] for item in run["observations"]], ["implementation"])
        self.assertEqual(run["issues"]["unconfirmed_child"], 1)
        self.assertEqual(run["issues"]["late_child"], 1)

    def test_missing_trace_and_duplicate_claude_start_have_distinct_reasons(self):
        self.arm("phase-1")
        self.hook("claude", "UserPromptSubmit")
        self.hook("claude", "UserPromptSubmit")
        self.hook("claude", "Stop")
        first, second = self.state()["runs"]
        self.assertEqual(first["status"], "superseded")
        self.assertEqual(first["issues"]["ambiguous_start"], 1)
        self.assertEqual(second["issues"]["missing_transcript"], 1)

    def test_retired_worktree_keeps_corroborated_project_usage(self):
        linked = self.base / "retired"
        git(self.repo, "worktree", "add", "-q", "-b", "retired-fixture", str(linked))
        self.arm("phase-2", repository=linked)
        self.hook("claude", "UserPromptSubmit", repository=linked)
        trace = self.traces / "retired.jsonl"
        trace.write_text(json.dumps({"timestamp": event_time(), "type": "assistant",
            "cwd": str(linked), "version": "2.1.334", "sessionId": "thread-a",
            "requestId": "retired-request", "message": {"id": "retired-event",
                     "model": "claude-opus-5-5", "usage": {"input_tokens": 25}}}) + "\n")
        self.hook("claude", "Stop", repository=linked, path=trace)
        git(self.repo, "worktree", "remove", str(linked))
        day = datetime.now(timezone.utc).date()
        from datetime import timedelta
        report = json.loads(self.invoke(HISTORY, ["import", "--repo", self.repo,
                            "--start", day.isoformat(), "--end", (day + timedelta(days=1)).isoformat(),
                            "--snapshot", self.base/"private-replay"/"observations.json",
                            "--journal", self.journal]))
        self.assertEqual(report["coverage"]["assigned_by_phase"], {"phase-2": 1})
        self.assertEqual(report["totals"]["fresh_input"]["known"], 25)

    def test_synthetic_review_launch_preserves_text_and_captures_usage(self):
        self.arm("phase-3")
        executable = self.base / "bin"
        executable.mkdir()
        fake = """#!/usr/bin/env python3
import json, os, sys
name = os.path.basename(sys.argv[0])
if sys.argv[1:3] == ["login", "status"]:
    raise SystemExit(0)
text = "Synthetic review text"
if name == "codex":
    from pathlib import Path
    Path(sys.argv[sys.argv.index("-o") + 1]).write_text(text + "\\n")
    print(json.dumps({"type": "thread.started", "thread_id": "codex-review"}))
    print(json.dumps({"type": "turn.completed", "usage": {
        "input_tokens": 11, "cached_input_tokens": 3, "output_tokens": 4
    }}))
else:
    failing = os.getenv("DVT_FIXTURE_FAIL")
    print(json.dumps({"type": "result", "subtype": "success", "session_id": "claude-failed" if failing else "claude-review",
                      "result": text, "modelUsage": {"claude-opus-5-5": {
                          "inputTokens": 7, "outputTokens": 6,
                          "cacheReadInputTokens": 2, "cacheCreationInputTokens": 1,
                      }}}))
    if failing:
        raise SystemExit(1)
"""
        for tool in ("codex", "claude"):
            target = executable / tool
            target.write_text(fake)
            target.chmod(0o700)
        env = dict(os.environ, PATH=str(executable) + os.pathsep + os.environ["PATH"])
        (self.repo / "synthetic.txt").write_text("A synthetic file")
        for tool in ("codex", "claude"):
            round_path = f"round-{tool}"
            self.invoke(REVIEW, ["brief", round_path, "--subject", "spec",
                                 "--question", "Assess the synthetic case", "--file", "synthetic.txt"], env=env)
            self.invoke(REVIEW, ["run", round_path, "--reviewer", tool, "--wait",
                                 "--usage-journal", self.journal], env=env)
            artifact = self.repo / round_path / "review.md"
            run = json.loads((artifact.parent / "run.json").read_bytes())
            self.assertEqual(artifact.read_bytes(), b"Synthetic review text\n")
            self.assertEqual(run["review_sha256"], hashlib.sha256(artifact.read_bytes()).hexdigest())
        orphan = "review-unarmed"
        self.invoke(REVIEW, ["brief", orphan, "--subject", "spec", "--question", "Review fixture",
                             "--file", "synthetic.txt"], env=env)
        self.invoke(REVIEW, ["run", orphan, "--reviewer", "codex", "--wait", "--usage-journal",
                             self.base / "unarmed" / "absent.json"], env=env)
        orphan_state = json.loads((self.repo / orphan / "run.json").read_bytes())
        self.assertEqual(orphan_state["state"], "done")
        self.assertEqual(orphan_state["usage_capture"], "setup_unavailable")
        rows = {run["harness"]:run for run in self.state()["runs"]}
        self.assertEqual(rows["codex"]["observations"][0]["tokens"]["fresh_input"], 8)
        self.assertEqual(rows["claude"]["observations"][0]["tokens"]["fresh_input"], 7)
        self.assertEqual(rows["codex"]["observations"][0]["source_version"], "codex-exec-json-v1")
        self.assertEqual(rows["claude"]["observations"][0]["source_version"], "claude-stream-result-v1")
        self.assertEqual({row["role"] for row in rows.values()}, {"review"})
        self.invoke(REVIEW, ["brief", "failed-round", "--subject", "spec",
                             "--question", "Assess a synthetic failure", "--file", "synthetic.txt"], env=env)
        failed = subprocess.run([sys.executable, str(REVIEW), "run", "failed-round",
                                 "--reviewer", "claude", "--wait", "--usage-journal", str(self.journal)],
                                text=True, capture_output=True, cwd=self.repo, env=dict(env, DVT_FIXTURE_FAIL="1"))
        self.assertEqual(failed.returncode, 1)
        run = self.state()["runs"][-1]
        self.assertEqual(run["status"], "failed")
        import re
        encoded = re.sub(r"[^A-Za-z0-9-]", "-", str(self.repo))
        path = self.traces/"projects"/encoded/"failed.jsonl"
        path.parent.mkdir(parents=True)
        path.write_text(json.dumps({"timestamp":run["ended"],"type":"assistant","cwd":str(self.repo),
            "version":"2.1.334","sessionId":"claude-failed","requestId":"failed-request","message":{
              "id":"failed-message","model":"claude-opus-5-5","usage":{
                  "input_tokens":7,"cache_read_input_tokens":2,"cache_creation_input_tokens":1}}})+"\n")
        day = datetime.fromisoformat(run["ended"]).date()
        from datetime import timedelta
        combined = json.loads(self.invoke(HISTORY, ["import", "--repo", self.repo, "--start", day.isoformat(),
                            "--end", (day + timedelta(days=1)).isoformat(), "--snapshot",
                            self.base/"private-replay"/"observations.json", "--claude-root", self.traces,
                            "--journal", self.journal]))
        self.assertEqual(combined["totals"]["fresh_input"]["known"], 22)
        self.assertEqual(combined["coverage"]["issues"]["overlap_suppressed"], 1)


def fixture_driver(project, milestone="reader", phase="phase-1", harness="codex"):
    """A synthetic, already completed driver. No hooks, operator locations or settings."""
    history = runpy.run_path(str(project.plugin / "skills/coders/scripts/usage_accounting.py"))
    root = project.root.resolve()
    key = history["digest"](str(root))
    binding = dict(milestone=milestone, phase=phase, project=history["project_identity"](root),
                   activation=event_time(), role="implementation")
    journal = root.parent / "fixture private" / "synthetic.json"
    journal.parent.mkdir(mode=0o700, exist_ok=True)
    private = dict(journal=str(journal), session="synthetic-driver-marker", completed="d" * 64)
    row = dict(role="implementation", tokens={k: 1 for k in history["BUCKETS"]})
    run = dict(binding, id=private["completed"], worktree=key, harness=harness,
               session=history["digest"](harness + ":" + private["session"]), status="completed",
               measurement="observed", observations=[row], issues={})
    journal.write_text(json.dumps(dict(version=1, worktrees={key: binding}, runs=[run])))
    journal.chmod(0o600)
    return private


class VerifiedDriverTest(unittest.TestCase):
    def test_verified_native_capture(self):
        from test_tools import ProgressProject, progress_files, verified_candidate, attest

        for side in ("dvtp", "dvtm"):
            with tempfile.TemporaryDirectory() as folder:
                project = ProgressProject(Path(folder).resolve(), side, "milestone")
                verified_candidate(project)
                private = fixture_driver(project)
                journal = Path(private["journal"])
                healthy = journal.read_bytes()
                for field, value in (("session", "wrong-driver"), ("completed", "f" * 64),
                                     ("journal", str(journal.with_name("absent")))):
                    attest(project, private | {field: value}, error="CAPTURE_REQUIRED")
                for edit in ({"role": "review"}, {"measurement": "unavailable"}, {"status": "interrupted"},
                             {"observations": []}, {"phase": "phase-2"}, {"harness": "claude"},
                             {"activation": "expired"}):
                    data = json.loads(healthy)
                    data["runs"][0].update(edit)
                    journal.write_text(json.dumps(data))
                    before = journal.read_bytes()
                    attest(project, private, error="CAPTURE_REQUIRED")
                    self.assertEqual(before, journal.read_bytes())
                data = json.loads(healthy)
                data["runs"].append(dict(data["runs"][0], id="e"*64, status="interrupted"))
                journal.write_text(json.dumps(data))
                attest(project, private, error="CAPTURE_REQUIRED")
                journal.write_bytes(healthy)
                script = project.plugin / "skills/coders/scripts/usage_capture.py"
                saved = script.read_bytes()
                script.unlink()
                attest(project, private, error="MISSING_HELPER")
                script.write_bytes(saved)
                receipt = attest(project, private)
                self.assertEqual(healthy, journal.read_bytes())
                self.assertEqual(receipt["usage"], "observed")
                for content in progress_files(project.root).values():
                    for marker in private.values():
                        self.assertNotIn(marker.encode(), content)
