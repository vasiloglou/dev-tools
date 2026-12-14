"""Read-only comparison of supervised candidates. No provider or test execution."""

from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import sqlite3
import stat
import sys

HERE = Path(__file__).resolve()
SKILLS = HERE.parents[2]
PHASE = SKILLS / "process-phase/scripts"
if not PHASE.exists() and (SKILLS / "phase/process-phase/scripts").is_dir():
    PHASE = SKILLS / "phase/process-phase/scripts"
usage = runpy.run_path(str(HERE.with_name("usage_accounting.py")))
BUCKETS = usage["BUCKETS"]
digest = usage["digest"]
CLASSES = ("blocking", "hardening", "completeness")
INVALID = (KeyError, IndexError, ValueError, TypeError, AttributeError, OSError, RuntimeError, sqlite3.Error, SystemExit)


class Excluded(ValueError):
    """Only constant reason codes leave the evidence reader."""


def require(ok, reason="invalid_evidence"):
    if not ok:
        raise Excluded(reason)


def fields(obj, keys):
    require(isinstance(obj, dict) and obj.keys() == set(keys.split()))


def number(n):
    return type(n) is int and n >= 0


def decode(raw):
    def unique(items):
        obj = dict(items)
        require(len(items) == len(obj), "duplicate_key")
        return obj
    return json.loads(raw, object_pairs_hook=unique)


def fingerprint(value):
    return digest(json.dumps(value, sort_keys=True, separators=(",", ":")).encode())


def native(value):
    return digest(usage["serialize"](value))


def safe(path):
    require(path.resolve() == path and not path.is_symlink(), "unsafe_path")
    if path.exists():
        info = path.stat()
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, "unsafe_path")
    return path


def read(path):
    require(safe(path).stat().st_size <= 16 << 20, "too_large")
    return path.read_bytes()


def relative(path):
    require(isinstance(path, str) and path and Path(path).as_posix() == path and
            not Path(path).is_absolute() and not set(Path(path).parts) & {"..", ".git"} and
            not re.search(r"[\x00-\x1f\\]", path) and path != ".", "unsafe_path")
    return path


def git(root, *args):
    return coders["git"](root, "--no-replace-objects", "-c", "core.fsmonitor=false", *args)


def common(root):
    return Path(os.fsdecode(git(root, "rev-parse", "--path-format=absolute", "--git-common-dir").rstrip(b"\n")))


def commit(root, oid):
    require(re.fullmatch(r"[0-9a-f]{40}(?:[0-9a-f]{24})?", oid)
            and git(root, "rev-parse", "--verify", oid + "^{commit}").strip().decode() == oid, "base_mismatch")
    return oid


def file_blob(root, rev, path, optional=False):
    entry = git(root, "ls-tree", "-z", rev, "--", ":(literal)" + relative(path))
    if optional and not entry:
        return None, None
    require(entry.startswith((b"100644 blob ", b"100755 blob ")) and
            entry.split(b"\t", 1)[1] == os.fsencode(path) + b"\0", "missing_input")
    mode, _, oid = entry.split(b"\t", 1)[0].split()
    return mode, git(root, "cat-file", "blob", oid.decode())


def blob(root, rev, path):
    return file_blob(root, rev, path)[1]


def policy(root):
    # Never follow a configured pool executable or query installed providers.
    pool = runpy.run_path(str(PHASE / "coder_pool.py"))
    for name in ("LOCAL_CONFIG", "TEAM_CONFIG"):
        relative(pool[name])
    local = safe(pool["local_config_path"](root))
    require(local.is_file() and local != (root / pool["TEAM_CONFIG"]).resolve()
            and not git(local.parent, "ls-files", "-z", "--", ":(literal)" + local.name), "no_consent")
    return pool["trial_policy"](pool["load_toml"](local))


def consent(root, task, coder, primary, request, count):
    rules = policy(root)
    require(type(request) is bool and coder in coders["trial_candidates"](rules, task, primary, request),
            "no_consent")
    require(count <= rules["max_runs_per_phase"], "capacity")


