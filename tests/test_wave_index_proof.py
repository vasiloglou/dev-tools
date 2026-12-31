"""A wave can land the refreshed component index, and nothing else outside its scope."""
import json
import shutil
import subprocess
import sys

import pytest

from test_tools import (PLAN, ProgressProject, commit, entry, execution_search, execution_tracks, git_in,  # noqa: F401
                        classic_objectives, offline_wave, phase, planned, project, record_clean_fixture_review,
                        review_classic_migration, state, wave_command, wave_decision, wave_integrate, wave_packet)

FOLDERS = ("docs/components", ".devtools/components")
TARGET = "reader/phase-01"


def refresh(root, scripts, cases, workflow="milestone", target=TARGET):
    """Write the generated pages, then publish a proof for these purpose queries."""
    tool = [sys.executable, "-B", str(scripts / "components_index.py"), "--root", str(root)]
    subprocess.run([*tool, "write"], cwd=root, check=True, capture_output=True)
    probes = [dict(component=c, positive=words, negative="rotate bitmap") for c, words in cases]
    result = subprocess.run([*tool, "workflow-check", "--workflow", workflow, "--target", target, "--verify-stdin"],
                            cwd=root, input=json.dumps(dict(version=1, cases=probes)), text=True, capture_output=True)
    assert result.returncode == 0, result.stdout + result.stderr


def forge(proof):
    value = json.loads(proof.read_bytes())
    value["inventory_sha256"] = "0" * 64
    proof.write_text(json.dumps(value))


class IndexedWave:
    """A native milestone whose two source files each have a component in a verified index."""

    def __init__(self, tmp_path, side, folder):
        p = self.p = ProgressProject(tmp_path, side, "milestone")
        self.folder, self.proof = folder, folder + "/verification.json"
        if folder != "docs/components":
            (p.root / ".devtools/components_index.settings.json").write_text(json.dumps(dict(docs_dir=folder)))
            p.settings.write_text(json.dumps(dict(planning_dir="my plans",
                                                  components_catalog=folder + "/COMPONENTS.md")))
            shutil.move(p.root / "docs/components", p.root / folder)
        (p.root / "src").mkdir()
        with (p.root / folder / "COMPONENTS.md").open("a") as catalog:
            for name, does in (("first", "Provide the alpha answer."), ("second", "Provide the beta reply.")):
                (p.root / f"src/{name}.py").write_text(f"def {name}():\n    return 1\n")
                catalog.write(entry("demo." + name, does, f"src/{name}.py"))
        self.cases = [("demo.first", "alpha answer"), ("demo.second", "beta reply")]
        self.refresh(p.root)
        commit(p.root)

    def refresh(self, root):
        refresh(root, self.p.plugin / "skills/components/scripts", self.cases)

    def start(self, declare=(), paths=None):
        """Admit wave 1 with both tracks. `declare` names the tracks that list the proof as a path, and
        `paths` replaces a track's source file."""
        p, contract = self.p, execution_tracks(self.p, ["first", "second"])
        for track in contract["waves"][0]:
            if track["id"] in (paths or {}):
                track["paths"] = [paths[track["id"]]]
            if track["id"] in declare:
                track["paths"].append(self.proof)
        execution_search(p, contract)
        if self.folder != "docs/components":
            for kind in ("receipts", "decisions"):
                shutil.move(p.root / "docs/components" / kind, p.root / self.folder / kind)
            shutil.rmtree(p.root / "docs")
        p.notes = p.prepare("reader", execution=contract)
        p.legacy_start("reader")
        wave_command(p, "start", 1)
        commit(p.root)

    def combine(self, args, change):
        """Rebuild the combined commit after `change` edits its tree."""
        tree = self.p.root.parent / "workers 1/combined"
        change(tree)
        git_in(tree, "add", "-A")
        git_in(tree, "commit", "-q", "--amend", "--no-edit")
        git_in(self.p.root, "fetch", "-q", "--no-tags", str(tree), "+HEAD:refs/fixture/combined-1")
        return ["--candidate", git_in(tree, "rev-parse", "HEAD"), *args[2:]]


