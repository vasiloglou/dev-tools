"""Opt-in capture through actual hook and review command entry points."""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from itertools import product
import hashlib
import json
import os
import runpy
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import pytest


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

    def hook(self, harness, event, *, repository=None, session="thread-a", turn="turn-a", path=None, agent=None, bound=False):
        return self.invoke(CAPTURE, ["hook", "--harness", harness, "--journal", self.journal,
                                     "--trace-root", self.traces], data={
            "hook_event_name": event, "cwd": str(repository or self.repo), "session_id": session,
            "turn_id": turn if bound or harness == "codex" else None,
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

    def test_automatic_scope_follows_open_approvals_and_freezes_on_submit(self):
        self.arm("phase-9", role="verification")
        self.invoke(CAPTURE, ["arm", "--auto", "--journal", self.journal])
        branch = git(self.repo, "branch", "--show-current").decode().strip()
        home = self.repo / ".planning/milestones/reader"
        notes = home / "notes"
        notes.mkdir(parents=True)
        (notes / "reader-plan.md").write_text("plan")
        def approve(phase, version):
            spec = notes / f"{phase}-spec.md"
            spec.write_text("approved")
            (notes / f"{phase}-approval.json").write_text(json.dumps(dict(
                format=f"milestone-phase/{version}", milestone="reader", phase=phase, branch=branch,
                project=git(self.repo, "rev-list", "--max-parents=0", "HEAD").decode().strip(),
                planning_dir=".planning", decision="owner approved", base_branch="other",
                plan_sha256=hashlib.sha256(b"plan").hexdigest(),
                spec_sha256=hashlib.sha256(spec.read_bytes()).hexdigest())))
            commit_evidence(self.repo, notes)

        def finish(turn, expected):
            self.hook("codex", "Stop", turn=turn, path=self.codex_trace(turn, turn, 40))
            run = self.state()["runs"][-1]
            row, = run["observations"]
            self.assertEqual((row["scope"], row["milestone"], row["phase"]), expected)
            self.assertEqual((run["role"], row["role"]), ("unknown", "unknown"))
        approve("phase-1", 2)
        self.hook("codex", "UserPromptSubmit")
        approve("phase-2", 3)
        finish("turn-a", ("phase", "reader", "phase-1"))
        self.hook("codex", "UserPromptSubmit", turn="both")
        finish("both", ("milestone", "reader", None))
        (home / "002-phase-1.md").write_text("done")
        self.hook("codex", "UserPromptSubmit", turn="next")
        finish("next", ("phase", "reader", "phase-2"))
        (notes / "phase-2-spec.md").write_text("changed")
        self.hook("codex", "UserPromptSubmit", turn="changed")
        finish("changed", ("project", None, None))
        (home / "004-close.md").write_text("closed")
        approve("phase-2", 3)
        self.hook("codex", "UserPromptSubmit", turn="closed")
        finish("closed", ("project", None, None))
        self.assertNotIn(SECRET, self.journal.read_text())
        day = datetime.now(timezone.utc).date()
        snapshot = self.base / "replay/snapshot.json"
        report = json.loads(self.invoke(HISTORY, ["import", "--repo", self.repo, "--journal", self.journal,
            "--snapshot", snapshot, "--start", day.isoformat(), "--end", (day + timedelta(days=1)).isoformat()]))
        replay = json.loads(self.invoke(HISTORY, ["report", "--snapshot", snapshot,
            "--sha256", report["snapshot_sha256"], "--rollups"]))
        self.assertEqual(replay["coverage"]["assigned_by_phase"], {"phase-1": 1, "phase-2": 1})
        self.assertEqual(replay["coverage"]["observations"], 5)
        self.assertEqual(replay["rollups"]["unassigned"]["observations"], 2)

    def test_automatic_scope_checks_checkpoint_and_topic_branch(self):
        self.invoke(CAPTURE, ["arm", "--auto", "--journal", self.journal])
        notes = self.repo / ".planning/milestones/reader/notes"
        notes.mkdir(parents=True)
        (notes / "reader-plan.md").write_bytes(b"plan")
        (notes / "phase-1-spec.md").write_bytes(b"spec")
        branch = git(self.repo, "branch", "--show-current").decode().strip()
        unit = dict(project=git(self.repo, "rev-list", "--max-parents=0", "HEAD").decode().strip(),
                    milestone="reader", phase="phase-1", planning_dir=".planning")
        approval = notes / "phase-1-approval.json"
        approval.write_text(json.dumps(dict(**unit, format="milestone-phase/2", branch=branch,
            base_branch="base", decision="delegated (auto=true) approved",
            spec_sha256=hashlib.sha256(b"spec").hexdigest(), plan_sha256=hashlib.sha256(b"plan").hexdigest())))
        digest = hashlib.sha256(approval.read_bytes()).hexdigest()
        progress = notes / "phase-1-progress.json"
        for turn, action, checksum, expected in (
                ("paused", "pause", digest, None), ("stale", "amend", "0" * 64, None),
                ("resumed", "resume", digest, "phase-1"), ("switched", "resume", digest, None)):
            if turn == "switched":
                git(self.repo, "checkout", "-qb", "unrelated")
            progress.write_text(json.dumps(dict(**unit, action=action, approval_sha256=checksum)))
            commit_evidence(self.repo, notes)
            self.hook("codex", "UserPromptSubmit", turn=turn)
            self.assertEqual(self.state()["runs"][-1]["phase"], expected)

    def test_automatic_commands_are_per_turn_and_never_driver_evidence(self):
        notes = self.repo / ".planning/milestones/reader/notes"
        notes.mkdir(parents=True)
        (notes / "reader-plan.md").write_text("plan")
        (notes / "phase-2-spec.md").write_text("spec")
        self.invoke(CAPTURE, ["arm", "--auto", "--journal", self.journal])
        for i, (prompt, milestone, phase) in enumerate((
                ("/dvtm:process-phase 2 reader auto=true", "reader", "phase-2"),
                ("$process-milestone reader", "reader", None),
                ("process-phase phase-9 reader", "reader", None),
                ("discuss process-phase 2 reader", None, None),
                ("process-phase 2 ../reader", None, None),
                ("process-milestone-phase phase-2 reader", "reader", "phase-2"))):
            self.invoke(CAPTURE, ["hook", "--harness", "codex", "--journal", self.journal,
                                  "--trace-root", self.traces], data=dict(
                hook_event_name="UserPromptSubmit", cwd=str(self.repo), session_id="thread-a",
                turn_id=str(i), prompt=prompt))
            row = self.state()["runs"][-1]
            self.assertEqual((row["milestone"], row["phase"], row["role"]), (milestone, phase, "unknown"))
            self.assertNotIn(prompt, self.journal.read_text())
        gate = subprocess.run([sys.executable, CAPTURE, "check", "--journal", self.journal,
            "--repo", self.repo, "--milestone", "reader", "--phase", "phase-2",
            "--harness", "codex", "--session", "thread-a"], capture_output=True,
            env={**os.environ, "DVT_CURRENT_TURN": str(i)})
        self.assertIn(b"arm the implementation worktree", gate.stderr)
        self.arm("phase-7")
        self.hook("codex", "UserPromptSubmit", turn="manual")
        self.assertEqual(self.state()["runs"][-1]["role"], "implementation")

    def test_phase_gate_binds_the_exact_driver_turn_and_activation(self):
        home_alias = self.base / "home-link"
        home_alias.symlink_to(self.base, target_is_directory=True)
        env = {**os.environ, "HOME": str(home_alias), "DVT_CURRENT_TURN": "turn-a"}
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
        run = subprocess.check_output(gate, cwd=self.repo, text=True,
                                      env=dict(os.environ, DVT_CURRENT_TURN="turn-a")).strip()
        self.hook("codex", "Stop", path=self.codex_trace("turn-a", "one", 40, writer="unversioned"))
        done = [*gate, "--completed", run]
        result = subprocess.run(done, cwd=self.repo, text=True, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("unsupported", result.stderr)
        self.hook("codex", "UserPromptSubmit", turn="two")
        run = subprocess.check_output(gate, cwd=self.repo, text=True,
                                      env=dict(os.environ, DVT_CURRENT_TURN="two")).strip()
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
            command=lambda name, settings, session=None: (command, "review.md"),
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

    def test_claude_subagent_hook_scopes_mixed_transcript_by_row(self):
        self.arm("phase-1")
        self.hook("claude", "UserPromptSubmit", session="parent")
        child = self.traces / "parent/subagents/agent-child.jsonl"
        child.parent.mkdir(parents=True)
        with mock.patch.object(self, "repo", self.base):
            self.claude_prompt(child, "foreign", session="child-session", usage=900)
        self.claude_prompt(child, "local", session="child-session", usage=13)
        self.hook("claude", "SubagentStop", session="parent", path=child, agent="child")
        row, = self.state()["runs"][0]["observations"]
        self.assertEqual((row["role"], row["tokens"]["fresh_input"]), ("subagent", 13))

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

    def claude_session(self, session="sess-a"):
        """A Claude Code transcript where the hooks' trace root expects it, as Claude 2.1.353 writes it."""
        folder = self.traces / "projects" / str(self.repo).replace("/", "-")
        folder.mkdir(parents=True, exist_ok=True)
        return folder / f"{session}.jsonl"

    def claude_prompt(self, path, prompt, *, usage=None, session="sess-a"):
        rows = [{"type": "user", "promptId": prompt, "uuid": prompt + "-entry", "sessionId": session,
                 "timestamp": event_time(), "message": {"role": "user", "content": SECRET}}]
        if usage:
            rows.append({"type": "user", "promptId": prompt, "uuid": prompt + "-tool", "sessionId": session,
                         "timestamp": event_time(), "message": {"role": "user", "content": [
                             {"type": "tool_result", "tool_use_id": "tool", "content": SECRET}]}})
            rows.append({"timestamp": event_time(), "type": "assistant", "cwd": str(self.repo),
                         "version": "2.1.353", "sessionId": session, "requestId": prompt + "-request",
                         "message": {"id": prompt + "-message", "model": "claude-opus-5-5",
                                     "usage": {"input_tokens": usage, "output_tokens": 3}}})
        with path.open("a") as stream:
            stream.write("".join(json.dumps(row) + "\n" for row in rows))

    def claude_hook(self, event, prompt, path, session="sess-a", root=None, cwd=None):
        payload = {"hook_event_name": event, "cwd": str(self.repo), "session_id": session,
                   "transcript_path": str(path), "prompt": SECRET}
        if prompt:
            payload["prompt_id"] = prompt
        return self.invoke(CAPTURE, ["hook", "--harness", "claude", "--journal", self.journal,
                                     "--trace-root", root or self.traces], data=payload, cwd=cwd)

    def claude_check(self, *extra, turn=None, session="sess-a"):
        env = {key: value for key, value in os.environ.items() if key != "DVT_CURRENT_TURN"}
        if turn:
            env["DVT_CURRENT_TURN"] = turn
        return subprocess.run([sys.executable, str(CAPTURE), "check", "--journal", str(self.journal),
                               "--milestone", "fixture", "--phase", "phase-1", "--harness", "claude",
                               "--session", session, *extra],
                              cwd=self.repo, env=env, text=True, capture_output=True)

    def test_claude_desktop_hooks_run_from_main_with_linked_event_cwd(self):
        main = self.repo
        linked = main / ".claude/worktrees/linked"
        git(main, "worktree", "add", "-q", "--detach", str(linked))
        self.arm("phase-1", repository=linked)
        transcript = self.claude_session()
        # Delivery with the unarmed main cwd leaves the same evidence as no delivery.
        before = self.journal.read_bytes()
        self.claude_hook("UserPromptSubmit", "wrong", transcript)
        self.assertEqual(self.journal.read_bytes(), before)
        self.repo = linked
        self.assertEqual(self.claude_check("--runs").stdout.strip(), "[]")
        missing = self.claude_check()
        self.assertEqual((missing.returncode, missing.stderr), (1, f"usage capture: {CLAUDE_NO_MATCH}\n"))

        self.claude_hook("UserPromptSubmit", "fresh", transcript, cwd=main)
        self.claude_prompt(transcript, "fresh", usage=40)
        entered = self.claude_check()
        self.assertEqual(entered.returncode, 0, entered.stderr)
        self.claude_hook("Stop", "fresh", transcript, cwd=main)
        done = self.claude_check("--completed", entered.stdout.strip())
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(json.loads(done.stdout)["observations"], 1)
        closed = self.claude_check()
        self.assertEqual(closed.returncode, 1)
        self.assertIn("All matching runs have ended", closed.stderr)
        self.assertNotIn("No run recorded", closed.stderr)

        # A later prompt can reach the transcript while its submit hook is missing.
        self.claude_prompt(transcript, "next")
        before = self.journal.read_bytes()
        missed = self.claude_check()
        self.assertEqual((missed.returncode, missed.stdout), (1, ""))
        for detail in ("All matching runs have ended", "--runs", "UserPromptSubmit", "cwd", "journal"):
            self.assertIn(detail, missed.stderr)
        self.assertEqual(self.journal.read_bytes(), before)
        self.claude_hook("UserPromptSubmit", "next", transcript, cwd=main)
        resumed = self.claude_check()
        self.assertEqual(resumed.returncode, 0, resumed.stderr)
        self.assertNotEqual(resumed.stdout, entered.stdout)

    def test_claude_prompt_id_binds_entry_and_completion_without_a_launcher(self):
        self.arm("phase-1")
        transcript = self.claude_session()
        # Claude Code runs UserPromptSubmit before it writes the prompt to the transcript.
        self.claude_hook("UserPromptSubmit", "prompt-1", transcript)
        self.claude_prompt(transcript, "prompt-1", usage=40)
        entered = self.claude_check()
        self.assertEqual(entered.returncode, 0, entered.stderr)
        run = entered.stdout.strip()
        self.assertRegex(run, "^[0-9a-f]{64}$")
        self.claude_hook("Stop", "prompt-1", transcript)
        done = self.claude_check("--completed", run)
        self.assertEqual(done.returncode, 0, done.stderr)
        report = json.loads(done.stdout)
        self.assertEqual(report["observations"], 1)
        self.assertEqual(report["tokens"]["fresh_input"]["known"], 40)

    def test_claude_linked_run_counts_only_its_own_rows_in_a_shared_transcript(self):
        main = self.repo
        linked = main / ".claude/worktrees/linked"
        git(main, "worktree", "add", "-q", "--detach", str(linked))
        transcript = self.claude_session()
        previous = {"type": "user", "sessionId": "sess-a", "promptId": "previous",
                    "timestamp": event_time(), "cwd": str(main),
                    "message": {"role": "user", "content": SECRET}}
        transcript.write_text(json.dumps(previous) + "\n")
        self.repo = linked
        self.arm("phase-1")
        self.claude_hook("UserPromptSubmit", "fresh", transcript)
        # Same session and time window, but the main checkout's usage is out of scope.
        with mock.patch.object(self, "repo", main):
            self.claude_prompt(transcript, "other", usage=900)
        self.claude_prompt(transcript, "fresh", usage=40)
        entered = self.claude_check()
        self.assertEqual(entered.returncode, 0, entered.stderr)
        self.claude_hook("Stop", "fresh", transcript)
        done = self.claude_check("--completed", entered.stdout.strip())
        self.assertEqual(done.returncode, 0, done.stderr)
        report = json.loads(done.stdout)
        self.assertEqual(report["observations"], 1)
        self.assertEqual(report["tokens"]["fresh_input"]["known"], 40)

    def test_claude_check_refuses_a_newer_prompt_and_keeps_the_launcher_override(self):
        self.arm("phase-1")
        transcript = self.claude_session()
        self.claude_hook("UserPromptSubmit", "prompt-1", transcript)
        self.claude_prompt(transcript, "prompt-1")
        run = self.claude_check().stdout.strip()
        self.claude_prompt(transcript, "prompt-2")
        refused = self.claude_check()
        self.assertNotEqual(refused.returncode, 0)
        self.assertIn("different current turn", refused.stderr)
        self.assertEqual(self.claude_check(turn="prompt-1").stdout.strip(), run)
        self.assertNotEqual(self.claude_check(turn="prompt-2").returncode, 0)

    def test_claude_stop_for_an_older_prompt_leaves_the_newer_run_open(self):
        self.arm("phase-1")
        transcript = self.claude_session()
        self.claude_hook("UserPromptSubmit", "prompt-1", transcript)
        self.claude_prompt(transcript, "prompt-1", usage=40)
        self.claude_hook("UserPromptSubmit", "prompt-2", transcript)
        self.claude_prompt(transcript, "prompt-2")
        self.claude_hook("Stop", "prompt-1", transcript)
        first, second = self.state()["runs"]
        self.assertEqual(first["status"], "superseded")
        self.assertEqual(first["issues"]["unmatched_lifecycle"], 1)
        self.assertEqual(second["status"], "open")
        self.assertEqual(self.claude_check().returncode, 0)

    def test_claude_without_prompt_id_or_transcript_is_refused(self):
        self.arm("phase-1")
        transcript = self.claude_session()
        self.claude_hook("UserPromptSubmit", None, transcript)
        self.claude_prompt(transcript, "prompt-1")
        self.assertIsNone(self.state()["runs"][0]["turn"])
        self.assertNotEqual(self.claude_check().returncode, 0)
        self.claude_hook("UserPromptSubmit", "prompt-2", transcript)
        transcript.unlink()
        missing = self.claude_check()
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn("different current turn", missing.stderr)
        # A recorded transcript replaced by a link to a file outside the trace root.
        self.claude_prompt(self.base / "elsewhere.jsonl", "prompt-2")
        self.claude_session().symlink_to(self.base / "elsewhere.jsonl")
        self.assertNotEqual(self.claude_check().returncode, 0)

    def test_claude_hook_trace_root_may_be_the_project_transcript_folder(self):
        self.arm("phase-1")
        transcript = self.claude_session()
        self.claude_hook("UserPromptSubmit", "prompt-1", transcript, root=transcript.parent)
        self.claude_prompt(transcript, "prompt-1")
        entered = self.claude_check()
        self.assertEqual(entered.returncode, 0, entered.stderr)

    def test_claude_check_fails_closed_on_an_unnamed_prompt_or_a_broken_line(self):
        for tail in ('{"type": "user", "sessionId": "sess-a", "message": {"role": "user", "content": "x"}}',
                     '{"type": "user", "promptId": "prompt-2"'):
            with self.subTest(tail=tail):
                self.journal.unlink(missing_ok=True)
                self.arm("phase-1")
                transcript = self.claude_session()
                transcript.unlink(missing_ok=True)
                self.claude_hook("UserPromptSubmit", "prompt-1", transcript)
                self.claude_prompt(transcript, "prompt-1")
                self.assertEqual(self.claude_check().returncode, 0)
                with transcript.open("a") as stream:
                    stream.write(tail + "\n")
                refused = self.claude_check()
                self.assertNotEqual(refused.returncode, 0)
                self.assertIn("different current turn", refused.stderr)

    def test_claude_check_reads_only_the_transcript_the_hook_recorded(self):
        self.arm("phase-1")
        transcript = self.claude_session()
        self.claude_hook("UserPromptSubmit", "prompt-1", transcript)
        self.claude_prompt(transcript, "prompt-1")
        self.claude_prompt(transcript, "prompt-2")
        # A caller cannot point check at another transcript.
        fake = self.base / "fake" / "p"
        fake.mkdir(parents=True)
        self.claude_prompt(fake / "sess-a.jsonl", "prompt-1")
        self.assertNotEqual(self.claude_check("--trace-root", self.base / "fake").returncode, 0)
        self.assertNotEqual(self.claude_check().returncode, 0)
        # A transcript outside the hook's trace root is never recorded.
        outside = self.base / "outside" / "sess-b.jsonl"
        outside.parent.mkdir()
        self.claude_hook("UserPromptSubmit", "prompt-3", outside, session="sess-b")
        self.claude_prompt(outside, "prompt-3", session="sess-b")
        self.assertIsNone(self.state()["runs"][-1]["transcript"])
        self.assertNotEqual(self.claude_check(session="sess-b").returncode, 0)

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
        self.arm("phase-3", role="review")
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


@pytest.mark.parametrize("plugin", ["dvtm"])
def test_desktop_counts_restart(tmp_path, plugin):
    import shutil

    base = tmp_path.resolve()
    skills = shutil.copytree(ROOT / "plugins" / plugin, base / plugin) / "skills"
    review = skills / "process-milestone-phase/scripts/review_tool.py"
    capture = skills / "coders/scripts/usage_capture.py"
    accounting = capture.with_name("usage_accounting.py")
    repo = base / "repo"
    repo.mkdir()
    git(repo, "init", "-q")
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "--allow-empty", "-qm", "fixture")
    (repo / "subject.txt").write_text("Synthetic review subject")
    journal = base / "private-journal-canary" / "journal.json"
    snapshot = base / "private-replay-canary" / "snapshot.json"
    canaries = (SECRET, "private-session-canary", "private-turn-canary", "private-payload-canary",
                journal.parent.name, snapshot.parent.name)
    executable = base / "bin" / "claude"
    executable.parent.mkdir()
    executable.write_text("""#!/usr/bin/env python3
import json, os
count = int(os.environ["FIXTURE_INPUT"])
print(json.dumps({"type": "fixture", "turn_id": "private-turn-canary",
                  "prompt": os.environ["FIXTURE_PROMPT"], "payload": "private-payload-canary"}))
print(json.dumps({"type": "result", "session_id": f"private-session-canary-{count}",
                  "result": "Fixture review", "modelUsage": {"claude-opus-4-8": {
                      "inputTokens": count - 2, "cacheReadInputTokens": 2,
                      "cacheCreationInputTokens": 0, "outputTokens": 0}}}))
""")
    executable.chmod(0o700)
    env = {"HOME": str(base), "PATH": str(executable.parent) + os.pathsep + os.environ["PATH"],
           "FIXTURE_PROMPT": SECRET}

    def check_private(output):
        for canary in canaries:
            assert canary not in output

    def call(script, *args, status=0):
        result = subprocess.run([sys.executable, str(script), *map(str, args)], env=env,
                                cwd=repo, capture_output=True, text=True)
        check_private(result.stdout + result.stderr)
        assert result.returncode == status, result.stderr
        if status:
            assert not result.stdout
        return result.stdout

    call(capture, "arm", "--repo", repo, "--journal", journal, "--milestone", "fixture",
         "--phase", "phase-3", "--role", "review")
    for count in (10, 20):
        folder = f"round-{count}"
        env["FIXTURE_INPUT"] = str(count)
        call(review, "brief", folder, "--subject", "spec", "--question", "Review the fixture",
             "--file", "subject.txt")
        call(review, "run", folder, "--reviewer", "claude", "--wait", "--usage-journal", journal)
        for artifact in (repo / folder).rglob("*"):
            if artifact.is_file():
                check_private(artifact.read_text())

    state = json.loads(journal.read_bytes())
    first, second = state["runs"]
    for run, count in ((first, 10), (second, 20)):
        row, = run["observations"]
        assert row["tokens"]["fresh_input"] + row["tokens"]["cache_read"] == count
    first["observations"].append(first["observations"][0].copy())
    journal.write_text(json.dumps(state))
    from datetime import timedelta
    start = datetime.fromisoformat(first["started"]).date()
    end = datetime.fromisoformat(second["ended"]).date() + timedelta(days=1)
    collect = ("import", "--repo", repo, "--journal", journal, "--snapshot")
    empty = snapshot.with_name("empty.json")
    call(accounting, *collect, empty, "--start", end, "--end", end + timedelta(days=1))
    window = ("--start", start, "--end", end)
    alias = journal.with_name("alias.json")
    alias.symlink_to(journal)
    call(accounting, "import", "--repo", repo, "--journal", alias, "--snapshot", snapshot, *window, status=1)
    alias.unlink()
    imported = json.loads(call(accounting, *collect, snapshot, *window))
    assert imported["coverage"]["issues"]["duplicate_rows"] == 1
    assert snapshot.stat().st_mode & 0o077 == 0
    journal.unlink()
    missing = snapshot.with_name("missing.json")
    missing_import = json.loads(call(accounting, *collect, missing, *window))
    assert missing_import["coverage"]["observations"] == 0
    missing_report = json.loads(call(accounting, "report", "--snapshot", missing,
                                     "--sha256", missing_import["snapshot_sha256"], "--rollups"))
    assert missing_report["rollups"]["project"]["coverage"] == "unavailable"
    assert missing_report["rollups"]["phases"] == []
    for folder in repo.glob("round-*"):
        shutil.rmtree(folder)

    replay = ("report", "--rollups", "--snapshot")
    empty_rollups = json.loads(call(accounting, *replay, empty))["rollups"]
    assert empty_rollups["project"]["coverage"] == "unavailable"
    assert empty_rollups["phases"] == []
    digest = imported["snapshot_sha256"]
    report = json.loads(call(accounting, *replay, snapshot, "--sha256", digest))
    phase, = report["rollups"]["phases"]
    assert (phase["milestone"], phase["phase"], phase["observations"]) == ("fixture", "phase-3", 2)
    assert (phase["observed_input"], phase["observed_helpers"]) == (30, 2)
    assert (phase["coverage"], phase["driver"], phase["driver_observations"]) == ("partial", "unverified", 0)
    assert phase["phase_total"] is None
    assert phase["tokens"]["output"] == {"known": 0, "unknown_rows": 0}
    bad_digest = ("0" if digest[0] != "0" else "1") + digest[1:]
    call(accounting, *replay, snapshot, "--sha256", bad_digest, status=1)
    snapshot.unlink()
    call(accounting, *replay, snapshot, "--sha256", digest, status=1)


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
        from test_ontology_admission import verify_entry_fixture
        from test_tools import ProgressProject, progress_files, verified_candidate, attest, entry

        def index_reader(project):
            with (project.root / "docs/components/COMPONENTS.md").open("a") as catalog:
                catalog.write(entry("demo.reader", "Read the answer", "src/reader.py"))
            verify_entry_fixture(project.root, project.plugin / "skills/components/scripts", workflow="milestone",
                                 component="demo.reader", positive="read answer")

        for side in ("dvtp", "dvtm"):
            with tempfile.TemporaryDirectory() as folder:
                project = ProgressProject(Path(folder).resolve(), side, "milestone", objectives=True)
                verified_candidate(project, change=index_reader)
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


MISMATCH = "This driver has an open run in another worktree. Reopen the requested worktree as the driver's checkout."
NO_MATCH = "No matching open run in this worktree. Check the driver's submit location, hook and journal."
CLAUDE_NO_MATCH = ("No matching open run in this worktree. No run recorded here for this session and phase "
                   "since arming. Check UserPromptSubmit, the event cwd and the journal. "
                   "Compare --session or CLAUDE_CODE_SESSION_ID with the hook's session_id. "
                   "For Claude Desktop worktrees, check .claude/settings.local.json in the main checkout.")
MULTIPLE = "Multiple open runs match this driver. Inspect --runs before resuming."
ARM_FIRST = "arm the implementation worktree for this milestone and phase before its next prompt"
UNKNOWN_ID = "no matching driver run for this activation; use the ID printed at entry"


@pytest.fixture(params=["codex", "claude"])
def checkout(request, monkeypatch):
    # Share the capture suite's real arm and synthetic event writers.
    fixture = CaptureTest()
    fixture.setUp()
    request.addfinalizer(fixture.doCleanups)
    fixture.harness = request.param
    fixture.no_match = CLAUDE_NO_MATCH if fixture.harness == "claude" else NO_MATCH
    fixture.session = "private-session-canary"
    fixture.linked = fixture.base / "B with spaces"
    git(fixture.repo, "worktree", "add", "-q", "--detach", str(fixture.linked))
    for root in (fixture.repo, fixture.linked):
        fixture.arm("phase-1", repository=root)
    monkeypatch.syspath_prepend(str(CAPTURE.parent))
    import usage_capture
    fixture.capture = usage_capture
    return fixture


def submit(f, root, **kwargs):
    f.hook(kwargs.pop("harness", f.harness), "UserPromptSubmit", repository=root, bound=True,
           session=kwargs.pop("session", f.session), **kwargs)
    return f.state()["runs"][-1]


def fixture_snapshot(base):
    return {p.relative_to(base): (p.lstat().st_mode, p.stat().st_mtime_ns, p.read_bytes() if p.is_file() else None)
            for p in base.rglob("*")}


def check_entry(f, *options, cwd=None, journal=None, session=None, error=None):
    before = fixture_snapshot(f.base)
    result = subprocess.run([sys.executable, "-B", str(CAPTURE), "check", "--journal", str(journal or f.journal),
                             "--milestone", "fixture", "--phase", "phase-1", "--harness", f.harness,
                             "--session", f.session if session is None else session, *options],
                            cwd=cwd or f.linked, env=dict(os.environ, DVT_CURRENT_TURN="turn-a"), capture_output=True, text=True)
    assert fixture_snapshot(f.base) == before
    if error is not None:
        assert (result.returncode, result.stdout, result.stderr) == (1, "", f"usage capture: {error}\n")
    else:
        assert (result.returncode, result.stderr) == (0, "")
        return result.stdout


@pytest.mark.parametrize("reverse", [False, True], ids=["main-to-linked", "linked-to-main"])
@pytest.mark.parametrize("location", ["root", "subdirectory", "different-unit"])
def test_entry_in_linked_checkout(checkout, reverse, location):
    f = checkout
    source, target = (f.linked, f.repo) if reverse else (f.repo, f.linked)
    if location == "different-unit":
        f.invoke(CAPTURE, ["arm", "--journal", f.journal, "--repo", source, "--milestone", "other",
                           "--phase", "phase-7", "--role", "implementation"])
    if location == "subdirectory":
        target = target / "nested"
        target.mkdir()
    submit(f, source)
    check_entry(f, cwd=target, error=MISMATCH)


@pytest.mark.parametrize("case", [
    "no-submit", "different-journal", "different-session", "different-harness", "clone",
    "retired", "switched-phase", "third-root", "duplicate", "missing-binding", "missing-activation",
])
def test_entry_without_reliable_location(checkout, case):
    f = checkout
    source, target = f.repo, f.linked
    selected = f.journal
    if case == "clone":
        source = f.base / "clone"
        git(f.repo, "clone", "-q", "--local", str(f.repo), str(source))
        f.arm("phase-1", repository=source)
    elif case == "retired":
        source, target = target, source
    elif case == "different-journal":
        f.journal = f.base / "elsewhere" / "other.json"
        f.arm("phase-1", repository=source)
    if case != "no-submit":
        other = "claude" if f.harness == "codex" else "codex"
        submit(f, source, session="session-T" if case == "different-session" else f.session,
               harness=other if case == "different-harness" else f.harness)
    if case in {"duplicate", "missing-binding", "missing-activation"}:
        state = f.state()
        row = state["runs"][0]
        if case == "duplicate":
            state["runs"].append(dict(row))
        elif case == "missing-binding":
            del state["worktrees"][row["worktree"]]
        else:
            del row["activation"]
            del state["worktrees"][row["worktree"]]["activation"]
        f.journal.write_text(json.dumps(state))
    elif case == "switched-phase":
        f.arm("phase-2", repository=source)
    elif case == "retired":
        git(target, "worktree", "remove", str(source))
    elif case == "third-root":
        third = f.base / "C"
        git(target, "worktree", "add", "-q", "--detach", str(third))
        f.arm("phase-1", repository=third)
        submit(f, third)
    check_entry(f, cwd=target, journal=selected, error=f.no_match)


@pytest.mark.parametrize("row_edit,binding_edit", [
    *(pytest.param({"status": status}, {}, id=status)
      for status in ("completed", "failed", "interrupted", "superseded")),
    *(pytest.param({field: "wrong"}, {}, id=field) for field in ("project", "milestone", "phase", "activation")),
    pytest.param({"role": "review"}, {"role": "review"}, id="review"),
    pytest.param({"role": "subagent", "observations": [{"role": "subagent"}]}, {"role": "subagent"}, id="child-only"),
    pytest.param({}, {"role": "review"}, id="binding-role"),
    pytest.param({}, {"project": "wrong"}, id="binding-project"),
    pytest.param({"project": "wrong"}, {"project": "wrong"}, id="foreign-project"),
    pytest.param({"activation": ""}, {"activation": ""}, id="empty-activation"),
])
def test_entry_without_reliable_location_fields(checkout, row_edit, binding_edit):
    f = checkout
    foreign = submit(f, f.repo)
    state = f.state()
    state["runs"][0].update(row_edit)
    state["worktrees"][foreign["worktree"]].update(binding_edit)
    f.journal.write_text(json.dumps(state))
    check_entry(f, error=f.no_match)


@pytest.mark.parametrize("field,value", [
    ("worktree", []), ("worktree", {}), ("binding", None), ("binding", ["project"]),
])
def test_malformed_sibling(checkout, field, value):
    f = checkout
    foreign = submit(f, f.repo)
    state = f.state()
    if field == "worktree":
        state["runs"][0]["worktree"] = value
    else:
        state["worktrees"][foreign["worktree"]] = value
    f.journal.write_text(json.dumps(state))
    check_entry(f, error=f.no_match)


def test_unencodable_root(checkout, monkeypatch):
    f = checkout
    submit(f, f.repo)
    history = f.capture.history
    roots = history.worktree_roots(f.linked)
    invalid = f.base / "caf\udce9"
    monkeypatch.setattr(history, "worktree_roots", lambda _: [invalid, *roots])
    with pytest.raises(ValueError) as exc:
        f.capture.check_phase(f.journal, f.linked, "fixture", "phase-1", f.harness, f.session, None, False)
    assert str(exc.value) == MISMATCH


def test_non_object_foreign_row(checkout):
    f = checkout
    state = f.state()
    state["runs"] = [SECRET]
    assert not f.capture._other_worktree_open(
        state, worktree=f.linked, project=f.capture.history.project_identity(f.linked),
        harness=f.harness, identity=f.capture.identifier(f.harness, f.session))


@pytest.mark.parametrize("case,error", [
    ("local-only", None), ("local-and-foreign", None), ("multiple", MULTIPLE),
    ("unarmed", ARM_FIRST), ("phase", ARM_FIRST), ("role", ARM_FIRST),
    ("session", "supply the implementation driver's session ID"),
])
def test_entry_precedence(checkout, case, error):
    f = checkout
    if case != "local-only":
        submit(f, f.repo)
    local = submit(f, f.linked)
    state = f.state()
    if case == "multiple":
        state["runs"].append(dict(local, id="second-local"))
    elif case == "unarmed":
        del state["worktrees"][local["worktree"]]
    elif case in {"role", "phase"}:
        state["worktrees"][local["worktree"]][case] = "review" if case == "role" else "phase-2"
    f.journal.write_text(json.dumps(state))
    out = check_entry(f, error=error, session="" if case == "session" else f.session)
    if error is None:
        assert out == local["id"] + "\n"


def test_foreign_run_stays_private(checkout):
    f = checkout
    foreign = submit(f, f.repo)
    state = f.state()
    state["runs"][0]["issues"] = {SECRET: 197531}
    f.journal.write_text(json.dumps(state))
    assert json.loads(check_entry(f, "--runs")) == []
    check_entry(f, "--completed", foreign["id"], error=UNKNOWN_ID)
    local = submit(f, f.linked)
    f.hook(f.harness, "Stop", repository=f.linked, session=f.session, bound=True)
    state = f.state()
    # Supply a synthetic observed row in the same shape as a measured stop.
    tokens = dict.fromkeys(f.capture.history.BUCKETS, 13)
    state["runs"][-1].update(measurement="observed", observations=[dict(tokens=tokens, role="implementation")],
                             issues={})
    f.journal.write_text(json.dumps(state))
    coverage = dict(id=local["id"], status="completed", observations=1, trace_issues={},
                    tokens={k: dict(known=13, unknown_rows=0) for k in tokens})
    assert json.loads(check_entry(f, "--runs")) == [coverage]
    assert json.loads(check_entry(f, "--completed", local["id"])) == coverage
    check_entry(f, error=MISMATCH)


@pytest.mark.parametrize("case,detail", [
    ("unobserved", "driver run completed, usage unavailable: missing_transcript. "
     "Verify the stop hook, trace root and supported writer version."),
    ("child-only", "driver run completed, usage observed: no completed driver observation. "
     "Verify the stop hook, trace root and supported writer version."),
    ("interrupted", "driver run interrupted. Inspect --runs, record the gap and "
     "re-verify affected work in a new measured implementation turn."),
    ("later-activation", UNKNOWN_ID),
])
def test_completion_stays_local(checkout, case, detail):
    f = checkout
    submit(f, f.repo)
    local = submit(f, f.linked)
    f.hook(f.harness, "Interrupt" if case == "interrupted" else "Stop", repository=f.linked, session=f.session, bound=True)
    if case in {"child-only", "later-activation"}:
        state = f.state()
        role = "subagent" if case == "child-only" else "implementation"
        observation = dict(role=role, tokens=dict.fromkeys(f.capture.history.BUCKETS, 7))
        state["runs"][-1].update(measurement="observed", observations=[observation], issues={})
        f.journal.write_text(json.dumps(state))
    if case == "later-activation":
        assert json.loads(check_entry(f, "--completed", local["id"]))["id"] == local["id"]
        f.arm("phase-2", repository=f.linked)
        f.arm("phase-1", repository=f.linked)
    check_entry(f, "--completed", local["id"], error=detail)


@pytest.mark.parametrize("case,detail", [
    ("inside", "usage journal must be outside the project's worktrees"),
    ("symlink", "usage journal path must not use a symbolic link"),
    ("directory", "usage journal directory must be private"), ("file", "usage journal must be private"),
])
def test_entry_read_only(checkout, case, detail):
    f = checkout
    submit(f, f.repo)
    path = f.journal
    if case == "inside":
        path = f.repo / "private-marker"
        path.write_bytes(f.journal.read_bytes())
    elif case == "symlink":
        path = f.journal.with_name("symlink-marker")
        path.symlink_to(f.journal)
    elif case == "directory":
        path.parent.chmod(0o755)
    else:
        path.chmod(0o644)
    check_entry(f, journal=path, error=detail)


@pytest.mark.parametrize("failure", ["registry", "owner", "other-owner", "project", "other-project"])
def test_additional_lookup_unavailable(checkout, monkeypatch, capsys, failure):
    f = checkout
    submit(f, f.repo)
    history = f.capture.history
    original_roots = history.worktree_roots
    original_owner = history.git_owner
    original_project = history.project_identity
    calls = []

    def roots(target):
        calls.append(target)
        if failure == "registry" and len(calls) > 1:
            raise subprocess.CalledProcessError(128, SECRET)
        return original_roots(target)

    def owner(root):
        if root == f.repo and failure in {"owner", "other-owner"}:
            return None if failure == "owner" else f.linked
        return original_owner(root)

    def project(root):
        if root == f.repo:
            if failure == "project":
                raise OSError(SECRET)
            if failure == "other-project":
                return "unrelated identity"
        return original_project(root)

    monkeypatch.setattr(history, "worktree_roots", roots)
    monkeypatch.setattr(history, "git_owner", owner)
    monkeypatch.setattr(history, "project_identity", project)
    before = fixture_snapshot(f.base)
    status = f.capture.main(["check", "--repo", str(f.linked), "--journal", str(f.journal),
                             "--milestone", "fixture", "--phase", "phase-1", "--harness", f.harness,
                             "--session", f.session])
    assert fixture_snapshot(f.base) == before
    assert status == 1
    assert capsys.readouterr() == ("", f"usage capture: {f.no_match}\n")


@pytest.mark.parametrize("mode", ["entry", "runs", "completed", "empty-list", "foreign-id", "mismatch"])
def test_entry_read_only_lookups(checkout, monkeypatch, mode):
    f = checkout
    foreign = submit(f, f.repo)
    local = submit(f, f.linked) if mode in {"entry", "runs", "completed"} else None
    if mode == "completed":
        state = f.state()
        state["runs"][-1].update(status="completed", measurement="observed", observations=[
            dict(role="implementation", tokens=dict.fromkeys(f.capture.history.BUCKETS, 1))])
        f.journal.write_text(json.dumps(state))

    # A diagnostic may inspect the registered sibling. Every process started
    # by check must still be a read-only Git lookup in the fixture.
    ran = []
    popen = subprocess.Popen

    def read_git(argv, *args, **kwargs):
        assert argv[:2] == ["git", "-C"]
        assert argv[2] == str(f.linked) or (mode == "mismatch" and argv[2] == str(f.repo))
        assert argv[3:] in (["worktree", "list", "--porcelain", "-z"], ["rev-parse", "--show-toplevel"],
                            ["rev-parse", "--path-format=absolute", "--git-common-dir"])
        ran.append(argv[3])
        return popen(argv, *args, **kwargs)

    monkeypatch.setattr(subprocess, "Popen", read_git)
    for entry in ("arm", "hook", "capture_review"):
        monkeypatch.setattr(f.capture, entry, lambda *a, **kw: pytest.fail("unexpected capture writer"))
    before = fixture_snapshot(f.base)
    if mode == "mismatch":
        with pytest.raises(ValueError) as refused:
            f.capture.check_phase(f.journal, f.linked, "fixture", "phase-1", f.harness, f.session, None, False)
        assert fixture_snapshot(f.base) == before
        assert str(refused.value) == MISMATCH
        return
    monkeypatch.setattr(f.capture, "_other_worktree_open",
                        lambda *a, **kw: pytest.fail("unexpected foreign lookup"), raising=False)
    args = (f.journal, f.linked, "fixture", "phase-1", f.harness, f.session)
    if mode == "entry":
        monkeypatch.delenv("DVT_CURRENT_TURN", raising=False)
        with pytest.raises(ValueError, match="missing or different current turn"):
            f.capture.check_phase(*args, None, False)
        assert ran.count("worktree") == 1
        assert fixture_snapshot(f.base) == before
        ran.clear()
        monkeypatch.setenv("DVT_CURRENT_TURN", "turn-a")
    if mode == "foreign-id":
        with pytest.raises(ValueError) as refused:
            f.capture.check_phase(*args, foreign["id"], False)
        assert str(refused.value) == UNKNOWN_ID
    else:
        result = f.capture.check_phase(*args, local["id"] if mode == "completed" else None,
                                       mode in {"runs", "empty-list"})
        if mode == "empty-list":
            assert json.loads(result) == []
        else:
            assert local["id"] in result
    assert ran.count("worktree") == 1
    assert fixture_snapshot(f.base) == before


DELEGATION_CASES = {case["id"]: case for case in json.loads((
    ROOT / ".planning/milestones/delegated-token-accounting/notes/phase-1/cases.json"
).read_text())}
LAUNCH_CASES = {case["id"]: case for case in json.loads((
    ROOT / ".planning/milestones/delegated-token-accounting/notes/phase-2/cases.json"
).read_text())}
DAY = "2026-12-16"
START = DAY + "T10:00:00+00:00"
OBSERVED = DAY + "T10:01:00+00:00"
STOP = DAY + "T10:02:00+00:00"


class DelegationCLI:
    def __init__(self, base, plugin):
        import shutil

        self.base = base.resolve()
        self.plugin = plugin
        self.bin = self.base / "bin"
        self.scripts = self.base / plugin / "skills/coders/scripts"
        shutil.copytree(ROOT / "plugins" / plugin / "skills/coders/scripts", self.scripts)
        self.repo = self.base / "repo"
        self.repo.mkdir()
        git(self.repo, "init", "-q")
        git(self.repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "--allow-empty", "-qm", "fixture")
        self.driver = self.base / "driver/journal.json"
        self.delegated = self.base / "delegated/journal.json"
        self.delegated.parent.mkdir(mode=0o700)
        self.scope = self.delegated.with_name("scope.json")
        self.launch_journal = self.base / "launch/launches.json"
        self.launch_scope = self.launch_journal.with_name("scope.json")
        self.traces = self.base / "traces"
        self.traces.mkdir(mode=0o700)

    def call(self, script, *args, data=None, clock=None, setup="", after_load="", stdin_bytes=None, status=0):
        target = self.scripts / script.name if script in (CAPTURE, HISTORY) else script
        command = [sys.executable, "-B", str(target)]
        if clock:
            # Drive the installed CLI parser with just its lifecycle clock fixed.
            driver = f"""
import runpy, sys
sys.path.insert(0, sys.argv.pop(1))
import usage_capture
at = sys.argv.pop(1)
usage_capture.now = lambda: at
target = sys.argv.pop(1)
sys.argv[0] = target
{setup}
main = usage_capture.main
if target != usage_capture.__file__:
    main = runpy.run_path(target)["main"]
    main.__globals__["now"] = lambda precise=False: at
{after_load}
sys.exit(main())
"""
            command = [sys.executable, "-I", "-B", "-c", driver, str(self.scripts), clock, str(target)]
        result = subprocess.run([*command, *map(str, args)], cwd=self.repo, text=stdin_bytes is None,
                                env={**os.environ, "HOME": str(self.base), "PYTHONPATH": "",
                                     "NO_COLOR": "1", "PATH": str(self.bin) + os.pathsep + os.environ["PATH"]},
                                input=json.dumps(data) if data is not None else stdin_bytes,
                                capture_output=True)
        if args[0] == "delegate" and result.returncode == 2:
            assert "invalid choice: 'delegate'" in result.stderr, result.stderr
            pytest.fail("installed usage_capture.py lacks the delegate subcommand")
        expected = status if isinstance(status, tuple) else (status,)
        assert result.returncode in expected, result.stderr + result.stdout
        return result

    def arm(self, phase="phase-1", at=START):
        self.call(CAPTURE, "arm", "--journal", self.driver, "--repo", self.repo,
                  "--milestone", "fixture", "--phase", phase, clock=at)

    def hook(self, name, at, trace=None):
        self.call(CAPTURE, "hook", "--journal", self.driver, "--harness", self.harness,
                  "--trace-root", self.traces, clock=at, data={
                      "cwd": str(self.repo), "session_id": "driver", "turn_id": "driver-turn",
                      "hook_event_name": name, "transcript_path": str(trace) if trace else None})

    def check(self, *args, phase="phase-1", status=0):
        return self.call(CAPTURE, "check", "--journal", self.driver, "--milestone", "fixture",
                         "--phase", phase, "--harness", self.harness, "--session", "driver",
                         *args, status=status)

    def authorize(self, case, *, phase="phase-1", at=START):
        self.harness = "claude" if case["id"] == "claude" else "codex"
        self.arm(phase, at)
        self.parent = "driver"
        if case.get("driver") is not None:
            self.hook("UserPromptSubmit", at)
            self.parent = self.check(phase=phase).stdout.strip()
        (worktree, binding), = json.loads(self.driver.read_text())["worktrees"].items()
        scope = {key: binding[key] for key in ("project", "activation", "milestone", "phase")}
        self.scope.write_text(json.dumps(dict(scope, version=1, worktree=worktree,
            parent=self.parent, harness=self.harness, root=str(self.traces),
            journal=str(self.delegated), driver_journal=str(self.driver))))
        self.scope.chmod(0o600)

    def delegate(self, event, status=0):
        before = self.driver.read_bytes()
        result = self.call(CAPTURE, "delegate", "--repo", self.repo, "--journal", self.delegated,
                           "--scope", self.scope, "--trace-root", self.traces, data=event, status=status)
        assert self.driver.read_bytes() == before
        return result

    def trace(self, attempt, usage, at=OBSERVED, *, history=False):
        if self.harness == "claude":
            path = self.traces / self.parent / "subagents" / f"agent-{attempt}.jsonl"
            rows = [dict(type="assistant", cwd=str(self.repo), timestamp=at, version="2.1.334",
                         sessionId=attempt, requestId="request", message=dict(
                             id="message", model="claude-opus-4-8", usage=usage, content=SECRET))]
        else:
            directory = self.traces / "sessions/2026/12/16" if history else self.traces
            path = directory / f"rollout-{attempt}.jsonl"
            inclusive, cached, output, reasoning = usage
            rows = [dict(type="session_meta", timestamp=at, payload=dict(
                cwd=str(self.repo), id=attempt, cli_version="0.174.0-alpha.17", model_provider="openai")),
                dict(type="token_usage_record", timestamp=at, payload=dict(
                    thread_id=attempt, response_id="response-" + attempt,
                    root_turn_id="driver-turn", turn_id="driver-turn" if attempt == "driver" else attempt,
                    model="gpt-5.1-codex-max" if attempt == "driver" else "gpt-4.1-mini",
                    usage=dict(input_tokens=inclusive, cached_input_tokens=cached, cache_write_input_tokens=0,
                               output_tokens=output, reasoning_output_tokens=reasoning), content=SECRET))]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(row) + "\n" for row in rows))
        path.chmod(0o600)
        return str(path)

    def authorize_launch(self, sources, *, parent=None, driver=None, native=None, activation=START, phase="phase-2"):
        history = runpy.run_path(str(self.scripts / HISTORY.name))
        binding = dict(version=1, project=history["project_identity"](self.repo),
                       worktree=history["digest"](str(self.repo)), milestone="fixture", phase=phase,
                       activation=activation, parent=parent, driver_journal=str(driver) if driver else None,
                       native_journal=str(native) if native else None, journal=str(self.launch_journal),
                       sources=list(sources))
        self.launch_scope.parent.mkdir(mode=0o700, exist_ok=True)
        self.launch_scope.write_text(json.dumps(binding))
        self.launch_scope.chmod(0o600)

    def launch_command(self, command, *args, clock=OBSERVED, **kwargs):
        return self.call(CAPTURE, command, "--repo", self.repo, "--launch-scope", self.launch_scope,
                         *args, clock=clock, **kwargs)

    def helper(self, attempt, *argv, **kwargs):
        return self.launch_command("launch", "--attempt", attempt, "--", "codex", "exec", "--ephemeral",
                                   "--json", *(argv or ("measure",)), **kwargs)

    def launch_report(self, *sources, **kwargs):
        return self.report("--launch-journal", self.launch_journal, *sources, native=False, **kwargs)

    def close_launches(self, expected, at=STOP, status=0):
        inventory = self.launch_scope.with_name("inventory.json")
        inventory.write_text(json.dumps(dict(version=1, expected=expected, at=at)))
        inventory.chmod(0o600)
        self.launch_command("launch-close", "--inventory", inventory, clock=at, status=status)

    def snapshot(self, start=DAY, end="2026-12-17"):
        return self.base / "snapshots" / f"{start}-{end}.json"

    def report(self, *sources, start=DAY, end="2026-12-17", snapshot=None, native=True):
        snapshot = snapshot or self.snapshot(start, end)
        imported = self.call(HISTORY, "import", "--repo", self.repo, "--start", start, "--end", end,
                             *(("--delegated-journal", self.delegated) if native else ()),
                             "--snapshot", snapshot, *sources)
        digest = hashlib.sha256(snapshot.read_bytes()).hexdigest()
        assert json.loads(imported.stdout)["snapshot_sha256"] == digest
        replay = self.call(HISTORY, "report", "--snapshot", snapshot, "--sha256", digest, "--rollups")
        assert SECRET not in replay.stdout
        return json.loads(replay.stdout)


