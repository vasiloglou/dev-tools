import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/commit-checks/scripts"))
import reach_changes as rc


def git(repo, *args):
    return subprocess.check_output(["git", "-C", repo, *args], text=True).strip()


@pytest.fixture
def repo(tmp_path):
    git(tmp_path, "init", "-q", "-b", "main")
    git(tmp_path, "config", "user.email", "fixture@example.org")
    git(tmp_path, "config", "user.name", "Fixture")
    return tmp_path


def save(repo, name, content):
    (repo / name).write_text(content)
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", "fixture")
    return git(repo, "rev-parse", "HEAD")


@pytest.mark.parametrize("count", [29, 30, 31])
def test_growth(repo, count):
    old = "def run(flag):\n    if flag:\n        pass\n    return 1\n"
    base = save(repo, "app.py", old)
    head = save(repo, "app.py", old.replace("        pass", "        value = 1\n" * count + "        pass"))
    (repo / "app.py").write_text("invalid python!!")
    rows = rc.classify_changes(repo, base, head, policy={})
    assert len(rows) == int(count >= 30)
    if rows:
        assert rows[0]["added"] == count
        assert [a["line"] for a in rows[0]["anchors"]] == list(range(3, 3 + count))


def test_partial_removal(repo):
    base = save(repo, "app.py", "def run(x):\n    if x:\n        return 4\n    else:\n        return 2\n")
    head = save(repo, "app.py", "def run(x):\n    if x:\n        return 4\n")
    rows = rc.classify_changes(repo, base, head, policy={})
    assert [(r["side"], r["kind"], r["span"]) for r in rows] == [("base", "removed_arm", [5, 5])]


@pytest.mark.parametrize("move", ["merge", "rebase"])
def test_upstream_attribution(repo, move):
    save(repo, "upstream.py", "old = 1\n")
    target = save(repo, "local.py", "def old(): pass\n")
    git(repo, "switch", "-qc", "phase")
    start = save(repo, "previous.py", "value = 1\n")
    (repo / "local.py").unlink()
    save(repo, "marker", "phase")
    git(repo, "switch", "-q", "main")
    (repo / "upstream.py").unlink()
    upstream = save(repo, "other", "upstream")
    git(repo, "switch", "-q", "phase")
    git(repo, move, "main")
    tree = rc.local_base(repo, start, target, upstream)
    rows = rc.classify_changes(repo, tree, "HEAD", policy={})
    assert {r["path"] for r in rows} == {"local.py"}


@pytest.mark.parametrize("side", ["dvtm", "dvtp"])
def test_phase_base_after_partial_publication(repo, side):
    import runpy
    script = Path(__file__).resolve().parents[1] / "plugins" / side / "skills/commit-checks/scripts/reach_changes.py"
    local_base = runpy.run_path(str(script))["local_base"]
    target = save(repo, "index.json", "original\n")
    git(repo, "switch", "-qc", "phase")
    shared = save(repo, "published.py", "value = 1\n")
    save(repo, "published.py", "value = 2\n")
    start = save(repo, "index.json", "phase\n")
    save(repo, "during.py", "value = 3\n")
    git(repo, "switch", "-q", "main")
    git(repo, "merge", "--ff-only", shared)
    save(repo, "index.json", "main\n")
    upstream = save(repo, "upstream.py", "value = 4\n")
    git(repo, "switch", "-q", "phase")
    git(repo, "merge", "-Xours", "--no-edit", "main")
    before = git(repo, "write-tree")
    # An unscoped reader (safety contracts) or a watched input stays strict.
    for inputs in (None, ["index.json"], ["."]):
        with pytest.raises(ValueError, match="index.json"):
            local_base(repo, start, target, upstream, runtime_inputs=inputs)
    tree = local_base(repo, start, target, upstream, runtime_inputs=[])
    assert git(repo, "diff", "--name-only", tree, "HEAD") == "during.py"
    assert git(repo, "write-tree") == before
    save(repo, "published.py", "value = 5\n")
    git(repo, "switch", "-q", "main")
    conflict = save(repo, "published.py", "value = 6\n")
    with pytest.raises(ValueError, match="published.py"):
        local_base(repo, start, target, conflict, runtime_inputs=[])


def test_nested_growth_and_counted_literal(repo):
    old = "class Box:\n    async def run(self):\n        return 1\n"
    base = save(repo, "box.py", old)
    new = old.replace("        return 1", '        """summary\n' + "        # text\n" * 29 + '        """\n'
                      + "        # ignored\n        def nested():\n            return 2\n        return 1")
    head = save(repo, "box.py", new)
    row, = rc.classify_changes(repo, base, head, policy={})
    assert (row["name"], row["added"]) == ("Box.run", 32)
    assert row["anchors"][5]["span"] == [3, 33]