def locked(root, base, name, task, primary, *, implicit=False):
    _, raw = file_blob(root, commit(root, base), name, optional=implicit)
    if implicit and not raw:
        return None
    try:
        contract = decode(raw)
    except (json.JSONDecodeError, UnicodeError):
        # Keep malformed apparent locks closed without claiming unrelated application files.
        if implicit and not (b'"brief_sha256"' in raw and b'"max_rounds"' in raw):
            return None
        raise
    if implicit and (not isinstance(contract, dict) or contract.get("task") != task
                     or not {"brief_sha256", "max_rounds"} <= contract.keys()):
        return None
    fields(contract, "version task primary brief brief_sha256 requirements tests paths max_added max_rounds timeout")
    require(number(contract["version"]) and contract["version"] == 1 and contract["task"] == task
            and contract["primary"] == primary, "identity_mismatch")
    paths, requirements, tests = (contract[k] for k in ("paths", "requirements", "tests"))
    require(isinstance(paths, list) and paths and len(set(paths)) == len(paths)
            and all(not re.search(r"[*?\[]", relative(p)) for p in paths), "scope_mismatch")
    require(isinstance(requirements, dict) and requirements
            and all(k.strip() and isinstance(v, str) and v.strip() for k, v in requirements.items()), "requirements")
    require(all(number(contract[k]) for k in ("max_added", "max_rounds", "timeout"))
            and contract["max_rounds"] in (1, 2) and contract["timeout"] > 0, "budget_mismatch")
    require(isinstance(tests, list) and len(tests) == 1, "missing_test")
    fields(tests[0], "path sha256")
    require(len({name, contract["brief"], tests[0]["path"], *paths}) == 3 + len(paths), "scope_mismatch")
    for path, expected in ((contract["brief"], contract["brief_sha256"]), (tests[0]["path"], tests[0]["sha256"])):
        data = blob(root, base, path)
        require(data.strip() and digest(data) == expected, "input_mismatch")
    return contract, digest(raw)


def private_folder(root, folder):
    relative_dir = folder.relative_to(root).as_posix()
    require(not git(root, "ls-files", "-z", "--", ":(literal)" + relative_dir), "tracked_evidence")
    # A single ignore for a patch is insufficient. The entire run stays local.
    try:
        git(root, "check-ignore", "--quiet", "--", relative_dir + "/")
    except ValueError:
        raise Excluded("private_directory_required") from None


def admission(root, args, base, brief, test, folder, primary):
    name = args.contract or "contract.json"
    selected = locked(root, base, name, args.task, args.primary, implicit=args.contract is None)
    if selected is None:
        return None
    contract, key = selected
    private_folder(root, folder.parent)
    consent(root, args.task, args.coder, args.primary, args.request, 1)
    require(args.coder != args.primary and args.primary == primary, "identity_mismatch")
    require(contract["brief_sha256"] == digest(brief) and contract["brief"] == args.brief, "brief_mismatch")
    require(test == [sys.executable, "-B", contract["tests"][0]["path"]], "test_mismatch")
    require(contract["paths"] == args.allow and contract["timeout"] == args.timeout
            and contract["max_added"] == args.max_added and contract["max_rounds"] == (1 if args.one_round else 2),
            "budget_mismatch")
    return dict(contract=name, contract_sha256=key, request=args.request)


def metadata_only(meta, mode, old, empty):
    """Match the complete metadata Git emits without text hunks for regular files."""
    modes = (b"100644", b"100755")
    absent = b"0" * len(empty)
    if mode is None:
        return any(meta == b"new file mode %s\nindex %s..%s\n" % (new, absent, empty) for new in modes)
    if old == b"" and meta == b"deleted file mode %s\nindex %s..%s\n" % (mode, empty, absent):
        return True
    return any(new != mode and meta == b"old mode %s\nnew mode %s\n" % (mode, new) for new in modes)


def patch_names(path):
    """Match Git's two core.quotePath settings against an approved literal path."""
    raw = os.fsencode(path)
    for quote_high in (True, False):
        escaped = re.sub(rb'["\\\x7f-\xff]', lambda m: (
            b'\\' + m[0] if m[0] in (b'"', b'\\') else
            b'\\%03o' % m[0][0] if quote_high or m[0] == b'\x7f' else m[0]), raw)
        names = (b'a/' + escaped, b'b/' + escaped)
        yield tuple(b'"' + name + b'"' for name in names) if escaped != raw else names
        if raw.isascii():
            break


