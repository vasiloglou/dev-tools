"""Read the bookshop snapshots as data and exercise the demonstrations and installed command."""
import ast
import hashlib
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

import pytest


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples/dependency-exposure"
KEYS = ROOT / "tests/fixtures/dependency-exposure"
EXPECTED = json.loads((KEYS / "expected.json").read_bytes())
SNAPSHOTS = ("before", "first", "repair")
PLANS = ".planning/phases/01-book-import"
SCRIPT = EXAMPLE / "round_trip.py"
PAGE = ROOT / "docs/dependency-exposure.html"
INDEX = ROOT / "docs/index.html"
README = EXAMPLE / "README.md"
PYTHON = [sys.executable, "-I", "-S", "-B"]


def inventory(root):
    return [{"snapshot": name, "path": file.relative_to(root / name).as_posix(),
             "sha256": hashlib.sha256(file.read_bytes()).hexdigest()}
            for name in SNAPSHOTS for file in sorted((root / name).rglob("*")) if file.is_file()]


def test_frozen_inventory_and_leaks(tmp_path):
    manifest = json.loads((KEYS / "manifest.json").read_bytes())
    assert inventory(EXAMPLE) == manifest
    for name in SNAPSHOTS:
        shutil.copytree(EXAMPLE / name, tmp_path / name)
    before = tmp_path / "before"
    for source in (KEYS / "expected.json", EXAMPLE / "repair/src/books/stops/offers.py"):
        extra = shutil.copy(source, before)
        assert inventory(tmp_path) != manifest
        Path(extra).unlink()
    plan = before / PLANS / "01-01-PLAN.md"
    plan.write_text("changed")
    assert inventory(tmp_path) != manifest
    plan.unlink()
    assert inventory(tmp_path) != manifest


# Run the installed functions with no other package, checkout or site modules on sys.path.
PROBE = """
import itertools, json, runpy, sys
from pathlib import Path
tool = runpy.run_path(sys.argv[1])
overlap = tool["overlap"]
plans = {}
for path in sorted(Path(sys.argv[2]).glob("*-PLAN.md")):
    plan = tool["parse_plan"](path.read_text(encoding="utf-8"))
    task, = plan["tasks"]
    scope, = task["files"]
    plans[path.name.removesuffix("-PLAN.md")] = (
        plan["wave"], scope, task["read_first"], plan["depends_on"], sorted(tool["dedup_declarations"](plan)))
pairs = list(itertools.permutations(plans, 2))
shared = [(a, b) for a, b in pairs if overlap(plans[a][1], plans[b][1])]
reads = [(a, b, p) for a, b in pairs for p in plans[b][2] if overlap(plans[a][1], p)]
owners = {p.as_posix(): [a for a in plans if overlap(plans[a][1], p.as_posix())] for p in Path("src").rglob("*.py")}
print(json.dumps([plans, shared, reads, owners]))
"""


def installed_reader(tmp_path, delivery):
    if delivery == "sync":
        project = tmp_path / "project"
        project.mkdir()
        (project / ".devtools.toml").write_text(
            '[[sync]]\nsource = "skills/phase/process-phase"\ndest = ".agents/skills/process-phase"\n')
        subprocess.run([*PYTHON, ROOT / "devtools/sync.py", "apply", "--as-is", "--project", project],
                       cwd=project, capture_output=True, check=True)
        home = project.rename(tmp_path / "moved") / ".agents"
    else:
        home = tmp_path / delivery
        shutil.copytree(ROOT / "plugins" / delivery, home)
    return home / "skills/process-phase/scripts/phase_tool.py"


def imports(root, owners):
    """Resolve the fixture's absolute imports without loading any bookshop code."""
    found, definitions = [], set()
    for path, (consumer,) in sorted(owners.items()):
        for node in ast.parse((root / path).read_bytes()).body:
            if isinstance(node, ast.FunctionDef):
                definitions.add((path, node.name))
            if isinstance(node, ast.ImportFrom):
                source = "src/" + node.module.replace(".", "/") + ".py"
                producer, = owners[source]
                if producer != consumer:
                    for alias in node.names:
                        found.append(dict(producer=producer, consumer=consumer, path=path, line=node.lineno,
                                          definition=source, name=alias.name))
    return found, definitions


@pytest.mark.parametrize("delivery", ["dvtp", "dvtm", "sync"])
def test_ownership_and_chronology(tmp_path, delivery):
    reader = installed_reader(tmp_path, delivery)
    wave = EXPECTED["wave_1"]
    alert, = wave["alerts"]
    edge = [alert["producer"], alert["consumer"], alert["read_first"]]
    scopes = {"01-01": "stops/", "01-02": "translate.py", "01-03": "covers.py",
              "01-04": "save_run.py", "01-05": "load_run.py"}

    def probe(root):
        return json.loads(subprocess.check_output([*PYTHON, "-c", PROBE, reader, PLANS], cwd=root))

    def check_reads(reads, name):
        assert reads == [edge] + ([["01-04", "01-05", "src/books/save_run.py"]] if name == "repair" else [])

    for name in SNAPSHOTS:
        root = tmp_path / name
        shutil.copytree(EXAMPLE / name, root)
        plans, shared, reads, owners = probe(root)
        assert shared == wave["overlap"]
        assert [p for p in plans if plans[p][0] == 1] == wave["roster"]
        assert [p for p in plans if plans[p][0] == 2] == EXPECTED["wave_2"][name]
        check_reads(reads, name)
        assert owners["src/books/covers.py"] == wave["unrelated"]
        for plan, (_, scope, paths, deps, additions) in plans.items():
            assert scope == "src/books/" + scopes[plan]
            assert paths == [p for _, b, p in reads if b == plan]
            assert deps == wave["declared_prerequisites"] and additions == []
        links, definitions = imports(root, owners)
        if name == "before":
            site = alert["import"]
            assert site["module"].replace(".", "/") + ".py" == edge[2].removeprefix("src/")
            assert links == [dict(producer=edge[0], consumer=edge[1], definition=edge[2],
                                  path=site["path"], line=site["line"], name=site["name"])]
            original = links
        else:
            new = wave[name + "_new_imports"]
            assert links == original + new
            assert all((row["definition"], row["name"]) in definitions for row in new)
            assert ("src/books/stops/offers.py", "ask_limit") not in definitions or name == "repair"

    before = tmp_path / "before"
    plan = before / PLANS / "01-01-PLAN.md"
    plan.write_text(plan.read_text().replace("stops/", "stops"))
    missing = probe(before)[2]
    assert missing == []  # Losing the directory declaration loses the witness.
    with pytest.raises(AssertionError):
        check_reads(missing, "before")
    repair = tmp_path / "repair"
    (repair / "src/books/covers.py").write_text("COVER = 'new'\n")
    (repair / "src/books/stops/offers.py").rename(repair / "src/books/stops/dialog.py")
    for file in (repair / "src/books/translate.py", repair / "src/books/stops/dialog.py"):
        file.write_text(file.read_text().replace("offers", "dialog").replace("ask_limit", "prompt"))
    changed, _ = imports(repair, probe(repair)[3])
    helper, = wave["repair_new_imports"]
    assert changed == original + [dict(helper, definition="src/books/stops/dialog.py", name="prompt")]


def expected_exit(scenario, reader):
    unexpected = EXPECTED["round_trip"][scenario][reader]
    return EXPECTED["exit_codes"]["nonempty_unexpected" if unexpected else "empty_unexpected"]


@pytest.mark.parametrize("scenario", EXPECTED["round_trip"])
@pytest.mark.parametrize("reader", ["original", "repaired"])
def test_round_trip(tmp_path, scenario, reader):
    unexpected = EXPECTED["round_trip"][scenario][reader]
    result = subprocess.run([*PYTHON, SCRIPT, scenario, reader], cwd=tmp_path, capture_output=True)
    assert result.returncode == expected_exit(scenario, reader) and not result.stderr, result.stderr
    report = json.loads(result.stdout)
    assert report["accepted"] is (not unexpected)
    assert report == dict(scenario=scenario, reader=reader, accepted=not unexpected, unexpected=unexpected)
    assert not list(tmp_path.iterdir())
    demo = runpy.run_path(str(SCRIPT))
    path = tmp_path / "job.json"
    demo["write_config"](path, scenario=scenario)
    values = {"limit": 5}
    if scenario in ("policy", "both"):
        values["stop_policy"] = "ask"
    if scenario in ("notice", "both"):
        values["stop_notice"] = "Ask before spending"
    if scenario == "unknown":
        values["unexpected"] = True
    assert json.loads(path.read_text(encoding="utf-8")) == values
    if unexpected:
        with pytest.raises(ValueError):
            demo["read_config"](path, reader=reader)
    else:
        assert demo["read_config"](path, reader=reader) == values


