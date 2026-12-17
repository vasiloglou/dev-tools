"""Exercise new Codex projects against isolated, locally installed dvt plugins."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import runpy
import shlex
import shutil
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
SOURCE = "https://github.com/vasiloglou/dev-tools.git"
SCRIPTS = Path("skills/coders/scripts")
NAME = "codex_hooks.py"
ROUTE = {"hooks": [{"type": "command", "command": "echo route"}]}


class Project:
    def __init__(self, base, provider):
        self.provider = provider
        self.home = base / "developer home"
        self.codex = self.home / ".codex"
        self.repo = self.home / "new project"
        self.market = self.codex / ".tmp/marketplaces/dvt"
        self.storage = self.home / ".local/share/dev-tools/codex-hooks" / provider
        self.journal = self.home / "private/journal.json"
        self.traces = self.home / ".codex/sessions"
        self.settings = self.repo / ".codex/hooks.json"
        self.env = dict(HOME=str(self.home), PATH=os.environ["PATH"], GIT_CONFIG_NOSYSTEM="1")
        for path in (self.repo, self.market, self.traces):
            path.mkdir(parents=True)
        self.git(self.repo, "init", "-q")
        self.git(self.market, "init", "-q")
        self.git(self.market, "remote", "add", "origin", SOURCE)
        self.settings.parent.mkdir()
        self.settings.write_text(json.dumps({"extra": 1, "hooks": {"UserPromptSubmit": [ROUTE]}}))
        self.install("0.1.1")

    def git(self, where, *args):
        return subprocess.check_output(["git", "-C", where, "-c", "user.name=Example",
                                        "-c", "user.email=fixture@example.invalid", *args],
                                       text=True, env=self.env).strip()

    def install(self, version, *, broken=False):
        src = ROOT / "plugins" / self.provider
        package = self.market / "plugins" / self.provider
        manifest = Path(".claude-plugin/plugin.json")
        (package / manifest.parent).mkdir(parents=True, exist_ok=True)
        (package / SCRIPTS).mkdir(parents=True, exist_ok=True)
        for name in (NAME, "usage_capture.py", "usage_accounting.py"):
            shutil.copyfile(src / SCRIPTS / name, package / SCRIPTS / name)
        data = json.loads((src / manifest).read_bytes())
        data["version"] = version
        (package / manifest).write_text(json.dumps(data))
        with (package / SCRIPTS / "usage_accounting.py").open("a") as out:
            print(f"# revision {version}", file=out)
            if broken:
                print("import absent_dvt_fixture", file=out)
        self.git(self.market, "add", "plugins")
        self.git(self.market, "commit", "-qm", version)
        self.rev = self.git(self.market, "rev-parse", "HEAD")
        (self.market / ".codex-marketplace-install.json").write_text(json.dumps(
            dict(source_type="git", source=SOURCE, revision=self.rev, ref_name=self.rev)))
        (self.codex / "config.toml").write_text(
            f'[marketplaces.dvt]\nsource_type="git"\nsource="{SOURCE}"\nref="{self.rev}"\n'
            f'[plugins."{self.provider}@dvt"]\nenabled=true\n')
        self.cache = self.codex / "plugins/cache/dvt" / self.provider / version
        shutil.copytree(package, self.cache)

    def setup(self, *args, ok=True):
        result = subprocess.run([sys.executable, "-I", "-S", "-B", self.cache / SCRIPTS / NAME, *args,
                                 "--project", self.repo, "--journal", self.journal, "--trace-root", self.traces],
                                cwd=self.repo, env=self.env, text=True, capture_output=True)
        if not ok:
            assert result.returncode and not result.stdout and "Traceback" not in result.stderr
            return
        assert result.returncode == 0, result.stderr
        return json.loads(result.stdout)

    def apply(self):
        preview = self.setup("preview")
        self.setup("apply", "--approve", preview["token"], "--confirm-sources")
        return preview

    def command(self, event):
        hooks = json.loads(self.settings.read_bytes())["hooks"]
        return hooks[event][-1]["hooks"][0]["command"]

    def event(self, name="UserPromptSubmit", turn="a", *, ok=True):
        trace = self.traces / (turn + ".jsonl")
        data = dict(cwd=str(self.repo), session_id=turn, turn_id=turn, transcript_path=str(trace),
                    hook_event_name=name, prompt="private prompt")
        result = subprocess.run(shlex.split(self.command(name)), input=json.dumps(data),
                                env=self.env, cwd=self.repo, text=True, capture_output=True)
        assert not result.stdout
        if ok:
            assert result.returncode == 0 and not result.stderr, result.stderr
        else:
            assert result.returncode and str(self.home) not in result.stderr and "Traceback" not in result.stderr

    def arm(self):
        subprocess.run([sys.executable, "-B", self.cache / SCRIPTS / "usage_capture.py", "arm",
                        "--repo", self.repo, "--journal", self.journal, "--milestone", "demo", "--phase", "phase-1"],
                       env=self.env, cwd=self.repo, check=True)

    def turn(self, name):
        self.event(turn=name)
        now = datetime.now(timezone.utc).isoformat()
        meta = dict(cwd=str(self.repo), id=name, cli_version="0.174.0-alpha.17", model_provider="openai")
        row = dict(thread_id=name, turn_id=name, root_turn_id=name, model="gpt-6.2-astra", response_id=name,
                   usage=dict(input_tokens=40, cached_input_tokens=10, cache_write_input_tokens=0,
                              output_tokens=6, reasoning_output_tokens=1))
        (self.traces / (name + ".jsonl")).write_text("".join(
            json.dumps(dict(timestamp=now, type=kind, payload=payload)) + "\n"
            for kind, payload in [("session_meta", meta), ("token_usage_record", row)]))
        self.event("Stop", name)


@pytest.fixture(params=["dvtm", "dvtp"])
def project(tmp_path, request):
    return Project(tmp_path.resolve(), request.param)


def test_new_project_and_upgrade(project):
    p = project
    original = p.settings.read_bytes()
    preview = p.setup("preview")
    assert p.settings.read_bytes() == original and not p.storage.exists()
    assert not p.journal.exists() and preview["provider"] == p.provider
    p.setup("apply", "--approve", preview["token"], ok=False)
    p.setup("apply", "--approve", preview["token"], "--confirm-sources")
    before = p.settings.read_bytes()
    p.apply()
    assert p.settings.read_bytes() == before
    data = json.loads(before)
    assert data["extra"] == 1 and data["hooks"]["UserPromptSubmit"][:-1] == [ROUTE]
    assert len(data["hooks"]["Stop"]) == 1
    assert p.command("UserPromptSubmit") == p.command("Stop") == preview["command"]
    assert str(p.storage / SCRIPTS / "usage_capture.py") in preview["command"]
    assert str(p.cache) not in preview["command"]
    p.arm()
    p.turn("before")
    shutil.rmtree(p.cache)
    p.install("0.1.2")
    p.turn("after")
    active = json.loads((p.storage / "active.json").read_bytes())
    assert active["revision"] == p.rev and active["version"] == "0.1.2"
    assert [len(r["observations"]) for r in json.loads(p.journal.read_bytes())["runs"]] == [1, 1]
    assert b"private prompt" not in p.journal.read_bytes()
    assert p.settings.read_bytes() == before


def test_refresh_failure_and_recovery(project):
    p = project
    p.apply()
    p.arm()
    current = p.storage / "active.json"
    old = current.read_bytes()
    shutil.rmtree(p.cache)
    p.install("0.1.2", broken=True)
    p.turn("fallback")
    assert [len(r["observations"]) for r in json.loads(p.journal.read_bytes())["runs"]] == [1]
    assert current.read_bytes() == old
    p.install("0.1.3")
    script = p.cache / SCRIPTS / "usage_capture.py"
    correct = script.read_bytes()
    script.write_text("raise SystemExit(9)")
    p.event()
    assert current.read_bytes() == old and (p.storage / "update-pending.txt").exists()
    script.unlink()
    p.event()
    assert current.read_bytes() == old
    script.symlink_to(p.market / "plugins" / p.provider / SCRIPTS / script.name)
    p.event()
    assert current.read_bytes() == old
    script.unlink()
    script.write_bytes(correct)
    p.git(p.market, "remote", "set-url", "origin", "https://example.invalid/other")
    p.event()
    assert current.read_bytes() == old
    p.git(p.market, "remote", "set-url", "origin", SOURCE)
    shutil.copytree(p.cache, p.cache.parent / "9.9.9")
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(p.turn, ["one", "two", "three", "four"]))
    measured = [r for r in json.loads(p.journal.read_bytes())["runs"] if r["observations"]]
    assert len(measured) == 5 and all(len(r["observations"]) == 1 for r in measured)
    assert json.loads(current.read_bytes())["revision"] == p.rev
    assert not (p.storage / "update-pending.txt").exists()
    (p.storage / "releases" / p.rev / "usage_accounting.py").write_text("raise SystemExit(0)")
    p.event(ok=False)


def test_stale_and_conflicting_sources(project):
    p = project
    token = p.setup("preview")["token"]
    p.settings.write_text("{}")
    p.setup("apply", "--approve", token, "--confirm-sources", ok=False)
    assert p.settings.read_text() == "{}" and not p.storage.exists()
    for event in ("Stop", "UserPromptSubmit"):
        before = json.dumps({"hooks": {event: [{"hooks": [{"type": "command",
                             "command": "python /old/usage_capture.py hook"}]}]}})
        p.settings.write_text(before)
        p.setup("preview", ok=False)
        assert p.settings.read_text() == before and not p.storage.exists()
    p.settings.write_text("{}")
    (p.repo / ".codex/config.toml").write_text('[[hooks.Stop]]\n')
    p.setup("preview", ok=False)
    assert not p.storage.exists()
    (p.repo / ".codex/config.toml").unlink()
    p.git(p.repo, "commit", "--allow-empty", "-qm", "base")
    p.git(p.repo, "worktree", "add", "-q", "--detach", str(p.home / "linked"))
    p.setup("preview", ok=False)
    assert not p.storage.exists()


def test_private_paths_and_source_changes(project):
    p = project
    config = p.repo / ".codex/config.toml"
    token = p.setup("preview")["token"]
    config.write_text("# changed between preview and apply\n")
    p.setup("apply", "--approve", token, "--confirm-sources", ok=False)
    assert not p.storage.exists()
    p.git(p.repo, "add", ".codex/hooks.json")
    p.setup("preview", ok=False)
    p.git(p.repo, "rm", "--cached", "-q", ".codex/hooks.json")
    p.storage.parent.mkdir(parents=True)
    p.storage.parent.chmod(0o777)
    p.setup("preview", ok=False)
    p.storage.parent.chmod(0o700)
    p.apply()
    assert (p.storage.stat().st_mode & 0o777) == 0o700
    active = p.storage / "active.json"
    (p.market / ".codex-marketplace-install.json").write_text("{")
    p.event()
    assert (p.storage / "update-pending.txt").exists()
    archived = p.storage / "releases" / p.rev
    unexpected = archived / "subprocess.py"
    unexpected.write_text("raise SystemExit(0)")
    p.event(ok=False)
    unexpected.unlink()
    active.unlink()
    p.event(ok=False)


def test_fresh_settings_and_partial_reapply(project):
    p = project
    p.settings.unlink()
    p.settings.parent.rmdir()
    preview = p.apply()
    assert preview["changed"] and not p.apply()["changed"]
    settings = json.loads(p.settings.read_bytes())
    settings["hooks"].pop("Stop")
    before = json.dumps(settings)
    p.settings.write_text(before)
    p.setup("preview", ok=False)
    assert p.settings.read_text() == before


def test_passive_detection(project, monkeypatch):
    p = project
    p.apply()
    doctor = runpy.run_path(str(ROOT / "plugins" / p.provider / "skills/commit-checks/scripts/install.py"))
    monkeypatch.setenv("HOME", str(p.home))
    monkeypatch.delenv("CODEX_HOME", raising=False)
    context = dict(harness="codex", effective_hooks=None, provider=p.provider, delivery="plugin",
                   delivery_root=p.cache, delivery_version="0.1.1", observer=p.cache / SCRIPTS / "usage_capture.py",
                   read_object=lambda path: json.loads(path.read_bytes()), path=lambda root, rel, local: root / rel)
    check = doctor["capture_setup"]
    assert check(p.repo, context, True) == ("configured", "handlers", "selected")
    assert check(p.repo, dict(context, provider="other"), True)[0] != "configured"
    assert check(p.repo, dict(context, delivery="sync"), True)[0] != "configured"
    assert check(p.repo, dict(context, provider="dvtp" if p.provider == "dvtm" else "dvtm"), True)[0] != "configured"
    assert check(p.repo, dict(context, delivery_root=p.home / "foreign"), True)[0] != "configured"
    monkeypatch.setenv("CODEX_HOME", str(p.home / "other"))
    assert check(p.repo, context, True)[0] != "configured"
    monkeypatch.delenv("CODEX_HOME")
    launcher = p.storage / SCRIPTS / "usage_capture.py"
    launcher.unlink()
    assert check(p.repo, context, True) == ("broken", "observer_missing", "selected")
    launcher.symlink_to(p.cache / SCRIPTS / NAME)
    assert check(p.repo, context, True)[0] != "configured"
    launcher.unlink()
    p.apply()
    original = p.settings.read_text()
    disabled = original.replace('"type": "command"', '"enabled": false, "type": "command"')
    p.settings.write_text(disabled)
    p.setup("preview", ok=False)
    assert check(p.repo, context, True) == ("broken", "handlers_disabled", "selected")
    assert p.settings.read_text() == disabled
    p.settings.write_text(original)
    other = p.command("Stop").replace(" -E -s -S -B ", " ")
    p.settings.write_text(p.settings.read_text().replace(p.command("Stop"), other))
    assert check(p.repo, context, True)[0] != "configured"


def test_checkout_name_and_detached_ref(project):
    p = project
    p.repo = p.repo.rename(p.home / "my worktree project")
    p.setup("preview")
    branch = p.git(p.market, "branch", "--show-current")
    p.git(p.market, "update-ref", "refs/remotes/origin/main", p.rev)
    p.git(p.market, "checkout", "-q", "--detach", "HEAD")
    p.git(p.market, "branch", "-D", branch)
    config = p.codex / "config.toml"
    config.write_text(config.read_text().replace(p.rev, "main"))
    p.setup("preview")
    config.write_text(config.read_text().replace('"main"', '"unknown"'))
    p.setup("preview", ok=False)


def test_unsafe_journals_and_existing_launcher(project):
    p = project
    original = p.journal
    p.apply()
    p.journal = p.storage / "active.json"
    p.settings.write_text("{}")
    p.setup("preview", ok=False)
    exposed = p.home / "open"
    exposed.mkdir()
    exposed.chmod(0o777)
    p.journal = exposed / "future/journal.json"
    p.setup("preview", ok=False)
    p.journal = original
    p.journal.parent.mkdir(mode=0o755, exist_ok=True)
    p.journal.parent.chmod(0o755)
    p.setup("preview", ok=False)
    p.journal.parent.chmod(0o700)
    p.journal.touch()
    p.journal.chmod(0o644)
    p.setup("preview", ok=False)
    p.journal.chmod(0o600)
    p.setup("preview")
    launcher = p.storage / SCRIPTS / "usage_capture.py"
    launcher.write_text("changed")
    p.setup("preview", ok=False)
    assert launcher.read_text() == "changed"


def test_storage_failure_and_exit_status(project, monkeypatch):
    p = project
    p.apply()
    result = subprocess.run([*shlex.split(p.command("Stop")), "--not-a-hook-argument"],
                            cwd=p.repo, env=p.env, text=True, capture_output=True)
    assert result.returncode == 2 and not result.stdout
    api = runpy.run_path(str(p.cache / SCRIPTS / NAME))
    before = set(p.storage.iterdir())

    def no_space(fd):
        raise OSError("no space")

    with monkeypatch.context() as patch:
        patch.setattr(os, "fsync", no_space)
        with pytest.raises(OSError, match="no space"):
            api["atomic"](p.storage / "output", b"data")
    assert set(p.storage.iterdir()) == before
    p.git(p.market, "remote", "set-url", "--add", "origin", SOURCE)
    p.setup("preview", ok=False)


def test_settings_changed_while_waiting(project, monkeypatch):
    from contextlib import contextmanager
    from types import SimpleNamespace

    p = project
    monkeypatch.setenv("HOME", str(p.home))
    monkeypatch.delenv("CODEX_HOME", raising=False)
    api = runpy.run_path(str(p.cache / SCRIPTS / NAME))
    args = SimpleNamespace(action="apply", project=p.repo, journal=p.journal, trace_root=p.traces,
                           approve=p.setup("preview")["token"], confirm_sources=True)

    @contextmanager
    def edit_settings(store):
        p.settings.write_text("{}")
        yield

    monkeypatch.setitem(api["install"].__globals__, "locked", edit_settings)
    with pytest.raises(ValueError, match="Settings changed"):
        api["install"](args)
    assert not (p.storage / "active.json").exists()
    assert not (p.storage / SCRIPTS / "usage_capture.py").exists()
