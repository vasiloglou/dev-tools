"""Tests that dev-tools' own component index (.devtools/components/) is current.

The check is the plugin's copy of components_index.py, run from the repository root as a
plugin install runs it, so it reads .devtools/components_index.settings.json. The first
test judges this checkout. The others copy the checkout, put the index out of date in one
way each, and show that the same judgment names what is wrong."""
import ast
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = "plugins/dvtm/skills/components/scripts/components_index.py"
INDEX = ".devtools/components"
BASELINE = INDEX + "/unassigned-baseline.txt"
# What the check reads: the index and its settings, the modules it counts, the test files
# the entries name, and the plugin that holds the script.
COPIED = (".devtools", "devtools", "skills", "tests", "plugins/dvtm")
HOW_TO_FIX = (
    "dev-tools' component index is out of date. For a `no component:` line, first add the "
    f"module to an entry of {INDEX}/COMPONENTS.md. Then run `python3 devtools/build_plugins.py` "
    f"and `python3 {SCRIPT} write`, and commit {INDEX}/ with the change."
)


def index(root: Path, *args: str) -> subprocess.CompletedProcess:
    """Run the plugin's copy of the script in the checkout at `root`. --no-cache: the test
    reads and writes nothing outside that checkout."""
    return subprocess.run([sys.executable, str(root / SCRIPT), "--no-cache", *args],
                          cwd=root, capture_output=True, text=True)


def problems(root: Path) -> list[str]:
    """What is wrong with the index of the checkout at `root`; empty when it is current."""
    run = index(root, "--check", "--strict")
    found = []
    if run.returncode:
        found.append(f"components_index.py --check --strict exited {run.returncode}")
        found.extend(line for line in (run.stdout + run.stderr).splitlines() if line.strip())
    return found


def copy_of_the_checkout(folder: Path) -> Path:
    """A copy of what the check reads, as a checkout of its own."""
    root = folder / "checkout"
    for part in COPIED:
        shutil.copytree(ROOT / part, root / part, ignore=shutil.ignore_patterns("__pycache__", ".pytest_cache"))
    (root / ".git").mkdir()  # all the script looks for to find the project; no git command runs
    return root


@pytest.fixture
def checkout(tmp_path) -> Path:
    return copy_of_the_checkout(tmp_path)


def add_module(root: Path) -> str:
    path = "skills/example/scripts/example.py"
    (root / path).parent.mkdir(parents=True)
    (root / path).write_text('"""An example tool."""\n', encoding="utf-8")
    return path


def test_the_index_is_current():
    found = problems(ROOT)
    assert found == [], HOW_TO_FIX + "\n" + "\n".join(found)


def test_a_copy_of_the_checkout_is_current(checkout):
    assert problems(checkout) == []


def test_the_copy_and_the_check_run_without_git(tmp_path, monkeypatch):
    monkeypatch.setenv("PATH", str(tmp_path))  # no git on it: a user's git settings cannot reach these tests
    assert problems(copy_of_the_checkout(tmp_path)) == []


def test_a_module_no_entry_lists_is_named(checkout):
    catalog = checkout / INDEX / "COMPONENTS.md"
    text = catalog.read_text(encoding="utf-8")
    line = re.search(r"^- modules: (\S+\.py)$", text, re.MULTILINE)
    assert line, "no entry lists exactly one module"
    catalog.write_text(text.replace(line.group(0), "- modules:", 1), encoding="utf-8")
    assert [p for p in problems(checkout) if p.startswith(f"no component: {line.group(1)} ")]


def test_a_baseline_is_refused(checkout):
    # allow_baseline is false here: every module has a component, and the strict check keeps it so.
    path = add_module(checkout)
    assert index(checkout, "write").returncode == 0
    (checkout / BASELINE).write_text(path + "\n", encoding="utf-8")
    assert problems(checkout) == [
        "components_index.py --check --strict exited 1",
        f"baseline refused: {BASELINE} exists and allow_baseline is false (give its modules a component, then delete the file)",
        f"no component: {path} (add it to the modules of an entry in {INDEX}/COMPONENTS.md)"]


def test_no_baseline_can_be_written_here(checkout):
    add_module(checkout)
    assert index(checkout, "write").returncode == 0
    run = index(checkout, "stats", "--write-baseline")
    assert run.returncode == 1 and "allow_baseline is false" in run.stderr, run.stderr
    assert not (checkout / BASELINE).exists()