def test_two_sided_and_declaration(repo):
    old = "def run():\n" + "".join(f"    x = {i}\n" for i in range(30))
    base = save(repo, "a.py", old)
    head = save(repo, "a.py", old.replace("x =", "y ="))
    decl = [{"path": "a.py", "span": [3, 4]}]
    rows = rc.classify_changes(repo, base, head, policy={}, declared_removals=decl)
    assert {(r["kind"], r["side"]) for r in rows} == {("growth", "head"), ("removed_lines", "base"), ("declared_removal", "base")}
    with pytest.raises(ValueError, match="overlap"):
        rc.classify_changes(repo, base, head, policy={}, declared_removals=[{"path": "a.py", "span": [1, 1]}])
    for invalid in [False, 0, 1.5, "30"]:
        with pytest.raises(ValueError, match="threshold"):
            rc.classify_changes(repo, base, head, policy={"threshold": invalid})


def test_split_threshold(repo):
    base = save(repo, "a.py", "def run():\n    pass\n")
    mid = save(repo, "a.py", (repo / "a.py").read_text() + "    value = 1\n" * 15)
    head = save(repo, "a.py", (repo / "a.py").read_text() + "    value = 2\n" * 15)
    assert not rc.classify_changes(repo, base, mid, policy={})
    assert not rc.classify_changes(repo, mid, head, policy={})
    assert rc.classify_changes(repo, base, head, policy={})[0]["added"] == 30
    assert rc.classify_changes(repo, base, mid, policy={"threshold": 10})[0]["added"] == 15


def test_scope_and_exact_rename(repo):
    (repo / "src").mkdir()
    base = save(repo, "src/a.py", "def old(): pass\n")
    git(repo, "mv", "src/a.py", "src/b.py")
    git(repo, "commit", "-qm", "rename")
    renamed = git(repo, "rev-parse", "HEAD")
    assert not rc.classify_changes(repo, base, renamed, policy={})
    git(repo, "mv", "src/b.py", "outside.py")
    git(repo, "commit", "-qm", "move")
    rows = rc.classify_changes(repo, renamed, "HEAD", policy={"include": ["src"]})
    assert {r["kind"] for r in rows} == {"deleted_definition", "deleted_module"}


@pytest.mark.parametrize(("old","new"), [
    ("while x:\n        pass\n    else:\n        stop()", "while x:\n        pass"),
    ("match x:\n        case 1: return 1\n        case _: return 2", "match x:\n        case _: return 2"),
    ("try:\n        go()\n    except ValueError:\n        stop()\n    finally:\n        end()", "try:\n        go()\n    finally:\n        end()"),
])
def test_removed_suites(repo, old, new):
    base = save(repo, "a.py", "def f(x):\n    " + old + "\n")
    head = save(repo, "a.py", "def f(x):\n    " + new + "\n")
    row, = rc.classify_changes(repo, base, head, policy={})
    assert row["kind"] == "removed_arm"


def test_root_observations(repo):
    base = save(repo, "a.py", "def entry(): pass\n")
    git(repo, "mv", "a.py", "b.py")
    git(repo, "commit", "-qm", "move")
    root, = rc.root_paths(repo, base, "HEAD", {"entry": "a.py"})
    assert root["head_path"] == "b.py" and root["head_blob"] == root["base_blob"]
    (repo / "b.py").unlink()
    save(repo, "README", "retired")
    root, = rc.root_paths(repo, base, "HEAD", {"entry": "a.py"})
    assert root["head_path"] is None


@pytest.mark.parametrize("setting", ["color.ui", "color.diff"])
def test_growth_ignores_git_color(repo, setting):
    base = save(repo, "a.py", "def f():\n    pass\n")
    head = save(repo, "a.py", (repo / "a.py").read_text() + "    x = 1\n" * 30)
    git(repo, "config", setting, "always")
    assert rc.classify_changes(repo, base, head, policy={})[0]["added"] == 30


def test_multiline_fstring(repo):
    base = save(repo, "a.py", "def f(x):\n    pass\n")
    head = save(repo, "a.py", 'def f(x):\n    s = f"""{x}\n' + 'literal\n' * 30 + '"""\n    pass\n')
    assert rc.classify_changes(repo, base, head, policy={})[0]["added"] == 32


def test_declaration_needs_removed_code(repo):
    base = save(repo, "a.py", "def f():\n    # note\n    x = 1\n    return 2\n")
    head = save(repo, "a.py", "def f():\n    return 2\n")
    with pytest.raises(ValueError, match="overlap"):
        rc.classify_changes(repo, base, head, policy={}, declared_removals=[{"path":"a.py","span":[2,2]}])
    row, = rc.classify_changes(repo, base, head, policy={}, declared_removals=[{"path":"a.py","span":[2,3]}])
    assert row["name"] == "f"


