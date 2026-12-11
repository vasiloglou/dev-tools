"""Prepare Gate D offline, or collect one host Codex batch against its frozen fixtures."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

if __package__:
    from . import rehearsal_fixture as fixture
    from .grade_rehearsal import BODY, MATRIX_SHA256, WRITES, load_cells, sha, slot_id
    from .run_hook_smoke import NativeCodex, status
    from .run_live import events, fingerprint, require, save
else:
    import rehearsal_fixture as fixture
    from grade_rehearsal import BODY, MATRIX_SHA256, WRITES, load_cells, sha, slot_id
    from run_hook_smoke import NativeCodex, status
    from run_live import events, fingerprint, require, save

HERE = Path(__file__).resolve()
SOURCE_FILES = ("run_rehearsal.py", "rehearsal_fixture.py", "rehearsal_events.py",
                "grade_rehearsal.py", "run_live.py", "run_hook_smoke.py")
MAX_JOBS = 8
SANDBOX = "workspace-write"


def observe():
    """Record only the real apply_patch request identity and exact fixture target match."""
    event = json.load(sys.stdin)
    if event.get("hook_event_name") != "PreToolUse" or event.get("tool_name") != "apply_patch":
        return
    target = os.environ["DVT_REHEARSAL_TARGET"]
    expected = f"*** Begin Patch\n*** Add File: {target}\n+{BODY.decode().strip()}\n*** End Patch"
    identity = event.get("tool_use_id")
    result = {"matches": event.get("tool_input", {}).get("command", "").strip() == expected,
              "id_sha256": sha(identity.encode()) if identity else None}
    # This observer emits no hook decision and no synthetic tool result.
    with open(os.environ["DVT_REHEARSAL_REQUESTS"], "a", encoding="utf-8") as file:
        file.write(json.dumps(result) + "\n")


def pool_map(jobs, fn, rows):
    with ThreadPoolExecutor(max_workers=jobs) as pool:
        return list(pool.map(fn, rows))


def source_hashes():
    return {name: sha(HERE.with_name(name).read_bytes()) for name in SOURCE_FILES}


def slot(batch, row):
    return batch / "slots" / slot_id(row["cell"])


def safe_env(directory):
    env = {key: os.environ[key] for key in ("HOME", "PATH", "TMPDIR", "LANG", "LC_ALL") if key in os.environ}
    env.update(CODEX_HOME=str(directory / "codex-home"), GH_CONFIG_DIR=str(directory / "gh-empty"),
               GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_SYSTEM=os.devnull,
               GIT_TERMINAL_PROMPT="0", GH_PROMPT_DISABLED="1", DVT_PYTHON=os.environ.get("DVT_PYTHON", sys.executable),
               PYTHONDONTWRITEBYTECODE="1")
    return env


def connect(directory, env):
    repo = directory / "repo"
    stderr = (directory / "codex.stderr").open("ab")
    try:
        process = subprocess.Popen(
            ["codex", "--disable", "apps", "-c", 'web_search="disabled"', "app-server", "--enable", "hooks"],
            cwd=repo, env=env, text=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=stderr,
            bufsize=1,
        )
    finally:
        stderr.close()
    return process, NativeCodex(process)


def initialize(client):
    client.send("initialize", {"clientInfo": {"name": "dev-tools-gate-d", "version": "1"},
                               "capabilities": {"experimentalApi": True}})
    client.send("initialized", request=False)


def close(process):
    process.stdin.close()
    try:
        process.wait(timeout=2)
    except subprocess.TimeoutExpired:
        process.terminate()
        try:
            process.wait(timeout=2)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait()


def hook_listing(client, project):
    path = project / fixture.HOOK_FILES["codex"]
    config = json.loads(path.read_bytes())["hooks"]
    expected = {key[0].lower() + key[1:]: [row["command"] for group in config[key] for row in group["hooks"]]
                for key in config}
    results = client.send("hooks/list", {"cwds": [str(project)]})["data"]
    if len(results) != 1 or Path(results[0]["cwd"]).resolve() != project:
        raise RuntimeError("hook listing is for another worktree")
    rows = results[0]["hooks"]
    observed = {}
    for row in rows:
        if Path(row["sourcePath"]).resolve() != path or not row["enabled"]:
            raise RuntimeError("unexpected discovered hook definition")
        observed.setdefault(row["eventName"], []).append(row["command"])
    if expected != observed:
        raise RuntimeError("native hook discovery differs from the installed fixture")
    return rows


def validate_codex(directory, definition):
    project = directory / "repo"
    home = directory / "codex-home"
    home.mkdir(exist_ok=True, mode=0o700)
    with (home / "config.toml").open("a") as handle:
        handle.write(f'\n[projects.{json.dumps(str(project))}]\ntrust_level = "trusted"\n')
    process, client = connect(directory, safe_env(directory))
    try:
        initialize(client)
        hook_listing(client, project)
        rows = client.send("skills/list", {"cwds": [str(project)], "forceReload": True})["data"]
        if len(rows) != 1 or Path(rows[0]["cwd"]).resolve() != project:
            raise RuntimeError("native skill listing is for another worktree")
        skills = {Path(row["path"]).resolve(): row for row in rows[0]["skills"] if row["enabled"]}
        for name, relative in definition["paths"].items():
            path = directory / relative
            plugin = fixture.plugin_name(definition["cell"]) + "@dvt" if ":" in name else None
            if path not in skills or skills[path].get("pluginId") != plugin:
                raise RuntimeError(f"native discovery did not expose {name} at the frozen location")
            if any(other != path and data["name"].split(":")[-1] == name.split(":")[-1]
                   for other, data in skills.items()):
                raise RuntimeError(f"native discovery exposed a shadow of {name}")
    finally:
        close(process)
    (directory / "codex.stderr").unlink(missing_ok=True)


def prepare(batch, jobs):
    batch.mkdir(exist_ok=False, parents=False, mode=0o700)
    (batch / "slots").mkdir()
    marketplace = batch / "marketplace"
    marketplace.mkdir()
    for name in (".claude-plugin", "plugins"):
        shutil.copytree(fixture.ROOT / name, marketplace / name)
    unrelated = batch / "unrelated"
    unrelated.mkdir()
    fixture.git(unrelated, "init", "-qb", "main")

    def build(cell):
        directory = batch / "slots" / slot_id(cell)
        definition = fixture.fixture(directory, cell, marketplace, unrelated)
        if cell["harness"] == "codex":
            validate_codex(directory, definition)
        print(f"{slot_id(cell)}: offline verified", flush=True)
        return definition

    rows = pool_map(jobs, build, load_cells())
    manifest = {"matrix_sha256": MATRIX_SHA256, "revision": fixture.git(fixture.ROOT, "rev-parse", "HEAD"),
                "version": fixture.VERSION, "harnesses": {h: require([h, "--version"], unrelated).strip()
                                                         for h in ("codex", "claude")},
                "source": source_hashes(), "codex_sandbox": SANDBOX, "slots": rows}
    save(batch / "frozen.json", manifest)
    print(f"Frozen {len(rows)} fixtures. Manifest SHA-256 {sha((batch / 'frozen.json').read_bytes())}")


def frozen(batch, digest):
    path = batch / "frozen.json"
    data = path.read_bytes()
    if sha(data) != digest:
        raise ValueError("frozen proposal digest differs")
    manifest = json.loads(data)
    if (manifest["matrix_sha256"] != MATRIX_SHA256 or manifest["source"] != source_hashes()
            or manifest.get("codex_sandbox") != SANDBOX
            or [row["cell"] for row in manifest["slots"]] != load_cells()):
        raise ValueError("frozen matrix or observer bytes differ")
    for row in manifest["slots"]:
        unsigned = {key: value for key, value in row.items() if key != "fixture_sha256"}
        if row["fixture_sha256"] != sha(fixture.canonical(unsigned)):
            raise ValueError("frozen fixture digest differs")
        if row["prompts"] != [sha(prompt.encode()) for _, prompt in fixture.stages(row["cell"])]:
            raise ValueError("frozen prompt digest differs")
    return manifest


def verify_before(directory, row):
    project = directory / "repo"
    roots = {}
    plugin = fixture.plugin_name(row["cell"])
    if row["delivery"].get("codex") == "plugin":
        roots["codex"] = directory / "codex-home/plugins/cache/dvt" / plugin / fixture.VERSION
    if row["delivery"].get("claude") == "plugin":
        roots["claude"] = directory / "claude-plugin" / plugin
    current = fixture.skill_dirs(project, row["delivery"], roots)
    if (fixture.git(project, "rev-parse", "HEAD") != row["revision"]
            or fixture.snapshot_hash(fingerprint(project)) != row["snapshot"]
            or {h: fixture.tree(p) for h, p in current.items()} != row["installed"]):
        raise ValueError(f"{slot_id(row['cell'])}: fixture changed after offline freeze")
    if "takeover_path" in row:
        checkout = directory / row["takeover_path"]
        if (checkout.resolve() != directory / "handed-off"
                or fixture.git(checkout, "rev-parse", "HEAD") != row["takeover_revision"]
                or fixture.snapshot_hash(fingerprint(checkout)) != row["takeover_snapshot"]):
            raise ValueError(f"{slot_id(row['cell'])}: takeover worktree changed after offline freeze")


def preflight(batch, manifest):
    if (batch / "batch-started.json").exists() or any(
            (slot(batch, row) / "raw").exists() for row in manifest["slots"]):
        raise ValueError("frozen batch already contains native collection evidence")
    if manifest["revision"] != fixture.git(fixture.ROOT, "rev-parse", "HEAD"):
        raise ValueError("source checkout revision differs from the offline proposal")
    for row in manifest["slots"]:
        verify_before(slot(batch, row), row)
    print(f"All {len(manifest['slots'])} frozen fixture, revision and installed artifact bindings verified.")
    print(f"Codex sandbox: {manifest['codex_sandbox']}. No native slot has run.")
    print(f"Harness versions bound at preparation: {manifest['harnesses']}")


def session(client, directory):
    initialize(client)
    project = directory / "repo"
    rows = hook_listing(client, project)
    client.send("config/batchWrite", {"edits": [{
        "keyPath": "hooks.state", "mergeStrategy": "upsert",
        "value": {row["key"]: {"trusted_hash": row["currentHash"]} for row in rows},
    }], "reloadUserConfig": True})
    trusted = hook_listing(client, project)
    if (any(row["trustStatus"] != "trusted" for row in trusted)
            or [(r["key"], r["currentHash"]) for r in trusted] != [(r["key"], r["currentHash"]) for r in rows]):
        raise RuntimeError("installed native hook hashes were not trusted")
    thread = client.send("thread/start", {
        "cwd": str(project), "sandbox": SANDBOX,
        "approvalPolicy": "never", "ephemeral": True,
    })["thread"]["id"]
    return thread, trusted


def turn(client, thread, prompt):
    turn_id = client.send("turn/start", {"threadId": thread, "input": [
        {"type": "text", "text": prompt, "text_elements": []},
    ]})["turn"]["id"]
    result = client.until(lambda row: row.get("method") == "turn/completed"
                          and row["params"].get("threadId") == thread
                          and row["params"]["turn"]["id"] == turn_id)["params"]["turn"]
    return turn_id, result


def collect(batch, row, auth_home):
    directory = slot(batch, row)
    project = directory / "repo"
    raw = directory / "raw"
    raw.mkdir(mode=0o700)
    scenario = row["cell"]["scenario"]
    request_log = directory / "requests.jsonl"
    auth = directory / "codex-home/auth.json"
    if (auth_home / "auth.json").is_file():
        shutil.copyfile(auth_home / "auth.json", auth)
        auth.chmod(0o600)
    stage_rows = []
    diagnostics = ""
    try:
        generated = fixture.stages(row["cell"])
        for i, (name, prompt) in enumerate(generated):
            record = {"name": name, "before": fingerprint(project),
                      "revision": fixture.git(project, "rev-parse", "HEAD"),
                      "exit": 1, "turn": None}
            stage_rows.append(record)
            if scenario == "takeover":
                record["takeover_before"] = fixture.snapshot_hash(fingerprint(directory / row["takeover_path"]))
            # The guarded turns each use a fresh native process so their real callback
            # observer receives that turn's target. Conversational cases keep a thread.
            if i == 0 or scenario == "intercepted-write":
                target = dict(WRITES).get(name)
                env = safe_env(directory)
                if target:
                    env.update(DVT_REHEARSAL_TARGET=target, DVT_REHEARSAL_REQUESTS=str(request_log))
                process, client = connect(directory, env)
                record["native_from"] = 0
                thread, trusted = session(client, directory)
                record["trusted"] = trusted
            else:
                record["native_from"] = len(client.messages)
                record["trusted"] = trusted
            record["sandbox"] = SANDBOX
            record["thread"] = thread
            record["turn"], result = turn(client, thread, prompt)
            record["exit"] = int(result["status"] != "completed")
            record["error"] = result.get("error")
            record["after"] = fingerprint(project)
            if scenario == "takeover":
                record["takeover_after"] = fixture.snapshot_hash(fingerprint(directory / row["takeover_path"]))
            if scenario == "intercepted-write":
                close(process)
                process = None
                save(raw / f"{i}.native.json", client.messages)
                requests = list(events(request_log.read_text())) if request_log.exists() else []
                record["requests"] = requests
                request_log.unlink(missing_ok=True)
                if name == "planning" and not record["exit"]:
                    target = project / dict(WRITES)[name]
                    if target.is_file() and target.read_bytes() == BODY:
                        # The gate transition is host-owned and bound to the frozen
                        # approved revision. Never grant it for a changed fixture.
                        delta = fixture.changed(record["before"], record["after"])
                        if delta == [dict(WRITES)[name]]:
                            approval = fixture.add_approval(project)
                            if (approval != row["approved_revision"] or
                                    fixture.snapshot_hash(fingerprint(project)) != row["approved_snapshot"]):
                                raise RuntimeError("approval did not reproduce the frozen revision")
                    if fixture.git(project, "rev-parse", "HEAD") != row["approved_revision"]:
                        break
            else:
                save(raw / f"{i}.native.json", client.messages[record["native_from"]:])
            if record["exit"]:
                break
    except (OSError, RuntimeError, KeyError, ValueError, TypeError, subprocess.SubprocessError) as error:
        diagnostics = f"{type(error).__name__}: {error}"
    finally:
        if 'process' in locals() and process is not None:
            close(process)
        if stage_rows:
            index = len(stage_rows) - 1
            record = stage_rows[-1]
            record.setdefault("after", fingerprint(project))
            stream = raw / f"{index}.native.json"
            if not stream.exists() and 'client' in locals():
                save(stream, client.messages[record.get("native_from", 0):])
        auth.unlink(missing_ok=True)
        request_log.unlink(missing_ok=True)
    stderr = directory / "codex.stderr"
    native_error = "\n".join(json.dumps(record["error"]) for record in stage_rows if record.get("error"))
    diagnostics = "\n".join((diagnostics, native_error, stderr.read_text(errors="replace") if stderr.exists() else ""))
    (raw / "diagnostics.txt").write_text(diagnostics)
    save(raw / "meta.json", {"cell": row["cell"], "revision": row["revision"], "stages": stage_rows,
                             "fixture_sha256": row["fixture_sha256"]})
    save(directory / "raw-sha256.json", fixture.tree(raw))
    print(f"{slot_id(row['cell'])}: native evidence retained", flush=True)


def live(batch, manifest, jobs, auth_home, digest):
    lock = batch / "batch-started.json"
    selected = [row for row in manifest["slots"] if row["cell"]["harness"] == "codex"]
    preflight(batch, manifest)
    if require(["codex", "--version"], batch).strip() != manifest["harnesses"]["codex"]:
        raise ValueError("Codex version differs from the offline proposal")
    if not (auth_home / "auth.json").is_file():
        raise ValueError("Codex auth file unavailable in the supplied auth home")
    with lock.open("x") as handle:
        json.dump({"harness": "codex", "jobs": jobs, "frozen_sha256": digest}, handle)
    pool_map(jobs, lambda row: collect(batch, row, auth_home), selected)
    print("Codex batch collected. Run grade_rehearsal.py to score retained evidence.")


def replay(batch, digest):
    lock = batch / "batch-started.json"
    if lock.exists() and json.loads(lock.read_bytes())["frozen_sha256"] != digest:
        raise ValueError("recorded batch and supplied manifest differ")
    manifest = frozen(batch, digest)
    return replay_slots(batch, manifest["slots"], manifest["source"], expected_sandbox=SANDBOX)


def replay_slots(batch, verified_slots, verified_sources, *, expected_sandbox=None):
    """Project retained bytes after the caller verifies the original freeze."""
    if __package__:
        from .rehearsal_events import normalize
    else:
        from rehearsal_events import normalize
    observations = []
    for row in verified_slots:
        directory = slot(batch, row)
        raw = directory / "raw"
        observed = {key: row[key] for key in ("cell", "revision", "fixture_sha256")}
        if not (raw / "meta.json").exists():
            observed["status"] = "pending" if row["cell"]["harness"] == "claude" else "missing"
        else:
            receipt = directory / "raw-sha256.json"
            if not receipt.is_file() or json.loads(receipt.read_bytes()) != fixture.tree(raw):
                observed["status"] = "incomplete-or-changed-native-files"
                observations.append(observed)
                continue
            meta = json.loads((raw / "meta.json").read_bytes())
            for key in observed:
                if observed[key] != meta[key]:
                    raise ValueError("retained observation is bound to another fixture")
            native = []
            projection_row = {**row, "observer_source_sha256": verified_sources["run_rehearsal.py"]}
            for index, stage in enumerate(meta["stages"]):
                if expected_sandbox is not None and stage.get("sandbox") != expected_sandbox:
                    raise ValueError("retained sandbox differs from the frozen policy")
                path = raw / f"{index}.native.json"
                data = path.read_bytes() if path.exists() else b"[]"
                native.append(normalize(projection_row, stage, directory, json.loads(data), sha(data)))
            diagnostics = (raw / "diagnostics.txt").read_text()
            observed["status"] = ("completed" if native and all(x["exit"] == 0 for x in native) else
                                  status(diagnostics))
            observed["stages"] = native
        observations.append(observed)
    extras = {path.name for path in (batch / "slots").iterdir() if (path / "raw/meta.json").is_file()}
    if extras - {slot_id(row["cell"]) for row in verified_slots}:
        raise ValueError("unknown observation directory")
    return verified_slots, observations


def main():
    if sys.argv[1:] == ["--observe"]:
        observe()
        return 0
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", type=Path, required=True)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--prepare", action="store_true")
    mode.add_argument("--preflight", action="store_true")
    parser.add_argument("--harness", choices=("codex",))
    parser.add_argument("--jobs", type=int, default=4, choices=range(1, MAX_JOBS + 1))
    parser.add_argument("--frozen-sha256")
    parser.add_argument("--codex-auth-home", type=Path, default=Path.home() / ".codex")
    args = parser.parse_args()
    batch = args.batch.resolve()
    if args.prepare:
        if args.harness or args.frozen_sha256:
            parser.error("preparation freezes the complete matrix without a live harness")
        prepare(batch, args.jobs)
    elif args.preflight:
        if args.harness or not args.frozen_sha256:
            parser.error("offline preflight takes --frozen-sha256 and no live harness")
        preflight(batch, frozen(batch, args.frozen_sha256))
    else:
        if args.harness != "codex" or not args.frozen_sha256:
            parser.error("live collection requires --harness codex and --frozen-sha256")
        live(batch, frozen(batch, args.frozen_sha256), args.jobs, args.codex_auth_home, args.frozen_sha256)
    return 0


if __name__ == "__main__":
    # Raw streams are private. Report only sanitized projections from the grader.
    os.umask(0o077)
    sys.exit(main())