@pytest.fixture(params=("dvtm", "dvtp"))
def delegation(tmp_path, request, monkeypatch):
    monkeypatch.setenv("DVT_CURRENT_TURN", "driver-turn")
    return DelegationCLI(tmp_path, request.param)


def native_family(cli, case, *, phase="phase-1", registered=None):
    cli.authorize(case, phase=phase)
    children = [name for name in ("child", "grandchild") if name in case]
    if "missing" in case:
        children.append(case["missing"])
    if not case.get("stop_only"):
        for name in children:
            parent = "child" if name == "grandchild" else cli.parent
            cli.delegate(dict(event="start", attempt=name, parent=parent, at=START))
    if registered is not None:
        registered()
    for name in reversed(children):
        parent = "child" if name == "grandchild" else cli.parent
        trace = cli.trace(name, case[name]) if name in case else None
        stop = dict(event="stop", attempt=name, parent=parent, at=STOP, trace=trace)
        cli.delegate(stop)
        if case.get("repeat") == name:
            cli.delegate(stop)
    sources = []
    if case.get("driver") is not None:
        cli.hook("Stop", STOP, cli.trace("driver", case["driver"]))
        completed = json.loads(cli.check("--completed", cli.parent, phase=phase).stdout)
        assert completed["observations"] == 1
        sources.extend(["--journal", cli.driver])
    else:
        assert json.loads(cli.check("--runs", phase=phase).stdout) == []
        assert "no matching driver run" in cli.check("--completed", "0" * 64, phase=phase, status=1).stderr
    if case.get("closed") or "summary" in case:
        summaries = []
        if "summary" in case:
            summary = case["summary"]
            covers = [cli.parent if name == "driver" else name for name in summary["covers"]]
            summaries.append(dict(covers=covers, input_tokens=summary["input"]))
        cli.delegate(dict(event="close", expected=[cli.parent, *children], summaries=summaries,
                          at=DAY + "T10:03:00+00:00"))
    if "reimport" in case or "same_response" in case:
        cli.trace("child", case.get("same_response", case["child"]), history=True)
        sources.extend(["--codex-root", cli.traces])
    return cli.report(*sources)