def test_invalid_data_and_cli(tmp_path, capsys, monkeypatch):
    demo = runpy.run_path(str(SCRIPT))
    path = tmp_path / "job.json"
    for reader in ("original", "repaired"):
        for invalid in ("{", "[]", "null", "{}", '{"limit":0}', '{"limit":-1}', '{"limit":true}',
                        '{"limit":1.0}', '{"limit":"5"}', '{"limit":5,"other":0}'):
            path.write_text(invalid)
            with pytest.raises(ValueError):
                demo["read_config"](path, reader=reader)
        path.write_text('{"zebra":1,"alpha":2}')
        with pytest.raises(ValueError, match="alpha.*zebra"):
            demo["read_config"](path, reader=reader)
    for key in ("stop_policy", "stop_notice"):
        valid = {"limit": 17, key: "Café"}
        path.write_text(json.dumps(valid, ensure_ascii=False), encoding="utf-8")
        assert demo["read_config"](path, reader="repaired") == valid
        for bad in ("", 2, None):
            path.write_text(json.dumps({"limit": 1, key: bad}))
            with pytest.raises(ValueError):
                demo["read_config"](path, reader="repaired")
    for args in (["bad", "original"], ["both", "bad"], []):
        with pytest.raises(SystemExit) as error:
            demo["main"](args)
        assert error.value.code == EXPECTED["exit_codes"]["invalid_cli"]

    def unavailable(*args, **kwargs):
        raise OSError("unavailable")

    monkeypatch.setitem(demo["main"].__globals__, "read_config", unavailable)
    with pytest.raises(OSError, match="unavailable"):
        demo["main"](["base", "original"])
    assert not capsys.readouterr().out


def test_cli_io_error_is_distinct_from_refusal(tmp_path):
    failed_write = """
import runpy, sys
from unittest.mock import patch
sys.argv.pop(0)
with patch("pathlib.Path.write_text", side_effect=OSError(28, "disk full")):
    runpy.run_path(sys.argv[0], run_name="__main__")
"""
    result = subprocess.run([*PYTHON, "-c", failed_write, SCRIPT, "notice", "repaired"],
                            cwd=tmp_path, capture_output=True)
    assert result.returncode == 3
    assert result.stdout == b""
    assert b"disk full" in result.stderr and b"Traceback" not in result.stderr


def test_offline_and_temporary(tmp_path):
    project = tmp_path / "bookshop"
    shutil.copytree(EXAMPLE / "before", project)
    subprocess.run(["git", "init", "-q", project], check=True)
    script = shutil.copy(SCRIPT, tmp_path / "renamed.py")

    def state():
        return {p: p.read_bytes() if p.is_file() else None for p in tmp_path.rglob("*")}

    before = state()
    guard = """
import runpy, sys
def check(event, args):
    if event.startswith("socket.") or event in ("subprocess.Popen", "os.system"):
        raise AssertionError(event)
sys.addaudithook(check)
sys.argv.pop(0)
runpy.run_path(sys.argv[0], run_name="__main__")
"""
    result = subprocess.run([*PYTHON, "-c", guard, script, "unknown", "repaired"], cwd=project,
                            env={**os.environ, "TMPDIR": str(tmp_path)}, capture_output=True)
    assert result.returncode == 1 and json.loads(result.stdout)["unexpected"] == ["unexpected"]
    assert state() == before


def test_walkthrough_and_captures(tmp_path):
    readme = README.read_text()
    check_readme(readme)
    check_walkthrough(tmp_path, PAGE.read_text(), readme, INDEX.read_text())


def test_comparison_disclosure():
    page = Page(PAGE.read_text()).root
    comparison = disclosure(page, ".//pre[@data-capture='comparison']")
    assert page.findall(".//*[@id='compare']") == [comparison[0]]
    assert comparison is not disclosure(page, ".//pre[@data-capture='preview']")
    assert "When did the shared helper appear?" in words(comparison)
    assert "Catalog and Translation" in words(comparison)
    for details in page.iter("details"):
        for child in list(details)[1:]:
            details.remove(child)
    for answer in ("Catalog and Translation", "ask_limit", "compare.py", "01-01 -> 01-02"):
        assert answer not in words(page)


@pytest.mark.parametrize("old,new", [
    ("</main>", "<a href='gone.html'>Missing</a></main>"),
    ("</main>", '<a href = "gone.html">Missing</a></main>'),
    ("<details", "<details open"),
    ("<figcaption", "<figcaption hidden"),
    ("<code>DAILY_LIMIT", '<code aria-hidden="true">DAILY_LIMIT'),
    ("Line 1 of", "Line 9 of"),
    ("Original · Refused", "Original · Accepted"),
    ("exit 1", "exit 0"),
])
def test_walkthrough_rejects_misleading_edits(tmp_path, old, new):
    html = PAGE.read_text().replace(old, new)
    with pytest.raises(AssertionError):
        check_walkthrough(tmp_path, html, README.read_text(), INDEX.read_text())


def test_readme_rejects_missing_target_and_wrong_exit():
    text = README.read_text()
    with pytest.raises(AssertionError, match="gone.md"):
        check_readme(text + "\n[more][ref]\n\n[ref]: gone.md\n")
    with pytest.raises(AssertionError):
        check_readme(text.replace("None | 0 | 0", "None | 1 | 0"))


def test_walkthrough_allows_other_sections_and_html_syntax(tmp_path):
    extra = """<section><details><summary>More</summary>
        <a href="adopt.html#from-gsd">Guide</a><br>
        <a href="https://docs.python.org/3/library/json.html">JSON&nbsp;docs</a>
        <pre data-capture="another">Another run</pre></details></section>"""
    html = PAGE.read_text().replace("</main>", extra + "</main>")
    index = INDEX.read_text().replace("<main>", '<main class="home">')
    readme = README.read_text() + '\n[x](round_trip.py "the script")\n'
    check_readme(readme)
    check_walkthrough(tmp_path, html, readme, index)


class Page(HTMLParser):
    """Read HTML syntax and keep the site's explicit nesting for scoped assertions."""

    VOID = "area base br col embed hr img input link meta param source track wbr".split()

    def __init__(self, html):
        super().__init__()
        self.tree = ElementTree.TreeBuilder()
        self.hrefs = []
        self.feed(html)
        self.close()
        self.root = self.tree.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "href" in attrs:
            self.hrefs.append(attrs["href"])
        if tag not in self.VOID:
            self.tree.start(tag, attrs)
        elif tag == "br":
            self.tree.data("\n")

    def handle_endtag(self, tag):
        if tag not in self.VOID:
            node = self.tree.end(tag)
            if (node.get("aria-hidden") or "").lower() == "true" or "hidden" in node.attrib:
                node.clear()  # Hidden diagrams cannot supply their own text alternatives.

    def handle_data(self, data):
        self.tree.data(data)


def words(node):
    assert node is not None
    return " ".join(" ".join(node.itertext()).split())


def link_targets(source, links):
    """Check local links and this repository's main-branch links offline."""
    targets = set()
    for link in links:
        url = urlsplit(link)
        path = unquote(url.path)
        if url.netloc or url.scheme:
            repo = re.fullmatch(r"/vasiloglou/dev-tools/(?:tree|blob)/main/(.+)", path)
            if url.hostname != "github.com" or not repo:
                continue
            target = ROOT / repo[1]
        else:
            target = source.parent / path if path else source
        target = target.resolve()
        assert target.is_relative_to(ROOT) and target.exists(), link
        if url.fragment and target.suffix == ".html":
            document = Page(target.read_text())
            assert any(n.get("id") == unquote(url.fragment) for n in document.root.iter()), link
        targets.add(target)
    return targets


def check_readme(readme):
    # Inline destinations and reference definitions, with an optional title after the path.
    links = re.findall(r"(?:\]\(\s*|^ {0,3}\[[^\]\n]+\]:\s*)<?([^\s)>]+)", readme, re.M)
    assert SCRIPT in link_targets(README, links)
    tool = runpy.run_path(str(ROOT / "skills/phase/process-phase/scripts/phase_tool.py"))
    tables = [table for table in tool["markdown_tables"](readme)
              if table[0][1][-2:] == ["Original exit", "Repaired exit"]]
    assert len(tables) == 1
    exits = [(cells[0].strip("`"), *cells[-2:]) for _, cells in tables[0][1:]]
    expected = [(case, str(expected_exit(case, "original")), str(expected_exit(case, "repaired")))
                for case in EXPECTED["round_trip"]]
    assert sorted(exits) == sorted(expected)


def disclosure(root, marker):
    matches = [d for d in root.iter("details") if d.find(marker) is not None]
    assert len(matches) == 1, marker
    details = matches[0]
    assert "open" not in details.attrib
    assert details[0].tag == "summary" and words(details[0])
    return details