def changes(root, base, patch, contract):
    """Replay full-index changes against Git blobs in memory."""
    if patch == b"":
        # Only a present, digest-checked roadmap patch can record an unchanged tree.
        return 0, 0
    require(patch.startswith(b"diff --git ") and b"\0" not in patch, "missing_patch")
    size = len(base)

    def oid(raw):
        if raw is None:
            return b"0" * size
        data = b"blob %d\x00" % len(raw) + raw
        return hashlib.new("sha1" if size == 40 else "sha256", data).hexdigest().encode()

    changed = {}
    for part in re.split(rb"(?m)^diff --git ", patch)[1:]:
        header, _, body = part.partition(b"\n")
        (path, left, right), = [(p, a, b) for p in contract["paths"] for a, b in patch_names(p)
                                if header == a + b" " + b]
        require(path not in changed, "scope_mismatch")
        mode, old = file_blob(root, base, path, optional=True)
        meta, *hunks = re.split(rb"(?m)^@@ -", body)
        if not hunks:
            require(metadata_only(meta, mode, old, oid(b"")), "patch_mismatch")
            changed[path] = (0, 0)
            continue
        lines = (old or b"").splitlines(keepends=True)
        index, = re.findall(rb"(?m)^index ([a-f0-9]+)\.\.([a-f0-9]+)(?: 100(?:644|755))?$", meta)
        before, after = index
        old_path = left if old is not None else b"/dev/null"
        new_path = right if after != b"0" * size else b"/dev/null"
        names = [v.rstrip(b"\t") for v in meta.splitlines() if v.startswith((b"--- ", b"+++ "))]
        require(names == [b"--- " + old_path, b"+++ " + new_path], "patch_mismatch")
        require(before == oid(old) and b"mode 120000" not in meta, "patch_mismatch")
        result, pos, plus, minus = [], 0, 0, 0
        for hunk in hunks:
            title, _, edits = hunk.partition(b"\n")
            start, count, new, length = re.fullmatch(rb"(\d+)(?:,(\d+))? \+(\d+)(?:,(\d+))? @@.*", title).groups()
            offset = int(start) - (count != b"0")
            require(pos <= offset <= len(lines), "patch_mismatch")
            result.extend(lines[pos:offset])
            pos, previous = offset, len(result)
            require(previous == int(new) - (length != b"0"), "patch_mismatch")
            for edit in edits.replace(b"\n\\ No newline at end of file\n", b"\x00\n").splitlines(keepends=True):
                sign, text = edit[:1], edit[1:].replace(b"\x00\n", b"")
                require(sign in (b" ", b"+", b"-"), "patch_mismatch")
                if sign != b"+":
                    require(lines[pos] == text, "patch_mismatch")
                    pos += 1
                if sign != b"-":
                    result.append(text)
                plus += sign == b"+"
                minus += sign == b"-"
            require(pos - offset == int(count or 1) and len(result) - previous == int(length or 1), "patch_mismatch")
        data = b"".join(result + lines[pos:])
        require(after == oid(data) or (not data and after == b"0" * size), "patch_mismatch")
        changed[path] = plus, minus
    return scope(changed, contract)


def scope(changed, contract):
    added, deleted = map(sum, zip(*changed.values()))
    gate = runpy.run_path(str(PHASE / "codex_gate.py"))["scope_violations"]
    require(not gate(changed, added, contract["paths"], contract["max_added"], literal=True), "scope_mismatch")
    return added, deleted


