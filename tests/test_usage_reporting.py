"""Verify replay, independently calculated price scenarios and installed scripts."""

from hashlib import sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import pytest

import test_usage_capture as native
from test_usage_capture import delegation, launch_cli


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/coders/scripts/usage_accounting.py"
RATES = ROOT / "examples/token-accounting-api-rates.json"


def canonical(obj):
    return (json.dumps(obj, indent=2, sort_keys=True) + "\n").encode()


def event(label, provider, model, *, milestone="accounting", phase="phase-1", basis="reported",
          tier="standard_short", ttl=None, tokens=(100, 40, 10, 20, 5)):
    return {
        "id": sha256(label.encode()).hexdigest(), "session": None,
        "source_version": "0.174.0-alpha.17" if provider == "openai" else "2.1.334", "timestamp": "2026-12-06T12:00:00+00:00",
        "harness": "codex" if provider == "openai" else "claude",
        "provider": provider, "model": model, "model_basis": basis, "tier": tier, "cache_write_ttl": ttl,
        "milestone": milestone, "phase": phase, "role": "implementation",
        "scope": "phase" if phase else "milestone" if milestone else "project", "scope_basis": "explicit_binding",
        "usage_basis": "observed",
        "tokens": dict(zip(("fresh_input","cache_read","cache_write","output","reasoning_output"), tokens)),
    }