def check_walkthrough(tmp_path, html, readme, index):
    assert Page(index).root.find(f".//main//a[@href='{PAGE.name}']") is not None
    page = Page(html)
    assert EXAMPLE in link_targets(PAGE, page.hrefs)

    plans = next((s for s in page.root.iter("section") if "plans" in s.get("class", "").split()), None)
    assert plans is not None
    assert words(plans.find(".//figure[ol]/figcaption"))
    first = disclosure(plans, ".//figure")
    assert words(first.find(".//figure/figcaption"))
    assert "covers.py" in words(first) and "covers.py" in readme
    paragraphs = [words(p) for p in first.findall(".//figure//p")]
    wave = EXPECTED["wave_1"]
    alert, = wave["alerts"]
    repair, = wave["repair_new_imports"]
    for site, source in ((alert["import"], alert["read_first"]), (repair, repair["definition"])):
        location = f"line {site['line']} of {Path(site['path']).name}"
        assert site["name"] in readme
        assert any(site["name"] in p and Path(source).name in p and "import" in p
                   and location in p.lower() for p in paragraphs), site

    runs = disclosure(page.root, ".//pre[@data-capture='original']")
    assert "stop_notice" in words(runs.find("p")) and "stop_notice" in readme
    shutil.copy(SCRIPT, tmp_path)
    for reader in ("original", "repaired"):
        selector = f".//pre[@data-capture='{reader}']"
        captures = runs.findall(selector)
        assert len(captures) == 1
        frame = runs.find(selector + "/..")
        body = "".join(captures[0].itertext())
        command, output = body.split("\n", 1)
        assert command == f"$ python3 round_trip.py notice {reader}"
        assert command[2:] in readme
        run = subprocess.run([sys.executable, *command.split()[2:]], cwd=tmp_path, capture_output=True)
        assert run.returncode == expected_exit("notice", reader) and not run.stderr
        outcome = "Accepted" if run.returncode == 0 else "Refused"
        assert words(frame.find("./div/b")) == f"{reader.title()} · {outcome}"
        assert words(frame.find("./div/em")) == f"exit {run.returncode}"
        assert run.stdout == output.encode()


PREVIEW_KEYS = ROOT / "tests/fixtures/dependency-exposure-phase-2"
CASES = json.loads((PREVIEW_KEYS / "cases.json").read_bytes())
ANSWERS = json.loads((PREVIEW_KEYS / "expected.json").read_bytes())
ROUTE = ".devtools/workflow-routing.json"
TOOL = ROOT / "plugins/dvtp/skills/process-phase/scripts/phase_tool.py"


def git(root, *args, stdin=None):
    search = os.pathsep.join(p for p in os.environ["PATH"].split(os.pathsep) if os.path.isabs(p))
    env = dict(PATH=os.defpath, GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_ALLOW_PROTOCOL="")
    return subprocess.check_output([shutil.which("git", path=search), "-c", "core.hooksPath=/dev/null",
                                    "-c", "user.name=Example", "-c", "user.email=example@example.invalid", *args],
                                   cwd=root, env=env, input=stdin, text=True).strip()


def freeze(root):
    git(root, "add", ".")
    git(root, "commit", "-qm", "snapshot")
    return git(root, "rev-parse", "HEAD")


def edit_plan(root, name, old, new):
    plan = root / PLANS / f"{name}-PLAN.md"
    text = plan.read_text()
    assert text.count(old) == 1
    plan.write_text(text.replace(old, new))


def project(tmp_path, case=None, delivery="dvtp"):
    root = tmp_path / "books"
    shutil.copytree(ROOT / CASES["template"], root)
    git(root, "init", "--template=", "-q")
    mode = "sync" if delivery == "sync" else "plugin"
    settings = dict(version=1, workflow="phase", delivery=dict(codex=mode, claude=mode))
    if mode == "plugin":
        settings["providers"] = dict(codex=delivery, claude=delivery)
    (root / ROUTE).parent.mkdir()
    (root / ROUTE).write_text(json.dumps(settings))
    (root / ".planning/milestones").mkdir()
    if case:
        for name, changes in case["replace"].items():
            for old, new in changes:
                edit_plan(root, name, old, new)
        for name, text in case["write"].items():
            (root / name).parent.mkdir(parents=True, exist_ok=True)
            (root / name).write_text(text)
    return root


def preview(root, base, wave=1, *, source="src", phase="01", tool=TOOL, harness=None, error=False,
            options=(), **extra):
    args = [*PYTHON, tool, "--format", "json", "wave-exposure", phase, str(wave), "--base", base,
            "--source-root", source]
    if harness:
        args += ["--harness", harness]
    args.extend(options)
    result = subprocess.run(args, cwd=root, env=dict(os.environ, **extra), capture_output=True, text=True)
    assert not result.stderr and str(root) not in result.stdout and "PRIVATE_TEXT" not in result.stdout
    report = json.loads(result.stdout)
    assert report["tool"] == "phase_tool.wave-exposure", report
    assert report["ok"] is not error and (result.returncode != 0) == error, report
    if error:
        assert report["error"]["code"] != "INTERNAL"
        return report["error"]
    return report["data"]


def check_binding(root, data, base, wave, source):
    assert (data["base"], data["phase"], data["wave"], data["source_root"]) == (base, "01", wave, source)
    assert data["coverage"] == "complete" and data["limitations"]
    assert re.fullmatch("[0-9a-f]{64}", data["repository"]) and re.fullmatch("[0-9a-f]{64}", data["input_id"])
    roster = EXPECTED["wave_1"]["roster"] if wave == 1 else EXPECTED["wave_2"]["before"]
    paths = [f"{PLANS}/{name}-PLAN.md" for name in roster]
    assert data["plans"] == [dict(id=name, path=path, sha256=hashlib.sha256((root / path).read_bytes()).hexdigest())
                             for name, path in zip(roster, paths)]


def test_preview_original_and_solo(tmp_path):
    root = project(tmp_path)
    base = freeze(root)
    wave = EXPECTED["wave_1"]
    alert, = wave["alerts"]
    report = preview(root, base)
    check_binding(root, report, base, 1, "src")
    assert report["overlap"] == wave["overlap"] and report["prerequisites"] == wave["declared_prerequisites"]
    row, = report["pairs"]
    assert [row["producer"], row["consumer"]] == [alert["producer"], alert["consumer"]]
    read, site = sorted(row["witnesses"], key=lambda w: w["kind"], reverse=True)
    assert (read["kind"], read["path"]) == ("read", alert["read_first"])
    assert site["kind"] == "import" and alert["import"].items() <= site.items()
    assert site["scope"] == read["scope"] == "src/books/stops/"
    assert site["shared"] is read["shared"] is False
    solo = preview(root, base, 2)
    check_binding(root, solo, base, 2, "src")
    assert solo["pairs"] == EXPECTED["wave_2"]["pair_credit"] and solo["input_id"] != report["input_id"]
    assert solo["repository"] == report["repository"]


@pytest.mark.parametrize("case", CASES["cases"], ids=lambda case: case["name"])
def test_preview_new_keys(tmp_path, case):
    root = project(tmp_path, case)
    source = case.get("source_root", "src")
    base = freeze(root)
    data = preview(root, base, CASES["wave"], source=source)
    check_binding(root, data, base, CASES["wave"], source)
    answer = ANSWERS[case["name"]]
    assert [[r["producer"], r["consumer"]] for r in data["pairs"]] == answer["pairs"]
    sites = data["pairs"][0]["witnesses"]
    assert [s["symbol"] for s in sites if s["kind"] == "symbol"] == answer["symbol"]
    assert [s["path"] for s in sites if s["kind"] == "read"] == answer["read"]
    assert [[s[k] for k in ("path", "line", "module", "name")] for s in sites
            if s["kind"] == "import"] == answer["import"]
    assert [s["path"] for s in data["unowned"]] == answer.get("unowned", [])
    assert all(s["scope"] == ("lib/map/ledger/*.py" if source == "lib" else "src/books/stops/") for s in sites)


def test_preview_shared_ownership_and_prerequisites(tmp_path):
    root = project(tmp_path)
    edit_plan(root, "01-03", "src/books/covers.py", "src/books/stops/*.py")
    edit_plan(root, "01-01", "**adds:** []", '**adds:** [{"target":"src/books/stops/new.py","symbol":"pause"}]')
    edit_plan(root, "01-02", "**action:** Ask", "**action:** Call pause. Ask")
    edit_plan(root, "01-02", "depends_on: []", "depends_on: [01]")
    data = preview(root, freeze(root))
    assert data["coverage"] == "partial"
    assert data["prerequisites"] == [{"producer": "01-01", "consumer": "01-02"}]
    overlap, = data["overlap"]
    assert overlap["plans"] == ["01-01", "01-03"]
    assert [(p["producer"], p["consumer"]) for p in data["pairs"]] == [("01-01", "01-02"), ("01-03", "01-02")]
    for row, kinds in zip(data["pairs"], (["import", "read", "symbol"], ["import", "read"])):
        assert sorted(w["kind"] for w in row["witnesses"]) == kinds
        assert all(w["shared"] for w in row["witnesses"])


def snapshot(root):
    return {p.relative_to(root): p.readlink() if p.is_symlink() else p.read_bytes() if p.is_file() else None
            for p in root.rglob("*")}


def test_preview_dirty_and_inert(tmp_path):
    root = project(tmp_path)
    edit_plan(root, "01-02", "</tasks>", "- **verify:** touch PRIVATE_TEXT\n</tasks>")
    path = root / "src/books/translate.py"
    path.write_text(path.read_text() + "open('PRIVATE_TEXT', 'w').close()\n")
    (root / ".gitattributes").write_text("*.py filter=trap\n")
    base = freeze(root)
    clean = preview(root, base)
    path.write_text("pass\n")
    changed = freeze(root)
    assert preview(root, changed)["input_id"] != clean["input_id"]
    assert [w["kind"] for w in preview(root, changed)["pairs"][0]["witnesses"]] == ["read"]
    git(root, "replace", base, changed)
    (root / PLANS / "01-01-PLAN.md").unlink()
    path.write_text("PRIVATE_TEXT\n")
    (root / ".planning/STATE.md").write_text("PRIVATE_TEXT")
    (root / "untracked").touch()
    git(root, "config", "filter.trap.clean", "touch PRIVATE_TEXT")
    git(root, "config", "filter.trap.smudge", "touch PRIVATE_TEXT")
    git(root, "config", "core.fsmonitor", "./monitor")
    (root / "monitor").write_text("#!/bin/sh\ntouch PRIVATE_TEXT\n")
    (root / "monitor").chmod(0o755)
    before = snapshot(root)
    trace = root / "trace"
    assert preview(root, base, GIT_TRACE=str(trace)) == clean
    assert snapshot(root) == before and not (root / "PRIVATE_TEXT").exists()
    preview(root, base, GIT_DIR=str(root / ".git"), error=True)