@pytest.mark.parametrize("folder", FOLDERS)
@pytest.mark.parametrize("side", ["dvtm"])
def test_parallel_wave_lands_its_refreshed_proof(tmp_path, side, folder):
    wave = IndexedWave(tmp_path, side, folder)
    p = wave.p
    wave.start()
    # Each edit moves a definition, so the page both files share changes with the proof.
    moved = {name: f"X = 1\ndef {name}():\n    return 1\n" for name in ("first", "second")}
    packet = wave_packet(p, 1, wave.combine(offline_wave(p, 1, texts=moved), wave.refresh))
    page = folder + "/modules/_root.md"
    assert packet["results"]["combined"]["files"].keys() == {"src/first.py", "src/second.py", page, wave.proof}
    assert all(row["checks"] == ["components"] for row in packet["results"].values()), "the packet format is unchanged"
    assert wave.proof in {row["path"] for row in packet["inventory"] if row["track"] == "combined"}
    record_clean_fixture_review(p.root, packet)
    commit(p.root)
    wave_decision(p, wave_command(p, "review", 1)["marker"], "DEC-001")
    wave_integrate(p, 1, packet)
    assert not wave_command(p, "resume", 1)["dispatch"]
    wave_command(p, "accept", 1, "--dec", "DEC-001")
    commit(p.root)

    # Replay judges the saved evidence. A later index version must not reopen an accepted wave.
    script = p.plugin / "skills/components/scripts/components_index.py"
    source = script.read_text()
    script.write_text(source.replace("def workflow_entry(", "def workflow_entry(*_):\n    raise SystemExit(9)\n\n\ndef _(", 1))
    assert p.unit("status")["accepted"] == [packet["candidate"]]
    script.write_text(source)

    # Between waves the proof has no exception, even alone in its commit.
    proof = p.root / wave.proof
    proof.write_text(json.dumps(json.loads(proof.read_bytes()), indent=1))
    commit(p.root)
    p.unit("status", error="BAD_EXECUTION", message="unadmitted changes between reviewed waves")


@pytest.mark.parametrize("folder", FOLDERS)
def test_wave_audit_refuses_any_other_combined_change(tmp_path, folder):
    """Each fault starts from the same reviewed tracks, so only the combined commit differs."""
    wave = IndexedWave(tmp_path, "dvtm", folder)
    p = wave.p
    wave.start()
    args = offline_wave(p, 1)
    wave_command(p, "audit", 1, *args, error="PROJECT_CHECK",
                 message="stale_proof. Run components Update and verify, then retry " + TARGET)

    def fault(change, code, message):
        wave_command(p, "audit", 1, *wave.combine(args, change), error=code, message=message)

    fault(lambda tree: forge(tree / wave.proof), "PROJECT_CHECK", "stale_proof")
    fault(lambda tree: (tree / wave.proof).unlink(), "PROJECT_CHECK", "missing_proof")

    def edited_page(tree):
        wave.refresh(tree)
        with (tree / folder / "modules/_root.md").open("a") as page:
            page.write("A line no source generates.\n")

    def edited_catalog(tree):
        catalog = tree / folder / "COMPONENTS.md"
        catalog.write_text(catalog.read_text().replace("Provide the alpha answer.", "Provide the first alpha answer."))
        wave.refresh(tree)

    def unrelated(tree):
        git_in(tree, "checkout", "-q", git_in(p.root, "rev-parse", "HEAD"), "--", folder)
        wave.refresh(tree)
        (tree / "README.md").write_text("unrelated\n")

    # "changed" runs before workflow-check and already refuses a page the sources do not generate.
    fault(edited_page, "PROJECT_CHECK", "components_index.py exited 1 on ")
    fault(edited_catalog, "SCOPE", f"outside allowlist: {folder}/COMPONENTS.md")
    fault(unrelated, "SCOPE", "outside allowlist: README.md")


@pytest.mark.parametrize("folder", FOLDERS)
def test_a_track_cannot_carry_an_undeclared_proof(tmp_path, folder):
    wave = IndexedWave(tmp_path, "dvtm", folder)
    wave.start()
    args = wave.combine(offline_wave(wave.p, 1, extra=wave.proof), wave.refresh)
    wave_command(wave.p, "audit", 1, *args, error="SCOPE", message="outside allowlist: " + wave.proof)


def test_a_track_check_leaves_the_catalog_as_the_track_wrote_it(tmp_path):
    """Its generated pages are refreshed for the check. A stale `uses` line is still the track's to declare."""
    wave = IndexedWave(tmp_path, "dvtm", "docs/components")
    wave.start()
    args = offline_wave(wave.p, 1, texts={"first": "from src import second\ndef first():\n    return second\n"})
    track = next(arg.removeprefix("first=") for arg in args if arg.startswith("first="))
    wave_command(wave.p, "audit", 1, *args, error="PROJECT_CHECK", message="components_index.py exited 1 on " + track)


def test_a_combined_change_may_refresh_a_nested_page(tmp_path):
    """The index names a page after its source folder, so the page of `tools/sub` is itself nested."""
    wave = IndexedWave(tmp_path, "dvtm", "docs/components")
    root, page = wave.p.root, "docs/components/modules/tools/sub.md"
    (root / ".devtools/components_index.settings.json").write_text(
        json.dumps(dict(extra_source_dirs=["tools/sub"], count_extra_dirs=True)))
    (root / "tools/sub").mkdir(parents=True)
    (root / "tools/sub/first.py").write_text("def aid():\n    return 1\n")
    with (root / "docs/components/COMPONENTS.md").open("a") as catalog:
        catalog.write(entry("demo.aid", "Provide the gamma notice.", "tools/sub/first.py"))
    wave.cases.append(("demo.aid", "gamma notice"))
    wave.refresh(root)
    commit(root)
    wave.start(paths={"first": "tools/sub/first.py"})
    args = offline_wave(wave.p, 1, texts={"first": "X = 1\ndef aid():\n    return 1\n"})

    def orphan(tree):
        wave.refresh(tree)
        (tree / page).with_name("extra.md").write_text("A page no source generates.\n")

    wave_command(wave.p, "audit", 1, *wave.combine(args, orphan), error="PROJECT_CHECK", message="stale_output")
    (root.parent / "workers 1/combined" / page).with_name("extra.md").unlink()
    packet = wave_command(wave.p, "audit", 1, *wave.combine(args, wave.refresh))["packet"]
    assert page in packet["results"]["combined"]["files"]