def test_repeated_arms_in_untouched_function(repo):
    other = "def g(x):\n" + "    if x: print(x)\n" * 2
    base = save(repo, "a.py", other + "def f(): return 1\n")
    head = save(repo, "a.py", other + "def f(): return 2\n")
    assert rc.classify_changes(repo, base, head, policy={}) == []


@pytest.mark.parametrize("exclude", ["plugins", "plugins/", "plugins/*", "./plugins", "**/plugins"])
def test_generated_copy(repo, exclude):
    (repo / "plugins").mkdir()
    content = "def f():\n    pass\n"
    (repo / "plugins/copy.py").write_text(content)
    base = save(repo, "a.py", content)
    content += "    x = 1\n" * 30
    (repo / "plugins/copy.py").write_text(content)
    head = save(repo, "a.py", content)
    row, = rc.classify_changes(repo, base, head, policy={"exclude":[exclude]})
    assert row["path"] == "a.py"


def test_cli_exit_and_ambiguous_move(repo):
    content = "class A: pass\n"
    (repo / "b.py").write_text(content)
    base = save(repo, "a.py", content)
    (repo / "a.py").rename(repo / "c.py")
    (repo / "b.py").rename(repo / "d.py")
    head = save(repo, "README", "moved")
    import json
    cmd = [sys.executable, rc.__file__, base, head]
    rows = json.loads(subprocess.check_output(cmd, cwd=repo))
    assert [(r["path"], r["span"]) for r in rows if r["kind"] == "deleted_definition"] == [
        ("a.py", [1,1]), ("b.py", [1,1])]
    assert subprocess.run([*cmd, "--policy", '{"threshold":0}'], cwd=repo).returncode == 2


def test_surviving_nested_function_owns_growth(repo):
    base = save(repo, "a.py", "def f():\n    def inner():\n        pass\n    return inner\n")
    new = (repo / "a.py").read_text().replace("def f():", "@dec\ndef f(\n    x=1,\n):")
    head = save(repo, "a.py", new.replace("        pass", "        x = 1\n" * 30 + "        pass"))
    row, = rc.classify_changes(repo, base, head, policy={"threshold":1})
    assert (row["name"],row["added"]) == ("f.inner",30)


def test_conflict_names_path(repo):
    target = save(repo, "a.py", "value = 0\n")
    git(repo, "switch", "-qc", "phase")
    start = save(repo, "a.py", "value = 1\n")
    git(repo, "switch", "-q", "main")
    head = save(repo, "a.py", "value = 2\n")
    with pytest.raises(ValueError, match="a.py"):
        rc.local_base(repo, start, target, head)


def test_property_setter_keeps_separate_obligations(repo):
    source = "class A:\n    @property\n    def x(self): return 1\n    @x.setter\n    def x(self,v): pass\n"
    base = save(repo, "a.py", source)
    head = save(repo, "a.py", source.replace("pass", "\n        self.value = v"))
    rows = rc.classify_changes(repo, base, head, policy={"threshold": 1})
    assert any(r["kind"] == "growth" and r["name"] == "A.x.setter" for r in rows)
    assert not any(r["name"] == "A.x" for r in rows)


@pytest.mark.parametrize("decorator", ["", "    @other.setter\n", "    @property\n", "    @x.setter\n"])
def test_duplicate_identities_refuse_explicitly(repo, decorator):
    source = "class A:\n    @property\n    def x(self): return 1\n"
    base = save(repo, "a.py", source)
    count = 2 if decorator == "    @x.setter\n" else 1
    head = save(repo, "a.py", source + (decorator + "    def x(self,v): pass\n") * count)
    with pytest.raises(ValueError, match="ambiguous definition: A.x"):
        rc.classify_changes(repo, base, head, policy={})


@pytest.mark.parametrize("bad", [[], {"treshold":10}, {"include":["absent"]}])
def test_invalid_scope_refuses(repo, bad):
    base = save(repo, "a.py", "def f(): pass\n")
    head = save(repo, "a.py", "def f(): return 1\n")
    with pytest.raises(ValueError):
        rc.classify_changes(repo, base, head, policy=bad)


def test_bare_cr_scope_refuses(repo):
    base = save(repo, "a.py", "def f():\r    pass\r")
    head = save(repo, "a.py", "def f():\r" + "    x = 1\r" * 30)
    with pytest.raises(ValueError, match="a.py"):
        rc.classify_changes(repo, base, head, policy={})