@pytest.mark.parametrize("source", ["from .stops import policy", "from books.stops.policy import *",
                                    "# coding: invalid_PRIVATE_TEXT\npass", "from absent import PRIVATE_TEXT",
                                    "import books.stops", "broken 'PRIVATE_TEXT", "__import__('PRIVATE_TEXT')"])
def test_preview_partial_reports(tmp_path, source):
    root = project(tmp_path)
    (root / "src/books/covers.py").write_text(source)
    report = preview(root, freeze(root))
    assert report["coverage"] == "partial" and report["pairs"]
    assert "src/books/covers.py" in json.dumps(report["limitations"])


def test_preview_refuses_invalid_bindings(tmp_path):
    root = project(tmp_path)
    base = freeze(root)
    tree = git(root, "rev-parse", "HEAD^{tree}")
    before = snapshot(root)
    for bad in ("HEAD", base[:10], "0" * 40, tree, "HEAD:PRIVATE_TEXT"):
        preview(root, bad, error=True)
    for source in ("/src", "../src", "src/../src", "src/books/translate.py", "absent", "C:/src", "src/*"):
        preview(root, base, source=source, error=True)
    preview(root, base, phase="../01", error=True)
    preview(root, base, wave=3, error=True)
    preview(root, base, wave="PRIVATE_TEXT", error=True)
    assert snapshot(root) == before
    for settings in ('{"PRIVATE_TEXT":true}', '{"planning_dir":"../PRIVATE_TEXT"}'):
        (root / ".devtools/phase_tool.settings.json").write_text(settings)
        preview(root, base, error=True)


@pytest.mark.parametrize("problem", ["source-link", "plan-link", "root-link", "duplicate-dir", "missing",
                                     "absolute", "read", "phase", "identity", "wave", "declaration", "tasks"])
def test_preview_refuses_unsafe_inventory(tmp_path, problem):
    root = project(tmp_path)
    plan = root / PLANS / "01-01-PLAN.md"
    if problem.endswith("-link"):
        path = {"source-link": root / "src/books/translate.py", "plan-link": plan, "root-link": root / "src"}[problem]
        path.rename(root / "other")
        path.symlink_to("other")
    elif problem == "duplicate-dir":
        shutil.copytree(root / PLANS, root / ".planning/phases/01-second")
    elif problem == "missing":
        shutil.rmtree(root / PLANS)
    elif problem == "read":
        edit_plan(root, "01-02", "src/books/stops/policy.py", "../PRIVATE_TEXT")
    else:
        old, new = {"absolute": ("src/books/stops/", "/PRIVATE_TEXT"),
                    "phase": ('phase: "01"', 'phase: "03"'), "identity": ('plan: "01-01"', 'plan: "01-02"'),
                    "wave": ("wave: 1", "wave: x"), "declaration": ("adds:** []", "adds:** PRIVATE_TEXT"),
                    "tasks": ("<tasks>", "")}[problem]
        edit_plan(root, "01-01", old, new)
    base = freeze(root)
    before = snapshot(root)
    preview(root, base, error=True)
    assert snapshot(root) == before


@pytest.mark.parametrize("delivery", ["dvtp", "dvtm", "sync"])
@pytest.mark.parametrize("harness", ["codex", "claude"])
def test_preview_delivery(tmp_path, delivery, harness):
    root = project(tmp_path, delivery=delivery)
    (root / ".planning").rename(root / "notes")
    settings = '{"planning_dir":"notes"}'
    if delivery == "sync":
        folder = ".agents/skills" if harness == "codex" else ".claude/skills"
        (root / ".devtools.toml").write_text(
            f'[[sync]]\nsource = "skills/phase/process-phase"\ndest = "{folder}/roadmap"\n'
            '[sync.settings."scripts/phase_tool.settings.json"]\nplanning_dir = "notes"\n'
            f'[[sync]]\nsource = "skills/workflow-routing"\ndest = "{folder}/routing"\n'
            f'[[sync]]\nsource = "skills/dependency-exposure"\ndest = "{folder}/signals"\n')
        subprocess.run([*PYTHON, ROOT / "devtools/sync.py", "apply", "--as-is", "--project", root],
                       cwd=root, check=True, capture_output=True)
        root = root.rename(tmp_path / "moved")
        home = root / folder
        tool = home / "roadmap/scripts/phase_tool.py"
    else:
        home = tmp_path / "installation/skills"
        shutil.copytree(ROOT / "plugins" / delivery, home.parent)
        tool = home / "process-phase/scripts/phase_tool.py"
        (root / ".devtools/phase_tool.settings.json").write_text(settings)
    skill = home / ("signals" if delivery == "sync" else "dependency-exposure")
    assert "disable-model-invocation: true" in (skill / "SKILL.md").read_text()
    assert "allow_implicit_invocation: false" in (skill / "agents/openai.yaml").read_text()
    base = freeze(root)
    before = snapshot(root)
    data = preview(root, base, tool=tool, harness=harness)
    assert len(data["pairs"]) == 1 and data["plans"][0]["path"].startswith("notes/phases/")
    assert "forecast" not in data
    assert "[shadow experiment](references/forecast.md)" in (skill / "SKILL.md").read_text()
    reference = (skill / "references/forecast.md").read_text()
    assert 'tool="$skill/scripts/partition_forecast.py"' in reference
    for action in ("packet", "seal", "score", "decision"):
        assert f'python3 -I -S -B "$tool" {action} < ' in reference
    helper = skill / "scripts/partition_forecast.py"
    assert helper.is_file()
    binding = {k: data[k] for k in ("phase", "wave", "plans", "repository", "source_root", "base")}
    plans = json.loads(subprocess.check_output(
        [*PYTHON, "-c", PROBE, tool, Path(data["plans"][0]["path"]).parent], cwd=root))[0]
    snap = dict(source="synthetic", project="shop", first_attempt=True, attempt="one", binding=binding,
                files={p["id"]: [plans[p["id"]][1]] for p in data["plans"]}, input_id=data["input_id"])
    digest = hashlib.sha256((json.dumps(snap, sort_keys=True, indent=2) + "\n").encode()).hexdigest()
    for extra in ({}, {"answer": "PRIVATE_TEXT"}):
        packet = subprocess.run([*PYTHON, helper, "packet"], cwd=root, input=json.dumps(
            dict(snapshot=snap, snapshot_sha256=digest, **extra)), capture_output=True, text=True)
        if extra:
            assert packet.returncode == 2 and not packet.stdout and "PRIVATE_TEXT" not in packet.stderr
        else:
            assert packet.returncode == 0 and json.loads(packet.stdout)["packet"]["snapshot"] == snap
    assert snapshot(root) == before
    record = assembly(root, data, "repair")
    options = pin(root, record)
    before = snapshot(root)
    checked = preview(root, base, tool=tool, harness=harness, options=options)
    assert checked["comparison"]["tracked"] == COMPARISONS["repair"]["tracked"]
    preview(root, base, tool=tool, harness=harness, options=options[:-1] + ["0" * 64], error=True)
    assert snapshot(root) == before
    saved = json.loads((root / ROUTE).read_bytes())
    for change in (dict(workflow="milestone"), dict(delivery={"codex": "disabled", "claude": "disabled"},
                                                    providers={})):
        (root / ROUTE).write_text(json.dumps(saved | change))
        before = snapshot(root)
        refused = preview(root, base, tool=tool, harness=harness, error=True)
        assert refused["code"] == "WORKFLOW" and refused["hint"]
        refused = preview(root, base, tool=tool, harness=harness, options=options, error=True)
        assert refused["code"] == "WORKFLOW"
        assert snapshot(root) == before
    if delivery == "sync":
        (root / ROUTE).write_text(json.dumps(saved))
        (home / "routing/scripts/setup.py").write_text("open('PRIVATE_TEXT', 'w').close()\n")
        before = snapshot(root)
        preview(root, base, tool=tool, harness=harness, error=True)
        assert snapshot(root) == before


def test_preview_documented_projection(tmp_path):
    root = project(tmp_path)
    route = '{"version":1,"workflow":"phase","delivery":{"codex":"plugin","claude":"disabled"},"providers":{"codex":"dvtp"}}'
    (root / ROUTE).write_text(route + "\n")
    base = freeze(root)
    readme = README.read_text()
    assert route in readme and 'python3 -I -S -B "$tool" --format json wave-exposure 01 1 --base "$base"' in readme
    capture = Page(PAGE.read_text()).root.find(".//pre[@data-capture='preview']")
    assert capture is not None
    raw = subprocess.check_output([*PYTHON, TOOL, "--format", "json", "wave-exposure", "01", "1", "--base", base],
                                  cwd=root)
    data = json.loads(raw)["data"]
    lines = [f'{p["producer"]} -> {p["consumer"]}  ' + ", ".join(sorted(w["kind"] for w in p["witnesses"]))
             for p in data["pairs"]]
    assert "".join(capture.itertext()).strip() == "\n".join(lines)