def phase_coverage(report):
    # Locate the public fragment without prescribing its nesting within the report.
    def rows(value):
        if isinstance(value, dict):
            if value.get("phase") == "phase-1" and "attempts" in value:
                yield value
            for child in value.values():
                yield from rows(child)
        elif isinstance(value, list):
            for child in value:
                yield from rows(child)
    return next(rows(report))


def test_delegated_phase_subtotal(delegation):
    report = native_family(delegation, DELEGATION_CASES["family"])
    assert report["schema_version"] == 2
    coverage = phase_coverage(report)
    assert (coverage["attempts"], coverage["measured"], coverage["coverage"]) == (3, 2, "partial")
    assert coverage["gaps"].get("missing") == 1
    phase, = report["rollups"]["phases"]
    assert (phase["milestone"], phase["phase"], phase["observations"]) == ("fixture", "phase-1", 2)
    buckets = ("fresh_input", "cache_read", "cache_write", "output", "reasoning_output")
    def amounts(row):
        return tuple(row["tokens"][key]["known"] for key in buckets)
    assert amounts(phase) == (110, 30, 0, 17, 5)
    assert {(r["role"], r["harness"], r["provider"], r["model"], r["observations"]): amounts(r)
            for r in phase["by_role_model"]} == {
        ("implementation", "codex", "openai", "gpt-5.1-codex-max", 1): (80, 20, 0, 12, 4),
        ("subagent", "codex", "openai", "gpt-4.1-mini", 1): (30, 10, 0, 5, 1)}


@pytest.mark.parametrize("name,fresh,reads,output,measured,coverage", [
    ("nested", 140, 40, 22, 3, "complete"), ("full", 120, 30, 17, 2, "complete"),
    ("helper", 30, 10, 5, 1, "partial"), ("unknown", 80, 20, 12, 2, "unknown"),
    ("claude", 8, 3, 0, 1, "partial"), ("partial", None, None, 5, 1, "partial"),
    ("conflict", 0, 0, 0, 0, "partial")])
def test_delegated_reconciliation(delegation, name, fresh, reads, output, measured, coverage):
    report = native_family(delegation, DELEGATION_CASES[name])
    row = phase_coverage(report)
    assert (row["measured"], row["coverage"]) == (measured, coverage)
    totals = report["totals"]
    assert totals["output"]["known"] == output
    if fresh is not None:
        assert (totals["fresh_input"]["known"], totals["cache_read"]["known"]) == (fresh, reads)
    if name == "unknown":
        phase, = report["rollups"]["phases"]
        child, = (r for r in phase["by_role_model"] if r["role"] == "subagent")
        assert all(bucket == {"known": 0, "unknown_rows": 0} for bucket in child["tokens"].values())
    if name == "claude":
        assert totals["output"]["unknown_rows"] == 1 and totals["cache_write"]["known"] == 2
    if name == "conflict":
        assert report["coverage"]["issues"]["conflicting_identity"] >= 1
        assert report["coverage"]["observations"] == 0
        assert all(not phase["by_role_model"] for phase in report["rollups"]["phases"])


def test_delegated_midnight(delegation):
    case = DELEGATION_CASES["midnight"]
    delegation.authorize(case)
    link = dict(attempt="child", parent=delegation.parent)
    delegation.delegate(dict(link, event="start", at=f"{DAY}T{case['register']}+00:00"))
    before = phase_coverage(delegation.report())
    first = delegation.snapshot().read_bytes()
    assert before["attempts"] == 1 and before["gaps"]["pending"] == 1
    delegation.arm(case["switch"], at="2026-12-17T00:00:00+00:00")
    at = f"2026-12-17T{case['next_day_stop']}+00:00"
    trace = delegation.trace("child", case["child"], at)
    delegation.delegate(dict(link, event="stop", at=at, trace=trace))
    after = delegation.report(start="2026-12-17", end="2026-12-18")
    assert phase_coverage(after)["attempts"] == 0
    phase, = after["rollups"]["phases"]
    assert (phase["phase"], phase["tokens"]["fresh_input"]["known"]) == ("phase-1", 30)
    assert phase_coverage(after)["carried_in"] == 1
    combined = delegation.report(end="2026-12-18")
    assert phase_coverage(combined)["attempts"] == phase_coverage(combined)["measured"] == 1
    assert [combined["totals"][k]["known"] for k in ("inclusive_input", "cache_read", "output")] == [40, 10, 5]
    revised = delegation.report(snapshot=delegation.snapshot().with_name("revised.json"))
    earlier = phase_coverage(revised)
    assert (earlier["attempts"], earlier["measured"], earlier["resolved_later"]) == (1, 0, 1)
    assert not earlier["gaps"].get("pending") and revised["coverage"]["observations"] == 0
    assert delegation.snapshot().read_bytes() == first


@pytest.mark.parametrize("variant", ["no-consent", "forged-origin", "implementation-role"])
def test_delegated_private(delegation, variant):
    case = DELEGATION_CASES["private"]
    assert variant in case["variants"]
    delegation.authorize(case)
    event = dict(event="start", attempt="child", parent=delegation.parent, at=START)
    if variant == "no-consent":
        delegation.scope.unlink()
    elif variant == "forged-origin":
        event["origin"] = "driver"
    else:
        event["role"] = "implementation"
    delegation.delegate(event, status=1)
    assert not delegation.delegated.exists()


def test_delegated_terminal_events_and_concurrent_registration(delegation):
    cli = delegation
    cli.authorize(DELEGATION_CASES["helper"])
    names = ["lost", "stopped", "aborted", "crashed", "unsupported"]

    def register(name):
        cli.delegate(dict(event="start", attempt=name, parent=cli.parent, at=START))

    with ThreadPoolExecutor(max_workers=len(names)) as pool:
        list(pool.map(register, names))
    pending = phase_coverage(cli.report(snapshot=cli.snapshot().with_name("pending.json")))
    assert pending["attempts"] == pending["gaps"]["pending"] == len(names)
    trace = cli.trace("crashed", [40, 10, 5, 1])
    unsupported = Path(cli.trace("unsupported", [99, 0, 1, 0]))
    unsupported.write_text(unsupported.read_text().replace("0.174.0-alpha.17", "unknown-writer"))
    for name, kind, path in [("stopped", "stop", None), ("aborted", "interrupt", None),
                             ("crashed", "fail", trace), ("unsupported", "stop", str(unsupported))]:
        cli.delegate(dict(event=kind, attempt=name, parent=cli.parent, at=STOP, trace=path))
    report = cli.report()
    coverage = phase_coverage(report)
    assert coverage["gaps"] == dict(pending=1, missing=1, interrupted=1, failed=1, unsupported=1)
    assert (coverage["attempts"], coverage["measured"], coverage["coverage"]) == (5, 1, "partial")
    assert report["totals"]["inclusive_input"]["known"] == 40
    assert report["totals"]["output"]["known"] == 5


def test_delegated_late_parent_and_unbound_stop(delegation):
    cli = delegation
    cli.authorize(DELEGATION_CASES["helper"])
    trace = cli.trace("grandchild", [40, 10, 5, 1])
    leaf = dict(attempt="grandchild", parent="child")
    cli.delegate(dict(event="stop", attempt="orphan", parent="absent", at=STOP, trace=trace), status=1)
    cli.delegate(dict(leaf, event="start", at=START))
    cli.delegate(dict(leaf, event="stop", at=STOP, trace=trace))
    unresolved = cli.report(snapshot=cli.snapshot().with_name("before-parent.json"))
    row = phase_coverage(unresolved)
    assert row["attempts"] == 1 and row["gaps"]["unbound"] >= 1
    assert row["measured"] == unresolved["coverage"]["observations"] == 0
    before = cli.delegated.read_bytes()
    cli.delegate(dict(event="start", attempt="child", parent="grandchild", at=START), status=1)
    assert cli.delegated.read_bytes() == before
    cli.delegate(dict(event="start", attempt="child", parent=cli.parent, at=START))
    result = cli.report()
    row = phase_coverage(result)
    assert (row["attempts"], row["measured"], row["gaps"]) == (2, 1, {"pending": 1, "unbound": 1})
    assert result["totals"]["inclusive_input"]["known"] == 40


def test_delegated_claude_rejects_a_foreign_first_cwd(delegation):
    cli = delegation
    cli.authorize(DELEGATION_CASES["claude"])
    trace = Path(cli.trace("child", DELEGATION_CASES["claude"]["child"]))
    previous = dict(type="user", cwd=str(cli.base), sessionId="child", timestamp=START)
    trace.write_text(json.dumps(previous) + "\n" + trace.read_text())
    cli.delegate(dict(hook_event_name="SubagentStop", cwd=str(cli.repo), session_id=cli.parent,
                      agent_id="child", agent_transcript_path=str(trace), at=STOP), status=1)
    assert not cli.delegated.exists()


def test_delegated_native_stop_and_private_labels(delegation):
    cli = delegation
    cli.authorize(DELEGATION_CASES["claude"])
    agent = "private-agent-marker"
    trace = Path(cli.trace(agent, DELEGATION_CASES["claude"]["child"]))
    raw = json.loads(trace.read_text())
    model = "claude-opus-4-private-customer-marker"
    raw["message"]["model"] = model
    trace.write_text(json.dumps(raw) + "\n")
    event = dict(hook_event_name="SubagentStop", cwd=str(cli.repo), session_id=cli.parent,
                 agent_id=agent, agent_transcript_path=str(trace), at=STOP, prompt=SECRET, error="private-error-marker")
    rejected = cli.delegate(dict(event, session_id="private-session-marker"), status=1)
    assert not cli.delegated.exists()
    success = cli.delegate(event)
    cli.delegate(event)
    report = cli.report("--journal", cli.driver)
    row = phase_coverage(report)
    assert (row["attempts"], row["measured"], row["inventory_closed"], row["driver_measured"]) == (1, 1, False, False)
    assert row["coverage"] == "partial" and row["gaps"]["unknown_counters"] == 1
    phase, = report["rollups"]["phases"]
    child, = phase["by_role_model"]
    assert (child["role"], child["harness"], child["model_basis"]) == ("subagent", "claude", "pseudonymous_alias")
    assert child["model"].startswith("alias-")
    assert [child["tokens"][k]["known"] for k in ("fresh_input", "cache_read", "cache_write")] == [8, 3, 2]
    assert child["tokens"]["output"] == {"known": 0, "unknown_rows": 1}
    retained = cli.delegated.read_text() + cli.snapshot().read_text() + json.dumps(report)
    diagnostics = rejected.stderr + rejected.stdout + success.stderr + success.stdout
    assert all(marker not in retained + diagnostics for marker in
               (agent, model, SECRET, str(cli.base), "private-session-marker", "private-error-marker"))
    journal = json.loads(cli.delegated.read_text())
    public = json.dumps(report) + diagnostics
    assert all(value not in public for scope in journal["scopes"] for value in
               (scope["worktree"], scope["project"], scope["id"], scope["root"]))
    assert all(attempt["id"] not in public for attempt in journal["attempts"])
    assert set(cli.delegated.parent.iterdir()) == {cli.delegated, cli.scope, cli.delegated.with_suffix(".json.lock")}
    assert not (cli.delegated.stat().st_mode | cli.snapshot().stat().st_mode) & 0o077


@pytest.mark.parametrize("variant", ["revoked", "foreign-checkout", "new-root", "driver-alias",
                                     "symlink", "hardlink", "controller", "trace-escape"])
def test_delegated_refused_paths_preserve_state(delegation, variant):
    cli = delegation
    cli.authorize(DELEGATION_CASES["private"])
    start = dict(event="start", attempt="child", parent=cli.parent, at=START)
    driver = cli.driver.read_bytes()
    state = cli.base / "controller"
    state.mkdir(mode=0o700)
    for name, contents in [("controller.json", b'{"version":1,"limit":1,"attempts":[]}'),
                           ("controller.lock", b"1"), ("implementation.json", driver)]:
        (state / name).write_bytes(contents)
        (state / name).chmod(0o600)
    controller = fixture_snapshot(state)
    cli.delegate(start)
    original = cli.delegated.read_bytes()
    assert fixture_snapshot(state) == controller
    repo, journal, root = cli.repo, cli.delegated, cli.traces
    trace = Path(cli.trace("child", [40, 10, 5, 1]))
    config = json.loads(cli.scope.read_text())
    if variant == "revoked":
        cli.scope.unlink()
    elif variant == "foreign-checkout":
        repo = cli.base / "linked"
        git(cli.repo, "worktree", "add", "--quiet", "--detach", repo)
    elif variant == "new-root":
        root = cli.base / "unapproved-traces"
        root.mkdir(mode=0o700)
    elif variant == "trace-escape":
        outside = cli.base / "private-trace-marker"
        trace.rename(outside)
        trace.symlink_to(outside)
    else:
        if variant == "controller":
            journal = state / "other.json"
        elif variant == "driver-alias":
            journal = cli.driver
        else:
            journal = cli.delegated.with_name("alias.json")
            if variant == "symlink":
                journal.symlink_to(cli.delegated)
            else:
                journal.hardlink_to(cli.delegated)
        # Match the path in the scope so the unsafe object itself is exercised.
        cli.scope.write_text(json.dumps(dict(config, journal=str(journal))))
    event = dict(start, event="stop", at=STOP, trace=str(trace))
    result = cli.call(CAPTURE, "delegate", "--repo", repo, "--journal", journal, "--scope", cli.scope,
                      "--trace-root", root, data=event, status=1)
    assert result.stderr and str(cli.base) not in result.stderr + result.stdout
    assert cli.driver.read_bytes() == driver and cli.delegated.read_bytes() == original
    assert fixture_snapshot(state) == controller
    assert not list(cli.delegated.parent.glob(".usage-capture-*"))


def test_delegated_atomic_failure_and_retry(delegation):
    cli = delegation
    cli.authorize(DELEGATION_CASES["private"])
    start = dict(event="start", attempt="child", parent=cli.parent, at=START)
    stop = dict(start, event="stop", at=STOP, trace=cli.trace("child", [40, 10, 5, 1]))
    # Inject an OS failure at the actual commit point, independent of effective UID.
    fault = ("import sys; sys.path.insert(0, sys.argv.pop(1)); import usage_capture as cap; "
             "from unittest.mock import patch; "
             "patch.object(cap.Path, 'replace', side_effect=OSError('private-error-marker')).start(); "
             "sys.exit(cap.main())")
    initial = cli.driver.read_bytes()
    for event in (start, stop):
        before = cli.delegated.read_bytes() if cli.delegated.exists() else None
        done = subprocess.run([sys.executable, "-I", "-B", "-c", fault, str(cli.scripts), "delegate",
                               "--repo", cli.repo, "--journal", cli.delegated, "--scope", cli.scope,
                               "--trace-root", cli.traces], input=json.dumps(event), text=True, capture_output=True,
                              env=dict(os.environ, DVT_CURRENT_TURN="driver-turn"))
        assert done.returncode == 1 and done.stderr
        assert "private-error-marker" not in done.stderr + done.stdout and str(cli.base) not in done.stderr
        assert not list(cli.delegated.parent.glob(".usage-capture-*"))
        if before is None:
            assert not cli.delegated.exists()
        else:
            assert cli.delegated.read_bytes() == before
            row = phase_coverage(cli.report(snapshot=cli.snapshot().with_name("after-failure.json")))
            assert row["attempts"] == row["gaps"]["pending"] == 1 and row["measured"] == 0
        cli.delegate(event)
    assert cli.driver.read_bytes() == initial
    assert phase_coverage(cli.report())["measured"] == 1


@pytest.mark.parametrize("bad", ["wrong-root", "extra-member", "negative", "inconsistent", "forged-role"])
def test_delegated_invalid_closure(delegation, bad):
    cli = delegation
    cli.authorize(DELEGATION_CASES["family"])
    cli.delegate(dict(event="start", attempt="child", parent=cli.parent, at=START))
    before = cli.delegated.read_bytes()
    close = dict(event="close", at=STOP, expected=[cli.parent, "child"],
                 summaries=[dict(covers=["child"], input_tokens=10)])
    if bad == "wrong-root":
        close["expected"].remove(cli.parent)
    elif bad == "extra-member":
        close["summaries"][0]["covers"].append("never-launched")
    elif bad == "negative":
        close["summaries"][0]["input_tokens"] = -1
    elif bad == "inconsistent":
        close["summaries"][0]["cached_input_tokens"] = 11
    else:
        close["role"] = "implementation"
    cli.delegate(close, status=1)
    assert cli.delegated.read_bytes() == before


