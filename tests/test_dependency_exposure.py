"""Check the bookshop snapshots as data and run only the standalone demonstration."""
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
from xml.etree import ElementTree

import pytest

from test_disk_cleanup import PageReader


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples/dependency-exposure"
KEYS = ROOT / "tests/fixtures/dependency-exposure"
EXPECTED = json.loads((KEYS / "expected.json").read_bytes())
SNAPSHOTS = ("before", "first", "repair")
PLANS = ".planning/phases/01-book-import"
SCRIPT = EXAMPLE / "round_trip.py"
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


@pytest.mark.parametrize("scenario", EXPECTED["round_trip"])
@pytest.mark.parametrize("reader", ["original", "repaired"])
def test_round_trip(tmp_path, scenario, reader):
    unexpected = EXPECTED["round_trip"][scenario][reader]
    result = subprocess.run([*PYTHON, SCRIPT, scenario, reader], cwd=tmp_path, capture_output=True)
    code = EXPECTED["exit_codes"]["nonempty_unexpected" if unexpected else "empty_unexpected"]
    assert result.returncode == code and not result.stderr, result.stderr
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
    docs = ROOT / "docs"
    page = docs / "dependency-exposure.html"
    html = page.read_text()
    readme = (EXAMPLE / "README.md").read_text()
    index = (docs / "index.html").read_text().split("<main>")[1].split("</main>")[0]
    assert f'href="{page.name}"' in index

    def check_links(text):
        for link in re.findall(r'href="([^"]+)"', text):
            prefix = "https://github.com/vasiloglou/dev-tools/"
            local = link.removeprefix(prefix).removeprefix("tree/main/").removeprefix("blob/main/")
            assert ((ROOT if link.startswith(prefix) else docs) / local).exists(), link

    check_links(html)
    assert "examples/dependency-exposure" in html and "round_trip.py" in readme
    for link in re.findall(r"\]\(([^)]+)\)", readme):
        assert (EXAMPLE / link).exists(), link
    with pytest.raises(AssertionError, match="missing.html"):
        check_links(html.replace('href="index.html"', 'href="missing.html"'))
    reveals = [ElementTree.fromstring(block) for block in re.findall(r"<details.*?</details>", html, re.S)]
    assert len(reveals) == 2
    for reveal in reveals:
        assert reveal[0].tag == "summary" and reveal[0].text.strip() and "open" not in reveal.attrib
    first, second = ["".join(item.itertext()) for item in reveals]
    assert all(token in first and token in readme for token in ("DAILY_LIMIT", "ask_limit", "covers.py"))
    assert "stop_notice" in second and "stop_notice" in readme
    assert "<figure" in html and "<figcaption" in html
    shutil.copy(SCRIPT, tmp_path)
    captures = PageReader(html).captures
    assert [name for name, _ in captures] == ["original", "repaired"]
    for reader, body in captures:
        command, output = body.split("\n", 1)
        assert command == f"$ python3 round_trip.py notice {reader}"
        assert command[2:] in readme
        run = subprocess.run([sys.executable, *command.split()[2:]], cwd=tmp_path, capture_output=True)
        assert run.returncode == (1 if reader == "original" else 0)
        assert run.stdout == output.encode()