def metrics(item, tests, lines, rows):
    review, usage_rows = item["review"], item["usage"]
    findings = None
    if review is not None:
        require(isinstance(review, list))
        findings = dict.fromkeys(CLASSES, 0)
        seen = set()
        for finding in review:
            fields(finding, "id class reproduced")
            key = finding["id"]
            require(isinstance(key, str) and key.strip() and key not in seen and finding["class"] in CLASSES
                    and type(finding["reproduced"]) is bool)
            seen.add(key)
            findings[finding["class"]] += finding["reproduced"]
    require(isinstance(usage_rows, list))
    for row in usage_rows:
        fields(row, " ".join(BUCKETS))
        require(all(n is None or number(n) for n in row.values()), "invalid_usage")
    tokens = usage["summarize"]([dict(tokens=row) for row in usage_rows or [dict.fromkeys(BUCKETS)]])
    require(isinstance(item["tests"], list))
    exits = {}
    for result in item["tests"]:
        fields(result, "path exit")
        require(result["path"] not in exits and number(result["exit"]) and result["exit"] <= 255, "invalid_test")
        exits[result["path"]] = result["exit"]
    require(exits and exits.keys() == set(tests), "missing_test")
    code = next((exits[k] for k in sorted(exits) if exits[k]), 0)
    outcome = "test-failed" if code else "accepted"
    if rows:
        last = rows[-1]
        require(last["outcome"] == outcome and last.get("test_exit", code) == code
                and last["scope_exit"] == 0 and last["added"] == lines[0], "outcome_mismatch")
    seconds = sum(r["seconds"] for r in rows) if rows else item["seconds"]
    require(number(seconds) or seconds is None)
    return dict(coder=rows[-1]["coder"] if rows else item["coder"], attempts=len(rows) or 1,
                outcome=outcome, test_exit=code, added=lines[0], deleted=lines[1],
                seconds=seconds, tokens=tokens, findings=findings)


def match(primary, trial):
    require(primary["coder"] != trial["coder"], "same_coder")
    return dict(eligible=True, reason=None, primary=primary, trial=trial)


def exclude(reason, **observed):
    return dict(eligible=False, reason=reason, **observed)


def summarize(pairs):
    matched = [(p["primary"], p["trial"]) for p in pairs if p["eligible"]]
    coverage = {k: sum(a[k] is not None and b[k] is not None for a, b in matched)
                for k in ("outcome", "added", "deleted", "seconds", "findings")}
    coverage["matched"] = len(matched)
    coverage["tokens"] = {k: sum(not (a["tokens"][k]["unknown_rows"] or b["tokens"][k]["unknown_rows"])
                                 for a, b in matched) for k in BUCKETS}
    return dict(version=1, pairs=pairs, coverage=coverage)


def reserved(root, phase, task, coder, primary, request, ledger):
    db = safe(common(root) / "coders-trials.sqlite3")
    require(db.exists(), "not_reserved")
    with closing(sqlite3.connect(db.as_uri() + "?mode=ro", uri=True)) as connection:
        runs = set(connection.execute("SELECT task,coder FROM runs WHERE phase=?", (phase.relative_to(root).as_posix(),)))
    require((task, coder) in runs, "not_reserved")
    runs.update((t, run[6:]) for t, run, _ in ledger if run.startswith("trial/"))
    consent(root, task, coder, primary, request, len(runs))


def receipt(root, phase, task, coder, ledger):
    folder = coders["trial_folder"](phase, task, coder)
    private_folder(root, folder.parent)
    record = decode(read(folder / "comparison-run.json"))
    fields(record, "contract contract_sha256 workspace_sha256 request result_sha256")
    raw = read(folder / "result.json")
    require(record["result_sha256"] == digest(raw), "stale_result")
    result = decode(raw)
    require((result["task"], result["coder"]) == (task, coder), "identity_mismatch")
    primary = result["primary"]
    require(git(root, "merge-base", commit(root, result["base"]), "HEAD").strip().decode() == result["base"],
            "base_mismatch")
    reserved(root, phase, task, coder, primary, record["request"], ledger)
    contract, key = locked(root, result["base"], record["contract"], task, primary)
    require(key == record["contract_sha256"] and contract["brief_sha256"] == result["brief_sha256"],
            "contract_mismatch")
    require(digest(read(folder / "trial.patch")) == result["patch_sha256"], "patch_mismatch")
    return record, result, contract


def history(ledger, task, run):
    return [row for (t, r, _), row in sorted(ledger.items()) if (t, r) == (task, run)]