def test_delegated_review_f1(delegation, monkeypatch):
    cli = delegation
    cli.authorize(DELEGATION_CASES["helper"])
    monkeypatch.delenv("DVT_CURRENT_TURN")
    before = fixture_snapshot(cli.delegated.parent)
    cli.delegate(dict(event="start", parent=cli.parent, attempt="child", at=START), status=1)
    assert fixture_snapshot(cli.delegated.parent) == before


@pytest.mark.parametrize("mismatch", ["session", "turn", "checkout"])
def test_delegated_review_f6(delegation, mismatch):
    cli = delegation
    cli.authorize(DELEGATION_CASES["helper"])
    # A stop with an unknown parent records one gap without registering an attempt.
    orphan = cli.trace("orphan", [40, 10, 5, 1])
    cli.delegate(dict(event="stop", attempt="orphan", parent="absent", at=OBSERVED, trace=orphan), status=1)
    before = cli.delegated.read_bytes()
    name = "another-session" if mismatch == "session" else "child"
    trace = Path(cli.trace(name, [40, 10, 5, 1]))
    if mismatch == "turn":
        trace.write_text(trace.read_text().replace("driver-turn", "another-turn"))
    elif mismatch == "checkout":
        other = cli.base / "linked"
        git(cli.repo, "worktree", "add", "--quiet", "--detach", other)
        trace.write_text(trace.read_text().replace(str(cli.repo), str(other)))
    cli.delegate(dict(event="stop", attempt="child", parent=cli.parent, trace=str(trace), at=STOP), status=1)
    assert cli.delegated.read_bytes() == before
    result = cli.report()
    row = phase_coverage(result)
    assert row["gaps"] == {"unbound": 1}
    assert row["attempts"] == row["measured"] == result["coverage"]["observations"] == 0


def test_delegated_completed_child_with_unmeasured_driver(delegation):
    cli = delegation
    cli.authorize(DELEGATION_CASES["family"])
    cli.delegate(dict(event="stop", attempt="child", parent=cli.parent, at=STOP,
                      trace=cli.trace("child", [40, 10, 5, 1])))
    cli.hook("Stop", STOP)
    cli.delegate(dict(event="close", at=STOP, expected=[cli.parent, "child"], summaries=[]))
    result = cli.report("--journal", cli.driver)
    row = phase_coverage(result)
    assert (row["attempts"], row["measured"], row["driver_measured"], row["coverage"]) == (2, 1, False, "partial")
    assert result["totals"]["inclusive_input"]["known"] == 40
    assert "missing_transcript" in cli.check("--completed", cli.parent, status=1).stderr


def test_delegated_scope_switch_refuses_reparenting(delegation):
    cli = delegation
    cli.authorize(DELEGATION_CASES["helper"])
    registration = dict(event="start", attempt="child", parent=cli.parent, at=START)
    cli.delegate(registration)
    first_scope = cli.scope.read_bytes()
    cli.authorize(DELEGATION_CASES["helper"], phase="phase-2", at=OBSERVED)
    before = cli.delegated.read_bytes()
    cli.delegate(dict(registration, at=OBSERVED), status=1)
    cli.delegate(dict(registration, attempt="grandchild", parent="child", at=OBSERVED), status=1)
    assert cli.delegated.read_bytes() == before
    cli.scope.write_bytes(first_scope)
    cli.delegate(dict(registration, attempt="unregistered", at=STOP), status=1)
    cli.delegate(dict(registration, event="stop", at=STOP, trace=cli.trace("child", [40, 10, 5, 1])))
    phase, = cli.report()["rollups"]["phases"]
    assert phase["phase"] == "phase-1" and phase["tokens"]["inclusive_input"]["known"] == 40


def launch_with_interrupted_settlement(cli, attempt, *, clock=OBSERVED, prelude=""):
    # Kill the collector at the atomic journal replacement, after the adapter
    # has consumed the real stream. Only a durable receipt can settle this run.
    setup = """
import json, os
from pathlib import Path
scope = Path(sys.argv[sys.argv.index('--launch-scope') + 1])
journal = Path(json.loads(scope.read_text())['journal'])
replace = os.replace
def interrupt(src, dst, *args, **kwargs):
    if Path(dst) == journal:
        attempts = json.loads(Path(src).read_bytes())['attempts']
        if any(a['source'] == 'codex-exec' and a['status'] == 'completed' for a in attempts):
            os._exit(73)
    return replace(src, dst, *args, **kwargs)
os.replace = interrupt
"""
    cli.launch_command("launch", "--attempt", attempt, "--", "codex", "exec", "--ephemeral",
                       "--json", "measure", setup=prelude + setup, clock=clock, status=73)
    pending, = (a for a in json.loads(cli.launch_journal.read_bytes())["attempts"]
                if a["status"] == "pending")
    assert pending["source"] == "codex-exec" and pending["ended"] is None


def recover_launch(cli, attempt, *, clock=STOP):
    args = ("launch-recover", "--attempt", attempt)
    cli.launch_command(*args, clock=clock)
    settled = json.loads(cli.launch_journal.read_bytes())
    cli.launch_command(*args, clock=clock)
    assert json.loads(cli.launch_journal.read_bytes()) == settled


def assert_launch_family(report):
    assert report["schema_version"] == 3 and "launch_attempts" not in report
    coverage, = report["coverage"]["phases"]
    assert (coverage["milestone"], coverage["phase"], coverage["attempts"], coverage["measured"],
            coverage["coverage"]) == ("fixture", "phase-2", 7, 4, "partial")
    assert coverage["driver_measured"] and coverage["inventory_closed"]
    assert coverage["gaps"] == {"missing": 1, "unsupported": 1, "interrupted": 1, "unknown_counters": 2}
    phase, = report["rollups"]["phases"]
    assert (phase["milestone"], phase["phase"], phase["observations"]) == ("fixture", "phase-2", 4)
    for scope in (report["rollups"]["project"], report["rollups"]["milestones"][0], phase):
        assert (scope["observed_helpers"], scope["driver_observations"], scope["observed_input"]) == (3, 1, 200)
    buckets = ("inclusive_input", "fresh_input", "cache_read", "cache_write", "output", "reasoning_output")
    for tokens in (report["totals"], phase["tokens"]):
        assert [tokens[key]["known"] for key in buckets] == [200, 158, 42, 0, 28, 5]
        assert [tokens[key]["unknown_rows"] for key in buckets] == [0, 0, 0, 2, 0, 2]
    roles = phase["by_role_model"]
    assert all(r["observations"] == 1 and (r["harness"], r["provider"]) == ("codex", "openai") for r in roles)
    assert {r["role"]: [r["tokens"][k]["known"] for k in buckets] for r in roles} == {
        "implementation": [100, 80, 20, 0, 12, 4], "subagent": [40, 30, 10, 0, 5, 1],
        "helper": [50, 40, 10, 0, 8, 0], "review": [10, 8, 2, 0, 3, 0]}


def deliver_launch_family(cli, workflow, reviews_first):
    import signal
    from test_review_tool import launch_review

    driver, native = cli.driver.read_bytes(), cli.delegated.read_bytes()
    cli.authorize_launch(["codex-exec", "review-codex", "review-agy"], parent=cli.parent,
                         driver=cli.driver, native=cli.delegated)
    helper = LAUNCH_CASES["combined"]["redeliver"]
    launch_with_interrupted_settlement(cli, helper)
    if not reviews_first:
        recover_launch(cli, helper)
    for reviewer in ("codex", "agy"):
        run, _ = launch_review(cli, workflow, reviewer, "round-" + reviewer,
                               "--launch-scope", cli.launch_scope, "--attempt", reviewer,
                               "--usage-journal", cli.driver)
        assert run["usage_capture"] == ("unsupported" if reviewer == "agy" else "observed")
    if reviews_first:
        recover_launch(cli, helper)
    cli.launch_command("launch", "--attempt", "second-helper", "--", "codex", "exec",
                       "--ephemeral", "--json", "interrupt", status=(-signal.SIGTERM, 128 + signal.SIGTERM))
    cli.close_launches([helper, "codex", "agy", "second-helper"])
    assert (cli.bin / "dispatches").read_text().splitlines() == ["codex", "codex", "agy", "codex"]
    assert cli.driver.read_bytes() == driver and cli.delegated.read_bytes() == native


def test_delegated_launch_family(delegation):
    from test_review_tool import install_launch_clients

    case = LAUNCH_CASES["combined"]
    for launches_first in (False, True):
        cli = (DelegationCLI(delegation.base / "reversed", delegation.plugin)
               if launches_first else delegation)
        install_launch_clients(cli)

        def deliver():
            workflow = "process-phase" if launches_first else "process-milestone-phase"
            deliver_launch_family(cli, workflow, reviews_first=launches_first)

        native_family(cli, DELEGATION_CASES["family"], phase="phase-2",
                      registered=deliver if launches_first else None)
        if not launches_first:
            deliver()
        assert json.loads(cli.check("--completed", cli.parent, phase="phase-2").stdout)["observations"] == 1
        snapshot = cli.snapshot().with_name("combined.json")
        for _ in range(case["imports"]):
            report = cli.report("--journal", cli.driver, "--launch-journal", cli.launch_journal, snapshot=snapshot)
            assert_launch_family(report)
        saved = json.loads(snapshot.read_bytes())
        launched = [r for r in saved["observations"] if r["role"] in {"helper", "review"}]
        assert len(launched) == 2
        assert all(datetime.fromisoformat(r["timestamp"]) == datetime.fromisoformat(OBSERVED) for r in launched)
        assert sorted((r["source"], r["status"]) for r in saved["launch_attempts"]) == [
            ("codex-exec", "completed"), ("codex-exec", "interrupted"),
            ("review-agy", "completed"), ("review-codex", "completed")]
        assert {(r["source"], r["attempts"], r["measured"], r["inventory_closed"]) for r in saved["launches"]} == {
            ("codex-exec", 2, 1, True), ("review-codex", 1, 1, True), ("review-agy", 1, 0, True)}
        for journal in (cli.driver, cli.delegated, cli.launch_journal):
            journal.rename(journal.with_suffix(".offline"))
        replay = cli.call(HISTORY, "report", "--snapshot", snapshot, "--sha256",
                          hashlib.sha256(snapshot.read_bytes()).hexdigest(), "--rollups")
        assert json.loads(replay.stdout) == report



@pytest.fixture
def launch_cli(delegation):
    from test_review_tool import install_launch_clients

    install_launch_clients(delegation)
    delegation.harness = "codex"
    delegation.authorize_launch(["codex-exec"])
    return delegation


def stream_turn(name, amounts, **fields):
    keys = ("input_tokens", "cached_input_tokens", "output_tokens", "reasoning_output_tokens")
    usage = {key: n for key, n in zip(keys, amounts, strict=True) if n is not None}
    return dict(type="turn.completed", turn_id=name, response_id="response-" + name, usage=usage, **fields)


def stream_wire(cli, events, tail=b"", session="private-stream"):
    records = [dict(type="thread.started", thread_id=session), *events]
    wire = b"".join(json.dumps(r, ensure_ascii=False).encode() + b"\r\n" for r in records) + tail
    (cli.bin / "stdout.bin").write_bytes(wire)
    return wire


@pytest.mark.parametrize("with_driver", [False, True], ids=["absent", "unmeasured"])
def test_delegated_launch_duplicate_claim_and_retry(launch_cli, with_driver):
    from threading import Barrier
    from test_review_tool import configure_launch_client

    cli = launch_cli
    if with_driver:
        cli.arm("phase-2")
        cli.authorize_launch(["codex-exec"], driver=cli.driver)
    before = cli.driver.read_bytes() if with_driver else None
    configure_launch_client(cli, helper=stream_turn("a", LAUNCH_CASES["helpers-only"]["calls"][0])["usage"])
    model_args = ("--model", "gpt-4.1-mini", "measure")
    ready = Barrier(2)

    def compete():
        ready.wait(timeout=10)
        return cli.helper("private-first", *model_args, status=(0, 1)).returncode

    with ThreadPoolExecutor(max_workers=2) as pool:
        attempts = [pool.submit(compete) for _ in range(2)]
        assert sorted(f.result() for f in attempts) == [0, 1]
    cli.helper("private-first", *model_args, status=1)
    cli.helper("private-retry", *model_args)
    cli.close_launches(["private-first", "private-retry"])
    assert (cli.bin / "dispatches").read_text().splitlines() == ["codex", "codex"]
    report = cli.launch_report(*(["--journal", cli.driver] if with_driver else []))
    phase, = report["coverage"]["phases"]
    assert (phase["attempts"], phase["measured"], phase["driver_measured"], phase["coverage"]) == (2, 2, False, "partial")
    assert [report["totals"][k]["known"] for k in ("inclusive_input", "fresh_input", "cache_read", "output")] == [
        100, 80, 20, 16]
    model, = report["by_model"]
    assert (model["model"], model["model_basis"], model["observations"]) == ("gpt-4.1-mini", "declared", 2)
    siblings = json.loads(cli.snapshot().read_bytes())["launch_attempts"]
    assert [s["ordinal"] for s in siblings] == [1, 2]
    assert all(s["source"] == "codex-exec" and s["status"] == "completed" and
               s["tokens"]["output"] == 8 for s in siblings)
    assert all(k not in json.dumps(report) for k in ("ordinal", "private-first", "private-retry"))
    cli.check("--completed", "0" * 64, phase="phase-2", status=1)
    assert (cli.driver.read_bytes() if cli.driver.exists() else None) == before


@pytest.mark.parametrize("exit_code", [0, 17, -15], ids=["completed", "failed", "interrupted"])
def test_delegated_launch_byte_forwarding(launch_cli, exit_code):
    from test_review_tool import configure_launch_client

    cli = launch_cli
    turn = stream_turn("private-call", [20, 4, 3, 1], model="gpt-4o-private-client")
    wire = stream_wire(cli, [dict(type="message", text="café " + SECRET), turn], b"\xffunfinished")
    stdin = b"\x00private input\r\n\xff"
    configure_launch_client(cli, echo_stdin=True, exit=exit_code if exit_code >= 0 else 0, signal=-min(exit_code, 0))
    result = cli.helper("private-key", "--", SECRET, stdin_bytes=stdin, status=exit_code)
    assert (result.stdout, result.stderr) == (wire, stdin)
    report = cli.launch_report()
    phase, = report["coverage"]["phases"]
    assert phase["attempts"] == phase["measured"] == phase["gaps"]["truncated"] == 1
    assert phase["gaps"].get("failed", 0) == int(exit_code > 0)
    assert phase["gaps"].get("interrupted", 0) == int(exit_code < 0)
    assert report["totals"]["output"] == {"known": 3, "unknown_rows": 0}
    state = json.loads(cli.launch_journal.read_bytes())
    attempt, = state["attempts"]
    assert attempt["status"] == {0: "completed", 17: "failed", -15: "interrupted"}[exit_code]
    retained = cli.launch_journal.read_text() + cli.snapshot().read_text() + json.dumps(report)
    for marker in (SECRET, "private input", "private-key", "private-stream", "private-call",
                   "gpt-4o-private-client", str(cli.base), "unfinished"):
        assert marker not in retained
    assert not (cli.launch_journal.stat().st_mode | cli.snapshot().stat().st_mode) & 0o077


def test_delegated_launch_midnight_recovery_and_closure(launch_cli):
    from test_review_tool import configure_launch_client

    cli = launch_cli
    story = LAUNCH_CASES["recovery"]
    configure_launch_client(cli, helper=stream_turn("late", story["usage"])["usage"])
    before, after = story["start"], story["stop"]
    clock = f"times = iter([{before!r}]); usage_capture.now = lambda: next(times, {after!r})\n"
    launch_with_interrupted_settlement(cli, "midnight", clock=before, prelude=clock)
    report = cli.launch_report()
    source, = report["coverage"]["launches"]
    assert (source["attempts"], source["measured"], source["gaps"]["pending"]) == (1, 0, 1)
    saved = cli.snapshot().read_bytes()
    cli.arm(story["later"], at=after)
    driver = cli.driver.read_bytes()
    for members in ([], ["midnight", "extra"], ["midnight", "midnight"]):
        initial = cli.launch_journal.read_bytes()
        cli.close_launches(members, at=after, status=1)
        assert cli.launch_journal.read_bytes() == initial
    cli.close_launches(["midnight"], at=after)
    cli.close_launches(["midnight"], at=after)
    cli.close_launches(["midnight"], at="2026-12-17T00:01:00Z", status=1)
    cli.helper("late-registration", clock=after, status=1)
    receipt, = cli.launch_scope.parent.glob(".launch-receipt-*")
    original = receipt.read_bytes()
    assert not receipt.stat().st_mode & 0o077
    initial = cli.launch_journal.read_bytes()
    receipt.unlink()
    cli.launch_command("launch-recover", "--attempt", "midnight", clock=after, status=1)
    receipt.write_text(json.dumps({**json.loads(original), "id": "0" * 64}))
    receipt.chmod(0o600)
    cli.launch_command("launch-recover", "--attempt", "midnight", clock=after, status=1)
    assert cli.launch_journal.read_bytes() == initial
    receipt.write_bytes(original)
    recover_launch(cli, "midnight", clock=after)
    assert not receipt.exists()
    terminal = cli.launch_journal.read_bytes()
    receipt.write_text(json.dumps({**json.loads(original), "outcome": "failed"}))
    receipt.chmod(0o600)
    cli.launch_command("launch-recover", "--attempt", "midnight", clock=after, status=1)
    assert cli.launch_journal.read_bytes() == terminal
    assert cli.driver.read_bytes() == driver and (cli.bin / "dispatches").read_text() == "codex\n"
    for start, end, expected in [(DAY, "2026-12-17", (1, 0, 0, 1)), ("2026-12-17", "2026-12-18", (0, 1, 1, 0)),
                                 (DAY, "2026-12-18", (1, 1, 0, 0))]:
        report = cli.launch_report(start=start, end=end, snapshot=cli.snapshot(start, end).with_suffix(".replay.json"))
        source, = report["coverage"]["launches"]
        assert source["phase"] == story["origin"] and source["inventory_closed"]
        assert tuple(source[k] for k in ("attempts", "measured", "carried_in", "resolved_later")) == expected
        assert report["totals"].get("inclusive_input", {}).get("known", 0) == 50 * expected[1]
    assert cli.snapshot().read_bytes() == saved


@pytest.mark.parametrize("fault", [
    "unapproved-source", "revoked", "foreign-checkout", "new-root", "role", "origin", "parent",
    "symlink", "hardlink", "scope-mode", "journal-mode", "driver-alias", "controller",
])
def test_delegated_launch_consent_before_dispatch(launch_cli, fault):
    cli = launch_cli
    cli.arm("phase-2")
    cli.authorize_launch(["review-codex"] if fault == "unapproved-source" else ["codex-exec"], driver=cli.driver)
    controller = cli.base / "controller"
    controller.mkdir(mode=0o700)
    (controller / "controller.json").write_text('{"version":1,"attempts":[]}')
    (controller / "controller.json").chmod(0o600)
    config = json.loads(cli.launch_scope.read_bytes())
    repo = cli.repo
    if fault == "revoked":
        cli.helper("authorized-call")
        cli.launch_scope.unlink()
    elif fault == "foreign-checkout":
        repo = cli.base / "linked"
        git(cli.repo, "worktree", "add", "--quiet", "--detach", repo)
    elif fault in ("role", "origin", "parent"):
        config[fault] = "implementation" if fault == "role" else "forged"
    elif fault == "new-root":
        config["worktree"] = hashlib.sha256(str(cli.base).encode()).hexdigest()
    elif fault in ("symlink", "hardlink"):
        link = cli.launch_journal
        (link.symlink_to if fault == "symlink" else link.hardlink_to)(cli.driver)
    elif fault == "driver-alias":
        config["journal"] = str(cli.driver)
    elif fault == "controller":
        config["journal"] = str(controller / "launches.json")
    elif fault == "scope-mode":
        cli.launch_scope.chmod(0o644)
    elif fault == "journal-mode":
        cli.helper("authorized-call")
        cli.launch_journal.chmod(0o644)
    if cli.launch_scope.exists():
        cli.launch_scope.write_text(json.dumps(config))
    initial = cli.launch_journal.read_bytes() if cli.launch_journal.exists() else None
    driver, control = cli.driver.read_bytes(), fixture_snapshot(controller)
    log = cli.bin / "dispatches"
    dispatched = log.read_bytes() if log.exists() else b""
    result = cli.call(CAPTURE, "launch", "--repo", repo, "--launch-scope", cli.launch_scope, "--attempt",
                      "private-refusal", "--", "codex", "exec", "--ephemeral", "--json", SECRET, clock=OBSERVED, status=1)
    assert result.stderr and not result.stdout
    assert all(marker not in result.stderr for marker in (SECRET, str(cli.base), "private-refusal"))
    assert (log.read_bytes() if log.exists() else b"") == dispatched
    assert (cli.launch_journal.read_bytes() if cli.launch_journal.exists() else None) == initial
    assert cli.driver.read_bytes() == driver and fixture_snapshot(controller) == control


@pytest.mark.parametrize("stage,child_status", [("registration", 19), ("settlement", 0), ("settlement", 19)])
def test_delegated_launch_atomic_failure(launch_cli, stage, child_status):
    from test_review_tool import configure_launch_client

    cli = launch_cli
    cli.arm("phase-2")
    cli.authorize_launch(["codex-exec"], driver=cli.driver)
    driver = cli.driver.read_bytes()
    configure_launch_client(cli, exit=child_status)
    fault = f"""
import os
from pathlib import Path
replace = os.replace
def fail(src, dst, *args, **kwargs):
    if Path(dst) == Path({str(cli.launch_journal)!r}):
        row, = json.loads(Path(src).read_bytes())['attempts']
        if {stage!r} == 'registration' or row['status'] != 'pending':
            raise OSError('private-{stage}-fault')
    return replace(src, dst, *args, **kwargs)
import json
os.replace = fail
"""
    result = cli.helper("private-claim", setup=fault, status=1 if stage == "registration" else child_status)
    assert result.stderr and all(m not in result.stderr for m in (str(cli.base), "private-claim", "-fault"))
    log = cli.bin / "dispatches"
    if stage == "registration":
        assert not cli.launch_journal.exists() and not log.exists()
    else:
        assert log.read_text() == "codex\n"
        row, = json.loads(cli.launch_journal.read_bytes())["attempts"]
        assert row["status"] == "pending"
        receipt, = cli.launch_scope.parent.glob(".launch-receipt-*")
        assert not receipt.stat().st_mode & 0o077 and "-fault" not in receipt.read_text()
        recover_launch(cli, "private-claim")
        row, = json.loads(cli.launch_journal.read_bytes())["attempts"]
        assert row["status"] == ("failed" if child_status else "completed")
        assert row["observations"][0]["tokens"]["output"] == 8
        assert not receipt.exists() and log.read_text() == "codex\n"
    assert cli.driver.read_bytes() == driver and not list(cli.launch_scope.parent.glob(".launch-stage-*"))