def test_a_new_module_is_named(checkout):
    path = add_module(checkout)
    assert [p for p in problems(checkout) if p.startswith(f"no component: {path} ")]


def test_a_changed_module_leaves_a_page_stale(checkout):
    module = checkout / "devtools/sync.py"
    module.write_text(module.read_text(encoding="utf-8") + "\n\ndef added_for_this_test():\n    return 1\n",
                      encoding="utf-8")
    assert [p for p in problems(checkout) if p.startswith(f"stale or missing: {INDEX}/modules/")]


def test_the_check_reads_this_projects_settings(checkout):
    (checkout / ".devtools/components_index.settings.json").unlink()
    found = problems(checkout)
    assert found[0] == "components_index.py --check --strict exited 1"
    assert [p for p in found if "COMPONENTS.md is missing" in p]


def test_the_index_shows_which_script_runs_which():
    catalog = (ROOT / INDEX / "COMPONENTS.md").read_text()

    def entry(name):
        start = catalog.index(f"### {name}\n")
        return catalog[start:catalog.index("\n### ", start + 1)] if "\n### " in catalog[start + 1:] else catalog[start:]

    def reverse_edges(name):
        line = next(row for row in entry(name).splitlines() if row.startswith("- run_by: "))
        return line.removeprefix("- run_by: ").split(", ")

    coder_targets = ["coders.usage", "components.index", "phase.coder_pool", "phase.codex_gate",
                     "review.rounds", "routing.setup"]
    for field in ("runs", "also_runs"):
        assert f"- {field}: {', '.join(coder_targets)}\n" in entry("coders.attribution")
    for target in coder_targets:
        assert "coders.attribution" in reverse_edges(target)

    assert "- runs: sync.copies\n" in entry("migrate.from_gsd")
    assert "migrate.from_gsd" in reverse_edges("sync.copies")

    installed_targets = [
        "cleanup.scan", "coders.attribution", "coders.capture", "coders.usage",
        "commits.audit", "commits.choices", "commits.check", "commits.install",
        "components.index", "components.ontology", "components.reach", "components.rules", "handoff.notes",
        "phase.coder_pool", "phase.codex_gate", "phase.state", "phase.test_selection",
        "review.rounds", "routing.prompt", "routing.setup", "coders.controller",
        "milestone.grants", "milestone.intake", "milestone.permissions", "phase.forecast",
        "milestone.preview",
    ]
    parity = entry("plugins.parity")
    assert f"- also_runs: {', '.join(installed_targets)}\n" in parity
    # The catalog abbreviates the parity worker's runs. The graph lists every target.
    parity_targets = sorted([*installed_targets, "plugins.build"])
    assert f"- runs: {', '.join(parity_targets[:12])}, … +{len(parity_targets) - 12} more (graph.md)\n" in parity
    graph = (ROOT / INDEX / "graph.md").read_text()
    assert re.findall(r"^#### plugins\.parity => (\S+) \(runs\)$", graph, re.MULTILINE) == parity_targets
    release = entry("plugins.release")
    assert "- runs: plugins.build, plugins.parity\n" in release
    assert "- also_runs: plugins.parity\n" in release
    assert reverse_edges("plugins.build") == ["plugins.parity", "plugins.release"]
    assert reverse_edges("plugins.parity") == ["plugins.release"]
    for target in ("cleanup.scan", "components.ontology", "components.reach", "milestone.intake", "milestone.preview",
                   "phase.forecast", "phase.test_selection", "routing.prompt"):
        assert reverse_edges(target) == ["plugins.parity"]
    assert reverse_edges("coders.controller") == ["milestone.preview", "plugins.parity"]
    assert reverse_edges("milestone.grants") == ["milestone.intake", "plugins.parity", "review.rounds"]
    assert reverse_edges("milestone.permissions") == ["milestone.intake", "plugins.parity"]
    assert "- runs: milestone.grants, milestone.permissions, review.rounds\n" in entry("milestone.intake")
    assert reverse_edges("commits.audit") == ["commits.choices", "plugins.parity"]
    assert reverse_edges("commits.choices") == ["commits.check", "plugins.parity", "routing.setup"]
    assert reverse_edges("commits.check") == [
        "commits.choices", "commits.install", "phase.state", "plugins.build", "plugins.parity", "sync.copies"]
    assert reverse_edges("commits.install") == [
        "commits.audit", "commits.check", "handoff.notes", "plugins.parity", "routing.setup"]
    assert reverse_edges("handoff.notes") == ["cleanup.scan", "plugins.parity"]

    scripts = "skills/phase/process-phase/scripts"
    execution_script = f"{scripts}/milestone_execution.py"
    milestone_script = f"{scripts}/milestone_state.py"
    phase_script = f"{scripts}/phase_tool.py"
    verification_script = f"{scripts}/phase_verification.py"
    state = entry("phase.state")
    state_modules = [execution_script, milestone_script, f"{scripts}/milestone_tests.py",
                     f"{scripts}/objective_witness.py", phase_script, verification_script]
    assert f"- modules: {', '.join(state_modules)}\n" in state
    state_targets = ["coders.attribution", "coders.capture", "coders.usage", "commits.check",
                     "components.index", "components.rules", "phase.coder_pool",
                     "phase.codex_gate", "review.rounds", "routing.setup"]
    for field in ("runs", "also_runs"):
        assert f"- {field}: {', '.join(state_targets)}\n" in state
    assert reverse_edges("phase.state") == [
        "commits.check", "components.rules", "milestone.grants", "milestone.preview", "phase.codex_gate",
        "plugins.parity"]
    assert reverse_edges("coders.attribution") == [
        "coders.dashboard", "commits.audit", "milestone.grants", "phase.state", "plugins.parity"]
    assert reverse_edges("coders.capture") == ["commits.check", "milestone.grants", "phase.state", "plugins.parity"]
    assert reverse_edges("coders.usage") == ["coders.attribution", "commits.check", "phase.state", "plugins.parity"]
    assert reverse_edges("components.index") == [
        "coders.attribution", "commits.audit", "commits.check", "commits.install", "components.rules", "phase.codex_gate",
        "phase.state", "plugins.parity"]
    for target in ("phase.coder_pool", "phase.codex_gate"):
        assert reverse_edges(target) == ["coders.attribution", "phase.state", "plugins.parity"]
    assert reverse_edges("review.rounds") == [
        "coders.attribution", "milestone.grants", "milestone.intake", "phase.state", "plugins.parity"]
    assert "- runs: milestone.grants\n" in entry("review.rounds")
    rules = entry("components.rules")
    for field in ("runs", "also_runs"):
        assert f"- {field}: components.index, phase.state, routing.setup\n" in rules
    checks = entry("commits.check")
    assert ("- runs: coders.capture, coders.usage, commits.choices, commits.install, "
            "components.index, components.rules, phase.state, routing.setup\n") in checks
    assert "- also_runs: components.index, components.rules, phase.state, routing.setup\n" in checks
    assert "- runs: routing.setup\n" in entry("coders.controller")
    assert reverse_edges("routing.setup") == [
        "coders.attribution", "coders.controller", "commits.check", "commits.choices", "components.rules",
        "milestone.grants", "milestone.preview", "phase.state", "plugins.parity"]
    assert "- runs: commits.install, components.rules\n" in entry("handoff.notes")
    assert reverse_edges("components.rules") == [
        "commits.check", "components.index", "handoff.notes", "phase.codex_gate", "phase.state", "plugins.parity"]
    assert "- runs: components.index, components.rules, phase.state\n" in entry("phase.codex_gate")
    grant_script = "skills/milestone/process-phase/scripts/milestone_grants.py"
    adapter = "skills/milestone/process-phase/scripts/local_review.py"
    assert f"- modules: {grant_script}, {adapter}\n" in entry("milestone.grants")
    grant_targets = ["routing.setup", "coders.attribution", "coders.capture", "phase.state", "review.rounds"]
    assert f"- runs: {', '.join(sorted(grant_targets))}\n" in entry("milestone.grants")
    assert f"- also_runs: {', '.join(grant_targets)}\n" in entry("milestone.grants")
    result = index(ROOT, "review", "--all")
    assert result.returncode == 0, result.stderr
    review = result.stdout
    # The package graph cannot resolve bare sibling imports in the installed coders scripts.
    # Pin both imports directly and require exactly these two leads across all flows.
    controller = "skills/coders/scripts/usage_controller.py"
    assert f"- modules: {controller}\n" in entry("coders.controller")
    assert "- flow: coders.controller -> coders.usage -> coders.capture\n" in entry("subsystem.measured_turn")
    lines = (ROOT / controller).read_text().splitlines()
    assert "import usage_accounting as history" in lines
    assert "import usage_capture as capture" in lines
    imports = {alias.name: alias.asname for node in ast.parse((ROOT / controller).read_bytes()).body
               if isinstance(node, ast.Import) for alias in node.names}
    assert imports["usage_accounting"] == "history" and imports["usage_capture"] == "capture"
    flow = review[review.index("## Flow steps"):].split("\n\n", 1)[0]
    assert flow.splitlines() == [
        "## Flow steps that no earlier step imports or runs (wrong order, or reached another way?) (2)",
        "subsystem.measured_turn: no earlier step of the flow imports coders.usage",
        "subsystem.measured_turn: no earlier step of the flow imports coders.capture",
    ]
    # phase_tool.py also calls the pool and review scripts through paths the index can resolve.
    assert "## Run-time loads an entry states and the code does not show (59)\n" in review
    assert [row for row in review.splitlines() if row.startswith("milestone.grants: also_runs ")] == [
        f"milestone.grants: also_runs {target}" for target in sorted(grant_targets) if target != "review.rounds"]
    assert [row for row in review.splitlines() if row.startswith("phase.state: also_runs ")] == [
        f"phase.state: also_runs {target}" for target in state_targets
        if target not in ("phase.coder_pool", "review.rounds")]
    # The preview already exposes routing.setup directly. The worker also loads it by installed path.
    assert [row for row in review.splitlines() if row.startswith("plugins.parity: also_runs ")] == [
        f"plugins.parity: also_runs {target}" for target in sorted(installed_targets) if target != "routing.setup"]
    assert [row for row in review.splitlines() if row.startswith("plugins.release: also_runs ")] == [
        "plugins.release: also_runs plugins.parity"]
    # Milestone and roadmap plan approval each load review_tool.py from a computed path.
    assert "## Run-time loads the script cannot read (a setting, a computed path) (59)\n" in review
    unread = review[review.index("## Run-time loads the script cannot read"):].split("\n\n")[0].splitlines()[1:]
    phase_source = (ROOT / phase_script).read_text()
    policy = next(node for node in ast.parse(phase_source).body
                  if isinstance(node, ast.FunctionDef) and node.name == "_usage_policy")
    policy_lines = [line.strip() for line in phase_source.splitlines()[policy.lineno - 1:policy.end_lineno]]
    load = policy_lines.index("governed = runpy.run_path(str(helper))")
    assert policy_lines[load - 2:load] == [
        'helper = native["safe"](release, "skills/commit-checks/scripts/governed.py")',
        'if PLUGIN:',
    ]
    # Both paths use the same catalog edge. Only the installed path uses runpy.
    read = policy_lines.index("source = helper.read_bytes()", load)
    verify = policy_lines.index("if hashlib.sha256(source).hexdigest() != GOVERNED_SHA256:", read)
    assert any(line.startswith("exec(compile(source, str(helper),") for line in policy_lines[verify + 1:])
    assert f"{phase_script}:{policy.lineno + load} (phase.state): runs" in unread
    rules_script = "skills/components/scripts/rules_check.py"
    parity_script = "devtools/plugin_parity.py"
    release_script = "devtools/release_plugins.py"
    execution_calls = []
    verification_calls = []
    grant_calls = []
    parity_calls = []
    release_calls = []
    found = []
    for row in unread:  # path:line (component): how
        place, _, how = row.rpartition(": ")
        path, _, rest = place.partition(":")
        line, _, component = rest.partition(" ")
        call = (ROOT / path).read_text().splitlines()[int(line) - 1]
        if path == parity_script:
            parity_calls.append(call.strip())
        if path == grant_script:
            grant_calls.append(call.strip())
        if path == release_script:
            release_calls.append(call.strip())
        if path == milestone_script:
            assert "runpy.run_path(" in call
        if path == execution_script:
            execution_calls.append(call)
        if path == verification_script:
            verification_calls.append(call)
        found.append((path, component, how, "spec_from_file_location" in call, "run(" in call or "run_path(" in call))
    assert len({row.split(" ")[0] for row in unread}) == len(unread), "each run-time call site should occupy its own line"
    assert grant_calls == ["router = runpy.run_path(str(self.plugin / ROUTER))",
                           'check = runpy.run_path(str(verification))["PRIVATE_CHECK"]']
    # The shared loader, then the worker, dispatch and preview of process-roadmap.
    for call, load in zip(parity_calls, (
            "runpy.run_path(str(path), init_globals=shared)", 'runpy.run_path(path)["advance_worker"]',
            'runpy.run_path(str(scripts / "dispatch.py"))["run"]', 'runpy.run_path(str(scripts / "roadmap.py"))["main"]'),
            strict=True):
        assert load in call
    # The automatic close check and the parity check both run from the release candidate.
    for call, load in zip(release_calls, ('[sys.executable, "-I", "-B", AUTO_CLOSE]',
                                          '[sys.executable, "-I", "-S", "-B", runner]'), strict=True):
        assert f"subprocess.run({load}" in call
    assert sum("runpy.run_path(" in call for call in execution_calls) == 1
    assert sum("subprocess.run([sys.executable," in call for call in execution_calls) == 1
    # Both computed paths use review_tool.py. The private capture check runs inline with Python -c.
    assert sum("runpy.run_path(" in call for call in verification_calls) == 1
    assert sum("subprocess.run([sys.executable," in call and '"status"' in call for call in verification_calls) == 1
    preview = "skills/milestone/process-roadmap/scripts"
    assert sorted(found) == sorted([("devtools/comparison_dashboard.py", "(coders.dashboard)", "runs", False, True),
                                    (grant_script, "(milestone.grants)", "runs", False, True),
                                    (grant_script, "(milestone.grants)", "runs", False, True),
                                    (f"{preview}/dispatch.py", "(milestone.preview)", "runs", False, True),
                                    ("skills/components/scripts/ontology_admission.py", "(components.ontology)", "runs", False, False),
                                    ("skills/components/scripts/ontology_admission.py", "(components.ontology)", "runs", False, True),
                                    ("skills/components/scripts/ontology_snapshot.py", "(components.ontology)", "runs", False, False),
                                    ("skills/coders/scripts/coders_tool.py", "(coders.attribution)", "runs", False, True),
                                    ("skills/phase/process-phase/scripts/codex_gate.py", "(phase.codex_gate)", "runs", False, True),
                                    (rules_script, "(components.rules)", "loads", True, False)]
                                   + [(parity_script, "(plugins.parity)", "runs", False, True)] * 4
                                   + [(release_script, "(plugins.release)", "runs", False, True)] * 2
                                   + [(f"{preview}/roadmap.py", "(milestone.preview)", "runs", False, True)] * 4
                                   + [("skills/components/scripts/components_index.py", "(components.index)", "runs", False, True)] * 2
                                   + [(rules_script, "(components.rules)", "runs", False, True)] * 2
                                   + [(execution_script, "(phase.state)", "runs", False, True)] * 2
                                   + [(milestone_script, "(phase.state)", "runs", False, True)] * 3
                                   + [(phase_script, "(phase.state)", "runs", False, True)] * 9
                                   + [("skills/coders/scripts/trial_comparison.py", "(coders.attribution)", "runs", False, True)] * 3
                                   + [("skills/commit-checks/scripts/audit.py", "(commits.audit)", "runs", False, True)] * 3
                                   + [("skills/workflow-routing/scripts/hook_setup.py", "(routing.setup)", "runs", False, True)] * 2
                                   + [("skills/workflow-routing/scripts/setup.py", "(routing.setup)", "runs", False, True)] * 2
                                   + [(verification_script, "(phase.state)", "runs", False, True)] * 2
                                   + [("skills/commit-checks/scripts/check.py", "(commits.check)", "runs", False, False)] * 2
                                   + [("skills/commit-checks/scripts/check.py", "(commits.check)", "runs", False, True),
                                      ("skills/commit-checks/scripts/reach_adopt.py", "(commits.install)", "runs", False, True),
                                      ("skills/commit-checks/scripts/reach_adopt.py", "(commits.install)", "runs", False, True),
                                      ("skills/commit-checks/scripts/reach_evidence.py", "(commits.check)", "loads", True, False),
                                      ("skills/commit-checks/scripts/reach_gate.py", "(commits.check)", "runs", False, True),
                                      ("skills/commit-checks/scripts/reach_probe.py", "(commits.check)", "runs", False, True),
                                      ("skills/dev-handoff/scripts/handoff.py", "(handoff.notes)", "runs", False, True)]), unread