def test_preview_common_import_and_ambiguous_module(tmp_path):
    root = project(tmp_path)
    edit_plan(root, "01-03", "src/books/covers.py", "tests/test_badges.py")
    (root / "tests").mkdir()
    (root / "tests/test_badges.py").write_text(
        "def test_badges():\n    from books.stops.policy import DAILY_LIMIT as limit\n")
    base = freeze(root)
    data = preview(root, base)
    assert [(p["producer"], p["consumer"]) for p in data["pairs"]] == [("01-01", "01-02"), ("01-01", "01-03")]
    site, = data["pairs"][1]["witnesses"]
    assert (site["path"], site["line"], site["name"]) == ("tests/test_badges.py", 2, "DAILY_LIMIT")
    assert not site["shared"]
    package = root / "src/books/stops/policy"
    package.mkdir()
    (package / "__init__.py").write_text("DAILY_LIMIT = 42\n")
    partial = preview(root, freeze(root))
    assert partial["coverage"] == "partial"
    imports = [w for w in partial["pairs"][0]["witnesses"] if w["kind"] == "import"]
    assert {w["target"] for w in imports} == {"src/books/stops/policy.py", "src/books/stops/policy/__init__.py"}
    assert all(w["shared"] for w in imports)


def test_preview_multiple_symbol_producers(tmp_path):
    root = project(tmp_path)
    for owner, file in (("01-01", "stops/new"), ("01-03", "covers")):
        addition = json.dumps([dict(target=f"src/books/{file}.py", symbol="get_credit")])
        edit_plan(root, owner, "**adds:** []", "**adds:** " + addition)
    edit_plan(root, "01-02", "**action:** Ask", "**action:** Call get_credit. Ask")
    data = preview(root, freeze(root))
    mentions = [(p["producer"], w["shared"]) for p in data["pairs"] if p["consumer"] == "01-02"
                for w in p["witnesses"] if w["kind"] == "symbol"]
    assert mentions == [("01-01", True), ("01-03", True)] and data["coverage"] == "partial"


@pytest.mark.parametrize("change", [
    '- **files:** `../PRIVATE_TEXT`\n- **files:** `src/item.py`',
    '- **files:** `src/foo.py`\n- **read_first:** `../PRIVATE_TEXT',
    '- **files:** `src/foo.py`\n- **adds:** [{"target":"../PRIVATE_TEXT","target":"src/foo.py"}]',
])
def test_preview_rejects_ambiguous_task_fields(tmp_path, change):
    root = project(tmp_path)
    edit_plan(root, "01-01", '- **files:** `src/books/stops/`\n- **adds:** []', change)
    preview(root, freeze(root), error=True)


def test_preview_rejects_redirected_provider_settings(tmp_path):
    root = project(tmp_path)
    base = freeze(root)
    (root / ".claude").mkdir()
    (root / "other.json").write_text("{}")
    (root / ".claude/settings.json").symlink_to("../other.json")
    before = snapshot(root)
    preview(root, base, harness="claude", error=True)
    assert snapshot(root) == before


@pytest.mark.parametrize("symbol", ["title", "auto", "verify", "run"])
def test_preview_ignores_scaffolding(tmp_path, symbol):
    root = project(tmp_path)
    if symbol == "run":
        template = (TOOL.parent.parent / "templates/PLAN.md").read_text().replace("{{PHASE}}", "01")
        for number in ("01", "02"):
            plan = template.replace("01-01", "01-" + number).replace("src/<package>/<pkg>/<module>.py",
                                                                     f"src/books/stops/book{number}.py")
            (root / PLANS / f"01-{number}-PLAN.md").write_text(plan)
    elif symbol == "verify":
        edit_plan(root, "01-03", "</tasks>", "- **verify:** `pytest`\n</tasks>")
    addition = json.dumps([dict(target="src/books/stops/book.py", symbol=symbol)])
    edit_plan(root, "01-01", "**adds:** []", "**adds:** " + addition)
    data = preview(root, freeze(root))
    assert [w for row in data["pairs"] for w in row["witnesses"] if w["kind"] == "symbol"] == []


@pytest.mark.parametrize("field", ["action", "acceptance", "verify"])
def test_preview_qualified_reference(tmp_path, field):
    root = project(tmp_path)
    edit_plan(root, "01-01", "**adds:** []", '**adds:** [{"target":"src/books/stops/book.py","symbol":"Ledger.close"}]')
    edit_plan(root, "01-02", "**action:** Ask", f"**{field}:** Check\n  - `Ledger.close()` then ask")
    edit_plan(root, "01-03", "**action:** Use", "**action:** Check close, OtherLedger.close, LedgerXclose and Ledger.closed. Use")
    data = preview(root, freeze(root))
    assert data["coverage"] == "complete"
    assert [(row["consumer"], w["line"], w["symbol"]) for row in data["pairs"]
            for w in row["witnesses"] if w["kind"] == "symbol"] == [("01-02", 25, "Ledger.close")]


@pytest.mark.parametrize("scope", ["src/books/stops/", "src/books/stops", "src/books/stops/*.py"])
def test_preview_directory_read(tmp_path, scope):
    root = project(tmp_path)
    edit_plan(root, "01-01", "src/books/stops/", scope)
    edit_plan(root, "01-02", "src/books/stops/policy.py", "src/books/stops")
    (root / "src/books/translate.py").write_text("pass\n")
    data = preview(root, freeze(root))
    assert data["unowned"] == [] and data["coverage"] == "complete"
    pair, = data["pairs"]
    assert (pair["producer"], pair["consumer"]) == ("01-01", "01-02")
    assert pair["witnesses"] == [dict(kind="read", path="src/books/stops", scope=scope, shared=False)]


@pytest.mark.parametrize("name,old,new", [
    ("01-04", "auto\n- **files:** `src/books/save_run.py`", "checkpoint:human-verify"),
    ("01-03", "auto\n- **files:** `src/books/covers.py`", "checkpoint:decision"),
    ("01-03", 'plan: "01-03"', 'plan: "01-03"   # covers'),
    ("01-04", 'phase: "01"', "phase: 1"),
    ("01-03", "wave: 1", 'wave: "1"  # draft'),
    ("01-02", "## Objective", "## Objective\nSee `<tasks>` for the work."),
    ("01-02", "**action:** Ask", "**action:** See </tasks> for the end. Ask"),
], ids=["checkpoint", "decision", "comment", "numeric", "wave-comment", "prose", "inline-end"])
def test_preview_valid_drafts(tmp_path, name, old, new):
    root = project(tmp_path)
    edit_plan(root, name, old, new)
    data = preview(root, freeze(root))
    assert data["coverage"] == "complete" and len(data["pairs"]) == 1


@pytest.mark.parametrize("change", [
    'phase: "01', "phase: 3", "phase: 1x", "phase: 1\nphase : 1", 'phase: 1\nplan: "01-04"',
    'phase: "01" PRIVATE_TEXT', "phase: 1\nwave : 2",
])
def test_preview_identity_diagnostic(tmp_path, change):
    root = project(tmp_path)
    edit_plan(root, "01-04", 'phase: "01"', change)
    error = preview(root, freeze(root), error=True)
    assert error["code"] == "WAVE_INPUT" and "01-04" in error["message"] and "identity" in error["message"]


@pytest.mark.parametrize("path", ["src/data/latest", "src/__init__.py", "src/books/stops/extra", "src/data",
                                 "src/other.py", "src/other"])
def test_preview_required_links(tmp_path, path):
    root = project(tmp_path)
    link = root / path
    link.parent.mkdir(exist_ok=True)
    link.symlink_to("PRIVATE_TEXT")
    if path == "src/data":
        edit_plan(root, "01-02", "src/books/stops/policy.py", "src/data/ledger")
    if path in ("src/other", "src/other.py"):
        (root / "src/books/translate.py").write_text("from other.book import number\n")
    if path in ("src/data/latest", "src/__init__.py"):
        assert preview(root, freeze(root))["coverage"] == "complete"
    else:
        assert "redirect" in preview(root, freeze(root), error=True)["message"].lower()


def test_preview_stdlib_and_local_shadow(tmp_path):
    root = project(tmp_path)
    source = root / "src/books/translate.py"
    source.write_text("from __future__ import annotations\nimport json\nfrom dataclasses import dataclass\n"
                      + source.read_text())
    data = preview(root, freeze(root))
    assert data["coverage"] == "complete" and data["pairs"][0]["witnesses"][0]["line"] == 4
    edit_plan(root, "01-03", "src/books/covers.py", "src/dataclasses.py`, `src/json.py")
    (root / "src/dataclasses.py").write_text("dataclass = 42\n")
    (root / "src/json.py").touch()
    data = preview(root, freeze(root))
    assert data["coverage"] == "partial"
    assert data["pairs"][1]["witnesses"][0]["target"] == "src/dataclasses.py"