def test_delegated_launch_receipt_requires_current_consent(launch_cli):
    cli = launch_cli
    cli.authorize({"id": "late", "driver": True}, phase="phase-2")
    link = dict(parent=cli.parent, attempt="native-child")
    cli.delegate(dict(link, event="start", at=START))
    cli.authorize_launch(["codex-exec"], driver=cli.driver, native=cli.delegated, parent=cli.parent)
    # A driver stop with no trace cannot be repaired by a later child or helper.
    cli.hook("Stop", OBSERVED)
    refusal = cli.check("--completed", cli.parent, phase="phase-2", status=1)
    state = cli.base / "controller"
    state.mkdir(mode=0o700)
    (state / "implementation.json").write_bytes(cli.driver.read_bytes())
    (state / "controller.lock").touch(mode=0o600)
    driver, controller = cli.driver.read_bytes(), fixture_snapshot(state)
    launch_with_interrupted_settlement(cli, "helper")
    cli.delegate(dict(link, event="stop", at=STOP, trace=cli.trace("native-child", [40, 10, 5, 1])))
    native_bytes = cli.delegated.read_bytes()
    receipt, = cli.launch_scope.parent.glob(".launch-receipt-*")
    pending, proof = cli.launch_journal.read_bytes(), receipt.read_bytes()
    revoked = cli.launch_scope.with_suffix(".revoked")
    cli.launch_scope.rename(revoked)
    cli.launch_command("launch-recover", "--attempt", "helper", status=1)
    assert (cli.launch_journal.read_bytes(), receipt.read_bytes()) == (pending, proof)
    revoked.rename(cli.launch_scope)
    recover_launch(cli, "helper")
    report = cli.report("--journal", cli.driver, "--launch-journal", cli.launch_journal)
    phase, = report["coverage"]["phases"]
    assert (phase["driver_measured"], phase["coverage"], phase["measured"]) == (False, "partial", 2)
    assert report["totals"]["inclusive_input"]["known"] == 90
    assert cli.check("--completed", cli.parent, phase="phase-2", status=1).stderr == refusal.stderr
    assert cli.driver.read_bytes() == driver and cli.delegated.read_bytes() == native_bytes
    assert fixture_snapshot(state) == controller and (cli.bin / "dispatches").read_text() == "codex\n"


def test_delegated_launch_refuses_unsupported_argv(launch_cli):
    cli = launch_cli
    before = fixture_snapshot(cli.launch_scope.parent)
    for argv in [("codex", "exec", "--json"), ("codex", "exec", "--ephemeral", "--", "--json"),
                 ("codex", "exec", "--json", "--ephemeral", "--cd", str(cli.base)),
                 ("claude", "--json"), ("codex", "exec", "resume", "--json", "--ephemeral")]:
        cli.launch_command("launch", "--attempt", "unsupported", "--", *argv, status=1)
        assert not (cli.bin / "dispatches").exists() and fixture_snapshot(cli.launch_scope.parent) == before


# A probe tells a submit for another checkout apart from no submit at all (#292).
PROBE_MATCH = "match: the submit event named this checkout.\n"
PROBE_EXCLUDED = (PROBE_MATCH[:-1] + " Its transcript is outside --trace-root. "
                  "Authorize the narrowest directory that holds this driver's transcripts.\n")
PROBE_DIFFERENT = ("different checkout: the submit event named another directory. "
                   "Open the driver in this worktree.\n")
PROBE_NONE = ("no observation: no matching submit arrived. "
              "Check that UserPromptSubmit is loaded and uses this journal.\n")
PROBE_REFUSED = "usage capture: no probe for this worktree. Issue one before reading its result.\n"
MILESTONE = ROOT / ".planning/milestones/reliable-delivery/notes"


class ProbeCase:
    """Main launches the shared hook. Only the linked checkout B is armed."""

    def __init__(self, base, script=CAPTURE):
        self.base, self.script = base.resolve(), script
        self.main, self.linked = self.base / "main", self.base / "B with spaces"
        self.main.mkdir()
        git(self.main, "init", "-q")
        git(self.main, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "--allow-empty", "-qm", "fixture")
        git(self.main, "worktree", "add", "-q", "--detach", str(self.linked))
        self.journal = self.base / "private" / "capture.json"
        self.probe_file = self.journal.with_name("capture.json.probe")
        self.traces = {name: self.base / "traces" / name for name in ("main", "B")}
        for folder in self.traces.values():
            folder.mkdir(parents=True)
        self.root = self.base / "traces"
        self.arm(self.linked)

    def run(self, *args, data=None, cwd=None):
        return subprocess.run([sys.executable, "-B", str(self.script), *map(str, args)], cwd=cwd or self.main,
                              input=None if data is None else json.dumps(data), text=True, capture_output=True)

    def arm(self, repo):
        armed = self.run("arm", "--journal", self.journal, "--repo", repo, "--milestone", "fixture",
                         "--phase", "phase-1")
        assert armed.returncode == 0, armed.stderr

    def issue(self, repo=None):
        issued = self.run("probe", "--journal", self.journal, "--repo", repo or self.linked)
        assert issued.returncode == 0, issued.stderr
        return issued.stdout.removesuffix("\n")

    def result(self, repo=None):
        before = fixture_snapshot(self.base)
        read = self.run("probe", "--result", "--journal", self.journal, "--repo", repo or self.linked)
        assert fixture_snapshot(self.base) == before
        return read.returncode, read.stdout, read.stderr

    def send(self, prompt, *, at="B", event="UserPromptSubmit", session="synthetic-b", turn="synthetic-turn",
             harness="claude", root=None, trace="B"):
        payload = {"hook_event_name": event, "cwd": str(self.linked if at == "B" else self.main),
                   "session_id": session, "transcript_path": str(self.traces[trace] / "session.jsonl"),
                   "prompt": prompt, ("prompt_id" if harness == "claude" else "turn_id"): turn}
        sent = self.run("hook", "--harness", harness, "--journal", self.journal, "--trace-root", root or self.root,
                        data=payload)
        assert (sent.returncode, sent.stdout, sent.stderr) == (0, "", "")

    def runs(self):
        return json.loads(self.journal.read_bytes())["runs"]

    def edit(self, **fields):
        state = json.loads(self.probe_file.read_bytes())
        target = state if fields.keys() <= {"version", "turns"} else state["probe"]
        target.update(fields)
        self.probe_file.write_text(json.dumps(state))


@pytest.fixture
def probe(tmp_path):
    return ProbeCase(tmp_path)


@pytest.mark.parametrize("plugin", ["dvtm"])
def test_claude_delivery_diagnostic(tmp_path, plugin):
    installed = tmp_path / plugin
    shutil.copytree(ROOT / "plugins" / plugin / "skills/coders", installed)
    case = ProbeCase(tmp_path, installed / "scripts/usage_capture.py")
    fixture = json.loads((MILESTONE / "fixtures/claude-delivery/events.json").read_bytes())
    expected = {"no observation": (1, PROBE_NONE, ""), "different checkout": (1, PROBE_DIFFERENT, ""),
                "match": (0, PROBE_MATCH, "")}
    assert (fixture["launcher"], fixture["armed"]) == ("main", "B")
    assert {row["expected"] for row in fixture["probes"]} == set(expected)
    before = case.journal.read_bytes()
    for row in fixture["probes"]:
        challenge = case.issue()
        if row["event_cwd"] is not None:
            where = case.linked if row["event_cwd"] == "B" else case.main
            values = {"{worktree}": str(where), "{transcript_b}": str(case.traces["B"] / "session.jsonl"),
                      fixture["submit"]["prompt"]: challenge}
            submit = {key: values.get(value, value) for key, value in fixture["submit"].items()}
            for event in (submit, {**submit, "hook_event_name": "Stop"}):
                sent = case.run("hook", "--harness", "claude", "--journal", case.journal,
                                "--trace-root", case.root, data=event)
                assert (sent.returncode, sent.stdout, sent.stderr) == (0, "", "")
        shown = case.result()
        assert shown == expected[row["expected"]]
        for private in (str(case.base), challenge, challenge.partition(":")[2], "synthetic-b", "synthetic-turn"):
            assert private not in shown[1]
        assert case.journal.read_bytes() == before
    assert case.runs() == []
    # The milestone's close command names this test, so every required control runs on the installed copy.
    for name, control in (("stale", lambda new: test_probe_refuses(new, "stale")), ("roots", test_probe_trace_root),
                          ("sessions", test_foreign_and_absent_sessions_match),
                          ("ordinary", test_probe_then_ordinary_pair)):
        (tmp_path / name).mkdir()
        control(ProbeCase(tmp_path / name, installed / "scripts/usage_capture.py"))


@pytest.mark.parametrize("fault", ["stale", "future", "wrong", "embedded", "uppercase"])
def test_probe_refuses(probe, fault):
    challenge = probe.issue()
    if fault in {"stale", "future"}:
        shift = timedelta(seconds=-601 if fault == "stale" else 60)
        probe.edit(issued=(datetime.now(timezone.utc) + shift).isoformat())
    prompt = {"wrong": challenge[:-1] + ("0" if challenge[-1] != "0" else "1"),
              "embedded": f"Please send {challenge} for me", "uppercase": challenge.upper()}.get(fault, challenge)
    probe.send(prompt)
    assert probe.result() == (1, PROBE_NONE, "")


def test_probe_is_used_once(probe):
    challenge = probe.issue()
    probe.send(challenge, at="main")
    probe.send(challenge, at="B", turn="second")
    assert probe.result() == (1, PROBE_DIFFERENT, "")
    # A new challenge replaces the old outcome, and the old text stays unusable.
    renewed = probe.issue()
    assert renewed != challenge
    probe.send(challenge)
    assert probe.result() == (1, PROBE_NONE, "")
    probe.send(renewed + "\n")
    assert probe.result() == (0, PROBE_MATCH, "")


@pytest.mark.parametrize("harness", ["claude", "codex"])
def test_probe_never_enters(probe, harness):
    probe.send("ordinary", harness=harness, turn="working")
    before = probe.journal.read_bytes()
    challenge = probe.issue()
    for _ in range(2):  # The second event is a repeat with nothing left to observe.
        probe.send(challenge, harness=harness)
        assert probe.journal.read_bytes() == before
    probe.send("", event="Stop", harness=harness)
    assert probe.journal.read_bytes() == before
    assert probe.result() == (0, PROBE_MATCH, "")
    run, = probe.runs()
    assert run["status"] == "open"
    # Another turn's stop still reaches ordinary capture.
    probe.send("", event="Stop", harness=harness, turn="working")
    assert probe.runs()[0]["status"] == "completed"


@pytest.mark.parametrize("fault", ["none", "stale", "wrong", "replaced", "malformed", "repeated"])
@pytest.mark.parametrize("end", ["Stop", "StopFailure", "SubagentStop"])
def test_rejected_probe_stop_leaves_the_journal(probe, fault, end):
    before = probe.journal.read_bytes()
    challenge = "dvt-capture-probe:" + "0" * 32 if fault == "none" else probe.issue()
    if fault == "stale":
        probe.edit(issued=(datetime.now(timezone.utc) - timedelta(seconds=601)).isoformat())
    elif fault == "malformed":
        probe.probe_file.write_text("{")
    elif fault == "repeated":
        probe.send(challenge, turn="first")
        probe.send("", event="Stop", turn="first")
    probe.send("dvt-capture-probe:" + "0" * 32 if fault == "wrong" else challenge, turn="rejected")
    if fault == "replaced":
        probe.issue()
    probe.send("", event=end, turn="rejected")
    assert probe.journal.read_bytes() == before
    for number in range(20):
        probe.send("dvt-capture-probe:" + "0" * 32, turn=f"later-{number}")
        probe.send("", event="Stop", turn=f"later-{number}")
    assert probe.journal.read_bytes() == before
    assert len(json.loads(probe.probe_file.read_bytes())["turns"]) <= 16


def test_probe_turn_identity_keeps_its_parts_apart(probe):
    probe.send(probe.issue(), session="s1", turn="23")
    probe.send("ordinary", session="s12", turn="3")
    probe.send("", event="Stop", session="s12", turn="3")
    assert [run["status"] for run in probe.runs()] == ["completed"]


@pytest.mark.parametrize("fields", [
    {"version": True}, {"version": 2}, {"challenge": None}, {"challenge": "short"}, {"worktree": None}, {"worktree": 1},
    {"turns": [42]}, {"turns": None}, {"turns": ["0" * 64] * 17}, {"issued": "2026-12-23T00:00:00"}, {"trace": True},
    {"outcome": True}, {"extra": 1},
], ids=str)
def test_probe_malformed_fields(probe, fields):
    probe.send(probe.issue())
    assert probe.result() == (0, PROBE_MATCH, "")
    probe.edit(**fields)
    assert probe.result() == (1, "", PROBE_REFUSED)


def test_probe_without_a_request_leaves_no_state(tmp_path):
    case = ProbeCase(tmp_path)
    shutil.rmtree(case.journal.parent)
    case.send("dvt-capture-probe:" + "0" * 32)
    case.send("dvt-capture-probe:" + "0" * 32, event="Stop")
    assert not case.journal.parent.exists()


@pytest.mark.parametrize("fault", ["missing", "foreign", "malformed", "outcome", "list", "public"])
def test_probe_state_private(probe, fault):
    refused = probe.run("probe", "--journal", probe.journal, "--repo", probe.main)
    assert (refused.returncode, refused.stdout) == (1, "") and "arm" in refused.stderr
    assert not probe.probe_file.exists()
    challenge = probe.issue()
    assert probe.probe_file.stat().st_mode & 0o777 == 0o600
    probe.send(challenge)
    text = probe.probe_file.read_text()
    for private in (str(probe.base), challenge.partition(":")[2], "synthetic-b", "synthetic-turn"):
        assert private not in text
    repo = probe.linked
    if fault == "missing":
        probe.probe_file.unlink()
    elif fault == "foreign":
        repo = probe.main
    elif fault == "malformed":
        probe.probe_file.write_text("{")
    elif fault == "outcome":
        probe.edit(outcome="/private/path")
    elif fault == "list":
        probe.probe_file.write_text("[]")
    else:
        probe.probe_file.chmod(0o644)
    assert probe.result(repo) == (1, "", PROBE_REFUSED)


def test_probe_trace_root(probe):
    probe.arm(probe.main)
    for repo, trace, root, expected in (
            (probe.main, "main", probe.traces["main"], (0, PROBE_MATCH, "")),
            (probe.linked, "B", probe.traces["main"], (1, PROBE_EXCLUDED, "")),
            (probe.linked, "B", probe.root, (0, PROBE_MATCH, ""))):
        challenge = probe.issue(repo)
        probe.send(challenge, at="B" if repo == probe.linked else "main", trace=trace, root=root)
        assert probe.result(repo) == expected
    assert probe.runs() == []


def test_probe_then_ordinary_pair(probe):
    probe.send(probe.issue(), turn="probe-turn")
    fixture = json.loads((MILESTONE / "fixtures/claude-delivery/events.json").read_bytes())["ordinary"]
    trace = probe.traces["B"] / "session.jsonl"
    probe.send("ordinary work")
    trace.write_text(json.dumps({
        "timestamp": event_time(), "type": "assistant", "cwd": str(probe.linked), "version": "2.1.353",
        "sessionId": "synthetic-b", "requestId": "request", "message": {
            "id": "message", "model": "claude-opus-5-5",
            "usage": {"input_tokens": fixture["input_tokens"], "output_tokens": 3}}}) + "\n")
    probe.send("", event="Stop")
    run, = probe.runs()
    assert (run["status"], len(run["observations"])) == ("completed", fixture["expected_observations"])
    assert run["observations"][0]["tokens"]["fresh_input"] == 40
    before = probe.journal.read_bytes()
    probe.send("ordinary work", at="main")
    assert probe.journal.read_bytes() == before


def test_foreign_and_absent_sessions_match(probe):
    def entry(session):
        found = probe.run("check", "--journal", probe.journal, "--milestone", "fixture", "--phase", "phase-1",
                          "--harness", "claude", "--session", session, cwd=probe.linked)
        return found.returncode, found.stdout, found.stderr
    absent = entry("synthetic-a")
    probe.send("ordinary work")
    assert entry("synthetic-a") == absent == (1, "", f"usage capture: {CLAUDE_NO_MATCH}\n")
    assert "CLAUDE_CODE_SESSION_ID" in absent[2]


def test_probe_decision_controls(tmp_path, monkeypatch):
    monkeypatch.syspath_prepend(str(CAPTURE.parent))
    import usage_capture
    model = json.loads((MILESTONE / "phase-1-model/model.orm.yaml").read_bytes())
    operation, = model["operations"]
    assert operation["id"] == "capture_probe_matches"
    required = {group["id"]: {atom["bind"]["signal"]: atom["bind"]["reading"] for atom in group["require"]}
                for group in operation["preconditions"]}
    shipped = usage_capture.PROBE_RULE
    assert shipped == required
    for name, changed, expected in (
            ("original", required, (0, PROBE_MATCH, "")),
            ("match", {**required, "match": {"checkout": "different"}}, (1, PROBE_DIFFERENT, "")),
            ("admit", {**required, "admit": {**required["admit"], "use": "used"}}, (1, PROBE_NONE, "")),
            ("restored", required, (0, PROBE_MATCH, ""))):
        folder = tmp_path / name
        shutil.copytree(CAPTURE.parent, folder / "scripts", ignore=shutil.ignore_patterns("__pycache__"))
        script = folder / "scripts/usage_capture.py"
        source = script.read_text()
        assert source.count(f"PROBE_RULE = {shipped!r}\n") == 1
        script.write_text(source.replace(f"PROBE_RULE = {shipped!r}\n", f"PROBE_RULE = {changed!r}\n"))
        case = ProbeCase(folder, script)
        case.send(case.issue())
        assert case.result() == expected, name


def automatic_model():
    root = ROOT / ".devtools/automatic-usage"
    return {"operations": [op for name in ("model.orm.yaml", "context.orm.yaml")
                           for op in json.loads((root / name).read_bytes())["operations"]]}


def test_automatic_scope_model_controls(monkeypatch):
    monkeypatch.syspath_prepend(str(CAPTURE.parent))
    import usage_capture
    model = automatic_model()
    rules = {}
    for operation in model["operations"]:
        guard, = operation["preconditions"]
        rules[operation["id"]] = {a["bind"]["signal"]: a["bind"]["reading"] for a in guard["require"]}
    assert usage_capture.SCOPE_RULES == rules
    one = {("reader", "phase-2")}
    assert usage_capture.unique_scope(one) == ("reader", "phase-2")
    assert usage_capture.unique_scope(one | {("other", "phase-2")}) == (None, None)
    assert usage_capture.unique_scope(one | {("reader", "phase-1")}) == ("reader", None)
    for key, answer in (("attribute_phase", ("reader", None)), ("attribute_milestone", (None, None))):
        changed = {**rules, key: {"milestones": "many"}}
        with monkeypatch.context() as controls:
            controls.setattr(usage_capture, "SCOPE_RULES", changed)
            assert usage_capture.unique_scope(one) == answer
        assert usage_capture.unique_scope(one) == ("reader", "phase-2")


AUTOMATIC_INPUT = (ROOT / ".planning/milestones/automatic-token-attribution/notes/inputs/turn.json")


def commit_evidence(repo, *paths):
    git(repo, "add", "--", *map(str, paths))
    git(repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
        "commit", "--allow-empty", "-qm", "Record planning evidence")


def automatic_unit(repo, milestone, phase, *, planning_dir=".planning", branch=None, base_branch="main",
                   committed=True):
    notes = repo / planning_dir / "milestones" / milestone / "notes"
    notes.mkdir(parents=True, exist_ok=True)
    plan = notes / f"{milestone}-plan.md"
    spec = notes / f"{phase}-spec.md"
    plan.write_text(f"Plan for {milestone}\n")
    spec.write_text(f"Spec for {milestone}/{phase}\n")
    if branch is not None:
        approval = dict(format="milestone-phase/2", milestone=milestone, phase=phase,
                        project=git(repo, "rev-list", "--max-parents=0", "HEAD").decode().strip(),
                        planning_dir=planning_dir, branch=branch, base_branch=base_branch,
                        decision="owner approved", plan_sha256=hashlib.sha256(plan.read_bytes()).hexdigest(),
                        spec_sha256=hashlib.sha256(spec.read_bytes()).hexdigest())
        (notes / f"{phase}-approval.json").write_text(json.dumps(approval))
        if committed:
            commit_evidence(repo, plan, spec, notes / f"{phase}-approval.json")
    return notes


@pytest.fixture
def automatic_capture(request, monkeypatch):
    case = CaptureTest()
    case.setUp()
    request.addfinalizer(case.doCleanups)
    monkeypatch.setenv("HOME", str(case.base))
    return case


def automatic_replay(case, scripts, *sources, snapshot=None):
    runs = case.state()["runs"]
    start = min(datetime.fromisoformat(run["started"]).date() for run in runs)
    end = max(datetime.fromisoformat(run["ended"]).date() for run in runs if run.get("ended")) + timedelta(days=1)
    snapshot = snapshot or case.base / "replay/snapshot.json"
    cli = scripts / "usage_accounting.py"
    imported = json.loads(case.invoke(cli, ["import", "--repo", case.repo, "--journal", case.journal,
                                           "--start", start, "--end", end, "--snapshot", snapshot, *sources]))
    return json.loads(case.invoke(cli, ["report", "--snapshot", snapshot,
                                       "--sha256", imported["snapshot_sha256"], "--rollups"]))


def automatic_turn(case, scripts, harness, prompt, usage, *, turn="turn-a", after_submit=None):
    args = ["hook", "--harness", harness, "--journal", case.journal, "--trace-root", case.traces]
    cli = scripts / "usage_capture.py"
    session = "sess-a" if harness == "claude" else "thread-a"
    event = dict(session_id=session, cwd=str(case.repo))
    if harness == "claude":
        path = case.claude_session(session)
        event.update(prompt_id=turn, transcript_path=str(path))
    else:
        event["turn_id"] = turn
    case.invoke(cli, args, data=dict(event, hook_event_name="UserPromptSubmit", prompt=prompt))
    if after_submit is not None:
        after_submit()
    if harness == "claude":
        case.claude_prompt(path, turn, session=session)
        measured = dict(input_tokens=usage["input_tokens"] - usage["cached_input_tokens"],
                        cache_read_input_tokens=usage["cached_input_tokens"],
                        cache_creation_input_tokens=usage["cache_write_input_tokens"],
                        output_tokens=usage["output_tokens"])
        row = dict(type="assistant", cwd=str(case.repo), timestamp=event_time(), version="2.1.353",
                   sessionId=session, requestId=turn + "-response", message=dict(
                       id=turn + "-message", model="claude-opus-5-5", usage=measured))
        with path.open("a") as stream:
            stream.write(json.dumps(row) + "\n")
    else:
        path = case.codex_trace(turn, turn + "-response", usage["input_tokens"])
        meta, record = map(json.loads, path.read_text().splitlines())
        record["payload"]["usage"] = usage
        path.write_text(json.dumps(meta) + "\n" + json.dumps(record) + "\n")
    case.invoke(cli, args, data=dict(event, hook_event_name="Stop", transcript_path=str(path)))


