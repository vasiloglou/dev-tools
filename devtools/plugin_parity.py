"""Exercise the authored routing preview from a source and plugin snapshot."""

import json
import os
import runpy
import shutil
import subprocess
import tempfile
from contextlib import chdir, redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
SETUP = ROOT / "skills/workflow-routing/scripts/setup.py"
ENTRIES = {"phase": "process-roadmap-phase", "milestone": "process-milestone-phase"}
PROVIDERS = ("dvtp", "dvtm")


def _snapshot(root):
    files = {}
    for path in root.rglob("*"):
        if path.is_symlink():
            content = path.readlink()
        else:
            content = path.read_bytes() if path.is_file() else None
        files[path.relative_to(root)] = (path.lstat().st_mode, content)
    return files


def preview(provider, workflow, harness, *, both=False) -> int:
    """Check one read-only setup preview, optionally leaving two providers unbound."""
    if provider not in PROVIDERS or workflow not in ENTRIES or harness not in ("codex", "claude"):
        raise ValueError("unknown provider, workflow or harness")
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp).resolve()
        project = root / "adopter project"
        (project / ".devtools").mkdir(parents=True)
        (project / ".devtools/project.md").write_text("# Adopter policy\n")
        plugin = root / "plugin cache" / provider
        shutil.copytree(ROOT / "plugins" / provider, plugin, symlinks=True)
        enabled = [f"{name}@dvt" for name in (PROVIDERS if both else (provider,))]
        settings = project / f".{harness}"
        settings.mkdir()
        if harness == "codex":
            (settings / "config.toml").write_text("".join(
                f'[plugins."{name}"]\nenabled = true\n' for name in enabled
            ))
        else:
            (settings / "settings.json").write_text(json.dumps({"enabledPlugins": dict.fromkeys(enabled, True)}))

        args = ["preview", "--project", str(project), "--workflow", workflow,
                f"--{harness}", "plugin", f"--{harness}-plugin-root", str(plugin)]
        env = {"HOME": str(root), "PATH": os.environ.get("PATH", os.defpath), "GIT_CONFIG_NOSYSTEM": "1"}
        with patch.dict(os.environ, env, clear=True), chdir(project):
            subprocess.run(["git", "init", "-q", "--template="], check=True)
            before = _snapshot(root)
            with redirect_stdout(StringIO()) as out, redirect_stderr(StringIO()) as err:
                code = runpy.run_path(str(SETUP))["main"](args)
            assert _snapshot(root) == before, "preview changed the disposable tree"
            if both:
                assert code == 1 and "multiple enabled providers" in err.getvalue(), "expected unbound refusal"
            else:
                assert code == 0, f"preview exited {code}"
                entry = f"`{provider}:{ENTRIES[workflow]}`"
                assert any(line.startswith(f"+- {harness}:") and entry in line
                           for line in out.getvalue().splitlines()), f"missing guidance for {entry}"
            return code