def test_preview_import_limits(tmp_path):
    root = project(tmp_path)
    (root / "src/books/stops/__init__.py").touch()
    (root / "src/books/translate.py").write_text("from books.stops import policy\n")
    (root / "src/books/covers.py").write_text("import unknown\n" * 68)
    data = preview(root, freeze(root))
    sites = [w for w in data["pairs"][0]["witnesses"] if w["kind"] == "import"]
    assert data["coverage"] == "partial" and len(sites) == 2 and all(w["shared"] for w in sites)
    assert len(data["limitations"]) < 10
    assert any("68" in limit and "covers.py" in limit for limit in data["limitations"])


def test_preview_flat_layout(tmp_path):
    root = project(tmp_path)
    (root / "src/books").rename(root / "books")
    for plan in (root / PLANS).glob("*-PLAN.md"):
        plan.write_text(plan.read_text().replace("src/", ""))
    base = freeze(root)
    data = preview(root, base, source=".")
    check_binding(root, data, base, 1, ".")
    assert data["pairs"][0]["witnesses"][0]["target"] == "books/stops/policy.py"
    for bad in ("", "./books", "./..", ".git", "../books"):
        preview(root, base, source=bad, error=True)


def test_preview_git_path(tmp_path):
    root = project(tmp_path)
    base = freeze(root)
    for folder in (root, root / "bin"):
        folder.mkdir(exist_ok=True)
        command = folder / "git"
        command.write_text("#!/bin/sh\nexit 99\n")
        command.chmod(0o755)
    command = tmp_path / "trusted/git"
    command.parent.mkdir()
    command.write_text(f'#!/bin/sh\n[ "$PATH" = "{os.defpath}" ] && [ -z "$GIT_TRACE" ] || exit 98\n'
                       f'echo git >> "{tmp_path}/used"\nexec "{shutil.which("git")}" "$@"\n')
    command.chmod(0o755)
    preview(root, base, PATH=f":bin:./:{tmp_path}/missing:{command.parent}", GIT_TRACE="1")
    assert (tmp_path / "used").is_file()
    error = preview(root, base, PATH=":bin:.", error=True)
    assert "Git" in error["message"] and error["code"] != "WORKFLOW"


@pytest.mark.parametrize("first,coverage", [
    ("pass", "complete"), ("# coding: utf-8", "complete"), ("# coding: utf_8_sig", "complete"),
    ("#!/usr/bin/python", "partial"), ("", "partial"),
])
def test_preview_cookie_position(tmp_path, first, coverage):
    root = project(tmp_path)
    (root / "src/books/covers.py").write_text(first + "\n# coding: invalid_PRIVATE_TEXT\n")
    data = preview(root, freeze(root))
    assert data["coverage"] == coverage


@pytest.mark.parametrize("change", [
    "checkpoint:unknown", "auto", "auto\n</tasks>\n<tasks>",
    'auto\n- **files:** `src/ok.py`\n- **adds:** [{"target":"src/ok.py","symbol":"Ledger..close"}]',
])
def test_preview_invalid_task_diagnostic(tmp_path, change):
    root = project(tmp_path)
    edit_plan(root, "01-04", "auto\n- **files:** `src/books/save_run.py`\n- **adds:** []", change)
    error = preview(root, freeze(root), error=True)
    assert "01-04" in error["message"] and "task" in error["message"]


COMPARISON_KEYS = ROOT / "tests/fixtures/dependency-exposure-phase-3"
ASSIGNMENTS = json.loads((COMPARISON_KEYS / "tracks.json").read_bytes())
COMPARISONS = json.loads((COMPARISON_KEYS / "expected.json").read_bytes())
CROSS = json.loads((COMPARISON_KEYS / "cross.json").read_bytes())
OFFERS = "src/books/stops/offers.py"
TRANSLATE = "src/books/translate.py"


def branch(root, base, files, message):
    """Make and verify one independent descendant in the disposable repository."""
    git(root, "read-tree", base)
    for name, text in files.items():
        if text is None:
            git(root, "update-index", "--force-remove", "--", name)
        else:
            blob = git(root, "hash-object", "-w", "--stdin", stdin=text)
            git(root, "update-index", "--add", "--cacheinfo", "100644", blob, name)
    tip = git(root, "commit-tree", git(root, "write-tree"), "-p", base, "-m", message)
    assert git(root, "rev-parse", tip + "^") == base
    assert git(root, "diff", "--no-renames", "--name-only", base, tip).splitlines() == sorted(files)
    return tip


def assembly(root, data, case, *, changes=None, assignment=None):
    assignment = ASSIGNMENTS[case] if assignment is None else assignment
    if changes is None:
        changes = CROSS if case == "cross" else {
            p: (EXAMPLE / case / p).read_text() for paths in assignment.values() for p in paths}
    base = data["base"]
    tracks = {key: branch(root, base, {p: changes[p] for p in files}, key) for key, files in assignment.items()}
    candidate = branch(root, base, changes, "assembled")
    return dict(version=1, input_id=data["input_id"], base=base, phase=data["phase"], wave=data["wave"],
                attempt="sample-1", stage="repair" if case == "repair" else "first", candidate=candidate,
                tracks=tracks)


def pin(root, record, raw=None):
    raw = json.dumps(record).encode() if raw is None else raw
    (root / "attempt.json").write_bytes(raw)
    return ["--candidate", record["candidate"], "--stage", record["stage"], "--manifest", "attempt.json",
            "--manifest-sha256", hashlib.sha256(raw).hexdigest()]


def compare_import(root, producers, consumer, *, covers=None):
    base = freeze(root)
    data = preview(root, base)
    cover = "src/books/covers.py"
    files = {**producers, TRANSLATE: consumer, cover: covers or CROSS[cover]}
    record = assembly(root, data, "first", changes=files,
                      assignment={"01-01": list(producers), "01-02": [TRANSLATE], "01-03": [cover]})
    return preview(root, base, options=pin(root, record))


@pytest.mark.parametrize("binding", ["reexport", "conditional", "alias", "constant", "no-alert"])
def test_comparison_indirect_binding(tmp_path, binding):
    root = project(tmp_path)
    if binding == "no-alert":
        edit_plan(root, "01-02", "src/books/stops/policy.py", "src/books/translate.py")
        (root / TRANSLATE).write_text("pass\n")
    if binding in ("reexport", "no-alert"):
        files = {"src/books/stops/impl.py": "def ask(): pass\n",
                 "src/books/stops/__init__.py": "from books.stops.impl import ask\n"}
        use = "from books.stops import ask\n"
    elif binding == "conditional":
        files = {OFFERS: "import sys\nif sys.version_info >= (3, 11):\n    def ask(): pass\n"}
        use = "from books.stops.offers import ask\n"
    else:
        files = {OFFERS: "class _Permit: pass\nPermit = _Permit\n" if binding == "alias" else "Permit = 1\n"}
        use = "from books.stops.offers import Permit\n"
    data = compare_import(root, files, use)
    assert data["coverage"] == "complete" and bool(data["pairs"]) == (binding != "no-alert")
    result = data["comparison"]
    assert result["coverage"] == "partial"
    assert result["tracked"] == result["planned"] == []
    assert all(site["path"] != TRANSLATE for site in result["sites"])
    assert any(e["path"] == TRANSLATE and e["line"] == 1 for e in result["excluded"])
    assert any("binding" in reason and TRANSLATE in reason for reason in result["limitations"])
    assert result["matches"] is result["first_matches"] is result["extra_alerts"] is result["missed_pairs"] is None


@pytest.mark.parametrize("origin", ["survives", "deleted", "reexports", "still-defined"])
def test_comparison_moved_definition(tmp_path, origin):
    root = project(tmp_path)
    policy = "src/books/stops/policy.py"
    (root / policy).write_text("LIMIT = 7\ndef ask(): pass\n")
    (root / TRANSLATE).write_text("from books.stops.policy import ask\n")
    remaining = {"survives": "LIMIT = 7\n", "deleted": None, "reexports": "from books.stops.offers import ask\n",
                 "still-defined": "LIMIT = 8\ndef ask(): pass\n"}
    data = compare_import(root, {policy: remaining[origin], OFFERS: "def ask(): pass\n"},
                          "from books.stops.offers import ask\n")
    assert data["coverage"] == "complete" and len(data["pairs"]) == 1
    result = data["comparison"]
    if origin == "still-defined":
        assert result["coverage"] == "complete" and result["first_matches"] == COMPARISONS["repair"]["tracked"]
        return
    assert result["tracked"] == result["planned"] == result["sites"] == []
    assert result["first_matches"] is None and result["coverage"] == "partial"
    assert any(e["name"] == "ask" and "move" in e["reason"] for e in result["excluded"])


@pytest.mark.parametrize("body,conflict", [
    ("match data:\n    case {**f}: pass", True),
    ("def reset():\n    global f\n    f = None", True),
    ("class Holder:\n    async def reset(self):\n        global f\n        del f", True),
    ("def reset():\n    global f\n    def inner(value=(f := None)): pass", True),
    ("def read():\n    global f\n    return f\ndef local():\n    f = 1", False),
    ("def read(items):\n    global f\n    return [f for f in items]", False),
    ("def local(data):\n    match data:\n        case {**f}: pass", False),
])
def test_comparison_global_and_mapping_bindings(tmp_path, body, conflict):
    root = project(tmp_path)
    result = compare_import(root, {OFFERS: "def f(): pass\n" + body + "\n"},
                            "from books.stops.offers import f\n")["comparison"]
    if conflict:
        assert result["sites"] == [] and result["coverage"] == "partial"
        assert result["tracked"] == [] and result["first_matches"] is None
    else:
        assert result["coverage"] == "complete" and result["first_matches"] == COMPARISONS["repair"]["tracked"]