@pytest.mark.parametrize("plugin", ["dvtm", "dvtp"])
@pytest.mark.parametrize("harness", ["codex", "claude"])
def test_automatic_turn_routing(automatic_capture, plugin, harness):
    case = automatic_capture
    scripts = shutil.copytree(ROOT / "plugins" / plugin, case.base / plugin) / "skills/coders/scripts"
    example = json.loads(AUTOMATIC_INPUT.read_bytes())
    git(case.repo, "branch", "-M", example["base_branch"])
    git(case.repo, "checkout", "-qb", example["branch"])
    automatic_unit(case.repo, **example["approval"], branch=example["branch"], base_branch=example["base_branch"])
    automatic_unit(case.repo, **example["named"])
    case.invoke(scripts / "usage_capture.py", ["arm", "--auto", "--journal", case.journal])
    automatic_turn(case, scripts, harness, example["prompt"], example["usage"])
    report = automatic_replay(case, scripts)
    rollups = report["rollups"]
    milestone, = rollups["milestones"]
    phase, = rollups["phases"]
    assert report["coverage"]["assigned_by_phase"] == {"phase-2": 1}
    assert milestone["milestone"] == phase["milestone"] == "other"
    assert phase["phase"] == "phase-2"
    assert rollups["unassigned"]["observations"] == milestone["unassigned_phase"]["observations"] == 0
    for scope in (rollups["project"], milestone, phase):
        assert (scope["observations"], scope["driver_observations"]) == (1, 0)
        assert scope["tokens"]["fresh_input"] == {"known": 30, "unknown_rows": 0}
        assert scope["tokens"]["cache_read"] == {"known": 10, "unknown_rows": 0}
        expected_output = {"known": 5, "unknown_rows": 0} if harness == "codex" else {"known": 0, "unknown_rows": 1}
        assert scope["tokens"]["output"] == expected_output
    for retained in (case.journal, case.base / "replay/snapshot.json"):
        content = retained.read_text()
        assert SECRET not in content and example["prompt"] not in content


def governed_restoration(base, monkeypatch):
    import test_governed_completion as governed

    # Use the same installed entry, attestation and record as governed completion.
    submit = governed.submit

    def opted_in(root, observer):
        governed.ok(governed.cli(root, observer, "arm", "--auto",
                                 "--journal", base / "private/driver.json"))
        binding, event, hook, gate = submit(root, observer, turn="unadmitted")
        prior = governed.stop(root, observer, binding, event, hook, gate)
        journal = Path(binding["journal"])
        before = journal.read_bytes()
        governed.refused(governed.cli(root, observer, "restore", *gate[1:], "--completed",
                                      prior["completed"]), "admitted")
        assert journal.read_bytes() == before
        return submit(root, observer)

    with monkeypatch.context() as patch:
        patch.setattr(governed, "submit", opted_in)
        root, gate, record, companion = governed.candidate(base)
    governed.save(root)
    observer = ROOT / "plugins/dvtm/skills/coders/scripts/usage_capture.py"
    journal = base / "private/driver.json"
    run = json.loads(journal.read_bytes())["runs"][-1]
    args = ["--journal", journal, "--milestone", "reader", "--phase", "phase-1",
            "--harness", "codex", "--session", "thread-a", "--completed", run["id"]]
    for _ in range(2):
        assert json.loads(governed.ok(governed.cli(root, observer, "check", *args)))["observations"] == 1
    files = [root / record, root / companion]
    retained = [path.read_bytes() for path in files]
    replay = ["pr", "--range", "target..HEAD"]
    governed.ok(governed.cli(root, gate, *replay))
    admin = submit(root, observer, turn="admin")
    before = journal.read_bytes()
    governed.refused(governed.cli(root, observer, "restore", *args), "open")
    assert journal.read_bytes() == before
    governed.stop(root, observer, *admin)
    before = json.loads(journal.read_bytes())
    governed.ok(governed.cli(root, observer, "restore", *args))
    assert json.loads(journal.read_bytes()) == {**before, "worktrees": {}}
    assert governed.cli(root, observer, "check", *args).returncode == 1
    governed.ok(governed.cli(root, gate, *replay))
    assert [path.read_bytes() for path in files] == retained


def reverse_scope_reading(script, signal, expected, opposite):
    source = script.read_text()
    before = json.dumps(signal) + ": " + json.dumps(expected)
    after = json.dumps(signal) + ": " + json.dumps(opposite)
    assert source.count(before) == 1
    script.write_text(source.replace(before, after))
    return source


@pytest.mark.parametrize("plugin", ["dvtp", "dvtm"])
@pytest.mark.parametrize("harness", ["codex", "claude"])
@pytest.mark.parametrize("scenario", [
    "legacy", "governed", "manual-only", "pending", "failed", "interrupted",
    "intervening", "role-switch", "stale", "replaced", "later-admission", "later-failure", "later-interrupt",
])
def test_automatic_reporting_restoration(automatic_capture, plugin, harness, scenario, monkeypatch):
    if scenario == "governed" and (plugin, harness) == ("dvtm", "codex"):
        home = automatic_capture.base / "governed"
        home.mkdir()
        governed_restoration(home, monkeypatch)
    case = automatic_capture
    monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")
    scripts = shutil.copytree(ROOT / "plugins" / plugin / "skills/coders/scripts", case.base / plugin,
                              ignore=shutil.ignore_patterns("__pycache__"))
    script = scripts / CAPTURE.name
    example = json.loads(AUTOMATIC_INPUT.read_bytes())
    git(case.repo, "checkout", "-qb", "topic")
    automatic_unit(case.repo, "reader", "phase-1", branch="topic")
    common = ["--journal", case.journal, "--repo", case.repo]
    assignment = ["--milestone", "reader", "--phase", "phase-1"]
    session = "thread-a" if harness == "codex" else "sess-a"

    def turn(name):
        automatic_turn(case, scripts, harness, SECRET, example["usage"], turn=name)
        return case.state()["runs"][-1]["id"]

    def hook(event, name, owner):
        case.invoke(script, ["hook", "--journal", case.journal, "--trace-root", case.traces,
                            "--harness", harness], data=dict(hook_event_name=event, cwd=str(case.repo),
                            session_id=owner, turn_id=name, prompt=SECRET))

    def proof(command, identity, *, refused=False):
        args = [command, *common, *assignment, "--harness", harness, "--session", session,
                "--completed", identity]
        if not refused:
            return case.invoke(script, args)
        before = case.journal.read_bytes()
        result = subprocess.run([sys.executable, script, *args], cwd=case.repo, capture_output=True)
        assert result.returncode == 1, result.stderr
        assert case.journal.read_bytes() == before

    governed_policy = scenario in {"governed", "replaced", "later-admission", "later-failure", "later-interrupt"}
    if governed_policy:
        policy = case.repo / ".devtools/governed-completion.json"
        policy.parent.mkdir(exist_ok=True)
        policy.write_text('{"version":1}\n')
        git(case.repo, "add", str(policy))
        git(case.repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "-qm", "Enable governed completion")
    if scenario != "manual-only":
        case.invoke(script, ["arm", *common, "--auto"])
        turn("before")
    case.invoke(script, ["arm", *common, *assignment, "--role", "implementation"])
    if scenario == "pending":
        # Start first so the completed proof remains the latest driver.
        hook("UserPromptSubmit", "pending", "other-session")
    if scenario in ("failed", "interrupted"):
        hook("UserPromptSubmit", "bad", session)
        hook("StopFailure" if scenario == "failed" else "Interrupt", "bad", session)
        run = case.state()["runs"][-1]
        assert run["status"] == scenario
        proof("restore", run["id"], refused=True)
        return

    identity = turn("measured")
    if governed_policy:
        proof("restore", identity, refused=True)
        # Seed the receipt fields that governed.py enter retains in the private journal.
        state = case.state()
        receipt = dict(scope="a" * 64, revision=git(case.repo, "rev-parse", "HEAD").decode().strip())
        state["runs"][-1]["governed"] = receipt
        if scenario == "replaced":
            state["runs"][-1]["replaced"] = True
        case.journal.write_text(json.dumps(state))
    before = case.journal.read_bytes()
    for _ in range(2):
        coverage = json.loads(proof("check", identity))
        assert (coverage["id"], coverage["observations"]) == (identity, 1)
        assert case.journal.read_bytes() == before

    if scenario.startswith("later-"):
        hook("UserPromptSubmit", "later", "other-session")
        if scenario == "later-admission":
            state = case.state()
            state["runs"][-2]["replaced"] = True
            state["runs"][-1]["governed"] = receipt
            case.journal.write_text(json.dumps(state))
            hook("Stop", "later", "other-session")
        else:
            event = "StopFailure" if scenario == "later-failure" else "Interrupt"
            hook(event, "later", "other-session")
        proof("restore", identity, refused=True)
        return
    if scenario == "governed":
        hook("UserPromptSubmit", "admin", "other-session")
        proof("restore", identity, refused=True)
        hook("Stop", "admin", "other-session")
    if scenario == "role-switch":
        source = reverse_scope_reading(script, "role_change", "yes", "no")
        for role in ("review", "implementation"):
            case.invoke(script, ["arm", *common, *assignment, "--role", role])
        proof("check", identity)
        script.write_text(source)
        for role in ("review", "implementation"):
            case.invoke(script, ["arm", *common, *assignment, "--role", role])
        proof("check", identity, refused=True)
        proof("restore", identity, refused=True)
        return
    if scenario == "intervening":
        case.invoke(script, ["arm", *common, "--milestone", "other", "--phase", "phase-2"])
    if scenario == "stale":
        other_harness = "claude" if harness == "codex" else "codex"
        automatic_turn(case, scripts, other_harness, SECRET, example["usage"], turn="later")
        later = case.state()["runs"][-1]
        assert (later["status"], later["measurement"]) == ("completed", "observed")
        assert json.loads(proof("check", identity))["observations"] == 1
    if scenario in ("manual-only", "replaced", "intervening", "stale"):
        proof("restore", identity, refused=True)
        return
    if scenario == "pending":
        assert any(run["status"] == "open" for run in case.state()["runs"])
        proof("restore", identity, refused=True)
        hook("Interrupt", "pending", "other-session")
    if scenario in ("legacy", "governed"):
        for key, reading in (("marker_order", "earlier"),
                             ("policy", "absent" if scenario == "legacy" else "committed")):
            source = reverse_scope_reading(script, key, reading, "invalid")
            proof("restore", identity, refused=True)
            script.write_text(source)
    if scenario == "legacy":
        source = reverse_scope_reading(script, "saved_opt_in", "matching", "missing")
        proof("restore", identity, refused=True)
        script.write_text(source)

    retained = case.state()
    proof("restore", identity)
    assert case.state() == {**retained, "worktrees": {}}
    proof("restore", identity, refused=True)
    proof("check", identity, refused=True)
    turn("ordinary")
    unknown = ("reader", "phase-1", "unknown")
    compatibility_report(case, scripts, harness, {
        "before": unknown, "measured": ("reader", "phase-1", "implementation"), "ordinary": unknown,
    })
    case.invoke(script, ["arm", *common, *assignment, "--role", "implementation"])
    proof("check", identity, refused=True)
    proof("restore", identity, refused=True)


@pytest.mark.parametrize("plugin", ["dvtp", "dvtm"])
@pytest.mark.parametrize("reviewer", ["codex", "claude"])
def test_automatic_attribution_reviews(tmp_path, plugin, reviewer, monkeypatch):
    import test_review_tool as reviews

    base = tmp_path / "plugins"
    base.mkdir()
    cli = DelegationCLI(base, plugin)
    reviews.install_launch_clients(cli)
    monkeypatch.setenv("PATH", str(cli.bin) + os.pathsep + os.environ["PATH"])
    assert Path(shutil.which(reviewer)) == cli.bin / reviewer
    monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")
    workflow = "process-milestone-phase"
    shutil.copytree(ROOT / "plugins" / plugin, base / plugin, dirs_exist_ok=True,
                    ignore=shutil.ignore_patterns("__pycache__"))
    monkeypatch.setattr(reviews, "ROOT", tmp_path)
    arm = ["arm", "--journal", cli.driver, "--repo", cli.repo]
    labels = ["--milestone", "fixture", "--phase", "phase-2"]
    script = cli.scripts / CAPTURE.name

    def optional(name, expected):
        before = cli.driver.read_bytes() if cli.driver.exists() else None
        run, _ = reviews.launch_review(cli, workflow, reviewer, name, "--usage-journal", cli.driver)
        assert run["usage_capture"] == expected
        if expected == "setup_unavailable":
            assert (cli.driver.read_bytes() if cli.driver.exists() else None) == before

    optional("unarmed", "setup_unavailable")
    write_null_binding(cli.repo, cli.driver)
    optional("null", "setup_unavailable")
    cli.call(CAPTURE, *arm, "--auto")
    optional("marker", "setup_unavailable")
    cli.call(CAPTURE, *arm, *labels, "--role", "implementation")
    optional("implementation", "setup_unavailable")
    cli.call(CAPTURE, *arm, *labels, "--role", "review")
    source = reverse_scope_reading(script, "review_assignment", "explicit", "absent")
    optional("reversed", "setup_unavailable")
    script.write_text(source)
    optional("restored", "observed")
    run, = json.loads(cli.driver.read_bytes())["runs"]
    start = datetime.fromisoformat(run["started"]).date()
    end = datetime.fromisoformat(run["ended"]).date() + timedelta(days=1)
    snapshot = cli.snapshot(start.isoformat(), end.isoformat())
    report = cli.report("--journal", cli.driver, native=False, start=start, end=end, snapshot=snapshot)
    row, = json.loads(snapshot.read_bytes())["observations"]
    assert (row["scope_basis"], row["run"]) == ("explicit_binding", run["id"])
    assert row["tokens"]["fresh_input"] == 8
    assert row["tokens"]["cache_read"] == (2 if reviewer == "codex" else 3)
    identity = hashlib.sha256(f"{reviewer}:{run['id']}:0".encode()).hexdigest()
    assert (row["id"], row["harness"], row["role"], row["milestone"], row["phase"]) == (
        identity, reviewer, "review", "fixture", "phase-2")
    phase, = report["rollups"]["phases"]
    assert (phase["milestone"], phase["phase"]) == ("fixture", "phase-2")
    assert report["coverage"]["assigned_by_phase"] == {"phase-2": 1}
    for scope in (phase, report["rollups"]["project"]):
        assert (scope["observations"], scope["driver_observations"]) == (1, 0)
        model, = scope["by_role_model"]
        assert (model["role"], model["harness"]) == ("review", reviewer)


def write_null_binding(repo, journal):
    """The v1 worktrees entry written by 3702285b before markers were separated."""
    state = json.loads(journal.read_bytes()) if journal.exists() else {"version": 1, "worktrees": {}, "runs": []}
    common = git(repo, "rev-parse", "--path-format=absolute", "--git-common-dir").decode().strip()
    key = hashlib.sha256(str(repo.resolve()).encode()).hexdigest()
    state["worktrees"][key] = dict(milestone=None, phase=None, role="unknown", activation=event_time(),
                                  project=hashlib.sha256(str(Path(common).resolve()).encode()).hexdigest())
    journal.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    journal.write_text(json.dumps(state))
    journal.chmod(0o600)


def historical_capture_pair(case, revision):
    scripts = case.base / revision
    scripts.mkdir()
    for script in (CAPTURE, HISTORY):
        blob = git(ROOT, "show", f"{revision}:{script.relative_to(ROOT).as_posix()}")
        (scripts / script.name).write_bytes(blob)
    return scripts


def compatibility_report(case, scripts, harness, expected):
    snapshot = case.base / "replay" / ("-".join(expected) + ".json")
    report = automatic_replay(case, scripts, snapshot=snapshot)
    digest = hashlib.sha256(snapshot.read_bytes()).hexdigest()
    reopened = case.invoke(scripts / HISTORY.name, ["report", "--snapshot", snapshot,
                                                    "--sha256", digest, "--rollups"])
    assert json.loads(reopened) == report
    rows = json.loads(snapshot.read_bytes())["observations"]
    assert len(rows) == len(expected)
    labels = {}
    for turn, binding in expected.items():
        response = turn + "-response"
        identity = response if harness == "codex" else json.dumps([response, turn + "-message"])
        labels[hashlib.sha256(f"{harness}:{identity}".encode()).hexdigest()] = binding
    assert {row["id"]: (row["milestone"], row["phase"], row["role"]) for row in rows} == labels
    count = len(expected)
    project = report["rollups"]["project"]
    assert project["observations"] == count
    assert project["driver_observations"] == sum(role == "implementation" for _, _, role in expected.values())
    for bucket, value in (("fresh_input", 30), ("cache_read", 10), ("cache_write", 0),
                          ("output", 5), ("reasoning_output", 2)):
        unknown = harness == "claude" and bucket in ("output", "reasoning_output")
        assert project["tokens"][bucket] == {"known": 0 if unknown else count * value,
                                             "unknown_rows": count if unknown else 0}


def compatibility_review(base, plugin):
    from test_review_tool import install_launch_clients, launch_review, prepare_launch_round

    cli = DelegationCLI(base, plugin)
    install_launch_clients(cli)
    cli.call(CAPTURE, "arm", "--auto", "--journal", cli.driver)
    before = cli.driver.read_bytes()
    workflow = "process-milestone-phase"
    run, _ = launch_review(cli, workflow, "codex", "optional", "--usage-journal", cli.driver)
    assert run["usage_capture"] == "setup_unavailable"
    watcher = prepare_launch_round(cli, workflow, "required")
    cli.call(watcher, "run", "required", "--reviewer", "codex", "--wait", "--usage-journal", cli.driver,
             "--launch-scope", cli.launch_scope, "--attempt", "required", status=1)
    folder = cli.repo / "required"
    refused = json.loads((folder / "run.json").read_bytes())
    assert (refused["state"], refused["usage_capture"]) == ("failed", "setup_unavailable")
    assert not (folder / "review.md").exists()
    assert not cli.launch_journal.exists()
    assert cli.driver.read_bytes() == before


@pytest.mark.parametrize("plugin", ["dvtp", "dvtm"])
@pytest.mark.parametrize("harness", ["codex", "claude"])
@pytest.mark.parametrize("client,initial", [
    *[pytest.param(client, initial, id=f"{client}-{initial}")
      for client, initial in product(("old", "candidate"), ("manual", "null", "marker"))],
    pytest.param("old", "raw-null", id="unmigrated-refusal"),
])
def test_automatic_hook_compatibility(automatic_capture, plugin, harness, client, initial, monkeypatch):
    case = automatic_capture
    monkeypatch.delenv("PYTHONPATH", raising=False)
    monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")
    candidate = shutil.copytree(ROOT / "plugins" / plugin / "skills/coders/scripts", case.base / plugin,
                                ignore=shutil.ignore_patterns("__pycache__"))
    old = historical_capture_pair(case, "245bee819100f2178d633a8613f32a57ddc48ecd")
    selected = old if client == "old" else candidate
    example = json.loads(AUTOMATIC_INPUT.read_bytes())
    automatic_unit(case.repo, **example["named"])
    manual = ("fixture", "phase-9", "implementation")
    named = ("other", "phase-2", "unknown")
    arm = ["arm", "--journal", case.journal]

    def turn(scripts, identity):
        automatic_turn(case, scripts, harness, example["prompt"], example["usage"], turn=identity)

    case.invoke(old / CAPTURE.name, [*arm, "--milestone", manual[0], "--phase", manual[1], "--role", manual[2]])
    turn(old, "prior")
    prior, = case.state()["runs"]
    expected = {"prior": manual}
    compatibility_report(case, old, harness, expected)
    key = hashlib.sha256(str(case.repo).encode()).hexdigest()
    if initial in ("null", "raw-null"):
        write_null_binding(case.repo, case.journal)
        binding = case.state()["worktrees"][key]
        assert (binding["milestone"], binding["phase"], binding["role"]) == (None, None, "unknown")
        if initial == "raw-null":
            turn(old, "collision")
            run = case.state()["runs"][-1]
            start = datetime.fromisoformat(prior["started"]).date()
            end = datetime.fromisoformat(run["ended"]).date() + timedelta(days=1)
            snapshot = case.base / "replay" / "collision.json"
            cli = [sys.executable, str(old / HISTORY.name)]
            imported = subprocess.run(
                [*cli, "import", "--repo", case.repo, "--journal", case.journal,
                 "--start", str(start), "--end", str(end), "--snapshot", snapshot],
                cwd=case.repo, text=True, capture_output=True)
            assert imported.returncode == 0, imported.stderr
            raw = snapshot.read_bytes()
            digest = hashlib.sha256(raw).hexdigest()
            assert digest == json.loads(imported.stdout)["snapshot_sha256"]
            collision, = (row for row in json.loads(raw)["observations"] if row["run"] == run["id"])
            assert (collision["scope"], collision["scope_basis"], collision["milestone"],
                    collision["phase"], collision["role"]) == ("milestone", "explicit_binding", None, None, "unknown")
            replay = subprocess.run(
                [*cli, "report", "--snapshot", snapshot, "--sha256", digest, "--rollups"],
                cwd=case.repo, text=True, capture_output=True)
            assert replay.returncode == 1
            assert replay.stderr.strip() == "usage accounting: invalid private snapshot or digest"
            return

    if initial == "marker" or (initial == "null" and client == "old"):
        case.invoke(candidate / CAPTURE.name, [*arm, "--auto"])
        state = case.state()
        assert key in state["automatic"] and key not in state["worktrees"]
        assert state["runs"] == [prior]
        probe = ["probe", "--repo", case.repo, "--journal", case.journal]
        challenge = case.invoke(candidate / CAPTURE.name, probe).strip()
        automatic_turn(case, candidate, harness, challenge, example["usage"], turn="probe")
        assert case.invoke(candidate / CAPTURE.name, [*probe, "--result"]) == PROBE_MATCH
        assert case.state()["runs"] == [prior]

    before = case.state()
    turn(selected, "selected")
    if initial == "manual" or client == "candidate":
        expected["selected"] = manual if initial == "manual" else named
    assert len(case.state()["runs"]) == len(expected)
    assert case.state()["worktrees"] == before["worktrees"]
    assert case.state().get("automatic") == before.get("automatic")
    compatibility_report(case, selected, harness, expected)
    retained = case.state()["runs"]
    case.invoke(candidate / CAPTURE.name, [*arm, "--auto"])
    turn(candidate, "resumed")
    expected["resumed"] = named
    assert case.state()["runs"][:-1] == retained
    assert retained[0] == prior
    compatibility_report(case, candidate, harness, expected)
    if (client, initial, harness) == ("candidate", "marker", "codex"):
        compatibility_review(case.base / "review", plugin)


@pytest.mark.parametrize("plugin", ["dvtp", "dvtm"])
@pytest.mark.parametrize("harness", ["codex", "claude"])
@pytest.mark.parametrize("initial", ["manual", "null"])
def test_first_opt_in_preserves_turn(automatic_capture, plugin, harness, initial):
    case = automatic_capture
    scripts = ROOT / "plugins" / plugin / "skills/coders/scripts"
    cli = scripts / CAPTURE.name
    usage = json.loads(AUTOMATIC_INPUT.read_bytes())["usage"]
    args = ["--journal", case.journal, "--milestone", "fixture", "--phase", "phase-9"]
    session = "thread-a" if harness == "codex" else "sess-a"
    manual = ["arm", *args, "--role", "implementation"]
    if initial == "manual":
        case.invoke(cli, manual)
    else:
        write_null_binding(case.repo, case.journal)

    def opt_in():
        before, = case.state()["runs"]
        assert "family" not in before and before["status"] == "open"
        case.invoke(cli, ["arm", "--journal", case.journal, "--auto"])
        assert case.state()["runs"] == [before]

    automatic_turn(case, scripts, harness, SECRET, usage, after_submit=opt_in)
    state = case.state()
    run, = state["runs"]
    assert run["status"] == "completed" and len(run["observations"]) == 1
    assert not state.get("orphan_events")
    expected = ("fixture", "phase-9", "implementation") if initial == "manual" else (None, None, "unknown")
    assert (run["milestone"], run["phase"], run["role"]) == expected
    # Replayed submit and stop must not create a second run under the new family.
    automatic_turn(case, scripts, harness, SECRET, usage)
    assert case.state() == state
    case.invoke(cli, manual)
    automatic_turn(case, scripts, harness, SECRET, usage, turn="later")
    good = case.state()["runs"][-1]["id"]
    case.invoke(cli, ["restore", *args, "--harness", harness, "--session", session, "--completed", good])
    assert automatic_replay(case, scripts)["rollups"]["project"]["observations"] == 2