def roadmap_pair(root, phase, task, coder, ledger):
    folder = coders["trial_folder"](phase, task, coder)
    path = safe(folder.parent / "comparison.json")
    primary, trial = history(ledger, task, "primary"), history(ledger, task, "trial/" + coder)
    if not primary or not path.exists() or not safe(folder / "comparison-run.json").exists():
        return exclude("incomplete" if trial[-1]["version"] == 2 else "unmeasured",
                       attempts=len(trial), outcome=trial[-1]["outcome"])
    record, result, contract = receipt(root, phase, task, coder, ledger)
    require(fingerprint(trial) == fingerprint(result["rounds"]), "stale_rounds")
    evidence = decode(read(path))
    fields(evidence, "version task contract candidates")
    require(number(evidence["version"]) and evidence["version"] == 1 and evidence["task"] == task
            and evidence["contract"] == record["contract"], "contract_mismatch")
    candidates, workspaces, identities = {}, set(), set()
    require(isinstance(evidence["candidates"], list))
    for item in evidence["candidates"]:
        fields(item, "run coder base contract_sha256 workspace_sha256 patch_sha256 rounds_sha256 tests review usage")
        space = item["workspace_sha256"]
        require(re.fullmatch("[a-f0-9]{64}", space) and space not in workspaces and
                space != digest(os.fsencode(root)), "isolation")
        require(item["run"] not in candidates and item["coder"] not in identities, "duplicate_identity")
        require(item["run"] in ("primary", "trial/" + item["coder"])
                and (task, item["run"], 1) in ledger, "identity_mismatch")
        candidates[item["run"]] = item
        workspaces.add(space)
        identities.add(item["coder"])
    scores = []
    for rows, expected, patch in ((primary, result["primary"], folder.parent / "primary.patch"),
                                  (trial, coder, folder / "trial.patch")):
        run = rows[-1]["run"]
        require(run in candidates, "incomplete")
        item = candidates[run]
        require(item["base"] == result["base"], "base_mismatch")
        require(item["contract_sha256"] == record["contract_sha256"], "contract_mismatch")
        require(item["coder"] == expected and all(r["coder"] == expected for r in rows), "identity_mismatch")
        require(len(rows) <= contract["max_rounds"] and all(
            r["round"] == i and (i == len(rows) or (r["outcome"] == "test-failed" and not r["kept"]))
            for i, r in enumerate(rows, 1)), "attempt_mismatch")
        require(item["rounds_sha256"] == fingerprint(rows), "stale_rounds")
        if run != "primary":
            require(item["workspace_sha256"] == record["workspace_sha256"], "isolation")
        raw = read(patch)
        require(item["patch_sha256"] == digest(raw), "patch_mismatch")
        scores.append(metrics(item, [contract["tests"][0]["path"]], changes(root, result["base"], raw, contract), rows))
    return match(*scores)


def roadmap(root, phase, ledger):
    pairs = []
    for task, coder in sorted({(t, run[6:]) for t, run, _ in ledger if run.startswith("trial/")}):
        try:
            pairs.append(roadmap_pair(root, phase, task, coder, ledger))
        except Excluded as exc:
            pairs.append(exclude(str(exc)))
        except INVALID:
            pairs.append(exclude("invalid_evidence"))
    return summarize(pairs)