@pytest.mark.parametrize("gap", ["candidate", "preview", "neither"])
def test_comparison_miss_bounds(tmp_path, gap):
    root = project(tmp_path)
    if gap == "preview":
        (root / "src/books/covers.py").write_text("from . import missing\n")
    use = "from books.stops.offers import Permit\n"
    data = compare_import(root, {OFFERS: CROSS[OFFERS]}, use,
                          covers=use * 2 + ("from . import missing\n" if gap == "candidate" else ""))
    assert data["coverage"] == ("partial" if gap == "preview" else "complete")
    result = data["comparison"]
    assert result["matches"] == result["first_matches"] == [["01-01", "01-02"]]
    assert result["tracked"] == [["01-01", "01-02"], ["01-01", "01-03"]]
    if gap == "neither":
        assert result["coverage"] == "complete" and result["missed_pairs"] == [["01-01", "01-03"]]
        assert result["extra_alerts"] == []
    else:
        assert result["coverage"] == "partial" and result["missed_pairs"] is result["extra_alerts"] is None
        assert result["lower_bounds"]["missed_pairs"] == (None if gap == "preview" else [["01-01", "01-03"]])


def test_comparison_partial_without_known_misses(tmp_path):
    result = compare_import(project(tmp_path), {OFFERS: CROSS[OFFERS]}, "from . import missing\n")["comparison"]
    assert result["coverage"] == "partial" and result["tracked"] == []
    assert result["missed_pairs"] is result["extra_alerts"] is None
    assert result["lower_bounds"]["missed_pairs"] == []
    assert result["lower_bounds"]["extra_alerts"] is None


@pytest.mark.parametrize("case", ["first", "repair", "cross"])
def test_comparison_frozen_cases(tmp_path, case):
    root = project(tmp_path)
    base = freeze(root)
    data = preview(root, base)
    assert "comparison" not in data
    record = assembly(root, data, case)
    options = pin(root, record)
    (root / TRANSLATE).write_text("PRIVATE_TEXT")
    (root / OFFERS).write_text("open('PRIVATE_TEXT', 'w').close()")
    (root / ".planning/STATE.md").write_text("PRIVATE_TEXT")
    git(root, "replace", record["candidate"], base)
    git(root, "config", "diff.external", "touch PRIVATE_TEXT")
    before = snapshot(root)
    checked = preview(root, base, options=options, GIT_TRACE=str(root / "trace"))
    result = checked.pop("comparison")
    assert checked == data and snapshot(root) == before
    assert all(result[k] == record[k] for k in ("candidate", "attempt", "stage", "tracks"))
    assert result["manifest_sha256"] == options[-1]
    answer = COMPARISONS[case]
    for method in ("planned", "tracked"):
        assert result[method] == answer[method]
    assert result["matches"] == answer["planned"]
    assert result["first_matches"] == (None if case == "repair" else result["matches"])
    sites = [[s[k] for k in ("target", "name", "definition_line", "path", "line")] for s in result["sites"]]
    if case != "cross":
        assert result["coverage"] == "complete"
        assert result["extra_alerts"] == (COMPARISONS["repair"]["planned"] if case == "first" else [])
        assert result["missed_pairs"] == []
        assert sites == answer["new_cross_imports"]
        return
    assert result["coverage"] == "partial" and result["limitations"]
    assert result["extra_alerts"] is result["missed_pairs"] is None
    assert result["lower_bounds"]["missed_pairs"] == answer["tracked"][1:]
    assert result["lower_bounds"]["matches"] == answer["planned"]
    assert sorted(sites) == sorted(answer["definition"] + s for s in answer["sites"])
    assert set(answer["excluded"]) <= {s["name"] for s in result["excluded"]}
    changes = {row["path"]: row for row in result["changes"]}
    assert set(changes) == set(CROSS)
    assert sorted(p for p, row in changes.items() if len(row["tracked"]) > 1) == answer["ambiguous_track"]
    assert sorted(p for p, row in changes.items() if not row["tracked"]) == answer["no_track"]
    assert sorted(p for p, row in changes.items() if not row["planned"]) == answer["no_plan"]
    for site in result["sites"]:
        for role, path in (("producer", site["target"]), ("consumer", site["path"])):
            expected = sorted(k for k, paths in ASSIGNMENTS[case].items() if path in paths)
            assert site[role]["tracked"] == expected
            assert site[role]["planned"] == ([] if path in answer["no_plan"] else expected)


def test_comparison_solo_and_missing_first(tmp_path):
    root = project(tmp_path)
    base = freeze(root)
    initial = preview(root, base, 2)
    unknown = preview(root, base, 2, options=["--missing-first"])["comparison"]
    assert unknown["stage"] == "first" and unknown["coverage"] == "unknown" and unknown["limitations"]
    assert all(unknown[k] is None for k in ("candidate", "tracked", "planned", "matches", "first_matches",
                                            "extra_alerts", "missed_pairs", "lower_bounds"))
    later = PLANS + "/01-05-PLAN.md"
    save = "src/books/save_run.py"
    files = {later: (EXAMPLE / "repair" / later).read_text(), save: "def save(): pass\n",
             "src/books/load_run.py": "from books.save_run import save\n"}
    record = assembly(root, initial, "repair", changes=files, assignment={"01-04": [save]})
    options = pin(root, record)
    response = preview(root, base, 2, options=options)
    result = response.pop("comparison")
    assert response == initial and [p["id"] for p in response["plans"]] == EXPECTED["wave_2"]["before"]
    assert result["first_matches"] is None and result["coverage"] == "partial"
    assert result["planned"] == result["tracked"] == EXPECTED["wave_2"]["pair_credit"]
    site, = result["sites"]
    assert site["consumer"] == dict(planned=[], tracked=[])
    solo = dict(record, candidate=record["tracks"]["01-04"], stage="first")
    result = preview(root, base, 2, options=pin(root, solo))["comparison"]
    assert result["coverage"] == "complete" and result["first_matches"] == []


def test_comparison_binding_controls(tmp_path):
    root = project(tmp_path)
    base = freeze(root)
    data = preview(root, base)
    first = assembly(root, data, "first")
    repair = assembly(root, data, "repair")
    options = pin(root, first)
    a, b, c = first["tracks"].values()
    swapped = {"01-01": b, "01-02": a, "01-03": c}
    for update in (dict(tracks=swapped), dict(candidate=repair["candidate"]), dict(stage="repair")):
        pin(root, first | update)
        preview(root, base, options=options, error=True)
    pin(root, first)
    for wrong in (options[2:], options[:4], options[:2] + options[4:], options[:-2], options + ["--missing-first"],
                  options + ["--stage", "first"], ["--stage", "first"], options[:3] + ["repair"] + options[4:],
                  ["--candidate", repair["candidate"]] + options[2:]):
        preview(root, base, options=wrong, error=True)
    (root / "alias").symlink_to("attempt.json")
    (root / "via").symlink_to(".")
    for name in ("alias", "via/attempt.json", "../attempt.json", ".git/HEAD", ".", str(root / "attempt.json")):
        preview(root, base, options=options[:5] + [name] + options[6:], error=True)
    tree = git(root, "rev-parse", "HEAD^{tree}")
    unrelated = git(root, "commit-tree", tree, "-m", "unrelated")
    # Even a local graft must not turn unrelated history into real ancestry.
    (root / ".git/info").mkdir(exist_ok=True)
    (root / ".git/info/grafts").write_text(f"{unrelated} {base}\n")
    for change in (dict(version=True), dict(wave=True), dict(phase="02"), dict(input_id="0" * 64),
                   dict(base=b), dict(attempt=" "), dict(extra=1), dict(tracks=swapped | {"01-03": b}),
                   dict(tracks={"01-01": a}), dict(tracks=swapped | {"01-05": unrelated}),
                   dict(tracks=swapped | {"01-02": unrelated}), dict(tracks=swapped | {"01-01": tree}),
                   dict(candidate=unrelated), dict(candidate=base), dict(candidate=a[:12]), dict(candidate=tree)):
        opts = pin(root, first | change)
        before = snapshot(root)
        assert preview(root, base, options=opts, error=True)["code"] == "WAVE_INPUT"
        assert snapshot(root) == before
    for raw in (b"PRIVATE_TEXT", json.dumps(first).replace('"tracks": {', f'"tracks": {{"01-01": "{a}",').encode()):
        preview(root, base, options=pin(root, first, raw), error=True)
    preview(root, base, source=".", options=pin(root, first), error=True)


@pytest.mark.parametrize("problem", ["syntax", "base-syntax", "unknown", "module", "shadow", "binding", "existing",
                                     "preexisting-use", "shared", "renamed", "async"])
