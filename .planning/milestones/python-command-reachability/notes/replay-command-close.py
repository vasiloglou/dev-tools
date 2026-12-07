"""Replay the shipped command corpus and two budget controls; print a JSON receipt."""

import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[4]
notes = Path(__file__).resolve().parent
corpus = notes / "command-corpus"
plugin = root / "plugins/dvtm/skills"
observer = plugin / "commit-checks/scripts/reach_evidence.py"
analyzer = plugin / "components/scripts/components_index.py"
engine = shutil.which("gnd")
assert engine, "use the repository-pinned GND"
engine_python = str(Path(engine).resolve().with_name("python"))
dated = dict(os.environ, GIT_AUTHOR_DATE="2026-12-07T00:00:00Z", GIT_COMMITTER_DATE="2026-12-07T00:00:00Z")
commands = []

def command_token(token, scratch):
    if token == sys.executable:
        return "$PYTHON"
    if token == engine_python:
        return "$GND_PYTHON"
    if isinstance(token, Path):
        if token.is_relative_to(root):
            return "$REPO/" + str(token.relative_to(root))
        if token.is_relative_to(scratch):
            return "../" + str(token.relative_to(scratch))
    return str(token)


def run(cwd, argv, expected):
    result = subprocess.run(argv, cwd=cwd, capture_output=True)
    if result.returncode != expected:
        raise RuntimeError(f"expected exit {expected} from {argv}: {result.stderr!r} {result.stdout[:1200]!r}")
    commands.append({"cwd": cwd.name,
                     "argv": [command_token(token, cwd.parent) for token in argv],
                     "expected_exit": expected, "exit": result.returncode})
    return json.loads(result.stdout)

with tempfile.TemporaryDirectory() as temp:
    scratch = Path(temp)
    repo = scratch / "project"
    shutil.copytree(corpus / "project", repo)
    def git(*args):
        return subprocess.check_output(["git", "-C", repo, *args], env=dated, text=True).strip()
    git("init", "-q")
    git("config", "user.name", "Console fixture")
    git("config", "user.email", "fixture@example.invalid")
    git("add", ".")
    git("commit", "-qm", "Pin adopter console fixture")
    revision = git("rev-parse", "HEAD")
    scenario = corpus / "scenarios/mixed.json"
    obs_args = [sys.executable, observer, "--observe-console", "--trusted-base", revision,
                "--revision", revision, "--scenario", scenario]
    static_args = [sys.executable, analyzer, "reach", "forward", "--revision", revision,
                   "--scenario", scenario, "--gnd-python", engine_python]
    observed = run(repo, obs_args, 0)
    analyzed = run(repo, static_args, 0)
    observed_path, analyzed_path = scratch / "observed.json", scratch / "analyzed.json"
    observed_path.write_text(json.dumps(observed))
    analyzed_path.write_text(json.dumps(analyzed))
    join_args = [sys.executable, observer, "--join-console", "--observed", observed_path, "--analyzed", analyzed_path]
    joined = run(repo, join_args, 0)
    assert [(row["observation"], row["static"]) for row in joined["targets"]] == [
        ("entered", "unresolved"), ("unseen", "possible"),
    ]
    limited_root = scratch / "limit"
    limited_root.mkdir()
    (limited_root / "app.py").write_text("def root():\n" + "    missing()\n" * 10001)
    limit = run(limited_root, [sys.executable, analyzer, "reach", "forward", "--entry", "app:root",
                                "--explain-limits", "--gnd-python", engine_python], 2)
    assert limit["code"] == "output_limit" and limit["limit"]["relation"] == "reachable_gap"
    fanout = scratch / "fanout"
    fanout.mkdir()
    (fanout / "pyproject.toml").write_text('[project.scripts]\nfan = "app:main"\n')
    leaves = "".join(f"def leaf_{i}(): pass\n" for i in range(1020))
    calls = "".join(f"        leaf_{i}()\n" for i in range(1020))
    (fanout / "app.py").write_text(
        "import sys\n" + leaves + "def selected(): pass\ndef main():\n"
        "    if sys.argv[1:2] != ['light']:\n" + calls + "    selected()\n"
    )
    preamble = [sys.executable, analyzer, "reach", "forward", "--console", "fan",
                "--explain-limits", "--gnd-python", engine_python]
    wide = run(fanout, preamble, 2)
    selected = run(fanout, preamble + ["--argv-json", '["light"]'], 0)
    assert wide["code"] == "context_limit" and wide["limit"]["contexts"] == 1000
    assert "app:selected" in {row["target"] for row in selected["results"]}
    replay = {
        "fixture_revision": revision,
        "scenario_file": str(scenario.relative_to(root)),
        "scenario_sha256": hashlib.sha256(scenario.read_bytes()).hexdigest(),
        "commands": commands,
        "observed": observed, "analyzed": analyzed, "joined": joined,
        "inference_limit": limit, "context_limit": wide, "selected": selected,
    }
    print(json.dumps(replay, indent=2, sort_keys=True))
