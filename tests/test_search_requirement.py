"""The opt-in search requirement through a released-layout plugin in fresh Git repositories."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "plugins/dvtp/skills/components/scripts"
INDEX = SCRIPTS / "components_index.py"
RULES = SCRIPTS / "rules_check.py"


def run(root, *argv, expected=0, env=None):
    done = subprocess.run(argv, cwd=root, capture_output=True, text=True, env=env)
    output = done.stdout + done.stderr
    assert done.returncode == expected, output
    return output


def index(root, *args, **kw):
    return run(root, sys.executable, INDEX, *args, **kw)


def git(root, *args):
    return run(root, "git", *args).strip()


@pytest.fixture
def repo(tmp_path):
    git(tmp_path, "init", "-qb", "main")
    git(tmp_path, "config", "user.name", "Test")
    git(tmp_path, "config", "user.email", "test@example.invalid")
    config = tmp_path / ".devtools/components_index.settings.json"
    config.parent.mkdir()
    config.write_text(json.dumps({"require_search": True, "growth_lines": 2}))
    (tmp_path / "src").mkdir()
    index(tmp_path, "init")
    catalog = tmp_path / "docs/components/COMPONENTS.md"
    with catalog.open("a") as stream:
        stream.write("\n### core.reader\n- does: Read the data.\n- verbs: read\n- status: canonical\n- modules: src/\n")
    index(tmp_path, "write")
    git(tmp_path, "add", ".")
    git(tmp_path, "commit", "-qm", "base")
    return tmp_path


def record(root):
    return index(root, "search", "--record", "read").split("receipt: ")[1].strip()


def test_separate_index_comparison_excludes_the_search_judgment(repo):
    settings = repo / ".devtools/rules_check.settings.json"
    settings.write_text(json.dumps({"gnd_command": "missing-separated-judge"}))
    assert "0 to fix" in index(repo, "changed", "--index-only", "--base", "HEAD", "--strict")
    assert "--index-only requires a base comparison" in index(repo, "changed", "--index-only", "--staged", expected=2)
    assert "GND" in index(repo, "changed", "--base", "HEAD", "--strict", expected=2)


def decide(root, receipt, name="src/new.py"):
    return index(root, "decision", "--file", name, "--receipt", receipt, "--action", "new",
                 "--reason", "Existing reader handles another input.").split("decision: ")[1].strip()


needs_gnd = pytest.mark.skipif(not shutil.which("gnd"), reason="requires GND")


@needs_gnd
def test_staged_and_range_use_their_own_records(repo):
    receipt = record(repo)
    module = repo / "src/new.py"
    module.write_text("def load():\n    return 1\n")
    git(repo, "add", "src")
    assert "module_search" in index(repo, "changed", "--staged", expected=1)
    decide(repo, receipt)
    assert "module_search" in index(repo, "changed", "--staged", expected=1)
    git(repo, "add", "docs")
    index(repo, "changed", "--staged")
    git(repo, "commit", "-qm", "one")
    git(repo, "switch", "-qc", "feature")
    (repo / "src/first.py").write_text("x=1\n")
    git(repo, "add", "src")
    git(repo, "commit", "-qm", "missing first")
    (repo / "src/second.py").write_text("x=2\n")
    git(repo, "add", "src")
    only_second = index(repo, "changed", "--staged", expected=1)
    assert "src/second.py" in only_second and "src/first.py" not in only_second
    git(repo, "commit", "-qm", "missing second")
    both = index(repo, "changed", "--range", "main..HEAD", expected=1)
    assert "src/first.py" in both and "src/second.py" in both


@needs_gnd
def test_a_later_confirmation_keeps_the_prior_receipt_valid(repo):
    early = record(repo)
    (repo / "src/new.py").write_text("value = 1\n")
    confirming = record(repo)
    index(repo, "decision", "--file", "src/new.py", "--receipt", early, "--receipt", confirming,
          "--action", "new", "--reason", "Searched before adding the reader, then confirmed the addition.")
    git(repo, "add", ".")
    assert "no new findings" in index(repo, "changed", "--staged")

    (repo / f"docs/components/receipts/{confirming}.json").unlink()
    git(repo, "add", "-u")
    assert "module_search" in index(repo, "changed", "--staged", expected=1)


@needs_gnd
def test_late_search_growth_override_and_absent_gnd(repo, tmp_path, monkeypatch):
    module = repo / "src/new.py"
    module.write_text("v=1\n")
    late = record(repo)
    decide(repo, late)
    git(repo, "add", ".")
    assert "prior_search_for_addition" in index(repo, "changed", "--staged", expected=1)
    overrides = repo / "docs/components/overrides"; overrides.mkdir()
    (overrides / "once.json").write_text(json.dumps({"version": 1, "files": ["src/new.py"], "reason": "restore reader",
                                                      "decision": "DEC-001"}))
    register = repo / ".planning/DECISIONS.md"; register.parent.mkdir()
    register.write_text("| DEC-002 | unrelated |\n")
    git(repo, "add", ".")
    assert "decision id" in index(repo, "changed", "--staged", expected=1)
    register.write_text("| DEC-001 | restore reader |\n")
    git(repo, "add", ".")
    assert "override once" in index(repo, "changed", "--staged")
    git(repo, "commit", "-qm", "recorded override")
    checkout = repo / "docs/components/COMPONENTS.md"
    checkout.write_text(checkout.read_text().replace("modules: src/", "modules: src/other.py"))
    module.write_text("v=1\na=1\nb=2\nc=3\n")
    git(repo, "add", ".")
    assert "grown_assignment" in index(repo, "changed", "--staged", expected=1)
    bin_dir = tmp_path / "bin"; bin_dir.mkdir()
    (bin_dir / "git").symlink_to(shutil.which("git"))
    without = dict(os.environ, PATH=str(bin_dir))
    assert "install" in index(repo, "changed", "--staged", expected=2, env=without)


@needs_gnd
def test_brief_delivery_and_both_opt_out_states(repo):
    receipt = record(repo)
    decision = decide(repo, receipt)
    brief = repo / "brief.md"
    brief.write_bytes(b"Read the sample.\n\n")
    assert "data line" in index(repo, "brief", "--check", brief, expected=1)
    index(repo, "brief", "--write", brief, "--decision", decision, "--file", "src/other.py")
    assert "brief_files" in index(repo, "brief", "--check", brief, expected=1)
    index(repo, "brief", "--write", brief, "--decision", decision, "--file", "src/new.py")
    digest = hashlib.sha256(brief.read_bytes()).hexdigest()
    for mode, reader in [([], "sys.stdin.buffer.read()"), (["{brief}"], "sys.argv[1].encode()")]:
        result = index(repo, "brief", "--check", brief, "--run", sys.executable, "-c",
                       f"import sys,hashlib; print(hashlib.sha256({reader}).hexdigest())", *mode)
        assert result.count(digest) == 2
    (repo / f"docs/components/receipts/{receipt}.json").unlink()
    assert "brief_search" in index(repo, "brief", "--check", brief, expected=1)
    (repo / ".devtools/components_index.settings.json").write_text("{}")
    assert index(repo, "brief", "--check", "absent.md").strip().startswith("skip:")
    assert "GND" not in index(repo, "changed", "--staged")


@needs_gnd
def test_starter_rule_examples_and_custom_remedies(repo):
    assert "prior_search_for_addition: passes" in run(repo, sys.executable, RULES, "test", "--search", "--require")
    custom = repo / "docs/components/search-rules.json"
    shipped = json.loads((SCRIPTS.parent / "references/search-rules.json").read_bytes())
    broken = dict(shipped["rules"][0]); broken.pop("consequent")
    custom.write_text(json.dumps({"rules": [broken, *shipped["rules"][1:]]}))
    assert "missing consequent" in run(repo, sys.executable, RULES, "test", "--search", "--require", expected=1)
    rule = dict(shipped["rules"][0], level="should", remedy="Search the reader catalog.")
    custom.write_text(json.dumps({"rules": [rule]}))
    (repo / "src/new.py").write_text("x=1\n")
    git(repo, "add", ".")
    output = index(repo, "changed", "--staged")
    assert "warn: module_search" in output and "Search the reader catalog." in output
    assert output.count("missing search starter rule: grown_assignment") == 1


@needs_gnd
def test_every_documented_coder_receives_the_checked_bytes(repo, tmp_path, monkeypatch):
    import shlex

    receipt = record(repo)
    decision = decide(repo, receipt)
    executable = tmp_path / "coders"
    executable.mkdir()
    standin = """#!/usr/bin/env python3