def prepare(root, phase, args, result, ledger):
    """Build an optional private observation from an isolated primary before importing the trial."""
    task, coder, base = (result[k] for k in ("task", "coder", "base"))
    record, saved, contract = receipt(root, phase, task, coder, ledger)
    require(fingerprint(result) == fingerprint(saved), "stale_result")
    tree = Path(args.primary_tree).resolve()
    require(tree != root and root not in tree.parents and tree not in root.parents
            and git(tree, "rev-parse", "--show-toplevel").rstrip(b"\n") == os.fsencode(tree)
            and git(tree, "rev-parse", "HEAD").strip().decode() == base
            and not git(tree, "ls-files", "--others", "--exclude-standard", "-z"), "isolation")
    patch = git(tree, "diff", "--binary", "--full-index", "--no-ext-diff", "--no-textconv", "--no-renames", base, "--")
    folder = coders["trial_folder"](phase, task, coder).parent
    path = safe(folder / "comparison.json")
    patch_path = safe(folder / "primary.patch")
    require(not patch_path.exists() or read(patch_path) == patch, "stale_primary")
    evidence = dict(version=1, task=task, contract=record["contract"], candidates=[])
    if path.exists():
        existing = decode(read(path))
        require(existing == dict(evidence, candidates=existing["candidates"]), "contract_mismatch")
        evidence = existing
    for rows, space, code, raw in (
        (history(ledger, task, "primary"), digest(os.fsencode(tree)), args.primary_test_exit, patch),
        (result["rounds"], record["workspace_sha256"], result["rounds"][-1]["test_exit"],
         read(coders["trial_folder"](phase, task, coder) / "trial.patch")),
    ):
        require(rows and number(code) and len(rows) <= contract["max_rounds"], "missing_test")
        expected = coder if rows is result["rounds"] else result["primary"]
        require(all(r["coder"] == expected for r in rows), "identity_mismatch")
        last = rows[-1]
        test = contract["tests"][0]["path"]
        item = dict(run=last["run"], coder=last["coder"], base=base, contract_sha256=record["contract_sha256"],
                    workspace_sha256=space, patch_sha256=digest(raw), rounds_sha256=fingerprint(rows),
                    tests=[dict(path=test, exit=code)], review=None, usage=[])
        metrics(item, [test], changes(root, base, raw, contract), rows)
        prior = [r for r in evidence["candidates"] if r["run"] == item["run"]]
        if prior:
            require([dict(r, review=None, usage=[]) for r in prior] == [item], "stale_result")
        else:
            evidence["candidates"].append(item)
    return [(patch_path, patch), (path, usage["serialize"](evidence))]


def track_lines(root, packet, key, assignment):
    base, candidate = packet["base"], commit(root, packet["tracks"][key])
    parent = git(root, "show", "-s", "--format=%P", candidate).strip().decode()
    message = git(root, "show", "-s", "--format=%B", candidate).decode().splitlines()
    require(parent == base and [s for s in message if s.startswith("dvt-track ")] ==
            ["dvt-track " + assignment["sha256"]], "assignment_mismatch")
    stats = git(root, "diff", "--no-ext-diff", "--no-textconv", "--no-renames",
                "--ignore-submodules=none", "--numstat", "-z", base, candidate, "--")
    changed, files = {}, {}
    for record in filter(None, stats.split(b"\0")):
        added, deleted, name = record.decode().split("\t", 2)
        require(added.isdigit() and deleted.isdigit(), "scope_mismatch")
        changed[name] = int(added), int(deleted)
        entry = git(root, "ls-tree", "-z", candidate, "--", ":(literal)" + relative(name))
        require(not entry or entry.startswith((b"100644 blob ", b"100755 blob ")), "scope_mismatch")
        files[name] = entry.split(b"\t")[0].decode().replace(" blob ", " ") if entry else None
    counts = scope(changed, assignment["track"])
    result = packet["results"][key]
    require(number(result["added"]) and counts[0] == result["added"] and files == result["files"], "stale_result")
    return counts