@pytest.mark.parametrize("plugin", ["dvtp", "dvtm"])
def test_first_opt_in_linked_entry(automatic_capture, plugin):
    case = automatic_capture
    scripts = ROOT / "plugins" / plugin / "skills/coders/scripts"
    cli = scripts / CAPTURE.name
    args = ["--journal", case.journal, "--milestone", "fixture", "--phase", "phase-9"]
    linked = case.base / "linked"
    git(case.repo, "worktree", "add", "-qb", "side", str(linked))
    case.invoke(cli, ["arm", *args])
    case.invoke(cli, ["arm", "--journal", case.journal, "--repo", linked, "--auto"])
    automatic_hook(case, scripts, "UserPromptSubmit", "active", prompt=SECRET)
    run, = case.state()["runs"]
    check = ["check", *args, "--harness", "codex", "--session", "thread-a"]
    env = dict(os.environ, DVT_CURRENT_TURN="active")
    assert case.invoke(cli, check, env=env).strip() == run["id"]
    case.invoke(cli, ["arm", *args])
    assert case.invoke(cli, check, env=env).strip() == run["id"]


def automatic_install(case, plugin):
    scripts = shutil.copytree(ROOT / "plugins" / plugin / "skills/coders/scripts", case.base / plugin,
                              ignore=shutil.ignore_patterns("__pycache__"))
    git(case.repo, "checkout", "-qb", "topic")
    case.invoke(scripts / "usage_capture.py", ["arm", "--auto", "--journal", case.journal])
    return scripts


def automatic_hook(case, scripts, event, turn, session="thread-a", **fields):
    case.invoke(scripts / "usage_capture.py", ["hook", "--harness", "codex", "--journal", case.journal,
                "--trace-root", case.traces], data=dict(hook_event_name=event, turn_id=turn,
                session_id=session, cwd=str(case.repo), **fields))


def automatic_expect(case, scripts, prompt, milestone=None, phase=None):
    count = len(case.state()["runs"])
    automatic_hook(case, scripts, "UserPromptSubmit", f"scope-{count}", prompt=prompt)
    runs = case.state()["runs"]
    assert len(runs) == count + 1
    row = runs[-1]
    assert (row["milestone"], row["phase"], row["role"]) == (milestone, phase, "unknown"), prompt


@pytest.mark.parametrize("plugin", ["dvtm", "dvtp"])
@pytest.mark.parametrize("finding", [None, "F7"])
def test_automatic_attribution_branch(automatic_capture, plugin, finding):
    if finding:
        review_scope_case(automatic_capture, automatic_install(automatic_capture, plugin), finding)
        return
    case = automatic_capture
    scripts = automatic_install(case, plugin)
    notes = automatic_unit(case.repo, "reader", "phase-2", branch="topic")
    foreign = automatic_unit(case.repo, "other", "phase-2", branch="heads/topic")
    approval = notes / "phase-2-approval.json"
    progress = notes / "phase-2-progress.json"

    def expect(*labels):
        automatic_expect(case, scripts, SECRET, *labels)

    reader = ("reader", "phase-2")
    (foreign / progress.name).write_text("{")
    git(case.repo, "tag", "topic")
    expect(*reader)
    git(case.repo, "tag", "-d", "topic")
    expect(*reader)
    git(case.repo, "checkout", "--detach", "-q")
    expect()
    git(case.repo, "checkout", "-q", "topic")
    foreign_approval = foreign / approval.name
    saved = foreign_approval.read_bytes()
    foreign_approval.write_text("{")
    expect()
    foreign_approval.write_bytes(saved)
    progress.write_text("{")
    expect()
    progress.unlink()
    approved = approval.read_bytes()
    for field, value in (("format", "unsupported"), ("decision", "pending"), ("base_branch", "topic"),
                         ("phase", "phase-3"), ("planning_dir", "elsewhere")):
        approval.write_text(json.dumps({**json.loads(approved), field: value}))
        expect()
    approval.write_bytes(approved)
    checksum = hashlib.sha256(approved).hexdigest()
    for action, digest, labels in (("start", checksum, reader), ("pause", checksum, ()),
                                   ("resume", checksum, reader), ("amend", "0" * 64, ()),
                                   ("amend", checksum, reader)):
        progress.write_text(json.dumps(dict(action=action, approval_sha256=digest, milestone="reader",
                                            project=json.loads(approved)["project"], phase="phase-2", planning_dir=".planning")))
        commit_evidence(case.repo, progress)
        expect(*labels)
    for path in (notes / "reader-plan.md", notes / "phase-2-spec.md"):
        saved = path.read_bytes()
        path.write_bytes(saved + b"changed")
        expect()
        path.write_bytes(saved)

    automatic_unit(case.repo, "reader", "phase-1", branch="topic")
    expect("reader")
    (notes.parent / "001-phase-1.md").touch()
    expect(*reader)
    (foreign / progress.name).unlink()
    automatic_unit(case.repo, "other", "phase-2", branch="topic")
    expect()
    close = foreign.parent / "002-close.md"
    close.touch()
    expect(*reader)
    close.unlink()
    automatic_unit(case.repo, "other", "phase-2", branch="heads/topic")

    # Both open submits have the same turn identifier. Each stop must use its own session.
    credential = "private-credential-sentinel"
    transcript = "private-transcript-sentinel"
    sessions = ("thread-a", "thread-b")
    prompts = (SECRET, "process-phase 2 other")
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(automatic_hook, case, scripts, "UserPromptSubmit", "shared",
                               session, prompt=prompt, api_key=credential)
                   for session, prompt in zip(sessions, prompts)]
        for future in futures:
            future.result()
    opened = case.state()["runs"][-2:]
    assert len({run["id"] for run in opened}) == 2
    assert {run["status"] for run in opened} == {"open"}
    reader_run, = [run for run in opened if run["milestone"] == "reader"]
    check = [sys.executable, scripts / "usage_capture.py", "check", "--journal", case.journal,
             "--repo", case.repo, "--milestone", "reader", "--phase", "phase-2",
             "--harness", "codex", "--session", "thread-a"]
    result = subprocess.run(check, cwd=case.repo, capture_output=True,
                            env={**os.environ, "DVT_CURRENT_TURN": "shared"})
    assert result.returncode != 0 and b"arm the implementation worktree" in result.stderr

    git(case.repo, "checkout", "-qb", "away")
    case.invoke(scripts / "usage_capture.py", ["arm", "--journal", case.journal,
                "--milestone", "reader", "--phase", "phase-2"])
    for i, session in enumerate(sessions):
        path = case.codex_trace("shared", session + "-response", 40 + 10 * i)
        meta, row = map(json.loads, path.read_text().splitlines())
        meta["payload"]["id"] = row["payload"]["thread_id"] = session
        row["payload"]["content"] = transcript
        path.write_text(json.dumps(meta) + "\n" + json.dumps(row) + "\n")
        history = case.traces / "archived_sessions" / f"rollout-{session}.jsonl"
        history.parent.mkdir(exist_ok=True)
        shutil.copyfile(path, history)
        for _ in range(2):
            automatic_hook(case, scripts, "Stop", "shared", session, transcript_path=str(path))
    result = subprocess.run([*check, "--completed", reader_run["id"]], cwd=case.repo, capture_output=True)
    assert result.returncode != 0 and b"no matching driver run" in result.stderr
    report = automatic_replay(case, scripts, "--codex-root", case.traces)
    snapshot = json.loads((case.base / "replay/snapshot.json").read_bytes())
    captured = [row["id"] for run in case.state()["runs"] for row in run["observations"]]
    assert len(captured) == len(set(captured)) == 2
    assert sorted(row["id"] for row in snapshot["observations"]) == sorted(captured)
    assert len(snapshot["sources"]["codex"]["fingerprints"]) == 2
    totals = report["rollups"]
    assert report["coverage"]["issues"]["overlap_suppressed"] == 2
    assert totals["project"]["observations"] == 2
    assert totals["project"]["driver_observations"] == 0
    assert report["coverage"]["assigned_by_phase"] == {"phase-2": 2}
    assert [(row["milestone"], row["phase"], row["observations"], row["tokens"]["fresh_input"]["known"])
            for row in sorted(totals["phases"], key=lambda row: row["milestone"])] == [
                ("other", "phase-2", 1, 40), ("reader", "phase-2", 1, 30)]
    for path in (case.journal, case.base / "replay/snapshot.json"):
        retained = path.read_text()
        for private in (*prompts, credential, transcript):
            assert private not in retained


@pytest.mark.parametrize("plugin", ["dvtm", "dvtp"])
@pytest.mark.parametrize("finding", [None, "F1", "F2", "F3", "F4", "F6", "r2-F1", "r2-F2", "r3-F1", "r3-F2",
                                     "r4-F1", "r4-F2", "r4-F3"])
