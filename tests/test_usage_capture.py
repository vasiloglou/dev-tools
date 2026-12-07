"""Opt-in capture through actual hook and review command entry points."""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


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

    def hook(self, harness, event, *, repository=None, session="thread-a", turn="turn-a", path=None):
        return self.invoke(CAPTURE, ["hook", "--harness", harness, "--journal", self.journal,
                                     "--trace-root", self.traces], data={
            "hook_event_name": event, "cwd": str(repository or self.repo), "session_id": session,
            "turn_id": turn if harness == "codex" else None,
            "transcript_path": str(path) if path else None, "prompt": SECRET,
        })

    def state(self):
        return json.loads(self.journal.read_bytes())

    def codex_trace(self, turn, identity, count):
        path = self.traces / f"{turn}.jsonl"
        events = [
            {"timestamp": event_time(), "type": "session_meta", "payload": {
                "cwd": str(self.repo), "id": "thread-a", "cli_version": "0.174.0-alpha.17",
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

    def test_phase_crossing_capture_deduplicates_historical_rows(self):
        self.arm("phase-1")
        self.hook("codex", "UserPromptSubmit")
        first = self.codex_trace("turn-a", "response-a", 40)
        self.arm("phase-2", role="verification")
        self.hook("codex", "Stop", path=first)
        self.hook("codex", "UserPromptSubmit", turn="turn-b")
        second = self.codex_trace("turn-b", "response-b", 60)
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
        report = json.loads(self.invoke(HISTORY, ["import", "--repo", self.repo,
                            "--start", day.isoformat(), "--end", (day + timedelta(days=1)).isoformat(),
                            "--snapshot", self.base/"private-replay"/"observations.json",
                            "--codex-root", self.traces, "--journal", self.journal]))
        self.assertEqual(report["coverage"]["observations"], 2)
        self.assertEqual(report["totals"]["fresh_input"]["known"], 80)
        self.assertEqual(report["coverage"]["assigned_by_phase"], {"phase-1": 1, "phase-2": 1})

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
    print(json.dumps({"type": "result", "subtype": "success", "session_id": "claude-review",
                      "result": text, "modelUsage": {"claude-opus-5-5": {
                          "inputTokens": 7, "outputTokens": 6,
                          "cacheReadInputTokens": 2, "cacheCreationInputTokens": 1,
                      }}}))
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
        rows = {run["harness"]:run for run in self.state()["runs"]}
        self.assertEqual(rows["codex"]["observations"][0]["tokens"]["fresh_input"], 8)
        self.assertEqual(rows["claude"]["observations"][0]["tokens"]["fresh_input"], 7)
        self.assertEqual({row["role"] for row in rows.values()}, {"review"})