def test_a_check_that_stops_early_reports_its_own_words(tmp_path):
    wave = IndexedWave(tmp_path, "dvtm", "docs/components")
    wave.start()
    args = wave.combine(offline_wave(wave.p, 1), wave.refresh)
    script = wave.p.plugin / "skills/components/scripts/components_index.py"
    script.write_text(script.read_text().replace(
        "def workflow_entry(", "def workflow_entry(*_):\n    raise SystemExit('settings: bad value')\n\n\ndef _(", 1))
    wave_command(wave.p, "audit", 1, *args, error="PROJECT_CHECK", message=f"exited 1 on {args[1]}: settings: bad value")


def test_the_combined_proof_replaces_the_one_a_track_declared(tmp_path):
    wave = IndexedWave(tmp_path, "dvtm", "docs/components")
    wave.start(declare=["first"])
    packet = wave_command(wave.p, "audit", 1, *wave.combine(offline_wave(wave.p, 1), wave.refresh))["packet"]
    combined = packet["results"]["combined"]
    assert wave.proof in combined["files"]
    # Earlier versions accepted packets like this one. Replay compares the bytes, so its values are fixed:
    # the count includes the declared proof, and no new check is named.
    assert combined["added"] == 3 and combined["checks"] == ["components"]


@pytest.mark.parametrize("case,code,error", [
    ("refreshed", 0, None), ("stale", 3, "INDEX_REQUIRED"), ("forged", 3, "INDEX_REQUIRED"),
    ("product", 1, "GATE_BLOCKED"),
])
def test_legacy_roadmap_wave_refreshes_its_proof(project, case, code, error):  # noqa: F811
    first = planned(project)
    for number in (2, 3):
        name = f"01-0{number}"
        first.with_name(name + "-PLAN.md").write_text(
            PLAN.replace("01-01", name).replace("wave: 1", f"wave: {number}")
                .replace("src/widget/scan.py", f"src/widget/work{number}.py"))
    catalog = project / "docs/components/COMPONENTS.md"
    owned = catalog.read_text().replace("- modules: src/widget/__init__.py\n", "- modules: src/widget/\n")
    assert owned.count("- modules: src/widget/\n") == 1
    catalog.write_text(owned)

    def index():
        refresh(project, project / "scripts", [("widget.package", "import namespace")], "phase", "01")

    def ok(*args):
        result, reply = phase(project, *args)
        assert result == 0, reply

    index()
    state(project, phase_status="plan_approved")
    (project / ".planning/DECISIONS.md").write_text("| DEC-001 | Fixture waiver |\n")
    commit(project)
    ok("dedup-init", "01", "--approved-rev", git_in(project, "rev-parse", "HEAD"))
    commit(project)
    state(project, phase_status="gaps_found")
    second = first.with_name("01-02-PLAN.md")
    capability = dict(task="01-02-T1", target="src/widget/work2.py", candidate=None, search="work",
                      verdict="new because no worker exists")
    second.write_text(second.read_text().replace("external:", f"capability: {json.dumps(capability)}\nexternal:"))
    classic_objectives(project, second, "src/widget/work2.py", review=True)
    approved = git_in(project, "rev-parse", "HEAD")
    commit(project)
    review_classic_migration(project, first.parent)
    ok("dedup-init", "01", "--gap-plan", "01-02", "--base", approved)
    ok("advance", "--to", "plan_approved", "--override", "DEC-001")
    commit(project)
    base = git_in(project, "rev-parse", "HEAD")
    ok("wave-start", "01", "2")
    ok("dedup-audit", "01-02", "--base", base, "--candidate", base, "--driver", "codex")
    ok("wave-accept", "01", "2", "--candidate", base)
    ok("wave-start", "01", "3")

    (project / "src/widget/work3.py").write_text("def old_work(): pass\n")
    proof = project / "docs/components/verification.json"
    before = proof.read_bytes()
    if case != "stale":
        index()
        assert proof.read_bytes() != before
    if case == "forged":
        forge(proof)
    if case == "product":
        (project / "README.md").write_text("unrelated\n")
    commit(project)
    result, reply = phase(project, "advance", "--to", "implemented", "--override", "DEC-001")
    assert result == code and (not error or reply["error"]["code"] == error), reply
    if case == "product":
        assert "dedup: phase branch moved after reviewed integration" in reply["data"]["hard"], reply
