"""Historical token-accounting contract through the standalone importer."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "skills/coders/scripts/usage_accounting.py"
STAMP = "2026-12-06T22:12:00Z"
SECRET = "fixture prompt content must never persist"


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def rows(path, *events):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("".join(json.dumps(event) + "\n" for event in events))
    return path


def codex_header(repo):
    return {"timestamp": STAMP, "type": "session_meta", "payload": {
        "cwd": str(repo), "id": "thread-1", "cli_version": "0.174.0-alpha.17",
        "model_provider": "openai",
    }}


def codex_usage(response="response-1", count=100):
    return {"timestamp": STAMP, "type": "token_usage_record", "payload": {
        "thread_id": "thread-1", "response_id": response, "turn_id": "turn-1",
        "model": "example-codex", "usage": {
            "input_tokens": count, "cached_input_tokens": 40, "cache_write_input_tokens": 0,
            "output_tokens": 10, "reasoning_output_tokens": 5,
        },
        "thread_token_usage": {"input_tokens": 10000}, "unretained": SECRET,
    }}


def claude_message(repo, request="request-a", count=10):
    return {"timestamp": STAMP, "type": "assistant", "version": "2.1.334",
            "cwd": str(repo), "sessionId": "claude-session", "requestId": request,
            "message": {"id": request + "-message", "model": "example-claude",
                        "usage": {"input_tokens": count, "cache_read_input_tokens": 20,
                                  "cache_creation_input_tokens": 3, "output_tokens": 99},
                        "content": SECRET}}


class HistoricalUsageTest(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory()
        self.addCleanup(self.scratch.cleanup)
        self.base = Path(self.scratch.name).resolve()
        self.repo = self.base / "project"
        self.repo.mkdir()
        git(self.repo, "init", "-q")
        git(self.repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "-q", "--allow-empty", "-m", "shared fixture baseline")
        self.codex = self.base / "codex"
        self.claude = self.base / "claude"
        self.snapshot = self.base / "private" / "holdout.json"

    def cli(self, *, repo=None, snapshot=None, extra=()):
        result = subprocess.run([sys.executable, str(SCRIPT), "import",
                                 "--repo", str(repo or self.repo),
                                 "--start", "2026-12-06", "--end", "2026-12-07",
                                 "--codex-root", str(self.codex),
                                 "--claude-root", str(self.claude),
                                 "--snapshot", str(snapshot or self.snapshot), *extra],
                                text=True, capture_output=True, check=False)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def seed(self):
        active = rows(self.codex / "sessions/2026/12/06/rollout-a.jsonl",
                      codex_header(self.repo), codex_usage(),
                      {"timestamp": STAMP, "type": "event_msg", "payload": {
                          "type": "token_count", "info": {"total_token_usage": {"input_tokens": 10000}}}})
        archived = self.codex / "archived_sessions" / "rollout-a.jsonl"
        archived.parent.mkdir()
        shutil.copyfile(active, archived)
        folder = re.sub(r"[^A-Za-z0-9-]", "-", str(self.repo))
        raw = claude_message(self.repo)
        rows(self.claude / "projects" / folder / "thread.jsonl", raw, raw)
        return active

    def test_disjoint_totals_duplicates_and_idempotent_private_replay(self):
        self.seed()
        report = self.cli()
        first = self.snapshot.read_bytes()
        self.assertEqual(self.cli(), report)
        self.assertEqual(self.snapshot.read_bytes(), first)
        self.assertEqual(report["snapshot_sha256"], hashlib.sha256(first).hexdigest())
        amounts = report["totals"]
        self.assertEqual(amounts["fresh_input"], {"known": 70, "unknown_rows": 0})
        self.assertEqual(amounts["cache_read"], {"known": 60, "unknown_rows": 0})
        self.assertEqual(amounts["cache_write"], {"known": 3, "unknown_rows": 0})
        self.assertEqual(amounts["output"], {"known": 10, "unknown_rows": 1})
        self.assertEqual(amounts["reasoning_output"], {"known": 5, "unknown_rows": 1})
        self.assertEqual(report["coverage"]["observations"], 2)
        self.assertNotIn(SECRET, first.decode())
        self.assertNotIn(str(self.repo), first.decode())
        self.assertNotIn("response-1", first.decode())
        self.assertNotIn(SECRET, json.dumps(report))
        self.assertEqual(self.snapshot.stat().st_mode & 0o777, 0o600)

    def test_conflicts_uncaptured_and_unrelated_work(self):
        self.seed()
        rows(self.codex / "sessions/2026/12/06/rollout-conflict.jsonl",
             codex_header(self.repo), codex_usage(count=101))
        rows(self.codex / "sessions/2026/12/06/rollout-unrelated.jsonl",
             codex_header(self.base / "unrelated"), codex_usage("foreign-response"))
        rows(self.codex / "sessions/2026/12/06/rollout-unknown.jsonl",
             {"timestamp": STAMP, "type": "session_meta",
              "payload": {"cwd": str(self.repo), "id":"other", "cli_version": "9.0.0"}},
             codex_usage("unsupported-response"))
        report = self.cli()
        self.assertEqual(report["coverage"]["observations"], 1)
        self.assertEqual(report["coverage"]["issues"]["conflicting_identity"], 1)
        self.assertEqual(report["coverage"]["issues"]["unsupported_source"], 1)
        self.assertEqual(report["totals"]["fresh_input"], {"known": 10, "unknown_rows": 0})

    def test_historical_mapping_and_unrelated_checkout(self):
        active = self.seed()
        fresh = self.base / "fresh"
        git(self.base, "clone", "-q", str(self.repo), str(fresh))
        without = self.cli(repo=fresh, snapshot=self.base/"none"/"nothing.json")
        self.assertEqual(without["coverage"]["observations"], 0)
        mapping = self.base / "mapping.json"
        mapping.write_text(json.dumps([{"cwd": str(self.repo), "commit": git(self.repo, "rev-parse", "HEAD"),
                                        "sha256": hashlib.sha256(active.read_bytes()).hexdigest()}]))
        mapped = self.cli(repo=fresh, snapshot=self.base/"mapped"/"replay.json",
                          extra=("--historical-map", str(mapping)))
        self.assertEqual(mapped["totals"]["fresh_input"], {"known": 60, "unknown_rows": 0})
        self.assertEqual(mapped["coverage"]["observations"], 1)

    def test_review_inventory_tracks_both_locations_and_origin(self):
        relative = Path(".planning/milestones/fixture/notes/reviews/phase-1-r1/run.json")
        rows(self.repo / relative, {"reviewer": "codex", "state": "done", "argv": ["codex", "--ephemeral"]})
        git(self.repo, "add", str(relative))
        git(self.repo, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
            "commit", "-qm", "review fixture")
        rows(self.repo / ".planning/reviews/pr-33-r1/run.json",
             {"reviewer": "claude", "state": "failed", "argv": ["claude"]})
        inventory = self.cli()["coverage"]["reviews"]
        self.assertEqual(inventory["tracked"]["milestone"]["codex"]["completed"], 1)
        self.assertEqual(inventory["tracked"]["milestone"]["codex"]["ephemeral"], 1)
        self.assertEqual(inventory["local_only"]["pull_request"]["claude"]["failed"], 1)
        self.assertEqual(inventory["usage_join_status"], "not_attempted")
