"""Historical token-accounting contract through the standalone importer."""
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import pytest

import test_usage_capture as native
from test_usage_capture import delegation, launch_cli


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

    def test_versioned_current_writer_rows_retain_usage_and_replay(self):
        active = self.seed()
        lines = [json.loads(line) for line in active.read_text().splitlines()]
        lines[0]["payload"]["cli_version"] = "0.174.0"
        rows(active, *lines)
        claude_file = next(self.claude.glob("projects/*/*.jsonl"))
        claude_rows = [json.loads(line) for line in claude_file.read_text().splitlines()]
        for row in claude_rows:
            row["version"] = "2.1.335"
        rows(claude_file, *claude_rows)
        report = self.cli()
        self.assertEqual(report["coverage"]["issues"].get("unsupported_source", 0), 0)
        self.assertGreaterEqual(report["coverage"]["observations"], 2)
        saved = json.loads(self.snapshot.read_text())
        self.assertEqual({row["source_version"] for row in saved["observations"]},
                         {"0.174.0", "2.1.335"})
        completed = subprocess.run([sys.executable, str(SCRIPT), "report", "--snapshot", str(self.snapshot),
                                    "--sha256", report["snapshot_sha256"]], text=True, capture_output=True)
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(json.loads(completed.stdout)["totals"], report["totals"])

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

    def backfill_config(self, *, start="2026-12-06", end="2026-12-07"):
        config = self.base / "backfill.json"
        config.write_text(json.dumps({
            "start": start, "end": end,
            "snapshot": str(self.snapshot), "codex_root": str(self.codex),
        }))
        self.base.chmod(0o700)
        config.chmod(0o600)
        return config

    def backfill(self, config, expected=0):
        result = subprocess.run([sys.executable, str(SCRIPT), "backfill",
                                 "--repo", str(self.repo), "--config", str(config)],
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, expected, result.stderr)
        return json.loads(result.stdout) if expected == 0 else result.stderr

    def test_backfill_can_revise_snapshot_without_moving_configured_path(self):
        trace = self.seed()
        config = self.backfill_config()
        first = self.backfill(config)
        self.assertEqual(first, self.backfill(config))
        linked = self.base / "linked"
        git(self.repo, "worktree", "add", "--quiet", "--detach", str(linked))
        relative = Path(".planning/reviews/pr-1-r1/run.json")
        rows(linked / relative, {"reviewer": "claude", "state": "done"})
        linked_result = subprocess.run([sys.executable, str(SCRIPT), "backfill",
                                        "--repo", str(linked), "--config", str(config)],
                                       text=True, capture_output=True)
        self.assertEqual(linked_result.returncode, 0, linked_result.stderr)
        with_review = json.loads(linked_result.stdout)
        self.assertEqual(with_review["report"]["coverage"]["reviews"]["local_only"]
                         ["pull_request"]["claude"]["completed"], 1)
        self.assertEqual(first, self.backfill(config))

        with trace.open("a") as stream:
            stream.write(json.dumps(codex_usage(response="late-response")) + "\n")
        with_trace = self.backfill(config)
        self.assertEqual(with_trace["report"]["coverage"]["observations"], 2)
        self.assertEqual(with_trace, self.backfill(config))
        versions = (first, with_review, with_trace)
        self.assertEqual(len({version["snapshot"] for version in versions}), 3)
        for version in versions:
            saved = self.snapshot.parent / version["snapshot"]
            self.assertEqual(hashlib.sha256(saved.read_bytes()).hexdigest(),
                             version["report"]["snapshot_sha256"])

    def test_backfill_reuses_pair_after_out_of_window_trace_appends(self):
        codex = self.seed()
        config = self.backfill_config()
        settings = json.loads(config.read_text())
        settings["claude_root"] = str(self.claude)
        config.write_text(json.dumps(settings))
        before = self.backfill(config)
        self.assertEqual(before["report"]["coverage"]["observations"], 2)
        artifacts = {path.name: path.read_bytes() for path in self.snapshot.parent.iterdir()}

        claude, = self.claude.glob("projects/*/thread.jsonl")
        for trace, row in ((codex, codex_usage(response="outside")),
                           (claude, claude_message(self.repo, request="outside"))):
            row["timestamp"] = "2026-12-07T00:00:00Z"
            with trace.open("a") as stream:
                stream.write(json.dumps(row) + "\n")
            self.assertEqual(self.backfill(config), before)
        self.assertEqual({path.name: path.read_bytes() for path in self.snapshot.parent.iterdir()},
                         artifacts)

        with claude.open("a") as stream:
            stream.write(json.dumps(claude_message(self.repo, request="late-in-window")) + "\n")
        changed = self.backfill(config)
        self.assertEqual(changed["report"]["coverage"]["observations"], 3)
        self.assertNotEqual(changed["snapshot"], before["snapshot"])

    def test_backfill_supports_distinct_long_base_names_and_offline_replay(self):
        self.seed()
        limit = os.pathconf(self.base, "PC_NAME_MAX")
        ascii_name = "x" * (limit - len(".json")) + ".json"
        stem = "é" * ((limit - len("a.json")) // 2)
        saved = []
        for name in (ascii_name, stem + "a.json", stem + "b.json"):
            self.snapshot = self.snapshot.parent / name
            self.assertLessEqual(len(os.fsencode(self.snapshot.name)), limit)
            config = self.backfill_config()
            result = self.backfill(config)
            self.assertEqual(self.backfill(config), result)
            snapshot = self.snapshot.parent / result["snapshot"]
            receipt = self.snapshot.parent / result["digest_receipt"]
            for path in (snapshot, receipt):
                self.assertLessEqual(len(os.fsencode(path.name)), limit)
                self.assertEqual(path.stat().st_mode & 0o777, 0o600)
            saved.append((result, snapshot, receipt))
        self.assertEqual(len({snapshot for _, snapshot, _ in saved}), 3)
        shutil.rmtree(self.codex)
        for result, snapshot, receipt in saved:
            replay = subprocess.check_output([sys.executable, str(SCRIPT), "report",
                                              "--snapshot", str(snapshot),
                                              "--sha256", receipt.read_text().strip(), "--rollups"],
                                             text=True)
            self.assertEqual(json.loads(replay), result["report"])

    def test_backfill_refuses_future_end_and_accepts_current_utc_boundary(self):
        today = datetime.now(timezone.utc).date()
        yesterday = (today - timedelta(days=1)).isoformat()
        config = self.backfill_config(start=yesterday, end=(today + timedelta(days=1)).isoformat())
        self.assertIn("future UTC end date", self.backfill(config, expected=1))
        self.assertFalse(self.snapshot.parent.exists())
        config = self.backfill_config(start=yesterday, end=today.isoformat())
        result = self.backfill(config)
        self.assertEqual(result["report"]["end_utc"], today.isoformat())

    def test_backfill_persists_digest_and_refuses_to_replace_tampered_receipt(self):
        self.seed()
        config = self.backfill_config()
        result = self.backfill(config)
        receipts = list(self.snapshot.parent.glob("*.sha256"))
        self.assertEqual(len(receipts), 1)
        receipt, = receipts
        self.assertEqual(receipt.name, result["digest_receipt"])
        self.assertEqual(receipt.stat().st_mode & 0o777, 0o600)
        saved = self.snapshot.parent / result["snapshot"]
        self.assertEqual(receipt.read_text(), hashlib.sha256(saved.read_bytes()).hexdigest() + "\n")
        receipt.unlink()
        self.assertEqual(self.backfill(config), result)

        wrong = "0" * 64 + "\n"
        receipt.write_text(wrong)
        self.assertIn("digest receipt mismatch", self.backfill(config, expected=1))
        self.assertEqual(receipt.read_text(), wrong)

    def test_backfill_refuses_snapshot_tampered_before_replay(self):
        self.seed()
        command = runpy.run_path(str(SCRIPT))["main"]
        namespace = command.__globals__
        original = namespace["write_private"]

        def corrupt_after_write(path, snapshot):
            imported = original(path, snapshot)
            path.write_bytes(path.read_bytes() + b" ")
            return imported

        config = self.backfill_config()
        with mock.patch.dict(namespace, {"write_private": corrupt_after_write}), \
                mock.patch("sys.stdout") as stdout, mock.patch("sys.stderr") as stderr:
            self.assertEqual(command(["backfill", "--repo", str(self.repo), "--config", str(config)]), 1)
        stdout.buffer.write.assert_not_called()
        self.assertIn("snapshot digest mismatch", stderr.write.call_args_list[0].args[0])

    def test_unknown_model_alias_does_not_publish_raw_value(self):
        opaque = "private-account-token-sentinel"
        event = codex_usage()
        event["payload"]["model"] = opaque
        rows(self.codex / "sessions/2026/12/06/rollout-alias.jsonl",
             codex_header(self.repo), event)
        report = self.cli()
        self.assertNotIn(opaque, json.dumps(report))
        self.assertNotIn(opaque, self.snapshot.read_text())
        self.assertTrue(report["by_model"][0]["model"].startswith("alias-"))

    def test_subdirectory_scope_excludes_nested_repository(self):
        cwd = self.repo / "normal"
        cwd.mkdir()
        unrelated = self.repo / "foreign"
        unrelated.mkdir()
        git(unrelated, "init", "-q")
        base_folder = str(self.repo).replace("/", "-").replace(".", "-").replace("_", "-")
        rows(self.claude / "projects" / (base_folder + "-normal") / "session.jsonl",
             claude_message(cwd))
        rows(self.claude / "projects" / (base_folder + "-foreign") / "session.jsonl",
             claude_message(unrelated, request="foreign-caller", count=5000))
        rows(self.codex / "sessions/2026/12/06/rollout-foreign.jsonl",
             codex_header(unrelated), codex_usage("foreign-response"))
        report = self.cli()
        self.assertEqual(report["coverage"]["observations"], 1)
        self.assertEqual(report["totals"]["fresh_input"]["known"], 10)

    def test_claude_malformed_rows_keep_project_scope_outside_window(self):
        folder = re.sub(r"[^A-Za-z0-9-]", "-", str(self.repo))
        old = dict(claude_message(self.repo), timestamp="2026-12-05T22:12:00Z")
        trace = rows(self.claude / "projects" / folder / "thread.jsonl", old)
        with trace.open("a") as stream:
            stream.write("{truncated\n")
        report = self.cli()
        self.assertEqual(report["coverage"]["issues"].get("malformed_rows"), 1)
        self.assertEqual(report["coverage"]["observations"], 0)
        self.assertEqual(report["coverage"]["sources"]["claude"]["matched_files"], 0)
        self.assertEqual(report["totals"]["fresh_input"]["known"], 0)

    def test_claude_malformed_rows_follow_the_matching_file(self):
        sibling = self.base / "project-two"
        git(self.repo, "init", "-q", str(sibling))
        folder = re.sub(r"[^A-Za-z0-9-]", "-", str(sibling))
        trace = rows(self.claude / "projects" / folder / "other.jsonl", claude_message(sibling))
        config = self.backfill_config()
        config.write_text(json.dumps({**json.loads(config.read_text()), "claude_root": str(self.claude)}))
        before = self.cli()
        saved = self.backfill(config)
        self.assertEqual(before["coverage"]["sources"]["claude"]["matched_files"], 0)
        with trace.open("a") as stream:
            stream.write("{truncated\n")
        self.assertEqual(self.cli(), before)
        self.assertEqual(self.backfill(config), saved)

        # A later project row makes this a mixed transcript. Keep its diagnostic.
        with trace.open("a") as stream:
            stream.write(json.dumps(claude_message(self.repo, request="local", count=13)) + "\n")
        mixed = self.backfill(config)["report"]
        self.assertEqual(mixed["coverage"]["issues"]["malformed_rows"], 1)
        self.assertEqual(mixed["totals"]["fresh_input"]["known"], 13)

    def test_claude_import_scopes_each_assistant_row_in_a_shared_transcript(self):
        foreign = self.base / "other"
        git(self.repo, "init", "-q", str(foreign))
        folder = re.sub(r"[^A-Za-z0-9-]", "-", str(self.repo))
        rows(self.claude / "projects" / folder / "mixed.jsonl",
             claude_message(foreign, request="outside", count=5000),
             claude_message(self.repo, count=13))
        report = self.cli()
        self.assertEqual(report["coverage"]["observations"], 1)
        self.assertEqual(report["totals"]["fresh_input"]["known"], 13)

    def test_recognized_route_preserves_model_identifier(self):
        self.seed()
        folder = re.sub(r"[^A-Za-z0-9-]", "-", str(self.repo))
        event = claude_message(self.repo, request="routed-model")
        model = "us.anthropic.claude-sonnet-4-5-20250929-v1:0"
        event["message"]["model"] = model
        rows(self.claude / "projects" / folder / "routed.jsonl", event)
        self.assertIn(model, {row["model"] for row in self.cli()["by_model"]})

    def test_deleted_project_directory_is_visible_without_hiding_valid_rows(self):
        missing = self.repo / "removed"
        folder = str(self.repo).replace("/", "-").replace(".", "-").replace("_", "-")
        rows(self.claude / "projects" / (folder + "-removed") / "mixed.jsonl",
             claude_message(missing, request="removed"), claude_message(self.repo, count=13))
        rows(self.codex / "sessions/2026/12/06/rollout-removed.jsonl",
             codex_header(missing), codex_usage())
        report = self.cli()
        self.assertEqual(report["coverage"]["observations"], 1)
        self.assertEqual(report["totals"]["fresh_input"]["known"], 13)
        self.assertEqual(report["coverage"]["issues"]["unresolved_scope_rows"], 1)
        self.assertEqual(report["coverage"]["issues"]["unresolved_scope_files"], 1)

    def test_public_route_prefixes_keep_distinct_labels(self):
        first = codex_usage("o3")
        second = codex_usage("mini")
        first["payload"]["model"] = "openai/o3"
        second["payload"]["model"] = "codex-mini-latest"
        rows(self.codex / "sessions/2026/12/06/rollout-routed.jsonl",
             codex_header(self.repo), first, second)
        self.assertEqual({item["model"] for item in self.cli()["by_model"]},
                         {"openai/o3", "codex-mini-latest"})

    def test_unchanged_evidence_reuses_original_capture_date(self):
        self.seed()
        self.cli()
        original = json.loads(self.snapshot.read_bytes())
        original["capture_date"] = "2000-01-01"
        self.snapshot.write_bytes((json.dumps(original, indent=2, sort_keys=True) + "\n").encode())
        original_bytes = self.snapshot.read_bytes()
        replayed = self.cli()
        self.assertEqual(replayed["capture_date"], "2000-01-01")
        self.assertEqual(replayed["snapshot_sha256"], hashlib.sha256(original_bytes).hexdigest())
        self.assertEqual(self.snapshot.read_bytes(), original_bytes)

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


@pytest.mark.parametrize("driver_first", [True, False])
def test_delegated_exhaustive_detail_and_replay(delegation, driver_first):
    cli = delegation
    case = native.DELEGATION_CASES["full"]
    cli.authorize(case)
    link = dict(attempt="child", parent=cli.parent)
    cli.delegate(dict(link, event="start", at=native.START))
    child = dict(link, event="stop", at=native.STOP, trace=cli.trace("child", case["child"], history=True))
    driver = cli.trace("driver", case["driver"])
    if driver_first:
        cli.hook("Stop", native.STOP, driver)
    cli.delegate(child)
    if not driver_first:
        cli.hook("Stop", native.STOP, driver)
    close = dict(event="close", expected=[cli.parent, "child"], at=native.STOP,
                 summaries=[dict(covers=[cli.parent, "child"], input_tokens=150)])
    cli.delegate(close)
    sources = ("--journal", cli.driver, "--codex-root", cli.traces)
    report = cli.report(*sources)
    snapshot = cli.snapshot().read_bytes()
    cli.delegate(child)
    cli.delegate(close)
    assert cli.report(*sources) == report and cli.snapshot().read_bytes() == snapshot
    row = native.phase_coverage(report)
    assert (row["coverage"], row["measured"], row["attempts"], row["driver_measured"]) == ("complete", 2, 2, True)
    assert json.loads(cli.check("--completed", cli.parent).stdout)["observations"] == 1
    phase, = report["rollups"]["phases"]
    for totals in (report["totals"], phase["tokens"]):
        assert [totals[k]["known"] for k in ("inclusive_input", "fresh_input", "cache_read", "output")] == [150, 120, 30, 17]
    assert {r["role"]: r["tokens"]["inclusive_input"]["known"] for r in phase["by_role_model"]} == {
        "implementation": 100, "subagent": 50}


def test_delegated_partial_summary_and_detail(delegation):
    report = native.native_family(delegation, native.DELEGATION_CASES["partial"])
    coverage = native.phase_coverage(report)
    assert coverage["measured"] == 1 and coverage["gaps"]["missing"] >= 1
    assert not coverage["driver_measured"] and coverage["coverage"] == "partial"
    phase, = report["rollups"]["phases"]
    child, = phase["by_role_model"]
    for group in (report["rollups"]["project"], phase):
        assert group["tokens"]["inclusive_input"] == {"known": 150, "unknown_rows": 0}
        summary, = group["summaries"]
        assert (summary["bucket"], summary["total"], summary["non_additive_detail"]) == ("inclusive_input", 150, 40)
    within, = child["within_summaries"]
    assert child["role"] == "subagent" and within["non_additive_detail"] == 40
    assert report["totals"]["inclusive_input"]["known"] == 150
    assert [report["totals"][k]["known"] for k in ("fresh_input", "cache_read", "output")] == [30, 10, 5]


def test_delegated_disputed_overlap_keeps_disjoint_buckets(delegation):
    cli = delegation
    cli.authorize(native.DELEGATION_CASES["helper"])
    cli.delegate(dict(event="stop", parent=cli.parent, attempt="child", at=native.STOP,
                      trace=cli.trace("child", [40, 10, 5, 1])))
    cli.delegate(dict(event="close", at=native.STOP, expected=["child", "sibling"], summaries=[
        dict(covers=["child", "sibling"], input_tokens=150), dict(covers=["child"], input_tokens=40)]))
    report = cli.report()
    assert native.phase_coverage(report)["gaps"]["conflicting_summary"] >= 1
    for totals in (report["totals"], report["rollups"]["phases"][0]["tokens"]):
        assert totals["inclusive_input"]["known"] == 0 and totals["inclusive_input"]["unknown_rows"] > 0
        assert totals["output"] == {"known": 5, "unknown_rows": 0}
    assert all(s["basis"] == "disputed" and s["total"] is None for s in report["summaries"])


def cross_phase_report(cli, *, conflicting_binding, launches=False):
    for phase, name in [("phase-1", "first"), ("phase-2", "second")]:
        start, observed, stop = (native.START, native.OBSERVED, native.STOP) if name == "first" else (
            native.DAY + "T11:00:00+00:00", native.DAY + "T11:01:00+00:00", native.DAY + "T11:02:00+00:00")
        cli.authorize(native.DELEGATION_CASES["helper"], phase=phase, at=start)
        trace = Path(cli.trace(name, [40, 10, 5, 1], at=observed))
        if conflicting_binding and name == "second":
            trace.write_text(trace.read_text().replace("response-second", "response-first"))
        cli.delegate(dict(event="stop", attempt=name, parent=cli.parent, at=stop, trace=str(trace)))
        if launches:
            cli.authorize_launch(["codex-exec"], native=cli.delegated, activation=start, phase=phase)
            cli.close_launches([], at=stop)
    if not conflicting_binding:
        members = ["first", "second", "missing"]
        cli.delegate(dict(event="close", expected=members, at=stop,
                          summaries=[dict(covers=members, input_tokens=150)]))
    sources = ("--launch-journal", cli.launch_journal) if launches else ()
    report = cli.report(*sources)
    rollups = report["rollups"]
    assert {row["phase"] for row in rollups["phases"]} == {"phase-1", "phase-2"}
    return report


def test_delegated_cross_phase_evidence(delegation):
    report = cross_phase_report(delegation, conflicting_binding=True)
    rollups = report["rollups"]
    assert all(row["observations"] == 0 for row in rollups["phases"])
    assert report["coverage"]["issues"]["conflicting_binding"] >= 1
    assert all(row["measured"] == 0 and row["gaps"]["conflicting_binding"] for row in report["coverage"]["phases"])
    assert rollups["unassigned"]["observations"] == 1
    only, = rollups["unassigned"]["by_role_model"]
    assert only["role"] == "unknown" and only["tokens"]["inclusive_input"]["known"] == 40


def test_delegated_review_f3(delegation):
    rollups = cross_phase_report(delegation, conflicting_binding=False)["rollups"]
    assert all(row["tokens"]["inclusive_input"]["known"] == 0 for row in rollups["phases"])
    assert rollups["project"]["tokens"]["inclusive_input"]["known"] == 150
    assert rollups["project"]["summaries"][0]["non_additive_detail"] == 80
    assert all(row["tokens"]["output"]["known"] == 5 for row in rollups["phases"])
    assert rollups["milestones"][0]["tokens"]["inclusive_input"]["known"] == 0
    unassigned = rollups["unassigned"]
    assert unassigned["tokens"].get("inclusive_input", {}).get("known", 0) == 0
    assert not unassigned.get("summaries")


def test_delegated_independent_driver_source(delegation):
    cli = delegation
    result = native.native_family(cli, native.DELEGATION_CASES["full"])
    assert native.phase_coverage(result)["driver_measured"]
    helper_only = cli.report(snapshot=cli.snapshot().with_name("delegated-only.json"))
    row = native.phase_coverage(helper_only)
    assert row["coverage"] == "partial" and not row["driver_measured"]
    other = cli.driver.with_name("unbound.json")
    shutil.copy2(cli.driver, other)
    snapshot = cli.snapshot().with_name("refused.json")
    failure = cli.call(native.HISTORY, "import", "--repo", cli.repo, "--start", native.DAY, "--end", "2026-12-17",
                       "--journal", other, "--delegated-journal", cli.delegated, "--snapshot", snapshot, status=1)
    assert failure.stderr and not snapshot.exists()


def test_delegated_missing_cache_split_and_untrusted_summary(delegation):
    cli = delegation
    cli.authorize(native.DELEGATION_CASES["helper"])
    trace = Path(cli.trace("child", [40, None, 5, 0]))
    records = [json.loads(line) for line in trace.read_text().splitlines()]
    payload = records[-1]["payload"]
    del payload["usage"]["cached_input_tokens"]
    payload["summaries"] = [dict(covers=["child"], input_tokens=150)]
    trace.write_text("".join(json.dumps(record) + "\n" for record in records))
    cli.delegate(dict(event="stop", attempt="child", parent=cli.parent, at=native.STOP, trace=str(trace)))
    report = cli.report()
    assert not report["summaries"]
    assert native.phase_coverage(report)["gaps"]["unknown_counters"] == 1
    tokens = report["totals"]
    assert tokens["inclusive_input"] == {"known": 40, "unknown_rows": 0}
    assert tokens["fresh_input"] == tokens["cache_read"] == {"known": 0, "unknown_rows": 1}
    assert tokens["reasoning_output"] == {"known": 0, "unknown_rows": 0}


@pytest.mark.parametrize("model", [
    "gpt-4o", "gpt-4o-mini", "gpt-5-codex-mini", "gpt-5.1-codex-max", "o3-pro",
    "gpt-4.1-2025-04-14", "claude-3-5-sonnet-20241022", "claude-3-7-sonnet-20250219",
    "gpt-4o-private-customer", "claude-3-5-sonnet-private-customer",
])
def test_delegated_review_f2(delegation, model):
    cli = delegation
    claude = model.startswith("claude-")
    case = native.DELEGATION_CASES["claude" if claude else "helper"]
    cli.authorize(case)
    trace = Path(cli.trace("child", case["child"]))
    trace.write_text(trace.read_text().replace("claude-opus-4-8" if claude else "gpt-4.1-mini", model))
    cli.delegate(dict(event="stop", parent=cli.parent, attempt="child", at=native.STOP, trace=str(trace)))
    report = cli.report()
    phase, = report["rollups"]["phases"]
    for rows in (report["by_model"], phase["by_role_model"]):
        row, = rows
        if model.endswith("private-customer"):
            assert row["model_basis"] == "pseudonymous_alias" and re.fullmatch(r"alias-[0-9a-f]{24}", row["model"])
            assert model not in cli.delegated.read_text() + cli.snapshot().read_text() + json.dumps(report)
        else:
            assert row["model"] == model
            assert row["model_basis"] == ("transcript_model" if claude else "sampling_or_configured")


@pytest.mark.parametrize("amount", [100, 101], ids=["matching", "conflicting"])
def test_delegated_review_f4(delegation, amount):
    cli = delegation
    case = native.DELEGATION_CASES["full"]
    cli.authorize(case)
    trace = Path(cli.trace("driver", case["driver"]))
    with trace.open("a") as stream:
        stream.write(trace.read_text().splitlines(keepends=True)[-1])
    cli.hook("Stop", native.STOP, str(trace))
    driver = json.loads(cli.check("--completed", cli.parent).stdout)
    assert driver["observations"] == driver["trace_issues"]["duplicate_rows"] == 1
    cli.delegate(dict(event="close", at=native.STOP, expected=[cli.parent],
                      summaries=[dict(covers=[cli.parent], input_tokens=amount)]))
    report = cli.report("--journal", cli.driver)
    phase, = report["rollups"]["phases"]
    if amount == 100:
        assert not report["summaries"]
        model, = report["by_model"]
        role, = phase["by_role_model"]
        for tokens in (report["totals"], phase["tokens"], model["tokens"], role["tokens"]):
            assert tokens["inclusive_input"] == {"known": 100, "unknown_rows": 0}
    else:
        summary, = report["summaries"]
        assert summary["basis"] == "disputed" and summary["total"] is None
        assert report["totals"]["inclusive_input"] == {"known": 0, "unknown_rows": 1}


def test_delegated_review_f5(delegation):
    cli = delegation
    case = native.DELEGATION_CASES["helper"]
    cli.authorize(case)
    cli.delegate(dict(event="stop", parent=cli.parent, attempt="child", at=native.STOP,
                      trace=cli.trace("child", case["child"])))
    members = ["child", "missing"]
    cli.delegate(dict(event="close", expected=members, at=native.STOP,
                      summaries=[dict(covers=members, input_tokens=n) for n in (150, 160)]))
    report = cli.report()
    phase, = report["rollups"]["phases"]
    for group in (report["rollups"]["project"], phase):
        assert group["tokens"]["inclusive_input"] == {"known": 0, "unknown_rows": 1}
        summary, = group["summaries"]
        assert (summary["basis"], summary["total"], summary["non_additive_detail"]) == ("disputed", None, 40)
        assert group["tokens"]["output"] == {"known": 5, "unknown_rows": 0}
    stored, = json.loads(cli.snapshot().read_text())["summaries"]
    assert stored["bucket"] == "inclusive_input" and stored["amount"] is None and stored["basis"] == "disputed"



@pytest.mark.parametrize("variant, inclusive, output, gap", [
    ("full", 50, 8, None), ("reversed", 50, 8, None), ("truncated", 20, 3, "truncated"),
    ("uncertain", 50, 8, "uncertain_overlap"), ("dispute", 0, 8, "conflicting_summary"),
    ("partial", 150, 8, None), ("no-boundary", 20, 3, "uncertain_overlap"), ("cache", 20, 3, "invalid_usage"), ("reasoning", 20, 3, "invalid_usage"),
])
def test_delegated_launch_stream_reconciliation(launch_cli, variant, inclusive, output, gap):
    cli = launch_cli
    stream = native.LAUNCH_CASES["stream"]
    a, b = (native.stream_turn(name, amounts) for name, amounts in zip(("a", "b"), stream["turns"], strict=True))
    summary = dict(type="usage.summary", covers=["a", "b"], usage=native.stream_turn("sum", stream["summary"])["usage"])
    events = [a, b, summary]
    tail = b""
    if variant == "reversed":
        events = [b, a, summary]
    elif variant == "truncated":
        events, tail = [a, dict(type="turn.started", turn_id="b")], json.dumps(b).encode()
    elif variant == "no-boundary":
        for event in (a, b):
            del event["turn_id"], event["response_id"]
        events.pop()
    elif variant == "uncertain":
        del summary["covers"]
    elif variant == "dispute":
        summary["usage"] = {"input_tokens": 60}
        events.append(summary.copy())
    elif variant == "partial":
        a["usage"]["input_tokens"] = 40
        del b["usage"]["input_tokens"]
        summary["usage"] = {"input_tokens": 150}
    elif variant in ("cache", "reasoning"):
        b["usage"]["cached_input_tokens" if variant == "cache" else "reasoning_output_tokens"] = 999
        events.pop()
    native.stream_wire(cli, events, tail)
    cli.helper("stream")
    report = cli.launch_report()
    source, = report["coverage"]["launches"]
    assert source["attempts"] == source["measured"] == 1
    if gap:
        assert source["gaps"][gap] == 1
    else:
        assert not source["gaps"].keys() - {"unknown_counters"}
    phase, = report["rollups"]["phases"]
    for tokens in (phase["tokens"], report["totals"]):
        assert tokens["inclusive_input"]["known"] == inclusive
        assert tokens["output"] == {"known": output, "unknown_rows": 0}
    if variant == "dispute":
        assert report["totals"]["inclusive_input"]["unknown_rows"] == 1
        assert len([s for s in report["summaries"] if s["basis"] == "disputed"]) == 1
    elif variant == "partial":
        covered, = report["summaries"]
        assert (covered["total"], covered["non_additive_detail"]) == (150, 40)
    assert phase["observations"] == (1 if variant in ("truncated", "cache", "reasoning", "no-boundary") else 2)


@pytest.mark.parametrize("variant", [*native.LAUNCH_CASES["collision"]["variants"], "turn_only", "ordinal_only"])
def test_delegated_launch_history_collision(launch_cli, variant):
    cli = launch_cli
    case = native.LAUNCH_CASES["collision"]
    turn = native.stream_turn("shared", case["helper"])
    if variant in ("turn_only", "ordinal_only"):
        del turn["response_id"]
    if variant == "ordinal_only":
        del turn["turn_id"]
    native.stream_wire(cli, [turn], session="shared")
    cli.helper("first")
    trace = Path(cli.trace("shared", case["history"], history=True))
    history = [json.loads(line) for line in trace.read_text().splitlines()]
    if variant == "different_amount":
        history[-1]["payload"]["usage"]["input_tokens"] += 1
    elif variant == "distinct_call":
        history[-1]["payload"]["response_id"] = "another-proven-call"
    elif variant == "different_phase":
        cli.authorize_launch(["codex-exec"], phase="phase-3", activation=native.STOP)
        cli.helper("other-binding", clock=native.STOP)
    rows(trace, *history)
    report = cli.launch_report("--codex-root", cli.traces)
    if variant in ("turn_only", "ordinal_only"):
        assert report["totals"]["inclusive_input"] == {"known": 50, "unknown_rows": 1}
        source, = report["coverage"]["launches"]
        assert source["gaps"]["uncertain_overlap"] == 1
        return
    if variant == "distinct_call":
        assert report["totals"]["inclusive_input"] == {"known": 100, "unknown_rows": 0}
    expected = {"same": 1, "different_amount": 0, "different_phase": 1, "distinct_call": 2}[variant]
    assert report["coverage"]["observations"] == expected
    assert report["totals"].get("inclusive_input", {}).get("known", 0) == 50 * expected
    assert report["totals"]["output"]["known"] == 8 * expected
    if variant == "different_amount":
        assert report["coverage"]["issues"]["conflicting_identity"] == 1
    elif variant == "different_phase":
        assert report["coverage"]["issues"]["conflicting_binding"] == 1
        assert report["rollups"]["unassigned"]["tokens"]["output"]["known"] == 8
        assert all(p["measured"] == 0 for p in report["coverage"]["phases"])


def test_delegated_launch_response_proof_binding(launch_cli):
    cli = launch_cli
    confirmed = native.stream_turn("confirmed", native.LAUNCH_CASES["collision"]["helper"])
    local = native.stream_turn("local", native.LAUNCH_CASES["collision"]["helper"])
    del local["response_id"]
    native.stream_wire(cli, [confirmed, local])
    cli.helper("two-turns")
    report = cli.launch_report()
    assert report["totals"]["inclusive_input"] == {"known": 100, "unknown_rows": 0}
    state = json.loads(cli.launch_journal.read_bytes())
    first, second = state["attempts"][0]["observations"]
    proof = first["response_proof"]
    assert "response_proof" not in second
    assert proof not in cli.snapshot().read_text() and proof not in json.dumps(report)
    second["response_proof"] = proof
    cli.launch_journal.write_text(json.dumps(state))
    destination = cli.snapshot().with_name("invalid-proof.json")
    cli.call(native.HISTORY, "import", "--repo", cli.repo, "--start", native.DAY, "--end", "2026-12-17",
             "--launch-journal", cli.launch_journal, "--snapshot", destination, status=1)
    assert not destination.exists()


def test_delegated_launch_cross_phase_summary(delegation):
    result = cross_phase_report(delegation, conflicting_binding=False, launches=True)
    assert result["schema_version"] == 3
    rollups = result["rollups"]
    assert rollups["project"]["tokens"]["inclusive_input"] == {"known": 150, "unknown_rows": 0}
    assert rollups["project"]["summaries"][0]["non_additive_detail"] == 80
    assert all(group["tokens"]["inclusive_input"]["known"] == 0
               for group in rollups["milestones"] + rollups["phases"])
    assert [group["tokens"]["output"]["known"] for group in rollups["phases"]] == [5, 5]


@pytest.mark.parametrize("observed_output", [None, 0])
def test_delegated_launch_mixed_providers(launch_cli, observed_output):
    from test_review_tool import configure_launch_client, launch_review

    cli = launch_cli
    case = native.LAUNCH_CASES["mixed"]
    cli.authorize({"id": "mixed", "driver": case["driver"]}, phase="phase-2")
    cli.hook("Stop", native.STOP, cli.trace("driver", case["driver"]))
    original = cli.driver.read_bytes()
    cli.authorize_launch(["review-claude"], parent=cli.parent, driver=cli.driver)
    configure_launch_client(cli, claude={"claude-opus-4-8": dict(case["claude"], outputTokens=observed_output)})
    launch_review(cli, "process-phase", "claude", "mixed", "--launch-scope", cli.launch_scope, "--attempt", "review")
    report = cli.launch_report("--journal", cli.driver)
    rollups = report["rollups"]
    for totals in [report["totals"], *(r["tokens"] for r in [rollups["project"], *rollups["milestones"], *rollups["phases"]])]:
        assert "inclusive_input" not in totals
        assert [totals[k]["known"] for k in ("fresh_input", "cache_read", "cache_write")] == [88, 23, 2]
        assert totals["output"] == {"known": 12, "unknown_rows": int(observed_output is None)}
    models = {r["provider"]: r for r in report["by_model"]}
    assert models["openai"]["tokens"]["inclusive_input"] == {"known": 100, "unknown_rows": 0}
    assert "inclusive_input" not in models["anthropic"]["tokens"]
    assert cli.driver.read_bytes() == original


def test_delegated_launch_ambiguous_interval(launch_cli):
    from test_review_tool import launch_review

    cli = launch_cli
    cli.authorize_launch(["review-claude"])
    launch_review(cli, "process-phase", "claude", "round", "--launch-scope", cli.launch_scope, "--attempt", "review")
    directory = cli.traces / "projects" / re.sub(r"[^A-Za-z0-9-]", "-", str(cli.repo))
    nearby = dict(claude_message(cli.repo), timestamp=native.OBSERVED, sessionId="session-1")
    separate = dict(claude_message(cli.repo, "disjoint", 7), timestamp=native.OBSERVED, sessionId="other")
    rows(directory / "calls.jsonl", nearby, separate)
    result = cli.launch_report("--claude-root", cli.traces)
    assert result["totals"]["fresh_input"] == {"known": 7, "unknown_rows": 1}
    for scope in (result["rollups"]["project"], *result["rollups"]["phases"]):
        assert scope["observed_input"] == sum(scope["tokens"][k]["known"]
                                              for k in ("fresh_input", "cache_read", "cache_write"))
    source, = result["coverage"]["launches"]
    assert source["gaps"]["uncertain_overlap"] == 1


def test_delegated_launch_unknown_and_closed_inventory(launch_cli):
    cli = launch_cli
    cli.authorize({"id": "measured", "driver": True}, phase="phase-2")
    cli.hook("Stop", native.STOP, cli.trace("driver", [100, 20, 12, 4]))
    cli.authorize_launch(["codex-exec", "review-agy"], driver=cli.driver, parent=cli.parent)
    turn = native.stream_turn("zero", [0, 0, 0, 0])
    turn["usage"]["cache_write_input_tokens"] = 0
    native.stream_wire(cli, [turn])
    cli.helper("zero")
    for closed in (False, True):
        if closed:
            cli.close_launches(["zero"])
        snapshot = cli.snapshot().with_name("closed.json" if closed else "open.json")
        report = cli.launch_report("--journal", cli.driver, snapshot=snapshot)
        phase, = report["coverage"]["phases"]
        assert (phase["attempts"], phase["measured"], phase["coverage"], phase["gaps"]) == (
            2, 2, "complete" if closed else "unknown", {})
        sources = {r["source"]: r for r in report["coverage"]["launches"]}
        assert sources["review-agy"]["attempts"] == 0 and sources["review-agy"]["inventory_closed"] is closed
        attempt, = json.loads(snapshot.read_bytes())["launch_attempts"]
        assert set(attempt["tokens"].values()) == {0}


@pytest.mark.parametrize("events,gap", [([], "missing"), ([{"type": "future.adapter"}], "unsupported")])
def test_delegated_launch_missing_measurement(launch_cli, events, gap):
    cli = launch_cli
    wire = b"".join(json.dumps(event).encode() + b"\n" for event in events)
    (cli.bin / "stdout.bin").write_bytes(wire)
    cli.helper("no-counters")
    result = cli.launch_report()
    phase, = result["coverage"]["phases"]
    assert (phase["attempts"], phase["measured"], phase["coverage"], phase["gaps"]) == (1, 0, "partial", {gap: 1})
    attempt, = json.loads(cli.snapshot().read_bytes())["launch_attempts"]
    assert attempt["status"] == "completed" and attempt["tokens"] is None