def test_automatic_attribution_planning(automatic_capture, plugin, finding):
    if finding and finding.startswith("r4-"):
        round_four_scope_case(automatic_capture, automatic_install(automatic_capture, plugin), finding)
        return
    if finding and finding.startswith("r3-"):
        round_three_scope_case(automatic_capture, automatic_install(automatic_capture, plugin), finding)
        return
    if finding and finding.startswith("r2-"):
        round_two_scope_case(automatic_capture, automatic_install(automatic_capture, plugin), finding)
        return
    if finding:
        review_scope_case(automatic_capture, automatic_install(automatic_capture, plugin), finding)
        return
    case = automatic_capture
    scripts = automatic_install(case, plugin)
    automatic_unit(case.repo, "reader", "phase-1", branch="topic")
    notes = automatic_unit(case.repo, "other", "phase-2")

    def expect(prompt, *labels):
        automatic_expect(case, scripts, prompt, *labels)

    phase = ("other", "phase-2")
    named = "process-phase 2 other"
    with mock.patch.object(sys, "path", [str(scripts), *sys.path]):
        scope = runpy.run_path(str(scripts / "usage_capture.py"))["automatic_scope"]
    iterdir = Path.iterdir
    for directory in (notes.parent, notes):
        target = case.base / directory.name
        directory.rename(target)
        directory.symlink_to(target, target_is_directory=True)

        def guarded_iterdir(path):
            assert not path.resolve().is_relative_to(target), path
            return iterdir(path)

        with mock.patch.object(Path, "iterdir", guarded_iterdir):
            assert scope(case.repo, named) == (None, None)
        expect(named)
        directory.unlink()
        target.rename(directory)

    for namespace in ("dvtp:", "dvtm:", ""):
        for marker, suffix in (("/", ""), ("$", " auto"), ("@", " auto=true"), ("", " auto=false")):
            prefix = marker + namespace
            expect(prefix + "process-milestone other" + suffix, "other")
            expect(prefix + "process-milestone-phase phase-2 other" + suffix, *phase)
        expect(namespace + named, *phase)
    for prompt in ("start-milestone other", "process-roadmap-phase 2 other", "review-pr 4",
                   named + " then continue", "alien:" + named, "process-phase zero other",
                   "process-phase 2 ../other", named + " auto=yes", "process-milestone", "",
                   "process-phase 2 absent"):
        expect(prompt)
    spec = notes / "phase-2-spec.md"
    spec.unlink()
    expect(named, "other")
    spec.touch()
    for label in ("phase-2", "close"):
        record = notes.parent / f"001-{label}.md"
        record.touch()
        expect(named)
        record.unlink()
    plan = notes / "other-plan.md"
    plan.unlink()
    expect(named)
    plan.touch()

    settings = case.repo / ".devtools/phase_tool.settings.json"
    settings.parent.mkdir(exist_ok=True)
    settings.write_text("{}")
    expect(named, *phase)
    custom = "plans/active"
    automatic_unit(case.repo, "custom", "phase-3", planning_dir=custom)
    request = "process-phase 3 custom"
    target = ("custom", "phase-3")
    configured = json.dumps({"planning_dir": custom})
    settings.write_text(configured)
    expect(request, *target)
    expect(named)
    link = case.repo / "linked"
    link.symlink_to(case.repo / ".planning", target_is_directory=True)
    for invalid in (str(case.repo / ".planning"), "plans/../.planning", link.name, 7, "", None):
        settings.write_text(json.dumps({"planning_dir": invalid}))
        expect(named)
    for malformed in ("[]", "{", '{"planning_dir":"bad","planning_dir":".planning"}'):
        settings.write_text(malformed)
        expect(named)
    settings.write_bytes(b" " * 65536 + b"{}")
    expect(named)
    settings.unlink()
    alias = case.repo / "alias.json"
    alias.write_text("{}")
    settings.symlink_to(alias)
    expect(named)
    settings.unlink()

    # sync permits an arbitrary file destination. phase_tool uses with_suffix beside that file.
    dest = "tools/phase/runner.py"
    delivered = case.repo / dest
    delivered.parent.mkdir(parents=True)
    delivered.write_bytes((ROOT / "skills/phase/process-phase/scripts/phase_tool.py").read_bytes())
    companion = delivered.with_suffix(".settings.json")
    companion.write_text(configured)
    receipt = case.repo / ".devtools-receipt.json"
    files = {}
    for path, origin in ((delivered, "skills/phase/process-phase/scripts/phase_tool.py"), (companion, "settings")):
        files[path.relative_to(case.repo).as_posix()] = dict(origin=origin, mode="0o644",
                                                            sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    receipt.write_text(json.dumps({"files": files}))
    expect(request, *target)
    settings.write_text(configured)
    expect(request, *target)
    settings.write_text("{}")
    expect(named)
    expect(request)
    settings.unlink()
    companion.write_text("{}")
    expect(named)
    companion.write_text(configured)
    delivered.write_text("# drift")
    expect(request)
    receipt.write_text("{")
    expect(named)


@pytest.mark.parametrize("plugin", ["dvtm", "dvtp"])
@pytest.mark.parametrize("finding", [None, "F5", "r2-F3", "r3-F4"])
def test_automatic_attribution_model(automatic_capture, plugin, finding, monkeypatch):
    monkeypatch.delenv("PYTHONPATH", raising=False)
    monkeypatch.setenv("PYTHONDONTWRITEBYTECODE", "1")
    if finding and finding.startswith("r3-"):
        round_three_scope_case(automatic_capture, automatic_install(automatic_capture, plugin), finding)
        return
    if finding and finding.startswith("r2-"):
        round_two_scope_case(automatic_capture, automatic_install(automatic_capture, plugin), finding)
        return
    if finding:
        review_scope_case(automatic_capture, automatic_install(automatic_capture, plugin), finding)
        return
    import ast

    case = automatic_capture
    scripts = automatic_install(case, plugin)
    automatic_unit(case.repo, "reader", "phase-1", branch="topic")
    automatic_unit(case.repo, "other", "phase-2")
    for name in ("model.orm.yaml", "context.orm.yaml"):
        path = ROOT / ".devtools/automatic-usage" / name
        subprocess.run(["gnd", "validate", str(path)], cwd=case.base, check=True)
    model = automatic_model()
    rules = {}
    for operation in model["operations"]:
        guard, = operation["preconditions"]
        rules[operation["id"]] = {row["bind"]["signal"]: row["bind"]["reading"] for row in guard["require"]}
    script = scripts / "usage_capture.py"
    source = script.read_text()
    assignment, = [node for node in ast.parse(source).body if isinstance(node, ast.Assign)
                   and any(isinstance(target, ast.Name) and target.id == "SCOPE_RULES" for target in node.targets)]
    assert ast.literal_eval(assignment.value) == rules
    original = ast.get_source_segment(source, assignment.value)
    assert source.count(original) == 1
    named = "process-phase 2 other"
    cases = {
        "planning_root": ("settings_roots", "many", named, ()),
        "invocation_scope": ("namespace", "other", named, ()),
        "branch_eligible": ("progress_action", "paused", SECRET, ()),
        "attribute_milestone": ("milestones", "many", named, ()),
        "attribute_phase": ("phases", "many", named, ("other",)),
    }
    assert rules.keys() == cases.keys() | {"automatic_binding", "restore_reporting", "review_binding",
                                          "renew_activation", "project_binding", "branch_snapshot",
                                          "module_reference", "ordinary_noun", "prior_opt_in",
                                          "legacy_final", "governed_final", "abandon_turn", "recover_open"}
    assert rules["automatic_binding"]["opt_in"] == "yes"
    changed = {**rules, "automatic_binding": {**rules["automatic_binding"], "opt_in": "no"}}
    script.write_text(source.replace(original, repr(changed)))
    arm = ["arm", "--auto", "--journal", case.journal]
    before = case.state()
    refused = subprocess.run([sys.executable, script, *arm], cwd=case.repo, capture_output=True)
    assert refused.returncode != 0 and b"unsupported automatic binding" in refused.stderr
    automatic_hook(case, scripts, "UserPromptSubmit", "reversed", prompt=named)
    assert case.state() == before
    script.write_text(source)
    case.invoke(script, arm)
    automatic_expect(case, scripts, named, "other", "phase-2")
    check = subprocess.run([sys.executable, script, "check", "--journal", case.journal,
                            "--repo", case.repo, "--milestone", "other", "--phase", "phase-2",
                            "--harness", "codex", "--session", "thread-a"], cwd=case.repo,
                           env={**os.environ, "DVT_CURRENT_TURN": "scope-0"}, capture_output=True)
    assert check.returncode != 0 and b"arm the implementation worktree" in check.stderr
    for operation, (signal, reversal, prompt, refused) in cases.items():
        assert reversal != rules[operation][signal]
        reversed_rules = {**rules, operation: {**rules[operation], signal: reversal}}
        script.write_text(source.replace(original, repr(reversed_rules)))
        automatic_expect(case, scripts, prompt, *refused)
        script.write_text(source)
        restored = ("reader", "phase-1") if prompt == SECRET else ("other", "phase-2")
        automatic_expect(case, scripts, prompt, *restored)

    decorated = "> **/dvtp:process-phase 2 other**"
    changed = {**rules, "branch_eligible": {**rules["branch_eligible"], "request": "workflow"}}
    try:
        script.write_text(source.replace(original, repr(changed)))
        automatic_expect(case, scripts, decorated, "reader", "phase-1")
        automatic_expect(case, scripts, SECRET)
    finally:
        script.write_text(source)
    automatic_expect(case, scripts, decorated)
    automatic_expect(case, scripts, SECRET, "reader", "phase-1")

    pre_spec = "process-phase 3 other"
    automatic_expect(case, scripts, pre_spec, "other")
    changed = {**rules, "attribute_phase": {**rules["attribute_phase"], "spec": "absent"}}
    script.write_text(source.replace(original, repr(changed)))
    automatic_expect(case, scripts, pre_spec, "other", "phase-3")
    script.write_text(source)
    automatic_expect(case, scripts, pre_spec, "other")



def review_scope_case(case, scripts, finding):
    notes = automatic_unit(case.repo, "reader", "phase-1", branch="topic")
    project = git(case.repo, "rev-list", "--max-parents=0", "HEAD").decode().strip()
    approval = notes / "phase-1-approval.json"
    data = {**json.loads(approval.read_bytes()), "project": project}
    approval.write_text(json.dumps(data))
    named = "process-phase 1 reader"

    def expect(prompt, *labels):
        automatic_expect(case, scripts, prompt, *labels)

    if finding == "F1":
        expect(named.replace("reader", "READER"))
        for filename in ("reader-plan.md", "phase-1-spec.md"):
            path = notes / filename
            alternate = notes / filename.upper()
            saved = path.read_bytes()
            path.unlink()
            alternate.write_bytes(saved)
            expect(named)
            alternate.unlink()
            path.write_bytes(saved)
    elif finding == "F2":
        for prompt in ("\ufeff/dvtp:process-phase 2 missing", "\u200b$dvtm:unknown",
                       "`/dvtm:process-phase 1 missing`", "- process-milestone missing",
                       "“/dvtp:process-phase 1 missing”", "> **alien:process-phase 1 missing**"):
            expect(prompt)
    elif finding == "F3":
        for prompt in ("Note: fix this", "components index is stale", "/Users/me/file.py fails",
                       "https://example.test fails", "re: yesterday"):
            expect(prompt, "reader", "phase-1")
        for prompt in ("alien:process-phase 2 reader", "/dvtm:unknown", "$dvtp:unknown"):
            expect(prompt)
    elif finding == "F4":
        for number in ("0", "01", "12345"):
            expect(f"process-phase {number} reader")
        for name in ("reader.v2", "x" * 65):
            automatic_unit(case.repo, name, "phase-1")
            expect(f"process-phase 1 {name}")
    elif finding == "F5":
        model = json.loads((ROOT / ".devtools/automatic-usage/model.orm.yaml").read_bytes())
        rules = {op["id"]: {r["bind"]["signal"]: r["bind"]["reading"]
                            for r in op["preconditions"][0]["require"]} for op in model["operations"]}
        assert rules["attribute_phase"]["spec"] == "present"
        assert "command" not in rules["invocation_scope"]
        assert rules["branch_eligible"]["request"] == "prose"
        assert "branch" not in rules["branch_eligible"]
        assert all(rules["branch_eligible"][signal] == "absent" for signal in ("close_record", "phase_record"))
        expect("process-phase 2 reader", "reader")
    elif finding == "F6":
        tool = case.repo / "tools/phase_tool.py"
        tool.parent.mkdir()
        tool.write_bytes((ROOT / "skills/phase/process-phase/scripts/phase_tool.py").read_bytes())
        origin = "skills/phase/process-phase/scripts/phase_tool.py"
        files = {"tools/phase_tool.py": dict(origin=origin, sha256=hashlib.sha256(tool.read_bytes()).hexdigest())}
        (case.repo / ".devtools-receipt.json").write_text(json.dumps({"files": files}))
        automatic_unit(case.repo, "reader", "phase-1", planning_dir="custom")
        settings = case.repo / ".devtools/phase_tool.settings.json"
        settings.parent.mkdir(exist_ok=True)
        settings.write_text(json.dumps({"planning_dir": "custom"}))
        expect(named)
    elif finding == "F7":
        progress = notes / "phase-1-progress.json"
        for identity in ({"project": "0" * len(project)}, {}):
            foreign = data.copy()
            del foreign["project"]
            foreign.update(identity)
            approval.write_text(json.dumps(foreign))
            progress.write_text(json.dumps({**foreign, "action": "resume",
                                            "approval_sha256": hashlib.sha256(approval.read_bytes()).hexdigest()}))
            expect(SECRET)
            approval.write_text(json.dumps(data))
            progress.write_text(json.dumps({**foreign, "action": "resume",
                                            "approval_sha256": hashlib.sha256(approval.read_bytes()).hexdigest()}))
            expect(SECRET)


def round_two_scope_case(case, scripts, finding):
    notes = automatic_unit(case.repo, "reader", "phase-1", branch="topic")
    automatic_unit(case.repo, "other", "phase-2")
    branch = ("reader", "phase-1")

    def expect(prompt, *labels):
        automatic_expect(case, scripts, prompt, *labels)

    expect("Explain the current change", *branch)
    named = "/dvtp:process-phase 2 other"
    expect(named, "other", "phase-2")
    if finding == "r2-F1":
        for prefix in ("\u2060", "\u200c", "\u00ad", "- [ ] ", "• ", "17. > **"):
            expect(prefix + named)
    elif finding == "r2-F2":
        for prompt in ("@tests/test_usage_capture.py fails, why?", "$HOME/.zshrc is broken",
                       "/Users/me/file.py fails", "process-wide lock leaks", "start_run returns None",
                       "review-pr-template needs edits", "components index is stale"):
            expect(prompt, *branch)
        for skill in (ROOT / "plugins/dvtm/skills").iterdir():
            if skill.is_dir():
                expect(f"/{skill.name} extra instructions")
        for namespace in ("dvtm", "dvtp"):
            expect(f"@{namespace}:unsupported request")
        expect("foreign:review-pr 4")
    else:
        assert finding == "r2-F3"
        script = scripts / "usage_capture.py"
        source = script.read_text()
        with mock.patch.object(sys, "path", [str(scripts), *sys.path]):
            rules = runpy.run_path(str(script))["SCOPE_RULES"]
        for label, signal in (("phase-1", "phase_record"), ("close", "close_record")):
            record = notes.parent / f"001-{label}.md"
            record.touch()
            expect(SECRET)
            changed = {**rules, "branch_eligible": {**rules["branch_eligible"], signal: "present"}}
            try:
                script.write_text(source.replace("def scope_verdicts(", f"SCOPE_RULES = {changed!r}\n\ndef scope_verdicts("))
                expect(SECRET, *branch)
            finally:
                script.write_text(source)
            expect(SECRET)
            record.unlink()
            expect(SECRET, *branch)


def round_four_scope_case(case, scripts, finding):
    automatic_unit(case.repo, "reader", "phase-1", branch="topic")
    branch = ("reader", "phase-1")
    cases = {
        "r4-F1": [("_Run /review-pr_", ()), ("~~Do not run /phase-tests~~", ()),
                  ("___/review-pr___", ()), ("___process-phase 2 other___", ()),
                  ("Please run _/review-pr_:", ()), ("Discuss ~~/phase-tests~~:", ()),
                  ("_review-pr_:", ()), ("/_review-pr_:4", ()), ("/dvtm:_review-pr_:4", ()),
                  ("~/review-pr~:", ()), ("~/review-pr 4~:", ()), ("coders: foo", ()),
                  ("dvtm:", ()), ("Open ~/review-pr:", branch)],
        "r4-F2": [("Fix the dvtm review-pr skill wording", branch), ("- [x] dvtm review-pr", ()),
                  ("Discuss /dvtm process-phase", ()), ("Discuss $dvtp process-milestone", ())],
        "r4-F3": [("diff ~/review-pr ~/backup", branch), ("Open ~/review-pr then save a backup~", branch),
                  ("~/review-pr~", ()), ("~/dvtm:process-phase 2 other~", ())],
    }
    for prompt, labels in cases[finding]:
        automatic_expect(case, scripts, prompt, *labels)

    with mock.patch.object(sys, "path", [str(scripts), *sys.path]):
        parse = runpy.run_path(str(scripts / "usage_capture.py"))["workflow_request"]
    for path in (ROOT / "plugins" / scripts.name / "skills").glob("*/SKILL.md"):
        name = path.parent.name
        if finding == "r4-F1":
            for sigil, namespace, mark, suffix in product(
                ("", "/", "@", "$"), ("", "dvtm:", "dvtp::", "foreign:"),
                ("_", "___", "~~", "_~~_~"), (":", ".?:", ":?", "?:4", ".:4"),
            ):
                prefix = "Please run " if sigil or namespace else ""
                close = mark[::-1]
                for head in (f"{mark}{sigil}{namespace}{name}{close}",
                             f"{sigil}{namespace}{mark}{name}{close}"):
                    prompt = prefix + head + suffix
                    assert parse(prompt) == name, prompt
                control = f"Inspect src/{mark}{name}_helper{close}{suffix}"
                assert parse(control) is None, control
            for mark in ("_", "___", "~~~~~", "_~~"):
                for sigil in "/@$":
                    close = mark[::-1]
                    for prompt in (f"({mark}{sigil}{name}{close}).", f"{mark}Do not run {sigil}{name}{close}?",
                                   f"{mark}**{sigil}{name}**{close}", f"{mark}{name} extra words{close}"):
                        assert parse(prompt) == name, prompt
        elif finding == "r4-F2":
            for ns in ("dvtm", "dvtp"):
                assert parse(f"Explain the {ns} {name} skill") is None
                assert parse(f"- [ ] {ns} {name}") == name
        else:
            for prompt in (f"diff ~/{name} ~/backup", f"~/{name}", f"~/{name}/guide~",
                           f"/{name}_helper", f"https://host/{name}", f"Edit $HOME/{name}",
                           f"Contact user@{name}.org"):
                assert parse(prompt) is None, prompt
            assert parse(f"~/{name}~") == name
            for namespace in ("dvtm:", "dvtp:", ""):
                head = f"~/{namespace}{name}"
                for args in ("4~", "2 reader~", "phase-2 reader auto=true~?"):
                    assert parse(f"Please run {head} {args}") == name
                for tail in (" 2 reader~test", " 2 reader~/guide", " 2 reader~.txt",
                             " 2 ~/backup~", " then save a backup~", "/guide"):
                    assert parse(head + tail) is None, head + tail


def round_three_scope_case(case, scripts, finding):
    automatic_unit(case.repo, "reader", "phase-1", branch="topic")
    script = scripts / "usage_capture.py"
    with mock.patch.object(sys, "path", [str(scripts), *sys.path]):
        parse = runpy.run_path(str(script))["workflow_request"]
    if finding == "r3-F4":
        source = script.read_text()
        for key in ("request", "phase_record", "close_record"):
            mutation = f'del SCOPE_RULES["branch_eligible"]["{key}"]\n\n'
            try:
                script.write_text(source.replace("def scope_verdicts(", mutation + "def scope_verdicts("))
                automatic_expect(case, scripts, SECRET)
            finally:
                script.write_text(source)
        automatic_expect(case, scripts, SECRET, "reader", "phase-1")
        return

    if finding == "r3-F1":
        for prompt in ("_/dvtm:process-phase 2 reader_", "__@dvtp:process-milestone foo__",
                       "Please run ~~$process-phase 2 missing~~", "- [x] _process-phase 1 reader_",
                       "### ~**/process-phase 1 reader**~"):
            automatic_expect(case, scripts, prompt)
        for prefix in ("- [x] ", "a) ", "[1] ", "Please run "):
            automatic_expect(case, scripts, prefix + "/dvtp:process-phase 2 other")
        for prompt in ("phase-tests fail on beast-3, why?", "review-pr left three findings, fix them"):
            automatic_expect(case, scripts, prompt)
            automatic_expect(case, scripts, "Explain why " + prompt, "reader", "phase-1")
    else:
        assert finding == "r3-F2"
        for prompt in ("review-pr: 4", "/process-phase:2 other", "process-milestone: other",
                       "/dvtm process-phase 2 other", "$dvtp process-milestone other"):
            automatic_expect(case, scripts, prompt)

    skills = ROOT / "plugins" / scripts.name / "skills"
    for path in skills.glob("*/SKILL.md"):
        name = path.parent.name
        for mark in ("_", "__", "~", "~~"):
            for prefix in ("", "- [x] ", "### "):
                prompt = f"{prefix}{mark}{name} 2 reader{mark}"
                assert parse(prompt) == name, prompt
            for sigil in "/@$":
                prompt = f"Please run {mark}{sigil}dvtm:{name} 2 reader{mark}"
                assert parse(prompt) == name, prompt
            assert parse(f"Discuss {mark}{name} today{mark}") is None
        for prefix in ("", "- [X] ", "a) ", "(17) ", "[1] ", "• **"):
            assert parse(prefix + name) == name
        for sigil in "/@$":
            for namespace in ("", "dvtp:", "dvtm:", "codex:", "claude:"):
                prompt = f"Please run {sigil}{namespace}{name} now"
                assert parse(prompt) == name, prompt
            for namespace in ("dvtm", "dvtp"):
                assert parse(f"Please run {sigil}{namespace} {name}") is not None
        for prompt in (f"Run foreign:{name}", f"Use dvtp::{name}", f"{name}: extra"):
            assert parse(prompt) is not None, prompt
        for prompt in (f"Discuss {name} today", f"Try /{name}-template", f"{name}_helper",
                       f"Inspect src/{name}", f"https://host/{name}", f"See /{name}/guide",
                       f"Edit {name}.py", f"Contact dev@{name}.org"):
            assert parse(prompt) is None, prompt
    for prompt in ("Note: fix this", "@someone mentioned it", "$HOME/.config", "coders need help",
                   "components index is stale", "Explain review-pr: four findings", "/Users/me/review-pr",
                   "~/review-pr", "~/code", "@file", "$HOME", "process-phase_helper"):
        assert parse(prompt) is None, prompt


@pytest.mark.parametrize("plugin", ["dvtm", "dvtp"])
@pytest.mark.parametrize("harness", ["codex", "claude"])
def test_automatic_reused_worktree(automatic_capture, plugin, harness):
    case = automatic_capture
    first = case.repo
    second = case.base / "second"
    second.mkdir()
    git(second, "init", "-q")
    commit_evidence(second, ".")
    case.repo = path = case.base / "shared"
    git(first, "worktree", "add", "-qb", "first", str(path))
    scripts = automatic_install(case, plugin)
    script = scripts / CAPTURE.name
    args = ["--journal", case.journal, "--repo", path]
    example = json.loads(AUTOMATIC_INPUT.read_bytes())
    event = dict(cwd=str(path), turn_id="pending", session_id="other")
    hook = ["hook", "--journal", case.journal, "--harness", harness]
    case.invoke(script, hook, data=dict(event, hook_event_name="UserPromptSubmit", prompt=SECRET))
    original = case.state()
    source = reverse_scope_reading(script, "journal_project", "matching", "different")
    case.invoke(script, hook, data=dict(event, turn_id="reversed", hook_event_name="UserPromptSubmit", prompt=SECRET))
    assert case.state() == original
    script.write_text(source)
    git(first, "worktree", "remove", str(path))
    git(second, "worktree", "add", "-qb", "second", str(path))
    automatic_unit(path, **example["named"])
    automatic_turn(case, scripts, harness, example["prompt"], example["usage"])
    assert case.state() == original
    assert subprocess.run([sys.executable, script, "probe", *args], capture_output=True).returncode == 1
    case.invoke(script, ["arm", *args, "--auto"])
    case.invoke(script, hook, data=dict(event, hook_event_name="Stop"))
    assert case.state()["runs"] == original["runs"]
    automatic_turn(case, scripts, harness, example["prompt"], example["usage"], turn="armed")
    assert automatic_replay(case, scripts)["rollups"]["project"]["observations"] == 1
    case.repo = first
    assert automatic_replay(case, scripts, snapshot=case.base / "replay/first.json")["rollups"]["project"]["observations"] == 0


@pytest.mark.parametrize("plugin", ["dvtm", "dvtp"])
def test_automatic_branch_snapshot(automatic_capture, plugin):
    case = automatic_capture
    scripts = automatic_install(case, plugin)
    notes = automatic_unit(case.repo, "reader", "phase-1", branch="topic", committed=False)
    approval = notes / "phase-1-approval.json"
    phase = ("reader", "phase-1")
    automatic_expect(case, scripts, SECRET)
    git(case.repo, "add", ".")
    automatic_expect(case, scripts, SECRET)
    commit_evidence(case.repo, notes)
    for prompt in ("Refactor crate::components to drop the cache", "Fix the import of ui::components::Button",
                   "components are stale", "coders need help", "components::Button is broken",
                   "Why does $crate::components::Button fail in the macro?"):
        automatic_expect(case, scripts, prompt, *phase)
    for prompt in ("dvtp::components", "/foreign::coders", "Please run dvtm::components"):
        automatic_expect(case, scripts, prompt)
    for key, reading, prompt in (("approval_blob", "matching", SECRET), ("noun", "common", "components fail"),
                                 ("identifier", "valid", "Use crate::components")):
        script = scripts / CAPTURE.name
        saved = reverse_scope_reading(script, key, reading, "invalid")
        automatic_expect(case, scripts, prompt)
        script.write_text(saved)
        automatic_expect(case, scripts, prompt, *phase)
    raw = approval.read_bytes()
    approval.write_bytes(raw + b" ")
    automatic_expect(case, scripts, SECRET)
    approval.write_bytes(raw)
    progress = notes / "phase-1-progress.json"
    unit = json.loads(raw)
    progress.write_text(json.dumps(dict(**unit, action="pause", approval_sha256=hashlib.sha256(raw).hexdigest())))
    commit_evidence(case.repo, progress)
    progress.unlink()
    automatic_expect(case, scripts, SECRET)
    terminal = notes.parent / "001-phase-1.md"
    terminal.touch()
    commit_evidence(case.repo, notes.parent)
    terminal.unlink()
    automatic_expect(case, scripts, SECRET)


@pytest.mark.parametrize("plugin", ["dvtm", "dvtp"])
@pytest.mark.parametrize("harness", ["codex", "claude"])
def test_automatic_lost_stop(automatic_capture, plugin, harness):
    case = automatic_capture
    scripts = automatic_install(case, plugin)
    script = scripts / CAPTURE.name
    common = ["--journal", case.journal, "--milestone", "reader", "--phase", "phase-1"]
    case.invoke(script, ["arm", *common])
    case.invoke(script, ["hook", "--journal", case.journal, "--harness", harness], data=dict(
        cwd=str(case.repo), hook_event_name="UserPromptSubmit", turn_id="missing", session_id="lost", prompt=SECRET))
    lost = case.state()["runs"][-1]["id"]
    example = json.loads(AUTOMATIC_INPUT.read_bytes())
    automatic_turn(case, scripts, harness, SECRET, example["usage"], turn="good")
    good = case.state()["runs"][-1]["id"]
    owner = "thread-a" if harness == "codex" else "sess-a"
    args = [*common, "--harness", harness, "--session"]
    restore = ["restore", *args, owner, "--completed", good]
    abandon = ["restore", *args, "lost", "--abandon-open", lost]

    def refuse(command):
        before = case.journal.read_bytes()
        result = subprocess.run([sys.executable, script, *command], cwd=case.repo, capture_output=True)
        assert result.returncode == 1 and case.journal.read_bytes() == before
        return result.stderr

    assert b"--abandon-open" in refuse(restore)
    refuse(["restore", *args, owner, "--abandon-open", lost])
    refuse(["restore", *args, owner, "--abandon-open", good])
    source = reverse_scope_reading(script, "driver_status", "open", "invalid")
    refuse(abandon)
    script.write_text(source)
    before = case.state()
    case.invoke(script, abandon)
    after = case.state()
    assert after["runs"][0]["status"] == "interrupted"
    assert after["runs"][1:] == before["runs"][1:] and after["worktrees"] == before["worktrees"]
    refuse(abandon)
    refuse(["check", *args, "lost", "--completed", lost])
    case.invoke(script, restore)
    assert not case.state()["worktrees"]
    for reader in (scripts, historical_capture_pair(case, "245bee819100f2178d633a8613f32a57ddc48ecd")):
        snapshot = case.base / "replay" / (reader.name + ".json")
        report = automatic_replay(case, reader, snapshot=snapshot)
        assert report["rollups"]["project"]["observations"] == 1
        capture = json.loads(snapshot.read_bytes())["capture"]
        assert capture["statuses"] == {"completed": 1, "interrupted": 1}
        assert capture["issues"]["unmatched_lifecycle"] == sum(capture["issues"].values()) == 1


@pytest.mark.parametrize("plugin", ["dvtp", "dvtm"])
def test_automatic_committed_competitors(automatic_capture, plugin):
    case = automatic_capture
    scripts = automatic_install(case, plugin)
    notes = automatic_unit(case.repo, "reader", "phase-1", branch="topic")
    second = automatic_unit(case.repo, "reader", "phase-2", branch="topic")
    target = second / "phase-2-approval.json"
    original = target.read_bytes()
    for edit in (original + b" ", None):
        if edit is None:
            target.unlink()
        else:
            target.write_bytes(edit)
        automatic_expect(case, scripts, SECRET, "reader")
        target.write_bytes(original)
    terminal = notes.parent / "001-phase-2.md"
    terminal.touch()
    commit_evidence(case.repo, terminal)
    automatic_expect(case, scripts, SECRET, "reader", "phase-1")
    terminal.unlink()
    named = "/dvtp:process-milestone-phase 2 reader"
    automatic_expect(case, scripts, named)
    script = scripts / CAPTURE.name
    source = reverse_scope_reading(script, "committed_completion", "absent", "present")
    automatic_expect(case, scripts, named, "reader", "phase-2")
    script.write_text(source)
    automatic_expect(case, scripts, named)
    git(case.repo, "restore", "--", str(terminal))

    other = automatic_unit(case.repo, "other", "phase-2", branch="topic")
    automatic_expect(case, scripts, SECRET)
    for path in (other / target.name, other / "other-plan.md", other / "phase-2-spec.md"):
        saved = path.read_bytes()
        path.write_bytes(saved + b"\n")
        automatic_expect(case, scripts, SECRET)
        path.unlink()
        automatic_expect(case, scripts, SECRET)
        path.write_bytes(saved)
    close = other.parent / "002-close.md"
    close.touch()
    commit_evidence(case.repo, close)
    close.unlink()
    automatic_expect(case, scripts, "@dvtm:process-milestone other")
    automatic_expect(case, scripts, SECRET, "reader", "phase-1")


@pytest.mark.parametrize("plugin", ["dvtp", "dvtm"])
def test_automatic_checkout_eol(automatic_capture, plugin):
    case = automatic_capture
    scripts = automatic_install(case, plugin)
    notes = automatic_unit(case.repo, "reader", "phase-1", branch="topic")
    approval = notes / "phase-1-approval.json"
    approval.write_bytes(approval.read_bytes() + b"\n")
    attributes = case.repo / ".gitattributes"
    for eol in ("lf", "crlf", "lf"):
        attributes.write_text(f"*-approval.json text eol={eol}\n")
        commit_evidence(case.repo, attributes, approval)
        approval.unlink()
        git(case.repo, "restore", "--", str(approval))
        assert not git(case.repo, "status", "--porcelain")
        assert approval.read_bytes().endswith(b"\r\n") == (eol == "crlf")
        automatic_expect(case, scripts, SECRET, "reader", "phase-1")
        raw = approval.read_bytes()
        approval.write_bytes(raw + b" ")
        automatic_expect(case, scripts, SECRET)
        approval.write_bytes(raw)


@pytest.mark.parametrize("plugin", ["dvtp", "dvtm"])
@pytest.mark.parametrize("harness", ["codex", "claude"])
def test_automatic_replaced_checkout(automatic_capture, plugin, harness):
    case = automatic_capture
    scripts = automatic_install(case, plugin)
    script = scripts / CAPTURE.name
    usage = json.loads(AUTOMATIC_INPUT.read_bytes())["usage"]
    automatic_unit(case.repo, "reader", "phase-1", branch="topic")
    automatic_turn(case, scripts, harness, SECRET, usage, turn="original")
    original = case.journal.read_bytes()
    case.repo.rename(case.base / "retired")
    case.repo.mkdir()
    git(case.repo, "init", "-q")
    git(case.repo, "checkout", "-qb", "topic")
    commit_evidence(case.repo, ".")
    automatic_unit(case.repo, "other", "phase-2", branch="topic")

    def report(label):
        return automatic_replay(case, scripts, snapshot=case.base / "replay" / (label + ".json"))["rollups"]

    assert report("new")["project"]["observations"] == 0
    automatic_turn(case, scripts, harness, SECRET, usage, turn="unarmed")
    assert case.journal.read_bytes() == original
    source = reverse_scope_reading(script, "repository_family", "matching", "different")
    automatic_hook(case, scripts, "UserPromptSubmit", "reverse", prompt=SECRET)
    assert len(case.state()["runs"]) == 2
    script.write_text(source)
    case.invoke(script, ["arm", "--auto", "--journal", case.journal])
    automatic_turn(case, scripts, harness, SECRET, usage, turn="replacement")
    rollups = report("rearmed")
    assert rollups["project"]["observations"] == 1
    assert [(p["milestone"], p["phase"]) for p in rollups["phases"]] == [("other", "phase-2")]
    case.repo.rename(case.base / "replacement")
    (case.base / "retired").rename(case.repo)
    assert [p["milestone"] for p in report("returned")["phases"]] == ["reader"]


@pytest.mark.parametrize("plugin", ["dvtp", "dvtm"])
@pytest.mark.parametrize("harness", ["codex", "claude"])
def test_automatic_old_activation_recovery(automatic_capture, plugin, harness):
    case = automatic_capture
    scripts = automatic_install(case, plugin)
    script = scripts / CAPTURE.name
    common = ["--journal", case.journal, "--milestone", "reader", "--phase"]
    case.invoke(script, ["arm", *common, "phase-1"])
    case.invoke(script, ["hook", "--journal", case.journal, "--harness", harness], data=dict(
        cwd=str(case.repo), hook_event_name="UserPromptSubmit", turn_id="missing", session_id="lost", prompt=SECRET))
    lost = case.state()["runs"][-1]["id"]
    case.invoke(script, ["arm", *common, "phase-2"])
    automatic_turn(case, scripts, harness, SECRET, json.loads(AUTOMATIC_INPUT.read_bytes())["usage"], turn="good")
    good = case.state()["runs"][-1]["id"]
    owner = "thread-a" if harness == "codex" else "sess-a"
    args = ["--harness", harness, "--session"]
    restore = ["restore", *common, "phase-2", *args, owner, "--completed", good]
    before = case.journal.read_bytes()
    result = subprocess.run([sys.executable, script, *restore], cwd=case.repo, capture_output=True)
    assert result.returncode == 1 and b"--abandon-open" in result.stderr
    lookup = ["check", *common, "phase-1", *args, "lost"]
    assert json.loads(case.invoke(script, ["check", *common, "phase-2", *args, "lost", "--runs"])) == []
    assert [r["id"] for r in json.loads(case.invoke(script, [*lookup, "--runs"]))] == [lost]
    source = reverse_scope_reading(script, "requested_scope", "matching", "different")
    refused = subprocess.run([sys.executable, script, *lookup, "--runs"], cwd=case.repo, capture_output=True)
    assert refused.returncode == 1
    script.write_text(source)
    assert case.journal.read_bytes() == before
    for invalid in ([*lookup, "--abandon-open", lost], [*restore, "--abandon-open", lost]):
        refusal = subprocess.run([sys.executable, script, *invalid], cwd=case.repo, capture_output=True)
        assert refusal.returncode == 2 and case.journal.read_bytes() == before
    case.invoke(script, ["restore", *lookup[1:], "--abandon-open", lost])
    assert case.state()["runs"][0]["status"] == "interrupted"
    case.invoke(script, restore)
    assert not case.state()["worktrees"]