def test_comparison_exact_targets(tmp_path, problem):
    root = project(tmp_path)
    files = dict(CROSS)
    assignment = {p: list(paths) for p, paths in ASSIGNMENTS["repair"].items()}
    files = {p: files[p] for paths in assignment.values() for p in paths}
    if problem == "base-syntax":
        (root / OFFERS).write_text("broken 'PRIVATE_TEXT")
    if problem == "syntax":
        files[OFFERS] = "broken 'PRIVATE_TEXT"
    if problem == "unknown":
        files[OFFERS] = "pass\n"
    if problem == "module":
        package = OFFERS[:-3] + "/__init__.py"
        files[package] = files[OFFERS]
        assignment["01-01"].append(package)
    if problem == "shadow":
        (root / "src/books/stops.py").write_text("pass\n")
    if problem == "binding":
        files[OFFERS] += "Permit = 0\n"
    if problem == "existing":
        (root / OFFERS).write_text("Permit = None\n")
    if problem == "preexisting-use":
        (root / TRANSLATE).write_text("from books.stops.offers import Permit\n")
    if problem == "shared":
        assignment["01-03"].append(OFFERS)
    if problem == "renamed":
        renamed = "src/books/moved.py"
        files[renamed], files[TRANSLATE] = files[TRANSLATE], None
        assignment["01-02"].append(renamed)
    if problem == "async":
        files[OFFERS] = "async def Permit(): pass\n"
    base = freeze(root)
    record = assembly(root, preview(root, base), "first", changes=files, assignment=assignment)
    result = preview(root, base, options=pin(root, record))["comparison"]
    if problem in {"async", "renamed"}:
        assert len(result["sites"]) == 2 and result["tracked"] == COMPARISONS["repair"]["tracked"]
        if problem == "renamed":
            assert result["planned"] == [] and result["coverage"] == "partial"
            assert {r["path"] for r in result["changes"]} >= {TRANSLATE, renamed}
    else:
        assert result["tracked"] == []
        assert result["matches"] == ([] if problem == "existing" else None)
        if problem == "shared":
            assert result["planned"] == COMPARISONS["repair"]["planned"]
        else:
            assert result["sites"] == []
        if problem != "existing":
            assert result["coverage"] == "partial" and result["extra_alerts"] is None


def test_comparison_track_content_and_self_edge(tmp_path):
    root = project(tmp_path)
    base = freeze(root)
    data = preview(root, base)
    record = assembly(root, data, "repair")
    record["tracks"]["01-01"] = branch(root, base, {OFFERS: "def other(): pass\n"}, "other")
    result = preview(root, base, options=pin(root, record))["comparison"]
    assert result["planned"] == COMPARISONS["repair"]["planned"]
    assert result["coverage"] == "partial" and result["tracked"] == [] and result["matches"] is None
    assert next(r for r in result["changes"] if r["path"] == OFFERS)["differs"]
    record = assembly(root, data, "repair", assignment={
        "01-01": [OFFERS, TRANSLATE], "01-02": ["src/books/stops/policy.py"], "01-03": ["src/books/covers.py"]})
    result = preview(root, base, options=pin(root, record))["comparison"]
    assert result["sites"] and result["tracked"] == [] and result["matches"] is None


def test_comparison_alternate_root_and_existing_use(tmp_path):
    case = next(c for c in CASES["cases"] if c["name"] == "alternate")
    root = project(tmp_path, case)
    target, consumer = "lib/map/ledger/limit.py", "lib/map/check.py"
    initial = (root / consumer).read_text()
    (root / consumer).write_text(initial + "from map.ledger.limit import prior\n")
    base = freeze(root)
    data = preview(root, base, source="lib")
    files = {target: "CAP = 2\ndef prior(): pass\nclass Budget: pass\n",
             consumer: initial + "from map.ledger.limit import prior, Budget as Limit\n",
             "lib/map/color.py": "LABEL = 1\n"}
    record = assembly(root, data, "first", changes=files, assignment=dict(zip(
        EXPECTED["wave_1"]["roster"], ([p] for p in files))))
    options = pin(root, record)
    result = preview(root, base, source="lib", options=options)["comparison"]
    assert result["planned"] == result["tracked"] == ANSWERS["alternate"]["pairs"]
    site, = result["sites"]
    assert (site["target"], site["name"], site["definition_line"], site["path"], site["line"]) == (
        target, "Budget", 3, consumer, 3)
    assert any(e["name"] == "prior" and "pre-existing" in e["reason"] for e in result["excluded"])
    text = subprocess.check_output([*PYTHON, TOOL, "wave-exposure", "01", "1", "--base", base,
                                    "--source-root", "lib", *options], cwd=root, text=True)
    assert "comparison" in text and "Budget" in text and "first" in text


def test_comparison_unchanged_import_and_redirected_track(tmp_path):
    root = project(tmp_path)
    (root / OFFERS).write_text("pass\n")
    (root / TRANSLATE).write_text("from books.stops.offers import Permit\n")
    base = freeze(root)
    data = preview(root, base)
    paths = {"01-01": [OFFERS], "01-02": [], "01-03": ["src/books/covers.py"]}
    files = {p: CROSS[p] for names in paths.values() for p in names}
    record = assembly(root, data, "first", changes=files, assignment=paths)
    result = preview(root, base, options=pin(root, record))["comparison"]
    assert result["tracked"] == [] and result["sites"] == []
    assert any(e["path"] == TRANSLATE and e["name"] == "Permit" and "pre-existing" in e["reason"]
               for e in result["excluded"])
    git(root, "read-tree", base)
    link = git(root, "hash-object", "-w", "--stdin", stdin="../PRIVATE_TEXT")
    git(root, "update-index", "--add", "--cacheinfo", "120000", link, OFFERS)
    unsafe = git(root, "commit-tree", git(root, "write-tree"), "-p", base, "-m", "redirect")
    for bad in (dict(record, candidate=unsafe), dict(record, tracks=record["tracks"] | {"01-01": unsafe})):
        opts = pin(root, bad)
        before = snapshot(root)
        assert preview(root, base, options=opts, error=True)["code"] == "WAVE_INPUT"
        assert snapshot(root) == before


def test_comparison_example():
    command = "python3 examples/dependency-exposure/compare.py"
    assert command in README.read_text()
    run = subprocess.run([sys.executable, command.split()[1]], cwd=ROOT, capture_output=True, text=True)
    assert run.returncode == 0 and not run.stderr
    assert "first" in run.stdout.lower() and "repair" in run.stdout.lower() and "ask_limit" in run.stdout
    capture = Page(PAGE.read_text()).root.find(".//pre[@data-capture='comparison']")
    assert "".join(capture.itertext()) == "$ " + command + "\n" + run.stdout


def test_forecast_example_and_capture(tmp_path):
    command = "python3 examples/dependency-exposure/forecast.py"
    example = EXAMPLE / "forecast.py"
    done = subprocess.run([*PYTHON, example], cwd=tmp_path, capture_output=True, text=True)
    assert done.returncode == 0 and not done.stderr and not list(tmp_path.iterdir()), done.stderr
    assert command in README.read_text() and "[forecast.py](forecast.py)" in README.read_text()
    page = Page(PAGE.read_text())
    assert {example, ROOT / "skills/dependency-exposure/references/forecast.md"} <= link_targets(PAGE, page.hrefs)
    selector = ".//pre[@data-capture='forecast']"
    reveal = disclosure(page.root, selector)
    assert page.root.findall(".//*[@id='forecast']") == [reveal[0]]
    assert "".join(reveal.find(selector).itertext()) == "$ " + command + "\n" + done.stdout
    assert all(word in done.stdout.lower() for word in ("synthetic", "1/3", "2/3", "unproven"))
    assert reveal is not disclosure(page.root, ".//pre[@data-capture='comparison']")


def test_forecast_projection(tmp_path):
    example = runpy.run_path(str(EXAMPLE / "forecast.py"))["example"]
    root = project(tmp_path)
    base = freeze(root)
    plans = json.loads(subprocess.check_output([*PYTHON, "-c", PROBE, TOOL, PLANS], cwd=root))[0]
    for wave in (1, 2):
        data = example(wave)
        real = preview(root, base, wave)
        snap = data["packet"]["snapshot"]
        assert snap["files"] == {p: [info[1]] for p, info in plans.items() if info[0] == wave}
        for field in ("phase", "wave", "source_root", "plans"):
            assert snap["binding"][field] == real[field]
        assert data["rules"]["coverage"] == real["coverage"] == "complete"
        assert data["rules"]["prerequisites"] == real["prerequisites"] == []
        assert data["rules"]["overlap"] == real["overlap"] == []
        assert sorted((w["kind"], w["pair"], w["interface"]) for w in data["rules"]["witnesses"]) == sorted(
            (w["kind"], [p["producer"], p["consumer"]], w.get("target", w["path"]))
            for p in real["pairs"] for w in p["witnesses"])
        assert data["first"]["stage"] == "first"
        assert data["first"]["pairs"] == (COMPARISONS["first"]["tracked"] if wave == 1 else
                                          EXPECTED["wave_2"]["pair_credit"])
        if wave == 1:
            original = assembly(root, real, "first")
            compared = preview(root, base, options=pin(root, original))["comparison"]
            assert data["first"]["pairs"] == compared["tracked"]
            assert data["first"]["coverage"] == compared["coverage"]
        assert set(data["first"]["tracks"]) == set(snap["files"])
        assert "01-05" not in json.dumps(snap)