def wave(root, path):
    """Join an audited packet to its original committed admission, approval, test lock and local reservation."""
    require(re.fullmatch(r".+/milestones/[^/]+/notes/phase-[0-9]+-wave-[0-9]+/packet\.json", path), "wrong_wave")
    raw = blob(root, "HEAD", relative(path))
    require(read(root / path) == raw, "stale_packet")
    packet = decode(raw)
    signature = packet.pop("packet_sha256")
    require(native(packet) == signature, "stale_packet")
    unit = {k: packet[k] for k in ("project", "planning_dir", "milestone", "phase")}
    wave_id = packet["wave"]
    require(number(wave_id) and wave_id > 0, "wrong_wave")
    stem = "{planning_dir}/milestones/{milestone}/notes/{phase}".format(**unit)
    prefix = f"{stem}-wave-{wave_id}"
    require(path == prefix + "/packet.json", "wrong_wave")
    base = commit(root, packet["base"])
    require(git(root, "merge-base", base, "HEAD").strip().decode() == base, "base_mismatch")
    start = blob(root, base, prefix + "-start.json")
    admitted = decode(start)
    require(admitted["format"] == "milestone-wave/2" and admitted["wave"] == wave_id
            and all(admitted[k] == v for k, v in unit.items()) and native(admitted) == packet["admission_sha256"]
            and git(root, "show", "-s", "--format=%P", base).strip().decode() == admitted["head"]
            and blob(root, "HEAD", prefix + "-start.json") == start, "admission_mismatch")
    saved = decode(read(common(root) / "dvt-milestone-waves.json"))
    require(native(saved.get(native([unit, wave_id]), {}).get("admission")) == native(admitted), "not_reserved")
    raw = blob(root, base, stem + "-approval.json")
    approved = decode(raw)
    require(all(approved[k] == v for k, v in unit.items()) and digest(raw) == admitted["approval_sha256"] and
            digest(blob(root, base, stem + "-spec.md")) == approved["spec_sha256"], "contract_mismatch")
    assignments = admitted.pop("assignments")
    waves = approved["execution"]["waves"]
    tracks = {t["id"]: t for t in waves[wave_id - 1]}
    limits = admitted["limits"]
    require(all(number(limits[k]) for k in ("effective_tracks", "max_sessions_per_account")), "capacity")
    execution = runpy.run_path(str(PHASE / "milestone_execution.py"),
                               init_globals={"require": lambda ok, *_: require(ok, "capacity")})
    execution["capacity"](list(tracks.values()), limits)
    require(packet["tracks"].keys() == assignments.keys() == tracks.keys()
            and len(set(packet["tracks"].values())) == len(tracks), "identity_mismatch")
    for key, assignment in assignments.items():
        require(assignment == dict(track=tracks[key], sha256=native([admitted, tracks[key]])), "assignment_mismatch")
    trials = [t for t in tracks.values() if "trial_of" in t]
    require(trials, "no_trials")
    count = sum("trial_of" in t for group in waves[:wave_id] for t in group)
    require(len({(t["trial_of"], t["coder"]) for t in trials}) == len(trials), "duplicate_identity")
    for trial in trials:
        primary = tracks[trial["trial_of"]]
        require("trial_of" not in primary and all(trial[k] == primary[k] for k in ("paths", "requirements", "max_added")),
                "scope_mismatch")
        consent(root, trial["id"], trial["coder"], primary["coder"], True, count)
    if not admitted["inputs"]["lock_sha256"]:
        return summarize([exclude("missing_lock") for t in trials])
    lock = blob(root, base, stem + "-testlock.json")
    require(digest(lock) == admitted["inputs"]["lock_sha256"], "lock_mismatch")
    frozen = decode(lock)["files"]
    tests = approved["acceptance"]["cases"]
    require(tests and all(node.split("::")[0] in frozen for node in tests), "missing_test")
    for name in {node.split("::")[0] for node in tests}:
        entry = git(root, "ls-tree", "-z", base, "--", ":(literal)" + relative(name))
        require(entry.split(b"\t")[0].decode().replace(" blob ", " ") == frozen[name], "lock_mismatch")
    path = safe(common(root) / "coders-comparisons" / (signature + ".json"))
    if not path.exists():
        return summarize([exclude("incomplete") for t in trials])
    observations = decode(read(path))
    require(observations.keys() <= tracks.keys(), "identity_mismatch")
    spaces, scores = set(), {}
    for key, item in observations.items():
        track = tracks[key]
        fields(item, "assignment_sha256 candidate workspace_sha256 tests seconds review usage")
        require(item["assignment_sha256"] == assignments[key]["sha256"] and
                item["candidate"] == packet["tracks"][key], "assignment_mismatch")
        space = item["workspace_sha256"]
        require(re.fullmatch("[a-f0-9]{64}", space) and space not in spaces and
                space != digest(os.fsencode(root)), "isolation")
        spaces.add(space)
        require(not frozen.keys() & set(track["paths"]), "scope_mismatch")
        lines = track_lines(root, packet, key, assignments[key])
        scores[key] = metrics(dict(item, coder=track["coder"]), tests, lines, [])
    return summarize([match(scores[t["trial_of"]], scores[t["id"]])
                      if {t["id"], t["trial_of"]} <= scores.keys() else exclude("incomplete") for t in trials])