class UsageReportTest(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.base = Path(self.directory.name)
        self.snapshot = self.base / "snapshot.json"
        self.observations = [
            event("openai", "openai", "gpt-6.2-sol", ttl="30m"),
            event("anthropic", "anthropic", "claude-opus-4-8", phase="phase-2", ttl="5m",
                  tokens=(50,40,10,10,3)),
            event("unknown-ttl", "anthropic", "claude-opus-4-8", phase=None, milestone=None,
                  tokens=(1,2,3,4,None)),
            event("unknown-tier", "openai", "gpt-6.2-sol", milestone="other", tier=None, ttl="30m",
                  tokens=(7,2,0,11,1)),
            event("declared", "openai", "gpt-6.2-sol", basis="declared", ttl="30m",
                  tokens=(5,0,0,3,1)),
            event("missing-rate", "openai", "gpt-6.2-terra", ttl="30m", tokens=(3,0,0,2,1)),
            event("unknown-output", "anthropic", "claude-opus-4-8", ttl="5m",
                  tokens=(2,0,0,None,None)),
        ]
        self.data = {"schema_version":1, "start_utc":"2026-12-06", "end_utc":"2026-12-07",
                     "capture_date":"2026-12-07", "sources":{}, "observations":self.observations,
                     "issues":{}, "reviews":{"usage_join_status":"not_attempted"}}
        self.write()

    def write(self):
        self.snapshot.write_bytes(canonical(self.data))
        self.snapshot.chmod(0o600)

    def call(self, *args, script=SCRIPT):
        return subprocess.run([sys.executable,str(script),"report","--snapshot",str(self.snapshot),
                               *map(str,args)], cwd=self.base, capture_output=True, text=True)

    def test_api_equivalent_arithmetic_and_coverage(self):
        outcome = self.call("--rollups","--prices",RATES)
        self.assertEqual(outcome.returncode,0,outcome.stderr)
        report=json.loads(outcome.stdout)
        amounts=report["pricing"]
        self.assertEqual(amounts["estimated_usd"],"0.0010115")
        self.assertEqual(amounts["by_provider"],{"anthropic":"0.0005825","openai":"0.000429"})
        self.assertEqual(amounts["priced_observations"],2)
        self.assertEqual(amounts["unpriced"],{"missing_cache_write_ttl":1,"missing_rate":1,
                                            "missing_tier":1,"unknown_tokens":1,"unmeasured_model":1})
        self.assertEqual(report["totals"]["fresh_input"],{"known":168,"unknown_rows":0})
        self.assertEqual(report["totals"]["output"],{"known":50,"unknown_rows":1})
        rollups=report["rollups"]
        self.assertEqual(rollups["project"]["observations"],7)
        self.assertEqual(rollups["unassigned"]["observations"],1)
        self.assertEqual([(row["milestone"],row["phase"],row["observations"]) for row in rollups["phases"]],
                         [("accounting","phase-1",4),("accounting","phase-2",1),("other","phase-1",1)])

    def test_identical_replay_from_both_installed_copies(self):
        expected=sha256(self.snapshot.read_bytes()).hexdigest()
        reference=self.call("--sha256",expected)
        self.assertEqual(reference.returncode,0,reference.stderr)
        for plugin in ("dvtm","dvtp"):
            installed = self.base / plugin / "skills/coders/scripts"
            installed.mkdir(parents=True)
            copy = installed / SCRIPT.name
            shutil.copyfile(ROOT / "plugins" / plugin / "skills/coders/scripts" / SCRIPT.name, copy)
            output=self.call("--sha256",expected,script=copy)
            self.assertEqual(output.returncode,0,output.stderr)
            self.assertEqual(output.stdout,reference.stdout)
        self.assertEqual(self.call("--sha256","0"*64).returncode,1)

    def test_desktop_counts_partial_driver_and_helpers(self):
        run, child = "a" * 64, "b" * 64

        def bound(label, role, *, session=None, provider="openai", **kwargs):
            model = "gpt-6.2-sol" if provider == "openai" else "claude-opus-4-8"
            row = event(label, provider, model, tokens=(3, 2, 1, 4, 3), **kwargs)
            return dict(row, role=role, run="d" * 64 if role == "review" else run, session=session)

        driver = bound("driver", "implementation")
        driver["tokens"]["cache_write"] = None
        driver["usage_basis"] = "partial"
        self.observations[:] = [
            driver, bound("driver-again", "implementation"),
            bound("review", "review"), bound("review-again", "review"),
            bound("child", "subagent", session=child), bound("child-again", "subagent", session=child),
            bound("second-child", "subagent", session="c" * 64),
            bound("other-harness", "subagent", session=child, provider="anthropic"),
            bound("other-review-harness", "review", provider="anthropic"),
            dict(bound("unbound-child", "subagent", session="f" * 64), run=None),
            dict(bound("unbound-review", "review"), scope_basis="worktree", run="1" * 64),
            dict(bound("unbound-driver", "implementation"), scope_basis="worktree"),
            bound("unidentified-child", "subagent"), dict(bound("no-run", "review"), run=None),
            dict(bound("legacy", "implementation"), run=None),
            dict(bound("other-phase", "review", phase="phase-2"), run="e" * 64),
        ]
        history = bound("history", "implementation", milestone=None, phase=None)
        self.observations.append(dict(history, scope_basis="historical_file", run=None))
        self.write()
        outcome = self.call("--rollups")
        self.assertEqual(outcome.returncode, 0, outcome.stderr)
        scopes = json.loads(outcome.stdout)["rollups"]
        phase, other = scopes["phases"]
        self.assertEqual((phase["phase"], other["phase"]), ("phase-1", "phase-2"))
        self.assertEqual(phase["tokens"]["cache_write"], {"known": 14, "unknown_rows": 1})
        self.assertEqual(phase["tokens"]["output"], {"known": 60, "unknown_rows": 0})
        for scope, inputs, helpers, drivers, coverage in (
            (phase, 89, 5, 2, "partial"), (other, 6, 1, 0, "partial"),
            (scopes["project"], 101, 6, 2, "partial"),
            (scopes["milestones"][0], 95, 6, 2, "partial"),
            (scopes["unassigned"], 6, 0, 0, "partial"),
            (scopes["milestones"][0]["unassigned_phase"], 0, 0, 0, "unavailable"),
        ):
            with self.subTest(inputs=inputs, coverage=coverage):
                self.assertIs(type(scope["observed_input"]), int)
                self.assertEqual((scope["observed_input"], scope["observed_helpers"],
                                  scope["driver_observations"]), (inputs, helpers, drivers))
                self.assertEqual((scope["coverage"], scope["driver"]), (coverage, "unverified"))
                self.assertIsNone(scope["phase_total"])

    def test_desktop_counts_history_only(self):
        history = event("legacy", "openai", "gpt-6.2-sol", milestone=None, phase=None)
        self.observations[:] = [dict(history, role="unknown", scope_basis="worktree")]
        self.write()
        outcome = self.call("--rollups")
        self.assertEqual(outcome.returncode, 0, outcome.stderr)
        scopes = json.loads(outcome.stdout)["rollups"]
        self.assertEqual((scopes["milestones"], scopes["phases"]), ([], []))
        self.assertEqual(scopes["project"], scopes["unassigned"])
        scope = scopes["unassigned"]
        self.assertEqual((scope["observed_input"], scope["observed_helpers"]), (150, 0))
        self.assertEqual((scope["coverage"], scope["driver"], scope["driver_observations"]),
                         ("partial", "unverified", 0))
        self.assertIsNone(scope["phase_total"])

    def test_milestone_only_rollup_and_no_price(self):
        self.observations[:] = [
            event("milestone", "openai", "gpt-6.2-sol", phase=None, tier=None),
        ]
        self.write()
        outcome = self.call("--rollups", "--prices", RATES)
        self.assertEqual(outcome.returncode, 0, outcome.stderr)
        report = json.loads(outcome.stdout)
        self.assertIsNone(report["pricing"]["estimated_usd"])
        self.assertEqual(report["coverage"]["unassigned_phase"], 1)
        rollups = report["rollups"]
        self.assertEqual(rollups["milestones"][0]["unassigned_phase"]["observations"], 1)
        self.assertEqual(rollups["unassigned"]["observations"], 0)
        self.assertEqual(rollups["phases"], [])

    def test_replay_timestamp_and_equivalent_cache_duration(self):
        row = event("claude", "anthropic", "claude-opus-4-8", ttl="60m")
        row["timestamp"] = "2026-12-06T12:00:00Z"
        self.observations[:] = [row]
        self.write()
        outcome = self.call("--prices", RATES)
        self.assertEqual(outcome.returncode, 0, outcome.stderr)
        pricing = json.loads(outcome.stdout)["pricing"]
        self.assertEqual(pricing["estimated_usd"], "0.00112")
        row["cache_write_ttl"] = "10m"
        self.write()
        outcome = self.call("--prices", RATES)
        self.assertEqual(json.loads(outcome.stdout)["pricing"]["unpriced"],
                         {"missing_cache_write_rate": 1})

    def test_wrong_provider_and_scope_bindings(self):
        self.observations[:] = [event("wrong-provider", "anthropic", "gpt-6.2-sol", ttl="5m")]
        self.write()
        outcome = self.call("--prices", RATES)
        self.assertEqual(outcome.returncode, 0, outcome.stderr)
        pricing = json.loads(outcome.stdout)["pricing"]
        self.assertEqual(pricing["unpriced"], {"unmeasured_model": 1})
        self.assertEqual(pricing["unpriced_tokens"]["fresh_input"]["known"], 100)
        self.observations[0]["scope"] = "project"
        self.write()
        self.assertEqual(self.call().returncode, 1)

    def test_pending_capture_statuses_replay(self):
        self.data["capture"] = {"statuses": {"open": 1, "superseded": 1},
                                "unavailable": 2, "issues": {"ambiguous_start": 1}}
        self.write()
        outcome = self.call()
        self.assertEqual(outcome.returncode, 0, outcome.stderr)
        self.assertEqual(json.loads(outcome.stdout)["coverage"]["capture"], self.data["capture"])

    def test_invalid_privacy_and_counter_shapes_are_refused(self):
        self.observations[0]["tokens"]["output"]=-1
        self.write()
        invalid=self.call("--rollups")
        self.assertEqual(invalid.returncode,1)
        self.assertEqual(invalid.stdout,"")
        self.observations[0]["tokens"]["output"]=20
        self.data["issues"]["PRIVATE-SYNTHETIC-MARKER"]="/fixture/private/raw"
        self.write()
        leaked=self.call()
        self.assertEqual(leaked.returncode,1)
        self.assertNotIn("PRIVATE-SYNTHETIC-MARKER",leaked.stdout+leaked.stderr)


def pinned_scripts(cli, revision):
    provider = cli.plugin
    directory = Path("plugins") / provider / "skills/coders/scripts"
    old = cli.base / "pinned" / revision / directory
    listing = subprocess.check_output(["git", "ls-tree", "-r", "-z", "--name-only", revision, "--", directory], cwd=ROOT)
    paths = [Path(name.decode()) for name in listing.split(b"\0") if name]
    assert {native.CAPTURE.name, native.HISTORY.name} <= {p.name for p in paths}
    for path in paths:
        destination = old / path.relative_to(directory)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(subprocess.check_output(["git", "show", f"{revision}:{path.as_posix()}"], cwd=ROOT))

    return old


def test_delegated_legacy_readers(delegation):
    from test_review_tool import install_launch_clients

    cli = delegation
    installed = cli.scripts
    old = pinned_scripts(cli, "0d47df77f2c081abcfd836b21d616578b6a3cbde")
    phase_one = pinned_scripts(cli, "d3b539d9596c2886cea3d67af4cc00cf01871996")
    install_launch_clients(cli)
    cli.authorize_launch(["codex-exec"])
    cli.helper("v3-control")
    launch_snapshot = cli.snapshot().with_name("launch.json")
    launch_digest = cli.launch_report(snapshot=launch_snapshot)["snapshot_sha256"]

    # Produce both earlier formats with their own pinned writers.
    cli.scripts = phase_one
    report = native.native_family(cli, native.DELEGATION_CASES["family"])
    current_snapshot = cli.snapshot()
    current_digest = report["snapshot_sha256"]
    current_driver = cli.driver
    cli.scripts = old
    cli.driver = cli.base / "legacy-driver/journal.json"
    cli.arm()
    cli.hook("UserPromptSubmit", native.START)
    parent = cli.check().stdout.strip()
    cli.hook("Stop", native.STOP, cli.trace("driver", [100, 20, 12, 4]))
    completed = json.loads(cli.check("--completed", parent).stdout)
    assert completed["status"] == "completed" and completed["observations"] == 1
    old_snapshot = cli.snapshot().with_name("legacy.json")
    window = ("--repo", cli.repo, "--start", native.DAY, "--end", "2026-12-17")
    imported = cli.call(native.HISTORY, "import", *window, "--journal", cli.driver, "--snapshot", old_snapshot)
    legacy = json.loads(imported.stdout)
    digest = sha256(old_snapshot.read_bytes()).hexdigest()
    assert legacy["schema_version"] == 1 and legacy["snapshot_sha256"] == digest
    replay = ("report", "--snapshot", old_snapshot, "--sha256", digest, "--rollups")
    control = cli.call(native.HISTORY, *replay).stdout
    assert json.loads(control)["totals"]["fresh_input"]["known"] == 80

    inputs = [cli.driver, current_driver, cli.delegated, old_snapshot, current_snapshot]
    before = [p.read_bytes() for p in inputs]
    refused = old_snapshot.with_name("refused.json")
    check = cli.call(native.CAPTURE, "check", "--repo", cli.repo, "--milestone", "fixture", "--phase", "phase-1",
                     "--harness", "codex", "--session", "driver", "--completed", cli.parent,
                     "--journal", cli.delegated, status=1)
    collect = cli.call(native.HISTORY, "import", *window, "--journal", cli.delegated, "--snapshot", refused, status=1)
    reject = cli.call(native.HISTORY, "report", "--snapshot", current_snapshot, "--sha256", current_digest, status=1)
    assert "unsupported usage journal" in check.stderr and "unsupported usage journal" in collect.stderr
    assert "invalid private snapshot or digest" in reject.stderr
    assert not any(out.stdout for out in (check, collect, reject)) and not refused.exists()
    # Compare the complete v1 report with the reader that introduced Desktop rollups.
    cli.scripts = pinned_scripts(cli, "e1ec714d377992e6b9b743eab9d0bb82663dd5fb")
    desktop = cli.call(native.HISTORY, *replay).stdout
    cli.scripts = installed
    assert cli.call(native.HISTORY, *replay).stdout == desktop
    assert [p.read_bytes() for p in inputs] == before
    cli.scripts = phase_one
    cli.driver = current_driver
    assert json.loads(cli.check("--completed", cli.parent).stdout)["observations"] == 1
    assert cli.call(native.HISTORY, *replay).stdout == control
    pinned_snapshot = cli.snapshot().with_name("pinned-native.json")
    native_control = cli.report("--journal", cli.driver, snapshot=pinned_snapshot)
    assert native_control["schema_version"] == 2 and native_control["totals"]["fresh_input"]["known"] == 110
    native_replay = ("report", "--snapshot", pinned_snapshot, "--sha256", native_control["snapshot_sha256"], "--rollups")
    inputs += [pinned_snapshot, cli.launch_journal, launch_snapshot]
    before = [p.read_bytes() for p in inputs]
    for reader in (old, phase_one):
        cli.scripts = reader
        refused_check = cli.call(native.CAPTURE, "check", "--repo", cli.repo, "--milestone", "fixture",
                                 "--phase", "phase-1", "--harness", "codex", "--session", "driver",
                                 "--journal", cli.launch_journal, status=1)
        refused_import = cli.call(native.HISTORY, "import", *window, "--journal", cli.launch_journal,
                                  "--snapshot", refused, status=1)
        refused_report = cli.call(native.HISTORY, "report", "--snapshot", launch_snapshot, "--sha256",
                                  launch_digest, "--rollups", status=1)
        assert "unsupported usage journal" in refused_check.stderr and "unsupported usage journal" in refused_import.stderr
        assert "invalid private snapshot or digest" in refused_report.stderr
        assert all(not r.stdout for r in (refused_check, refused_import, refused_report))
        if cli.scripts == phase_one:
            result = cli.call(native.HISTORY, "import", *window, "--delegated-journal", cli.launch_journal,
                              "--snapshot", refused, status=1)
            assert "invalid delegated import" in result.stderr and not result.stdout
        assert not refused.exists() and [p.read_bytes() for p in inputs] == before
    cli.scripts = installed
    replayed = json.loads(cli.call(native.HISTORY, *native_replay).stdout)
    # Older writers predate these six fields. Verify the additions and every original value.
    rollups = replayed["rollups"]
    milestone, = rollups["milestones"]
    phase, = rollups["phases"]
    for scope in (rollups["project"], milestone, phase, rollups["unassigned"], milestone["unassigned_phase"]):
        populated = bool(scope["observations"])
        assert scope.pop("coverage") == ("partial" if populated else "unavailable")
        assert scope.pop("driver") == "unverified" and scope.pop("phase_total") is None
        assert scope.pop("driver_observations") == int(populated)
        assert scope.pop("observed_helpers") == int(populated)
        assert scope.pop("observed_input") == (140 if populated else 0)
    assert replayed == native_control


@pytest.mark.parametrize("fault", ["digest", "invalid-coverage"])
def test_delegated_replay_validates_snapshot(delegation, fault):
    cli = delegation
    report = native.native_family(cli, native.DELEGATION_CASES["helper"])
    snapshot = cli.snapshot()
    digest = report["snapshot_sha256"]
    if fault == "digest":
        digest = "0" * 64
    else:
        data = json.loads(snapshot.read_bytes())
        data["delegated"][0]["measured"] = data["delegated"][0]["attempts"] + 1
        snapshot.write_bytes(canonical(data))
        digest = sha256(snapshot.read_bytes()).hexdigest()
    before = snapshot.read_bytes()
    rejected = cli.call(native.HISTORY, "report", "--snapshot", snapshot, "--sha256", digest, "--rollups", status=1)
    assert "invalid private snapshot or digest" in rejected.stderr and not rejected.stdout
    assert snapshot.read_bytes() == before



def test_delegated_launch_invalid_snapshot(launch_cli):
    cli = launch_cli
    cli.helper("private-attempt")
    report = cli.launch_report()
    path = cli.snapshot()
    raw = path.read_bytes()
    for fault in ("digest", "attempts", "ordinal", "label", "negative", "source-count"):
        snapshot = json.loads(raw)
        if fault == "attempts":
            del snapshot["launch_attempts"]
        elif fault == "ordinal":
            snapshot["launch_attempts"][0]["ordinal"] = 0
        elif fault == "label":
            snapshot["launches"][0]["source"] = "private-label"
        elif fault == "negative":
            snapshot["launch_attempts"][0]["tokens"]["output"] = -1
        elif fault == "source-count":
            snapshot["launches"][0]["measured"] += 1
        content = canonical(snapshot)
        path.write_bytes(content)
        digest = "0" * 64 if fault == "digest" else sha256(content).hexdigest()
        result = cli.call(native.HISTORY, "report", "--snapshot", path, "--sha256", digest, status=1)
        assert not result.stdout and "invalid private snapshot or digest" in result.stderr
        assert "private-label" not in result.stderr and path.read_bytes() == content
    path.write_bytes(raw)
    assert json.loads(cli.call(native.HISTORY, "report", "--snapshot", path, "--sha256",
                               report["snapshot_sha256"], "--rollups").stdout) == report


def test_delegated_launch_import_bindings(launch_cli):
    cli = launch_cli
    native.native_family(cli, native.DELEGATION_CASES["full"], phase="phase-2")
    cli.authorize_launch(["codex-exec"], driver=cli.driver, native=cli.delegated, parent=cli.parent)
    cli.helper("private-key")
    sources = ["--journal", cli.driver, "--delegated-journal", cli.delegated]
    combined_path = cli.snapshot().with_name("combined.json")
    combined = cli.launch_report(*sources, snapshot=combined_path)
    assert combined["totals"]["inclusive_input"] == {"known": 200, "unknown_rows": 0}
    assert not combined["summaries"] and combined["coverage"]["observations"] == 3
    missing_path = cli.snapshot().with_name("without-native.json")
    missing = cli.launch_report("--journal", cli.driver, snapshot=missing_path)
    assert missing["coverage"]["phases"][0]["gaps"]["missing"] == 1
    assert missing["totals"]["inclusive_input"] == {"known": 150, "unknown_rows": 0}
    same_bytes = cli.driver.with_name("unbound.json")
    shutil.copy2(cli.driver, same_bytes)
    alias = cli.launch_journal.with_name("hardlink.json")
    unused = cli.snapshot().with_name("refused.json")
    before = {p: p.read_bytes() for p in (cli.driver, cli.delegated, cli.launch_scope, cli.launch_journal,
                                          cli.snapshot(), combined_path, missing_path)}
    for supplied, destination in [(["--journal", same_bytes], unused),
                                  (["--delegated-journal", cli.launch_journal], unused),
                                  (sources, cli.snapshot()),
                                  (sources, cli.driver), (sources, cli.delegated), (sources, cli.launch_scope),
                                  (sources, cli.launch_journal), (sources, alias)]:
        if destination == alias:
            alias.hardlink_to(cli.launch_journal)
        result = cli.call(native.HISTORY, "import", "--repo", cli.repo, "--start", native.DAY,
                          "--end", "2026-12-17", "--launch-journal", cli.launch_journal, *supplied,
                          "--snapshot", destination, status=1)
        assert result.stderr and not result.stdout and str(cli.base) not in result.stderr
        assert all(p.read_bytes() == data for p, data in before.items())
        assert not unused.exists()
