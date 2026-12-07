"""Black-box controls for the installed Python reachability query."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
NOTES = ROOT / ".planning/milestones/python-reachability/notes"
CLI = ROOT / "skills/components/scripts/components_index.py"
# CI installs GND as an isolated uv tool. Its executable lives beside its Python.
gnd = shutil.which("gnd")
ENGINE = os.environ.get("GND_PYTHON", str(Path(gnd).resolve().with_name("python")) if gnd else sys.executable)

requires_dispatch_gnd = pytest.mark.skipif(
    ENGINE == sys.executable and importlib.util.find_spec("gnd") is None,
    reason="dispatch context queries require GND",
)


def run(project, *args, cli=CLI, code=0, engine=ENGINE):
    result = subprocess.run([sys.executable, str(cli), "--root", str(project), "reach",
                             *args, "--gnd-python", engine], cwd=project,
                            capture_output=True, text=True)
    assert result.returncode == code, (result.stderr, result.stdout)
    return json.loads(result.stdout)


@pytest.fixture
def project(tmp_path):
    return shutil.copytree(NOTES / "phase-2-corpus/project", tmp_path / "sample")


@pytest.mark.parametrize("holdout", [False, True])
def test_callback_depends_on_receiver(project, holdout):
    if holdout:
        path = project / "src/folio/routes.py"
        shutil.copy(NOTES / "phase-2-corpus/holdout/styles.py", path)
        root, pair, selected = "folio.routes:start", ("west", "east"), 0
    else:
        path = project / "src/folio/core.py"
        root, pair, selected = "folio.core:render", ("plain", "rich"), 1
    module = root.split(":")[0]
    original = path.read_text()
    cls = "Routes" if holdout else "Styles"
    original += f"\ndef unused_pair():\n    return {cls}({pair[1]}, {pair[0]})\n"
    original += "\nclass Other:\n    back = None\n    second = None\n"
    for order in (pair, pair[::-1]):
        path.write_text(original.replace(", ".join(pair) + "))", ", ".join(order) + "))"))
        report = run(project, "forward", "--entry", root)
        by_target = {r["target"]: r for r in report["results"]}
        hit = by_target[module + ":" + order[selected]]
        assert module + ":" + order[1-selected] not in by_target
        assert len({s for s in hit["sites"]}) >= 3


def test_roots_and_file_dependencies(project):
    entries = ("--entry", "folio.core:render", "--console", "folio", "--script", "src/folio/app.py")
    report = run(project, "reverse", "--target", "folio.core:render", *entries)
    paths = {r["root"]: r["sites"] for r in report["results"]}
    assert set(paths) == {"folio.core:render", "console:folio", "script:src/folio/app.py"}
    assert any(s.startswith("src/folio/app.py:9:") for s in paths["script:src/folio/app.py"])
    assert any(s.startswith("src/folio/__init__.py:1:") for s in paths["console:folio"])
    assert not any(s.startswith("src/folio/app.py:9:") for s in paths["console:folio"])
    for file, relations in [("body", {"requires-file", "loads-file"}),
                            ("header", {"requires-file"}), ("spare", set())]:
        report = run(project, "reverse", "--target", f"file:src/folio/{file}.py")
        assert {r["relationship"] for r in report["results"]} == relations
    report = run(project, "forward", "--target", "folio.body:<module>")
    assert report["results"][0]["root"] == "console:folio"
    assert not (project / "docs").exists()


def test_registry_requires_both_premises(project):
    prefix = "folio.registry:"
    path = "src/folio/registry.py"
    declarations = [
        dict(operation="register", registry="handlers", callable=prefix+"register", handler=prefix+"handler",
             site=path+":9:4-9:31"),
        dict(operation="read", registry="handlers", callable=prefix+"read", site=path+":13:4-13:32")]
    context = project / "context.json"
    context.write_text(json.dumps(dict(version=1, declarations=declarations)))
    options = ("reverse", "--target", prefix+"handler", "--context", str(context))
    together = run(project, *options, "--entry", prefix+"together")["results"]
    assert [r["relationship"] for r in together] == ["conditionally-retained"]
    assert together[0]["declarations"] == [d["site"] for d in declarations]
    assert len(together[0]["sites"]) == 2
    assert not run(project, *options, "--entry", prefix+"read", "--entry", prefix+"register")["results"]
    assert not run(project, "reverse", "--target", prefix+"handler", "--entry", prefix+"together")["results"]


def test_profiles_observations_and_implicit_dispatch(tmp_path):
    project = tmp_path
    source = project / "example.py"
    source.write_text("def prod():\n    return live()\ndef live():\n    pass\n"
                      "def tests():\n    pass\ndef observed():\n    pass\ndef unused():\n    pass\n"
                      "def dynamic(x):\n    return x.prop\n")
    baseline = run(project, "candidates", "--entry", "example:prod")
    context = project / "context.json"
    ctx = dict(version=1, profiles=[dict(name="tests", entries=["example:tests"])],
               observations=[dict(definition="example:observed", snapshot=baseline["snapshot"])])
    context.write_text(json.dumps(ctx))
    result = run(project, "candidates", "--context", str(context), "--entry", "example:prod")
    assert result["candidates"]["example:tests"] == "other-profile-only"
    assert result["candidates"]["example:observed"] == "observed-only"
    assert result["candidates"]["example:unused"] == "outside modeled paths"
    dynamic = run(project, "candidates", "--entry", "example:dynamic", "--entry", "example:prod")
    assert dynamic["candidates"]["example:unused"] == "gap-qualified"
    assert dynamic["candidates"]["example:live"] == "reachable"
    assert {g["root"] for g in dynamic["gaps"]} == {"example:dynamic"}
    source.write_text(source.read_text()+"\n")
    assert "snapshot" in run(project, "candidates", "--context", str(context),
                             "--entry", "example:prod", code=2)["reason"]


def test_error_and_read_only_controls(project):
    sentinel = project / "SENTINEL"
    spare = project / "src/folio/spare.py"
    spare.write_text(f"open({str(sentinel)!r}, 'w').close()\n")
    run(project, "forward")
    assert not sentinel.exists()
    (project / "pyproject.toml").unlink()
    assert "no entry" in run(project, "candidates", code=2)["reason"]
    assert run(project, "candidates", engine="/missing/gnd-python", code=2)["status"] == "incomplete"
    spare.write_text("def (")
    failed = run(project, "candidates", "--entry", "folio.core:render", code=2)
    assert "candidates" not in failed and "spare.py" in failed["reason"]


@pytest.mark.parametrize(("workflow", "plugin_name"), [("phase", "dvtp"), ("milestone", "dvtm")])
def test_distributed_commands(project, tmp_path, workflow, plugin_name):
    plugin = ROOT / f"plugins/{plugin_name}/skills/components/scripts/components_index.py"
    args = ("reverse", "--target", "folio.core:rich")
    answer = run(project, *args)
    assert run(project, *args, cli=plugin) == answer
    settings = (ROOT / f"examples/{workflow}-project.devtools.toml").read_text()
    checkout = tmp_path / workflow
    checkout.mkdir()
    # Omit the example's optional post-sync actions. The sync itself is under test.
    (checkout / ".devtools.toml").write_text("\n".join(line for line in settings.splitlines()
                                                      if not line.startswith("after_apply =")))
    subprocess.run([sys.executable, str(ROOT / "devtools/sync.py"), "apply", "--as-is", "--project",
                    str(checkout)], capture_output=True, text=True, check=True)
    assert run(project, *args, cli=checkout / "scripts/components_index.py") == answer
    assert not (project / "docs").exists()


def test_local_controls_with_incomplete_evidence(project, tmp_path):
    # Exercise the installed process boundary with deliberately broken workers.
    def mutated_cli(label, before, after):
        folder = tmp_path / label
        folder.mkdir()
        for name in ("components_index.py", "python_reach.py", "python_reach.orm.json"):
            shutil.copy(CLI.with_name(name), folder / name)
        worker = folder / "python_reach.py"
        text = worker.read_text()
        assert text.count(before) == 1
        worker.write_text(text.replace(before, after))
        return folder / CLI.name

    missing = mutated_cli("dropped", "self.evaluated.add((owner, loc))", "pass")
    bounded = mutated_cli("bounded", "OUTPUT_LIMIT = 10000", "OUTPUT_LIMIT = 1")
    for cli, reason in [(missing, "missing call disposition"), (bounded, "output-limit")]:
        report = run(project, "candidates", cli=cli, code=2)
        assert reason in report["reason"] and "candidates" not in report

    many = tmp_path / "many"
    many.mkdir()
    (many / "app.py").write_text(
        "def hit(): pass\ndef unused(): pass\ndef start(obj):\n    hit()\n" +
        "    obj.dynamic\n" * 40)
    limited = mutated_cli("gap-bound", "OUTPUT_LIMIT = 10000", "OUTPUT_LIMIT = 16")
    full = run(many, "forward", "--entry", "app:start", cli=limited, code=2)
    assert full["reason"] == "reachable_gap: output-limit"
    for target, count in [("app:hit", 1), ("app:unused", 0)]:
        args = ("reverse", "--entry", "app:start", "--target", target)
        report = run(many, *args, cli=limited)
        assert len(report["results"]) == count and len(report["gaps"]) == 40
        assert report["gaps"] == run(many, "forward", "--entry", "app:start")["gaps"]


def test_renamed_layout_is_independent(project, tmp_path):
    source = project / "src/folio"
    other = tmp_path / "different" / "src" / "almond"
    shutil.copytree(source, other)
    for path in other.glob("*.py"):
        path.write_text(path.read_text().replace("render", "paint").replace("rich", "dark")
                        .replace("body.py", "page.py").replace("header.py", "title.py"))
    (other / "body.py").rename(other / "page.py")
    (other / "header.py").rename(other / "title.py")
    options = ("forward", "--entry")
    report = run(project, *options, "folio.core:render")
    renamed = run(other.parents[1], *options, "almond.core:paint")
    def normalize(s):
        for old, new in [("almond", "folio"), ("paint", "render"), ("dark", "rich"),
                         ("page.py", "body.py"), ("title.py", "header.py"), ("folio.page:", "folio.body:")]:
            s = s.replace(old, new)
        return s
    # Source columns naturally move under renames of unequal length.
    assert renamed["model"] == report["model"]
    pairs = {(r["relationship"], r["target"]) for r in report["results"]}
    assert {(r["relationship"], normalize(r["target"]))
            for r in renamed["results"]} == pairs
    for row in renamed["results"]:
        for span in row["sites"]:
            filename, first, rest = span.split(":", 2)
            col, finish = rest.split("-")
            last, end_col = finish.split(":")
            lines = (other.parents[1] / filename).read_bytes().splitlines()
            assert 0 <= int(col) <= len(lines[int(first)-1])
            assert 0 <= int(end_col) <= len(lines[int(last)-1])


@pytest.mark.parametrize("layout", ["chain", "relocated"])
def test_installed_phase_one_profiles(tmp_path, layout):
    trial = NOTES / "trial"
    key = json.loads((trial / "expected.json").read_bytes())
    checkout = shutil.copytree(trial / layout, tmp_path / layout)
    def identifier(short):
        module, definition = short.split(".")
        if layout == "relocated":
            return f"{key['relocated_package']}.{key['rename'][module]}:{key['rename'][definition]}"
        return f"{key['flat_package']}.{module}:{definition}"
    for profile in key["profiles"]:
        entry = identifier(profile["root"])
        report = run(checkout, "forward", "--entry", entry)
        functions = {r["target"] for r in report["results"] if not r["target"].endswith(":<module>")}
        assert functions == {identifier(name) for name in profile["reachable"]}
        assert bool(report["gaps"]) == bool(profile["gap_sites"])


@pytest.mark.parametrize("statement", ["import pkg.mod", "from pkg import mod"])
def test_submodule_initialization_is_reachable(tmp_path, statement):
    package = tmp_path / "pkg"
    package.mkdir()
    (package / "__init__.py").touch()
    (package / "mod.py").write_text("def used(): pass\nused()\n")
    (tmp_path / "entry.py").write_text(f"def main():\n    {statement}\n")
    result = run(tmp_path, "candidates", "--entry", "entry:main")
    assert result["candidates"]["pkg.mod:used"] == "reachable"


def test_phase_review_initialization_and_bindings(tmp_path):
    pkg = tmp_path / "pkg"
    pkg.mkdir()
    (pkg / "__init__.py").touch()
    (pkg / "defs.py").write_text("def new(): pass\ndef handler(): pass\nhandler = new\n")
    (pkg / "main.py").write_text("from pkg.defs import handler\ndef old(): pass\ncb = old\n"
                                 "def cb(): pass\ndef entry(flag):\n    cb()\n    if flag:\n        handler()\n")
    result = run(tmp_path, "candidates", "--entry", "pkg.main:entry")
    paths = {r["target"]: r for r in result["results"]}
    assert result["candidates"]["file:pkg/__init__.py"] == "reachable"
    assert "pkg.main:cb" in paths and "pkg.main:old" not in paths
    assert "pkg.defs:new" in paths and "pkg.defs:handler" not in paths
    assert "pkg/main.py:7:7-7:11" in paths["pkg.defs:new"]["sites"]
    assert paths["pkg:<module>"]["sites"] == ["pkg/main.py:5:0-8:17"]


def test_phase_review_paths_and_lambda(tmp_path):
    pkg = tmp_path / "pkg"
    pkg.mkdir()
    (pkg / "x.py").touch()
    path = pkg / "main.py"
    src = ("from pathlib import Path\nfrom runpy import run_path\n"
           "def hidden(): pass\nX = Path(__file__).parent / '../pkg/x.py'\n"
           "def entry():\n    f = lambda: hidden()\n    run_path(str(X))\n")
    path.write_text(src)
    paths = {r["target"] for r in run(tmp_path, "forward", "--entry", "pkg.main:entry")["results"]}
    assert "pkg.main:hidden" not in paths and "file:pkg/x.py" in paths
    path.write_text(src.replace("parent / '../pkg/x.py'", "parent.parent.parent / 'pkg/x.py'"))
    result = run(tmp_path, "forward", "--entry", "pkg.main:entry")
    assert all(r["target"] != "file:pkg/x.py" for r in result["results"])
    assert any(g["reason"] == "unresolved loader argument" for g in result["gaps"])


def test_phase_review_console_and_declaration(project):
    pyproject = project / "pyproject.toml"
    pyproject.write_text(pyproject.read_text().replace("folio.app:main", "folio.app:main [cli]"))
    assert run(project, "forward")["roots"][0]["entry"] == "folio.app:main"
    ctx = project / "ctx.json"
    ctx.write_text(json.dumps(dict(version=1, declarations=[dict(
        operation="register", registry="handlers", callable="folio.registry:register",
        handler="folio.registry:read", site="src/folio/registry.py:9:4-9:31")])))
    assert "handler" in run(project, "candidates", "--context", str(ctx), code=2)["reason"]


def test_self_import_in_package_initializer(tmp_path):
    package = tmp_path / "pkg"
    package.mkdir()
    (package / "__init__.py").write_text("from . import plugin\n")
    (package / "plugin.py").write_text("def setup(): pass\nsetup()\n")
    (package / "tool.py").write_text("def main(): pass\n")
    report = run(tmp_path, "candidates", "--entry", "pkg.tool:main")
    assert report["candidates"]["pkg.plugin:setup"] == "reachable"


def test_direct_script_and_conditional_expression(tmp_path):
    package = tmp_path / "pkg"
    package.mkdir()
    (package / "__init__.py").write_text("def boot(): pass\nboot()\n")
    (package / "tool.py").write_text("def f(): pass\ndef go(flag):\n    return f() if flag else 0\n"
                                    "if __name__ == '__main__': go(True)\n")
    paths = {r["target"]: r["sites"] for r in run(tmp_path, "forward", "--script", "pkg/tool.py")["results"]}
    assert "pkg:boot" not in paths
    assert "pkg/tool.py:3:18-3:22" in paths["pkg.tool:f"]


def test_declaration_must_identify_a_value_at_the_registration(project):
    name = "src/folio/registry.py"
    path = project / name
    path.write_text(path.read_text().replace('handlers["print"] = handler', 'handlers["print"] = handler\n    read()'))
    ctx = project / "context.json"
    for span in ["8:0-10:10", "10:4-10:10", "10:4-10:8"]:
        ctx.write_text(json.dumps(dict(version=1, declarations=[dict(
            operation="register", registry="handlers", callable="folio.registry:register",
            handler="folio.registry:read", site=name+":"+span)])))
        assert "handler" in run(project, "candidates", "--context", str(ctx), code=2)["reason"]


def test_iteration_and_exception_paths_are_advisory(tmp_path):
    fixture = NOTES.parent / "evidence/phase-3/controls/neutral.py"
    shutil.copy(fixture, tmp_path)
    report = run(tmp_path, "candidates", "--entry", "neutral:delayed")
    assert report["advisory"] is True
    assert report["candidates"]["neutral:source"] == "reachable"
    assert report["candidates"]["neutral:accept"] == "gap-qualified"
    assert any(gap["reason"] == "call depends on comprehension iteration" for gap in report["gaps"])
    handler = run(tmp_path, "reverse", "--entry", "neutral:guarded", "--target", "neutral:rescue")
    assert [row["target"] for row in handler["results"]] == ["neutral:rescue"]


@pytest.mark.parametrize("prefix", ["", "async "])
def test_with_items_are_evaluated_in_order(tmp_path, prefix):
    (tmp_path / "scope.py").write_text(
        "def first(): pass\ndef alternate(): pass\ndef second(x): pass\n"
        "def slot(): pass\ndef inside(): pass\ndef callback(): pass\n"
        f"{prefix}def entry(flag, slots):\n"
        f"    {prefix}with (first() if flag else alternate()) as callback, second(callback()) as slots[slot()]:\n"
        "        inside()\n    callback()\n")
    report = run(tmp_path, "candidates", "--entry", "scope:entry")
    paths = {r["target"]: r["sites"] for r in report["results"]}
    assert all("scope:" + name in paths for name in ("first", "alternate", "second", "slot", "inside"))
    assert "scope:callback" not in paths
    assert report["advisory"] and report["candidates"]["scope:callback"] == "gap-qualified"


@pytest.mark.parametrize("binding,decorator", [
    ("from functools import cache as remember", "remember"), ("import functools as ft", "ft.cache"),
])
def test_cached_body_reachable_on_miss(tmp_path, binding, decorator):
    (tmp_path / "sample.py").write_text(
        f"{binding}\ndef leaf(): pass\n@{decorator}\ndef compute(): leaf()\n"
        "def entry(): compute()\n")
    report = run(tmp_path, "reverse", "--entry", "sample:entry", "--target", "sample:leaf")
    row, = report["results"]
    assert row["cache_miss_sites"] == [f"sample.py:3:1-3:{len(decorator)+1}"]
    assert row["cache_miss_sites"][0] in row["sites"]


def test_unrelated_cache_decorator_is_opaque(tmp_path):
    (tmp_path / "sample.py").write_text(
        "def cache(fn): return fn\ndef leaf(): pass\n@cache\ndef compute(): leaf()\n"
        "from functools import cache\ndef entry(): compute()\n")
    assert not run(tmp_path, "reverse", "--entry", "sample:entry", "--target", "sample:leaf")["results"]


def test_match_subject_guard_capture_and_body(tmp_path):
    (tmp_path / "sample.py").write_text(
        "def subject(): pass\ndef check(x): pass\ndef body(): pass\ndef captured(): pass\n"
        "def entry():\n    match subject():\n        case [captured] if check(captured):\n"
        "            captured()\n            body()\n        case _:\n            pass\n")
    r = run(tmp_path, "forward", "--entry", "sample:entry")
    rows = {row["target"]: row for row in r["results"]}
    assert {"sample:subject", "sample:check", "sample:body"} <= rows.keys()
    assert "sample:captured" not in rows
    assert {"sample.py:7:13-7:23", "sample.py:7:27-7:42"} <= set(rows["sample:body"]["sites"])


def test_loader_witness_keeps_its_call_arguments(tmp_path):
    (tmp_path / "example.py").write_text(
        "from pathlib import Path\nfrom runpy import run_path\n"
        "def load(path): run_path(str(path))\ndef relay(path): load(path)\n"
        "def entry(unknown):\n    relay(unknown)\n"
        "    relay(Path(__file__).parent / 'one.py')\n"
        "    relay(Path(__file__).parent / 'two.py')\n")
    for name in ("one", "two"):
        (tmp_path / f"{name}.py").write_text("value = 1\n")
    report = run(tmp_path, "forward", "--entry", "example:entry")
    for line, name in [(7, "one"), (8, "two")]:
        for row in [next(r for r in report["results"] if r["target"] == target and r["relationship"] == rel)
                    for target, rel in [(f"file:{name}.py", "loads-file"), (f"{name}:<module>", "reachable")]]:
            assert [int(s.split(":")[1]) for s in row["sites"]] == [line, 4, 3]
    assert any(g["reason"] == "unresolved loader argument" for g in report["gaps"])


def test_field_calls_keep_keyword_only_bindings(tmp_path):
    (tmp_path / "example.py").write_text(
        "from dataclasses import dataclass\nfrom pathlib import Path\nfrom runpy import run_path\n"
        "@dataclass\nclass Box:\n    action: object\n"
        "def load(*, path): run_path(str(path))\n"
        "def relay(box, path): box.action(path=path)\n"
        "def entry():\n    box = Box(load)\n"
        "    relay(box, Path(__file__).parent / 'one.py')\n"
        "    relay(box, Path(__file__).parent / 'two.py')\n")
    for name in ("one", "two"):
        (tmp_path / f"{name}.py").touch()
    report = run(tmp_path, "forward", "--entry", "example:entry")
    origins = {row["target"]: row["sites"][0] for row in report["results"]
               if row["relationship"] == "loads-file"}
    assert {target: int(span.split(":")[1]) for target, span in origins.items()} == {
        "file:one.py": 11, "file:two.py": 12}


def test_try_exit_bindings(tmp_path):
    (tmp_path / "scope.py").write_text(
        "def first(): pass\ndef other(): pass\ndef stop(): raise ValueError\n"
        "def entry():\n"
        "    try:\n        callback = first\n        saved = callback\n"
        "    except ValueError:\n        raise\n    except TypeError:\n        stop()\n"
        "    else:\n        next_call = saved\n    finally:\n        cleanup = other\n"
        "    next_call()\n    cleanup()\n"
        "def ambiguous():\n    try:\n        callback = first\n"
        "    except Exception:\n        callback = other\n    callback()\n")
    results = run(tmp_path, "forward", "--entry", "scope:entry")["results"]
    assert {"scope:first", "scope:other"} <= {row["target"] for row in results}
    report = run(tmp_path, "forward", "--entry", "scope:ambiguous")
    assert not {"scope:first", "scope:other"} & {row["target"] for row in report["results"]}
    assert report["gaps"]


def test_empty_reverse_explains_each_root(tmp_path):
    (tmp_path / "sample.py").write_text(
        "def items(): yield 1\ndef linked():\n    for item in items(): pass\n"
        "def uncertain(arg): arg()\ndef quiet(): pass\n")
    roots = ["sample:linked", "sample:uncertain", "sample:quiet", "sample:items"]
    args = [arg for root in roots for arg in ("--entry", root)]
    report = run(tmp_path, "reverse", *args, "--target", "sample:items")
    assert [row["root"] for row in report["results"]] == ["sample:items"]
    linked, general, quiet = report["unproved"]
    assert [row["root"] for row in report["unproved"]] == roots[:3]
    assert linked["target_gaps"] == [dict(owner="sample:linked", site="sample.py:3:16-3:23",
                                          reason="decorated or deferred callable")]
    assert general["reason"] == "only general gaps" and general["gap_count"] == 1
    assert quiet["reason"] == "no modeled path" and quiet["gap_count"] == 0


@pytest.mark.parametrize(("body", "expected"), [
    ("if flag:\n    action = other\n    action()", {"other"}),
    ("if flag:\n    action = other\nelse:\n    action = other\naction()", {"other"}),
    ("if flag:\n    action = other\naction()", set()),
    ("for action in (helper, other):\n    pass\naction()", {"other"}),
    ("for item in (1,):\n    action = other\naction()", {"other"}),
    ("for item in ():\n    action = other\naction()", {"helper"}),
    ("for item in (1, 2):\n    action()\n    action = other", {"helper", "other"}),
])
def test_callback_bindings_across_control_flow(tmp_path, body, expected):
    from textwrap import indent

    (tmp_path / "demo.py").write_text(
        "def helper(): pass\ndef other(): pass\ndef main(flag):\n    action = helper\n"
        + indent(body, "    ") + "\n")
    result = run(tmp_path, "candidates", "--entry", "demo:main")
    targets = {r["target"] for r in result["results"]}
    assert {name for name in ("helper", "other") if "demo:" + name in targets} == expected
    if not expected:
        assert result["candidates"]["demo:other"] == "gap-qualified"
    elif "other" in expected:
        assert result["candidates"]["demo:other"] == "reachable"


@pytest.mark.parametrize("loop", [
    "for i in (1,):\n    action = other",
    "for action in (other,):\n    pass",
])
def test_module_loop_drops_stale_callback(tmp_path, loop):
    (tmp_path / "demo.py").write_text("def old(): pass\ndef other(): pass\naction = old\n"
                                      + loop + "\ndef main(): action()\n")
    report = run(tmp_path, "candidates", "--entry", "demo:main")
    assert "demo:old" not in {row["target"] for row in report["results"]}
    assert report["candidates"]["demo:other"] in {"reachable", "gap-qualified"}


@pytest.mark.parametrize(("body", "called"), [
    ("if flag:\n    return\n    dead()\nlive()", True),
    ("try:\n    return\n    dead()\nexcept Exception:\n    pass", False),
    ("if flag:\n    return\nelse:\n    return\ndead()", False),
    ("for i in (1,):\n    return\ndead()", False),
    ("for i in ():\n    dead()\nlive()", True),
    ("for i in (*(),):\n    dead()\nlive()", True),
    ("action = dead\nfor i in (1,):\n    try: break\n    finally: action = live\naction()", True),
    ("for i in (1, 2):\n    if flag: continue\n    live()", True),
    ("for i in (1,):\n    while flag: break\n    live()", True),
    ("for i in (1, *flag):\n    live()", True),
    ("for i in (1, 2):\n    break\n    dead()\nelse:\n    dead()\nlive()", True),
])
def test_loop_and_exit_call_dispositions(tmp_path, body, called):
    from textwrap import indent

    (tmp_path / "demo.py").write_text("def dead(): pass\ndef live(): pass\ndef main(flag):\n"
                                      + indent(body, "    ") + "\n")
    report = run(tmp_path, "forward", "--entry", "demo:main")
    targets = {row["target"] for row in report["results"]}
    assert "demo:dead" not in targets
    assert ("demo:live" in targets) == called


@pytest.mark.parametrize("call_again", [False, True])
def test_script_callback_before_reassignment(tmp_path, call_again):
    (tmp_path / "driver.py").write_text("def run(fn): fn()\n")
    (tmp_path / "demo.py").write_text(
        "from driver import run\ndef first(): pass\ndef second(): pass\n"
        "action = first\ndef main(): action()\nrun(main)\naction = second\n"
        + ("run(main)\n" if call_again else ""))
    report = run(tmp_path, "candidates", "--script", "demo.py")
    calls = {r["target"]: r for r in report["results"]}
    assert "demo:first" in calls
    assert any(s.startswith("demo.py:6:") for s in calls["demo:first"]["sites"])
    assert ("demo:second" in calls) == call_again
    if call_again:
        assert any(s.startswith("demo.py:8:") for s in calls["demo:second"]["sites"])
    assert report["candidates"]["demo:first"] == "reachable"
    assert not report["gaps"]


def test_script_captured_callback_survives_original_name_rebinding(tmp_path):
    (tmp_path / "demo.py").write_text(
        "def original(): pass\ndef replacement(): pass\nsaved = original\n"
        "original = replacement\ndef main(): saved()\nmain()\n")
    report = run(tmp_path, "forward", "--script", "demo.py")
    targets = {row["target"] for row in report["results"]}
    assert "demo:original" in targets
    assert "demo:replacement" not in targets


@pytest.mark.parametrize("case", ["class", "nested-class", "cycle", "cycle-from", "three-modules", "cached", "cached-call", "cached-finally"])
def test_initializer_callbacks_match_python(tmp_path, case):
    definitions = ("def early(): print('early')\ndef late(): print('late')\n"
                   "action = early\ndef invoke(): action()\n")
    if case in {"class", "nested-class"}:
        body = ("    for action in (late,):\n        invoke()\n" if case == "class" else
                "    action = late\n    class Nested:\n        invoke()\n")
        (tmp_path / "demo.py").write_text(definitions + "class C:\n" + body)
        module = "demo"
    else:
        (tmp_path / "demo.py").write_text("import a\n")
        first_import = {
            "cached-call": "def load(): import b\nload()\n",
            "cached-finally": "def load():\n    try: return\n    finally: import b\nload()\n",
        }.get(case, "import b\n")
        (tmp_path / "a.py").write_text(definitions + first_import + "action = late\n"
                                      + ("import b\n" if case.startswith("cached") else ""))
        callback = "import a\na.invoke()\n" if case != "cycle-from" else "from a import invoke\ninvoke()\n"
        (tmp_path / "b.py").write_text("import c\n" if case == "three-modules" else callback)
        if case == "three-modules":
            (tmp_path / "c.py").write_text(callback)
        module = "a"

    runtime = subprocess.run([sys.executable, "demo.py"], cwd=tmp_path, text=True,
                             capture_output=True, check=True)
    assert runtime.stdout.splitlines() == ["early"]
    report = run(tmp_path, "candidates", "--script", "demo.py")
    assert report["candidates"][module + ":early"] == "reachable"
    assert module + ":late" not in {row["target"] for row in report["results"]}


@pytest.mark.parametrize("conditional", [False, True])
def test_first_import_in_cycle(tmp_path, conditional):
    script = "import sys\nif sys.argv[1:]:\n    import a\nelse:\n    import b\n" if conditional else "import a\nimport b\n"
    (tmp_path / "demo.py").write_text(script)
    (tmp_path / "a.py").write_text("def early(): pass\ndef late(): pass\naction = early\n"
                                   "def invoke(): action()\nimport b\naction = late\n")
    (tmp_path / "b.py").write_text("import a\na.invoke()\n")
    report = run(tmp_path, "candidates", "--script", "demo.py")
    assert report["candidates"]["a:late"] != "reachable"
    if conditional:
        assert report["candidates"]["a:early"] == "gap-qualified"
        assert any(g["reason"] == "ambiguous first import in cycle" for g in report["gaps"])
    else:
        assert report["candidates"]["a:early"] == "reachable"
        assert not report["gaps"]


def test_shared_imports_in_dense_acyclic_graph(tmp_path):
    (tmp_path / "demo.py").write_text("import m10\n")
    for i in range(11):
        (tmp_path / f"m{i}.py").write_text("".join(f"import m{j}\n" for j in range(i))
                                          + f"def f{i}(): pass\n")
    report = run(tmp_path, "candidates", "--script", "demo.py")
    assert not report["gaps"]
    for i in range(11):
        assert report["candidates"][f"m{i}:f{i}"] == "outside modeled paths"
        assert report["candidates"][f"file:m{i}.py"] == "reachable"


def test_package_initializers_reuse_completed_siblings(tmp_path):
    pkg = tmp_path / "pkg"
    pkg.mkdir()
    (tmp_path / "demo.py").write_text("import pkg\n")
    (pkg / "__init__.py").write_text("".join(f"from pkg import s{i}\n" for i in range(10)))
    (pkg / "util.py").write_text("def unused(): pass\n")
    for i in range(10):
        previous = f"from . import s{i-1}\n" if i else ""
        (pkg / f"s{i}.py").write_text("from pkg import util\n" + previous + "def unused(): pass\n")
    report = run(tmp_path, "candidates", "--script", "demo.py")
    assert not report["gaps"]
    assert list(report["candidates"].values()).count("reachable") == 13
    assert list(report["candidates"].values()).count("outside modeled paths") == 11


@pytest.mark.parametrize(
    ("name", "handler", "read_owner"),
    [("stage_table", "trim", "dispatch"), ("decorator_registry", "double", "run")],
)
@requires_dispatch_gnd
def test_dispatch_context_examples_validate_same_reverse_query(tmp_path, name, handler, read_owner):
    example = ROOT / "examples/dispatch-context" / f"{name}.py"
    shutil.copy(example, tmp_path / example.name)
    target = f"{name}:{handler}"
    entry = f"{name}:run"
    options = ("reverse", "--entry", entry, "--target", target)
    before = run(tmp_path, *options, "--suggest-context")
    assert not before["results"]
    context = before["dispatch_context"]
    assert context["unique_gaps"] == len({
        (row["root"], row["owner"], row["site"], row["reason"]) for row in before["gaps"]
    })
    assert sum(group["count"] for group in context["groups"]) == context["unique_gaps"]
    suggestion, = [row for row in context["suggestions"] if row["handler"] == target and row["root"] == entry]
    assert suggestion["context"] == json.loads(example.with_suffix(".context.json").read_bytes())
    registrations, reads = suggestion["context"]["declarations"]
    assert registrations["callable"] == f"{name}:<module>"
    assert reads["callable"] == f"{name}:{read_owner}"
    output = tmp_path / "context.json"
    output.write_text(json.dumps(suggestion["context"]))
    after = run(tmp_path, *options, "--context", "context.json", "--suggest-context")
    proved, = after["results"]
    assert proved["relationship"] == "conditionally-retained"
    assert proved["declarations"] == [registrations["site"], reads["site"]]
    assert any(row["owner"] == entry and "getattr" in row["reason"] for row in after["gaps"])
    assert before["snapshot"] == after["snapshot"]
    registrations["handler"] = f"{name}:run"
    output.write_text(json.dumps(suggestion["context"]))
    assert run(tmp_path, *options, "--context", "context.json", code=2)["status"] == "incomplete"


def test_dispatch_gap_counts_keep_distinct_reasons_at_one_span():
    import runpy

    worker = runpy.run_path(str(CLI.with_name("python_reach.py")))
    span = "sample.py:5:4-5:20"
    first = {"root": "sample:run", "owner": "sample:run", "site": span, "reason": "unresolved call"}
    second = dict(first, reason="dynamic getattr")
    third = dict(first, root="sample:other")
    groups = worker["dispatch_gap_groups"]([first, first, second, third])
    assert sum(row["count"] for row in groups) == 3
    assert {row["kind"]: row["count"] for row in groups} == {"unresolved call": 2, "dynamic getattr": 1}



@pytest.mark.parametrize(
    ("name", "original", "replacement"),
    [
        ("stage_table", "def dispatch(name, value):",
         'STAGES["trim"] = uppercase\n\ndef dispatch(name, value):'),
        ("decorator_registry", '@register("increment")', '@register("double")'),
    ],
)
@requires_dispatch_gnd
def test_dispatch_suggestions_withhold_ambiguous_registration(tmp_path, name, original, replacement):
    example = (ROOT / "examples/dispatch-context" / f"{name}.py").read_text()
    (tmp_path / f"{name}.py").write_text(example.replace(original, replacement))
    report = run(tmp_path, "candidates", "--entry", f"{name}:run", "--suggest-context")
    assert report["gaps"] and report["dispatch_context"]["suggestions"] == []



@pytest.mark.parametrize(
    ("name", "mutation"),
    [
        ("stage_table", 'alias = STAGES\nalias["trim"] = uppercase\n'),
        ("stage_table", 'import extension\n'),
        ("stage_table", 'dict.update(STAGES, trim=uppercase)\n'),
        ("decorator_registry", 'register("double")(increment)\n'),
        ("decorator_registry", 'class Plugins:\n    @register("double")\n    def triple(value):\n        return value * 3\n'),
    ],
)
@requires_dispatch_gnd
def test_dispatch_withholds_context_from_an_escaping_registration(tmp_path, name, mutation):
    examples = ROOT / "examples/dispatch-context"
    original = (examples / f"{name}.py").read_text()
    (tmp_path / f"{name}.py").write_text(original + "\n" + mutation)
    if mutation.startswith("import extension"):
        (tmp_path / "extension.py").write_text(
            'import stage_table\nstage_table.STAGES["trim"] = stage_table.uppercase\n')
    expected = "trim" if name == "stage_table" else "double"
    target = f"{name}:{expected}"
    query = ("reverse", "--entry", f"{name}:run", "--target", target)
    report = run(tmp_path, *query, "--suggest-context")
    assert report["gaps"] and not report["dispatch_context"]["suggestions"]
    shutil.copyfile(examples / f"{name}.context.json", tmp_path / "stale.json")
    result = run(tmp_path, *query, "--context", "stale.json", code=2)
    assert "unsupported module registration" in result["reason"]


@pytest.mark.parametrize(
    ("declaration", "reason"),
    [
        ({"operation": "read", "registry": "stages", "site": "source.py:1:0-1:4"},
         "invalid fields for read declaration"),
        ("read", "each declaration must be an object"),
    ],
)
def test_dispatch_reports_invalid_declaration_fields(tmp_path, declaration, reason):
    (tmp_path / "source.py").write_text("def run(): pass\n")
    (tmp_path / "context.json").write_text(json.dumps({"version": 1, "declarations": [declaration]}))
    result = run(tmp_path, "candidates", "--entry", "source:run", "--context", "context.json", code=2)
    assert result["reason"] == reason

SAFETY_CORPUS = (Path(__file__).resolve().parents[1] / ".planning/milestones"
                 / "python-safety-contracts/notes/phase-2-corpus")

def safety_query(root, entry="app:entry", cli=None):
    cli = cli or Path(__file__).resolve().parents[1] / "skills/components/scripts/components_index.py"
    return subprocess.run(
        [sys.executable, str(cli), "--root", str(root), "reach", "safety",
         "--source-dir", ".", "--entry", entry],
        capture_output=True, text=True, timeout=20,
    )

SAFETY_ANSWERS = json.loads((SAFETY_CORPUS / "tuning-answers.json").read_text())

@pytest.mark.parametrize("case", json.loads((SAFETY_CORPUS / "tuning.json").read_text()),
                         ids=lambda case: case["id"])
def test_python_safety_tuning(tmp_path, case):
    (tmp_path / "app.py").write_text(case["source"])
    result = safety_query(tmp_path)
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads(result.stdout)
    assert report["advisory"] is True
    assert report["version"] == 1
    answer = SAFETY_ANSWERS[case["id"]]
    findings = [row for row in report["findings"] if row["rule"] == answer["rule"]]
    gaps = [row for row in report["unresolved"] if answer["rule"] in row["rules"]]
    if answer["expected"] == "finding":
        assert findings and all(row["root"] == "app:entry" and row["path"] for row in findings)
    elif answer["expected"] == "unresolved":
        assert not findings and gaps
    else:
        assert not findings and not gaps

def test_python_safety_refuses_unknown_entry(tmp_path):
    (tmp_path / "app.py").write_text("def entry(): pass")
    result = safety_query(tmp_path, "app:missing")
    assert result.returncode == 2 and "unknown root" in result.stdout

@pytest.mark.parametrize("layout", ["dvtm", "dvtp"])
def test_delivered_python_safety(tmp_path, layout):
    root = Path(__file__).resolve().parents[1]
    cli = root / "plugins" / layout / "skills/components/scripts/components_index.py"
    (tmp_path / "app.py").write_text("import json\ndef entry(raw): return json.loads(raw)\n")
    result = safety_query(tmp_path, cli=cli)
    assert result.returncode == 0, result.stdout + result.stderr
    assert json.loads(result.stdout)["findings"][0]["rule"] == "escaping-json-decode"

@pytest.mark.parametrize("revision,expected", [("0dd174e50b1c579e3f7db61429f16511613d39e7", True),
                                              ("ccfb31defb19b6ab5235ca8f0015d1d237e599e0", False)])
def test_python_safety_phase_one_history(tmp_path, revision, expected):
    source = tmp_path / "src"
    source.mkdir()
    for name in ("devtools/sync.py", "skills/commit-checks/scripts/reach_gate.py"):
        raw = subprocess.check_output(["git", "show", f"{revision}:{name}"], cwd=ROOT)
        (source / Path(name).name).write_bytes(raw)
    decoded = safety_query(source, "sync:cmd_check")
    leaked = safety_query(source, "reach_gate:main")
    assert decoded.returncode == leaked.returncode == 0, (decoded.stdout, leaked.stdout)
    sync_result = [row for row in json.loads(decoded.stdout)["findings"]
                   if row["rule"] == "escaping-json-decode"]
    raw_sync = (source / "sync.py").read_text().splitlines()
    receipt_call = next(i for i, line in enumerate(raw_sync, 1)
                        if "receipt = read_" in line and i > 550)
    direct_prefix = f"sync.py:{receipt_call}:"
    assert any(row["path"][0].startswith(direct_prefix) for row in sync_result) == expected
    if not expected:
        journal_line = next(i for i, line in enumerate(raw_sync, 1)
                            if "read_json(project / JOURNAL)" in line)
        assert any(any(span.startswith(f"sync.py:{journal_line}:") for span in row["path"])
                   for row in sync_result), sync_result
    assert bool([row for row in json.loads(leaked.stdout)["findings"]
                 if row["rule"] == "temporary-publication-leak"]) == expected


@pytest.fixture
def console_source(tmp_path):
    source = ROOT / ".planning/milestones/python-command-reachability/notes/command-corpus"
    repo = tmp_path / "project"
    shutil.copytree(source / "project", repo)
    def git(*args):
        return subprocess.check_output(["git", "-C", repo, *args], text=True).strip()
    git("init", "-q")
    git("config", "user.name", "Fixture")
    git("config", "user.email", "fixture@example.org")
    git("add", ".")
    git("commit", "-qm", "pinned console")
    return repo, git("rev-parse", "HEAD"), source / "scenarios"


@requires_dispatch_gnd
@pytest.mark.parametrize("case, selected", [("render", "paper.render:run"), ("scan", "paper.scan:run")])
def test_pinned_console_route_uses_exact_invocation(console_source, case, selected):
    repo, revision, scenarios = console_source
    scenario = scenarios / f"{case}.json"
    checked = json.loads(scenario.read_bytes())
    observed = subprocess.run(
        [sys.executable, str(ROOT / "skills/commit-checks/scripts/reach_evidence.py"), "--observe-console",
         "--trusted-base", revision, "--revision", revision, "--scenario", str(scenario)],
        cwd=repo, capture_output=True, text=True,
    )
    assert observed.returncode == 0, observed.stdout
    (repo / "src/paper/cli.py").write_text("raise AssertionError('changed checkout')\n")
    report = run(repo, "forward", "--revision", revision, "--scenario", str(scenario))
    runtime = json.loads(observed.stdout)
    for field in ("revision", "source_dirs", "snapshot", "console", "argv"):
        assert report[field] == runtime[field]
    assert report["targets"] == [{key: row[key] for key in ("target", "path", "line")}
                                 for row in runtime["targets"]]
    handlers = [row for row in report["results"] if row["target"] in checked["targets"]]
    answers = json.loads((scenarios.parent / "answers.json").read_bytes())["static"][case]
    assert [row["target"] for row in handlers] == answers["possible"] == [selected]
    assert answers["imported_without_call"] in checked["targets"]
    assert "paper.idle:<module>" in {row["target"] for row in report["results"]}
    guard, call = (11, 12) if case == "render" else (13, 14)
    spans = handlers[0]["sites"]
    assert any(span.startswith(f"src/paper/cli.py:{guard}:") for span in spans)
    assert len({span for span in spans if span.startswith(f"src/paper/cli.py:{call}:")}) >= 2


@requires_dispatch_gnd
def test_console_argv_unknown_and_empty_stay_distinct(console_source):
    repo, _, _ = console_source
    unknown = run(repo, "forward", "--console", "paper")
    explicit = run(repo, "forward", "--console", "paper", "--argv-json", "[]")
    handlers = {"paper.render:run", "paper.scan:run"}
    assert handlers <= {row["target"] for row in unknown["results"]}
    assert not handlers & {row["target"] for row in explicit["results"]}
    assert explicit["argv"] == []


@requires_dispatch_gnd
@pytest.mark.parametrize("loader, call, expected", [
    ("from importlib import import_module as load", "load('driver').run()", True),
    ("import importlib", "importlib.import_module('driver').run()", True),
    ("from importlib import import_module as load", "load('driver')", False),
    ("from importlib import import_module as load", "load(f'{module}').run()", False),
    ("from importlib import import_module as load", "load(missing).run()", False),
    ("load = None", "load('driver').run()", False),
])
def test_console_literal_import_boundaries(tmp_path, loader, call, expected):
    (tmp_path / "driver.py").write_text("def run(): pass\n")
    (tmp_path / "app.py").write_text(f"{loader}\nmodule = 'driver'\ndef main():\n    {call}\n")
    report = run(tmp_path, "reverse", "--entry", "app:main", "--target", "driver:run")
    assert bool(report["results"]) is expected
    if "load('driver')" == call:
        result = run(tmp_path, "reverse", "--entry", "app:main", "--target", "driver:<module>")
        assert result["results"]
    elif not expected:
        assert report["gaps"]


@requires_dispatch_gnd
def test_console_argv_erasure_reaches_helper_after_write(console_source):
    repo, _, _ = console_source
    (repo / "src/paper/cli.py").write_text(
        "import sys\nfrom paper import render, scan\n"
        "def branch():\n    if sys.argv[1] == 'render':\n        render.run(None)\n"
        "    else:\n        scan.run(None)\n"
        "def clear():\n    sys.argv[:] = ['paper', 'scan']\n"
        "def main():\n    branch()\n    clear()\n    branch()\n"
    )
    report = run(repo, "forward", "--console", "paper", "--argv-json", '["render"]')
    assert {"paper.render:run", "paper.scan:run"} <= {row["target"] for row in report["results"]}


@requires_dispatch_gnd
def test_console_prunes_before_context_allocation(console_source):
    repo, _, _ = console_source
    leaves = "".join(f"def leaf_{i}(): pass\n" for i in range(1020))
    calls = "".join(f"        leaf_{i}()\n" for i in range(1020))
    (repo / "src/paper/cli.py").write_text(
        "import sys\n" + leaves + "def selected(): pass\n"
        "def main():\n    if sys.argv[1:2] != ['light']:\n" + calls + "    selected()\n"
    )
    wide = run(repo, "forward", "--console", "paper", "--explain-limits", code=2)
    assert wide["code"] == "context_limit"
    limit = wide["limit"]
    assert limit["ceiling"] == limit["contexts"] == 1000
    assert limit["contributors"] == sorted(limit["contributors"], key=lambda row: (-row["count"], row["owner"]))
    assert all(row["count"] == 1 for row in limit["contributors"])
    assert limit["next"]["owner"].startswith("paper.cli:leaf_")
    assert limit["next"]["site"].startswith("src/paper/cli.py:")
    light = run(repo, "reverse", "--console", "paper", "--argv-json", '["light"]',
                "--target", "paper.cli:selected")
    assert light["results"]


@requires_dispatch_gnd
@pytest.mark.parametrize("body", [
    "importlib.import_module = lambda name: None\n    importlib.import_module('driver').run()",
    "if unknown():\n        load = importlib.import_module\n    else:\n        load = None\n    load('driver').run()",
    "val = importlib.import_module('driver')\n    val.run = None\n    val.run()",
])
def test_literal_import_with_ambiguous_or_reassigned_members_is_unresolved(tmp_path, body):
    (tmp_path / "driver.py").write_text("def run(): pass\n")
    (tmp_path / "app.py").write_text("import importlib\ndef main():\n    " + body + "\n")
    report = run(tmp_path, "reverse", "--entry", "app:main", "--target", "driver:run")
    assert not report["results"]
    assert report["gaps"]


@requires_dispatch_gnd
def test_console_locally_bound_alias_negative_index_and_inequality(console_source):
    repo, _, _ = console_source
    (repo / "src/paper/cli.py").write_text(
        "from paper import render, scan\ndef main():\n"
        "    import sys as system\n"
        "    if system.argv[-1] != 'skip':\n        render.run(None)\n"
        "    else:\n        scan.run(None)\n"
    )
    report = run(repo, "forward", "--console", "paper", "--argv-json", '["skip"]')
    assert "paper.render:run" not in {row["target"] for row in report["results"]}
    assert "paper.scan:run" in {row["target"] for row in report["results"]}


@requires_dispatch_gnd
@pytest.mark.parametrize("layout", ["dvtm", "dvtp", "sync"])
@pytest.mark.parametrize("case, target", [("render", "paper.render:run"), ("wrapped", "paper.wrapping:handler"),
                                           ("mixed", "paper.scan:run")])
def test_pinned_static_scenario_through_delivery(console_source, layout, case, target):
    repo, revision, scenarios = console_source
    if layout == "sync":
        (repo / ".devtools.toml").write_text("""