import hashlib, sys
from pathlib import Path
name = Path(sys.argv[0]).name
raw = (sys.argv[sys.argv.index('-p')+1].encode() if name in ('agy', 'kimi')
       else sys.stdin.buffer.read())
Path('coder-started').touch()
print('coder-received:', hashlib.sha256(raw).hexdigest())
"""
    coders = ("codex", "agy", "claude", "qwen", "kimi")
    for name in coders:
        path = executable / name
        path.write_text(standin)
        path.chmod(0o755)
    monkeypatch.setenv("PATH", str(executable) + os.pathsep + os.environ["PATH"])
    doc = (ROOT / "skills/phase/process-phase/references/implement.md").read_text()
    lines = doc.replace("\\\n", " ").splitlines()
    commands = [line.split("brief --check ", 1)[1].split("| tee", 1)[0].split(' > "$transcript"', 1)[0]
                for line in lines if "scripts/components_index.py brief --check " in line and "--run " in line]
    commands = [shlex.split(cmd.replace("<scratch>/", "").replace('"$brief"', '"round brief.md"')
                            .replace('"$model"', "fixture-model")) for cmd in commands]
    assert sorted(argv[argv.index("--run") + 1] for argv in commands) == sorted((*coders, "codex", "claude"))
    for argv in commands:
        if argv[argv.index("--run") + 1] == "agy":
            assert "--model" in argv and "--disable-slash-commands" in argv
            assert "--approval-mode" not in argv and "--dangerously-skip-permissions" not in argv
        prompt = repo / argv[0]
        prompt.write_text("Use the receipt.\n\nKeep both trailing newlines.\n\n")
        marker = repo / "coder-started"
        marker.unlink(missing_ok=True)
        index(repo, "brief", "--check", *argv, expected=1)
        assert not marker.exists()
        index(repo, "brief", "--write", prompt, "--decision", decision, "--file", "src/new.py")
        digest = hashlib.sha256(prompt.read_bytes()).hexdigest()
        out = index(repo, "brief", "--check", *argv)
        assert marker.is_file() and "brief sha256: " + digest in out and "coder-received: " + digest in out


@needs_gnd
def test_staged_leads_and_working_tree_are_separate(repo):
    catalog = repo / "docs/components/COMPONENTS.md"
    catalog.write_text(catalog.read_text().replace("modules: src/", "modules: src/reader.py").replace("verbs: read", "verbs: read, load bytes") +
                       "\n### data.output\n- does: Write outputs.\n- verbs: publish\n- status: canonical\n- modules: src/output.py\n")
    (repo / "src/reader.py").write_text("def read():\n    pass\n")
    git(repo, "add", ".")
    git(repo, "commit", "-qm", "reader")
    early = record(repo)
    decide(repo, early, "src/output.py")
    (repo / "src/output.py").write_text("def read():\n    pass\n\ndef load_bytes():\n    pass\n")
    index(repo, "write")
    out = index(repo, "changed", "--base", "HEAD")
    assert "no new findings" in out
    assert "no new findings" in run(repo, sys.executable, RULES, "check", "--working-tree", "HEAD")
    assert "lead:" not in index(repo, "changed", "--staged")
    git(repo, "add", ".")
    leads = index(repo, "changed", "--staged")
    assert "adds read; see core.reader" in leads and "adds load_bytes; see core.reader" in leads


def test_phase_plan_resolves_receipt_ids_when_the_index_requires_search(repo):
    import importlib.util

    script = ROOT / "plugins/dvtp/skills/process-phase/scripts/phase_tool.py"
    spec = importlib.util.spec_from_file_location("phase_search_test", script)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    body = "## Reuse\n- searched: {}\n- external: none\n- reuse: core.reader\n"
    valid = record(repo)
    assert not module.check_plan_reuse(repo, body.format(valid), "plan.md")
    assert "missing search receipt" in str(module.check_plan_reuse(repo, body.format("unknown"), "plan.md"))


@needs_gnd
def test_a_search_on_an_unrelated_revision_cannot_support_a_decision(repo):
    git(repo, "switch", "-qc", "aside")
    (repo / "aside.txt").write_text("aside")
    git(repo, "add", "aside.txt")
    git(repo, "commit", "-qm", "aside")
    receipt = record(repo)
    decide(repo, receipt)
    # Receipts remain untracked across this switch; their recorded head stays on aside.
    git(repo, "switch", "-q", "main")
    (repo / "src/new.py").write_text("x = 1\n")
    git(repo, "add", ".")
    out = index(repo, "changed", "--staged", expected=1)
    assert "module_search" in out and "prior_search_for_addition" in out


@pytest.mark.parametrize(("filename", "content", "exit_code", "diagnostic"), [
    ("receipts/truncated.json", "{", 2, "truncated.json"),
    ("search-rules.json", "{}", 2, "rules"),
    ("overrides/manual.json", '{"version": 1, "reason": "restore", "files": ["src/new.py"]}', 1, "decision id"),
])
def test_search_views_agree_on_unreadable_inputs_and_override_findings(repo, filename, content, exit_code, diagnostic):
    path = repo / "docs/components" / filename
    path.parent.mkdir(exist_ok=True)
    path.write_text(content)
    register = repo / ".planning/DECISIONS.md"
    register.parent.mkdir()
    register.write_text("| DEC-001 | Restore the reader |\n")
    git(repo, "add", ".")
    for script, command in [(INDEX, "changed"), (RULES, "check")]:
        result = run(repo, sys.executable, script, command, "--staged", expected=exit_code)
        assert diagnostic in result and "Traceback" not in result
