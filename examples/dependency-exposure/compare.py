"""Replay the bookshop's first wave in a disposable repository with the installed CLI."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


EXAMPLE = Path(__file__).resolve().parent
TOOL = EXAMPLE.parents[1] / "plugins/dvtp/skills/process-phase/scripts/phase_tool.py"
# The supervisor records the assignments independently of the preview and the comparison.
TRACKS = {
    "01-01": ("src/books/stops/policy.py",),
    "01-02": ("src/books/translate.py",),
    "01-03": ("src/books/covers.py",),
}


def replay(root, executable):
    env = dict(PATH=os.defpath, HOME=str(root.parent), LC_ALL="C", GIT_CONFIG_GLOBAL=os.devnull,
               GIT_CONFIG_NOSYSTEM="1", GIT_ALLOW_PROTOCOL="", GIT_TERMINAL_PROMPT="0")

    def git(*args, data=None):
        return subprocess.check_output(
            [executable, "--no-replace-objects", "--no-pager", "-c", "core.hooksPath=" + os.devnull,
             "-c", "core.fsmonitor=false", "-c", "user.name=Example", "-c", "user.email=demo@example.invalid",
             *args], input=data, cwd=root, env=env).decode().strip()

    def report(*options):
        out = subprocess.run(
            [sys.executable, "-I", "-S", "-B", TOOL, "--format", "json", "wave-exposure", "01", "1",
             "--harness", "codex", "--base", base, *options], cwd=root, capture_output=True,
            env=dict(env, PATH=os.path.dirname(executable) + os.pathsep + os.defpath))
        reply = json.loads(out.stdout)
        if out.returncode:
            raise ValueError(reply["error"]["message"])
        return reply["data"]

    shutil.copytree(EXAMPLE / "before", root)
    git("init", "-q", "--template=")
    route = dict(version=1, workflow="phase", delivery=dict(codex="plugin", claude="disabled"),
                 providers=dict(codex="dvtp"))
    (root / ".devtools").mkdir()
    (root / ".devtools/workflow-routing.json").write_text(json.dumps(route))
    git("add", ".planning", "src", ".devtools")
    git("commit", "-qm", "Draft plans")
    base = git("rev-parse", "HEAD")
    preview = report()
    if [p["id"] for p in preview["plans"]] != list(TRACKS):
        raise ValueError("The preview does not match the original assignments.")

    def assemble(stage, paths, label):
        # Start every track and the assembled tree at the same commit. Leave the checkout alone.
        git("read-tree", base)
        for name in paths:
            blob = git("hash-object", "-w", "--stdin", data=(EXAMPLE / stage / name).read_bytes())
            git("update-index", "--add", "--cacheinfo", "100644", blob, name)
        tip = git("commit-tree", git("write-tree"), "-p", base, "-m", stage + " " + label)
        if git("diff-tree", "--no-renames", "--name-only", "-r", base, tip).splitlines() != sorted(paths):
            raise ValueError("Unexpected track changes.")
        return tip

    for pair in preview["pairs"]:
        print(f'Preview   {pair["producer"]} -> {pair["consumer"]}')
    for stage in ("first", "repair"):
        paths = TRACKS.copy()
        if stage == "repair":
            paths["01-01"] += ("src/books/stops/offers.py",)
        tracks = {key: assemble(stage, files, key) for key, files in paths.items()}
        candidate = assemble(stage, [p for files in paths.values() for p in files], "combined")
        record = dict(version=1, input_id=preview["input_id"], attempt="bookshop-1", phase="01", wave=1,
                      base=base, stage=stage, candidate=candidate, tracks=tracks)
        raw = json.dumps(record, sort_keys=True).encode()
        pin = hashlib.sha256(raw).hexdigest()
        manifest = stage + ".json"
        (root / manifest).write_bytes(raw)
        comparison = report("--stage", stage, "--candidate", candidate, "--manifest", manifest,
                            "--manifest-sha256", pin)["comparison"]
        if comparison["coverage"] != "complete":
            raise ValueError("Incomplete comparison. Inspect the reported limitations.")
        print(f'{stage.title():8}  Tracked pairs {len(comparison["tracked"])}   Matches {len(comparison["matches"])}')
        for site in comparison["sites"]:
            print(f'  {site["name"]} at {site["target"]}:{site["definition_line"]}')
            print(f'  imported at {site["path"]}:{site["line"]}')


def main():
    search = os.pathsep.join(p for p in os.environ.get("PATH", "").split(os.pathsep) if os.path.isabs(p))
    executable = shutil.which("git", path=search)
    if not executable or not os.path.isabs(executable):
        sys.exit("Put the trusted Git directory on PATH using an absolute path.")
    with tempfile.TemporaryDirectory() as temp:
        replay(Path(temp).resolve() / "bookshop", executable)


if __name__ == "__main__":
    main()