[[sync]]
source = "skills/components/scripts/components_index.py"
dest = "scripts/components_index.py"

[[sync]]
source = "skills/components/scripts/python_reach.py"
dest = "scripts/python_reach.py"

[[sync]]
source = "skills/components/scripts/python_reach.orm.json"
dest = "scripts/python_reach.orm.json"

[[sync]]
source = "skills/commit-checks"
dest = ".devtools/commit-checks"
""")
        subprocess.run([sys.executable, str(ROOT / "devtools/sync.py"), "apply",
                        "--project", str(repo), "--source", str(ROOT), "--as-is"],
                       check=True, capture_output=True)
        cli = repo / "scripts/components_index.py"
    else:
        cli = ROOT / "plugins" / layout / "skills/components/scripts/components_index.py"
    report = run(repo, "forward", "--revision", revision, "--scenario", str(scenarios / f"{case}.json"), cli=cli)
    assert report["revision"] == revision
    assert target in {row["target"] for row in report["results"]}
    if case == "mixed":
        scripts = repo / ".devtools/commit-checks/scripts" if layout == "sync" else (
            ROOT / "plugins" / layout / "skills/commit-checks/scripts")
        command = [sys.executable, str(scripts / "reach_evidence.py")]
        runtime = subprocess.check_output(command + ["--observe-console", "--trusted-base", revision, "--revision",
                                                      revision, "--scenario", str(scenarios / "mixed.json")], cwd=repo)
        observed, analyzed = repo / "observed.json", repo / "analyzed.json"
        observed.write_bytes(runtime)
        analyzed.write_text(json.dumps(report))
        joined = json.loads(subprocess.check_output(command + ["--join-console", "--observed", str(observed),
                                                                "--analyzed", str(analyzed)], cwd=repo))
        assert joined["targets"][0]["static"] == "unresolved"


@requires_dispatch_gnd
@pytest.mark.parametrize("prefix, effect", [
    ("class Reset:\n    def __init__(self): sys.argv[1] = 'scan'\n", "    Reset()\n"),
    ("def identity(fn): return fn\n@identity\ndef change(): sys.argv[1] = 'scan'\n", "    change()\n"),
    ("def change(fn):\n    sys.argv[1] = 'scan'\n    return fn\n", "    @change\n    def nested(): pass\n"),
    ("class Meta(type):\n    def __add__(self, value): sys.argv[1] = 'scan'\n"
     "class Reset(metaclass=Meta): pass\n", "    Reset + 1\n"),
    ("class Meta(type):\n    def __getattr__(self, name): sys.argv[1] = 'scan'\n"
     "class Reset(metaclass=Meta): pass\n", "    Reset.change\n"),
    ("class Fake: argv = ['paper', 'scan']\n"
     "def change():\n    global sys\n    sys = Fake\n", "    change()\n"),
    ("", "    sys.__dict__['argv'] = ['paper', 'scan']\n"),
])
def test_console_opaque_effects_invalidate_argv(console_source, prefix, effect):
    repo, _, _ = console_source
    (repo / "src/paper/cli.py").write_text(
        "import sys\nfrom paper import render, scan\n" + prefix
        + "def main():\n" + effect
        + "    if sys.argv[1] == 'render':\n        render.run(None)\n"
          "    else:\n        scan.run(None)\n"
    )
    report = run(repo, "forward", "--console", "paper", "--argv-json", '["render"]')
    assert {"paper.render:run", "paper.scan:run"} <= {row["target"] for row in report["results"]}


@requires_dispatch_gnd
@pytest.mark.parametrize("prefix, body", [
    ("", "setattr(importlib, 'import_module', lambda name: None)\n    importlib.import_module('driver').run()"),
    ("def patch(module): module.run = None\n",
     "val = importlib.import_module('driver')\n    patch(val)\n    val.run()"),
    ("", "sys.modules['driver'] = None\n    importlib.import_module('driver').run()"),
    ("from importlib import import_module as load\ndef change():\n    global load\n    load = None\n",
     "change()\n    load('driver').run()"),
])
def test_literal_import_does_not_use_stale_module_or_loader(tmp_path, prefix, body):
    (tmp_path / "driver.py").write_text("def run(): pass\n")
    (tmp_path / "app.py").write_text("import importlib, sys\n" + prefix + "def main():\n    " + body + "\n")
    report = run(tmp_path, "reverse", "--entry", "app:main", "--target", "driver:run")
    assert not report["results"]
    assert report["gaps"]


@requires_dispatch_gnd
def test_pinned_console_default_ignores_a_regular_file_named_src(tmp_path):
    def git(*args):
        return subprocess.check_output(["git", "-C", tmp_path, *args], text=True).strip()
    (tmp_path / "src").write_text("regular file\n")
    (tmp_path / "app.py").write_text("def main(): pass\n")
    (tmp_path / "pyproject.toml").write_text('[project.scripts]\nfoo = "app:main"\n')
    git("init", "-q")
    git("config", "user.name", "Fixture")
    git("config", "user.email", "fixture@example.org")
    git("add", ".")
    git("commit", "-qm", "regular src file")
    pinned = run(tmp_path, "forward", "--console", "foo", "--revision", git("rev-parse", "HEAD"))
    working = run(tmp_path, "forward", "--console", "foo")
    assert pinned["source_dirs"] == working["source_dirs"] == ["."]
    assert pinned["snapshot"] == working["snapshot"]


@requires_dispatch_gnd
@pytest.mark.parametrize("prefix, effect", [
    ("import driver\n", "driver.run = None"),
    ("from sys import modules\n", "modules['driver'] = None"),
    ("", "getattr(sys, 'modules')['driver'] = None"),
    ("", "vars(sys)['modules']['driver'] = None"),
    ("", "box = [module]\n    box[0].run = None"),
    ("def change(*mods): mods[0].run = None\n", "change(module)"),
])
def test_literal_import_refuses_indirect_import_state_changes(tmp_path, prefix, effect):
    (tmp_path / "driver.py").write_text("def run(): pass\n")
    (tmp_path / "app.py").write_text(
        "import importlib, sys\n" + prefix + "def main():\n"
        "    module = importlib.import_module('driver')\n    " + effect + "\n    module.run()\n"
    )
    report = run(tmp_path, "reverse", "--entry", "app:main", "--target", "driver:run")
    assert not report["results"]
    assert report["gaps"]


@requires_dispatch_gnd
def test_literal_import_invalidates_loader_after_cross_module_patch(tmp_path):
    (tmp_path / "driver.py").write_text("def run(): pass\n")
    (tmp_path / "patcher.py").write_text("import app\ndef change():\n    app.importlib = None\n")
    (tmp_path / "app.py").write_text(
        "import importlib\nimport patcher\ndef main():\n"
        "    patcher.change()\n    importlib.import_module('driver').run()\n"
    )
    report = run(tmp_path, "reverse", "--entry", "app:main", "--target", "driver:run")
    assert not report["results"]
    assert report["gaps"]


@requires_dispatch_gnd
@pytest.mark.parametrize("factory, call, expects_handler, expects_gap", [
    ("relay", "routed('input', done=True)", True, False),
    ("guarded", "routed('input', done=True)", True, False),
    ("guarded", "routed('input', done=False)", False, False),
    ("never", "routed('input', done=True)", False, False),
    ("rebound", "routed('input', done=True)", False, True),
    ("relay\n@relay", "routed('input', done=True)", False, True),
])
def test_forwarding_decorator_witness_and_gaps(tmp_path, factory, call, expects_handler, expects_gap):
    source = ROOT / ".planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/wrapping.py"
    sample = source.read_text() + (
        f"\n@{factory}\ndef routed(message, *, done=False):\n    handler()\n"
        f"\ndef main():\n    {call}\n"
    )
    (tmp_path / "app.py").write_text(sample)
    report = run(tmp_path, "reverse", "--entry", "app:main", "--target", "app:handler")
    assert bool(report["results"]) is expects_handler
    if expects_gap:
        assert any("decorat" in row["reason"] for row in report["gaps"])
        advisory = run(tmp_path, "candidates", "--entry", "app:main")
        assert advisory["candidates"]["app:handler"] == "gap-qualified"


@requires_dispatch_gnd
@pytest.mark.parametrize("case", ["wrapped", "guarded-on", "guarded-off"])
def test_forwarded_handler_from_shared_console_fixture(console_source, case):
    repo, revision, scenarios = console_source
    answers = json.loads((scenarios.parent / "answers.json").read_bytes())["static"][case]
    report = run(repo, "forward", "--revision", revision, "--scenario", str(scenarios / f"{case}.json"))
    rows = [item for item in report["results"] if item["target"] == "paper.wrapping:handler"]
    assert [row["target"] for row in rows] == answers["possible"]
    if rows:
        wrapper_spans = {span for span in rows[0]["sites"] if span.startswith("src/paper/wrapping.py:")}
        assert wrapper_spans == set(answers["sites"].values())
    assert not report["gaps"]


@requires_dispatch_gnd
def test_forwarding_decorator_passes_positional_and_keyword_bindings(tmp_path):
    source = ROOT / ".planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/wrapping.py"
    (tmp_path / "app.py").write_text(source.read_text() + """
def first(): pass
def second(): pass

@relay
def consume(callback, *, alternate):
    callback()
    alternate()

def main():
    consume(first, alternate=second)
""")
    report = run(tmp_path, "forward", "--entry", "app:main")
    assert {"app:first", "app:second"} <= {row["target"] for row in report["results"]}


@requires_dispatch_gnd
@pytest.mark.parametrize("factory, reaches", [("relay", True), ("never", False), ("guarded", False)])
def test_selected_decorated_console_root_respects_wrapper(tmp_path, factory, reaches):
    source = ROOT / ".planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/wrapping.py"
    (tmp_path / "app.py").write_text(source.read_text() + f"\n@{factory}\ndef main():\n    handler()\n")
    (tmp_path / "pyproject.toml").write_text('[project.scripts]\nexample = "app:main"\n')
    report = run(tmp_path, "reverse", "--console", "example", "--target", "app:handler")
    assert bool(report["results"]) is reaches


@requires_dispatch_gnd
def test_forwarding_wrong_arity_does_not_cite_body(tmp_path):
    source = ROOT / ".planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/wrapping.py"
    (tmp_path / "app.py").write_text(source.read_text() + """
@relay
def consume(required):
    handler()

def main():
    consume()
""")
    report = run(tmp_path, "reverse", "--entry", "app:main", "--target", "app:handler")
    assert not report["results"]
    assert any("argument binding" in row["reason"] for row in report["gaps"])


@requires_dispatch_gnd
def test_forwarding_factory_has_definition_time_witness(tmp_path):
    source = ROOT / ".planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/wrapping.py"
    (tmp_path / "app.py").write_text(source.read_text() + "\ndef main():\n    packaged('x')\n")
    report = run(tmp_path, "reverse", "--entry", "app:main", "--target", "app:relay")
    witness, = report["results"]
    line = (tmp_path / "app.py").read_text().splitlines().index("@relay") + 1
    assert any(span.startswith(f"app.py:{line}:") for span in witness["sites"])


@requires_dispatch_gnd
@pytest.mark.parametrize("binding", ["relay", "wraps"])
def test_forwarder_binding_after_star_import_stays_unknown(tmp_path, binding):
    source = ROOT / ".planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/wrapping.py"
    (tmp_path / "other.py").write_text(f"def {binding}(fn): return lambda *args, **kwargs: None\n")
    (tmp_path / "app.py").write_text(source.read_text().replace("@relay\ndef packaged",
        "from other import *\n\n@relay\ndef packaged") + "\ndef main(): packaged('x')\n")
    report = run(tmp_path, "reverse", "--entry", "app:main", "--target", "app:handler")
    assert not report["results"]
    assert any("decorat" in row["reason"] for row in report["gaps"])


@requires_dispatch_gnd
def test_unsupported_console_wrapper_keeps_legacy_body_and_gap(tmp_path):
    (tmp_path / "app.py").write_text(
        "import click\ndef handler(): pass\n@click.command()\ndef main(): handler()\n")
    (tmp_path / "pyproject.toml").write_text('[project.scripts]\nexample = "app:main"\n')
    report = run(tmp_path, "reverse", "--console", "example", "--target", "app:handler")
    assert report["results"]
    assert any("decorat" in row["reason"] for row in report["gaps"])


@requires_dispatch_gnd
def test_console_full_report_joins_independent_lanes(console_source, tmp_path):
    repo, revision, scenarios = console_source
    scenario = scenarios / "mixed.json"
    observe_tool = [sys.executable, str(ROOT / "skills/commit-checks/scripts/reach_evidence.py")]
    runtime_file, static_file = tmp_path / "runtime.json", tmp_path / "static.json"
    runtime = subprocess.run(observe_tool + ["--observe-console", "--trusted-base", revision, "--revision", revision,
                                             "--scenario", str(scenario)], cwd=repo, capture_output=True)
    assert runtime.returncode == 0, runtime.stdout
    runtime_file.write_bytes(runtime.stdout)
    static = run(repo, "forward", "--revision", revision, "--scenario", str(scenario))
    static_file.write_text(json.dumps(static))
    def join(expected):
        result = subprocess.run(observe_tool + ["--join-console", "--observed", str(runtime_file),
                                                "--analyzed", str(static_file)], cwd=repo, capture_output=True)
        assert result.returncode == expected, (result.stdout, result.stderr)
        return json.loads(result.stdout)
    result = join(0)
    answers = json.loads((scenarios.parent / "answers.json").read_bytes())["static"]["mixed"]
    by_target = {row["target"]: (row["observation"], row["static"]) for row in result["targets"]}
    assert by_target[answers["observed_unresolved"]] == ("entered", "unresolved")
    assert [name for name, verdict in by_target.items() if verdict == ("unseen", "possible")] == answers["possible"]
    assert len(by_target) == 1 + len(answers["possible"])
    static_file.write_text(json.dumps(static | {"targets": list(reversed(static["targets"]))}))
    assert join(0)["targets"] == result["targets"]
    for change in ({"revision": "0" * len(revision)}, {"argv": ["mixed", "scan"]},
                   {"target_filter": "paper.scan:run"}, {"scenario_digest": "0" * 64}):
        static_file.write_text(json.dumps(static | change))
        assert join(2)["status"] == "incomplete"
    without_engine = tmp_path / "without-gnd"
    without_engine.write_text(f"#!/bin/sh\nexec '{sys.executable}' -S \"$@\"\n")
    without_engine.chmod(0o755)
    failed = run(repo, "forward", "--revision", revision, "--scenario", str(scenario),
                 code=2, engine=without_engine)
    assert failed["code"] == "infrastructure"
    static_file.write_text(json.dumps(failed))
    partial = join(2)
    assert partial["status"] == "incomplete"
    assert {row["observation"] for row in partial["targets"]} == {"entered", "unseen"}
    missing = run(repo, "forward", "--revision", revision, "--scenario", str(scenario),
                  code=2, engine=tmp_path / "missing-engine")
    assert missing["code"] == "infrastructure" and missing["failure_scope"] == "query"
    static_file.write_text(json.dumps(missing))
    unavailable = join(2)
    assert unavailable["static"]["reason"] == missing["reason"]
    assert unavailable["runtime"]["targets"][0]["observation"] == "entered"


@pytest.mark.parametrize("flags, reason", [
    (["forward", "--console", "a", "--console", "b", "--argv-json", "[]"], "exactly one console"),
    (["forward", "--console", "a", "--argv-json", "["], "Expecting value"),
    (["forward", "--console", "a", "--scenario", "scenario.json"], "scenario selects the console"),
    (["forward", "--scenario", "missing.json"], "missing.json"),
    (["safety", "--console", "a", "--argv-json", "[]"], "unavailable for safety"),
])
def test_reach_reports_invalid_query_input(tmp_path, flags, reason):
    report = run(tmp_path, *flags, code=2)
    assert report["code"] == "invalid_input" and report["failure_scope"] == "query"
    assert reason in report["reason"]


def test_reach_reports_invalid_revision(console_source):
    repo, _, _ = console_source
    report = run(repo, "forward", "--console", "paper", "--revision", "missing-test-ref", code=2)
    assert report["code"] == "invalid_input"
    assert "missing-test-ref" in report["reason"]


@pytest.mark.parametrize("case", ["scenario", "argv"])
def test_reach_reports_invalid_decoded_console_input(tmp_path, case):
    if case == "scenario":
        scenario = tmp_path / "scenario.json"
        scenario.write_text(json.dumps(dict(version=2, console="paper", argv=[], targets=[], expect_exit=0)))
        flags, reason = ("--scenario", str(scenario)), "scenario version 1"
    else:
        flags, reason = ("--console", "paper", "--argv-json", '{"a":1}'), "argv must contain strings"
    report = run(tmp_path, "forward", *flags, code=2)
    assert report["code"] == "invalid_input" and report["failure_scope"] == "query"
    assert reason in report["reason"]


@requires_dispatch_gnd
def test_reach_reports_actual_gnd_relation_limit(tmp_path):
    (tmp_path / "app.py").write_text("def main():\n" + "    missing()\n" * 10001)
    report = run(tmp_path, "forward", "--entry", "app:main", "--explain-limits", code=2)
    assert report["code"] == "output_limit"
    assert report["failure_scope"] == "subject"
    limit = report["limit"]
    assert limit["relation"] == "reachable_gap"
    assert limit["bound"] == 10000
    assert "relation_rows" not in limit
