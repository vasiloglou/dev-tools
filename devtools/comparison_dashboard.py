"""Verify a dev-tools wave privately and refresh the anonymous Pages snapshot."""

import argparse
from collections import defaultdict
from contextlib import closing
from hashlib import sha256
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile

PUBLIC = Path(".planning/coder-results.json")
BATCH = 10
TOKEN_STEP = 100
TIME_STEP = 5
MAX_SAFE_INTEGER = 2**53 - 1  # The dashboard reads JSON numbers in JavaScript.
PRIMARIES = {"codex/gpt-6.2-astra": "Codex · GPT-6.2 Astra",
             "claude/claude-fable-5-2": "Claude Fable 5.2"}
TRIALS = {"qwen/glm-5.4": "GLM 5.4", "kimi/default": "Kimi",
          "qwen/deepseek/deepseek-v4.1-flash-1017": "DeepSeek V4.1 Flash",
          "qwen/qwen/qwen4-max": "Qwen 4 Max", "agy/gemini-4-neon-high": "Gemini 4 Neon High"}


def _require(condition):
    if not condition:
        raise ValueError("invalid comparison")


def _passed(score):
    code = score["test_exit"]
    _require(type(code) is int and code >= 0 and type(score["attempts"]) is int and score["attempts"] == 1)
    _require(score["outcome"] == ("accepted" if code == 0 else "test-failed"))
    return int(code == 0)


def _count(value):
    return type(value) is int and 0 <= value <= MAX_SAFE_INTEGER


def _tokens(score):
    """Use complete input and output totals. Reasoning is already included in output."""
    buckets = score.get("tokens", {})
    _require(isinstance(buckets, dict))
    total = 0
    for name in ("fresh_input", "cache_read", "cache_write", "output"):
        part = buckets.get(name)
        if part is None:
            return None
        _require(_count(part["known"]) and _count(part["unknown_rows"]))
        if part["unknown_rows"]:
            return None
        total += part["known"]
    reasoning = buckets.get("reasoning_output")
    if reasoning is not None:
        _require(_count(reasoning["known"]) and reasoning["known"] <= buckets["output"]["known"])
    _require(_count(total))
    return total


def _means(rows, start, step):
    """Withhold both averages unless both models have measurements for the entire batch."""
    means = []
    for index in (start, start + 1):
        values = [row[index] for row in rows]
        if None in values:
            return None
        _require(all(_count(n) for n in values))
        # Round the mean once, using integer arithmetic and rounding ties up.
        units = BATCH * step
        rounded = (sum(values) + units // 2) // units * step
        _require(_count(rounded))
        means.append(rounded)
    return means


def _snapshot(public):
    """Never carry arbitrary strings or extra fields from an existing snapshot."""
    _require(public.is_file() and not public.is_symlink() and not public.parent.is_symlink())
    rows = json.loads(public.read_bytes())
    _require(isinstance(rows, list))
    result = {}
    for row in rows:
        _require(isinstance(row, list) and len(row) in (4, 6))
        primary, trial, a, b, *metrics = row
        _require(primary in PRIMARIES.values() and trial in TRIALS.values())
        _require(all(type(n) is int and 0 <= n <= 4 for n in (a, b)))
        _require((primary, trial) not in result)
        for values, step in zip(metrics, (TOKEN_STEP, TIME_STEP)):
            _require(values is None or (isinstance(values, list) and len(values) == 2 and
                                        all(_count(n) and n % step == 0 for n in values)))
        result[primary, trial] = [a, b, *metrics]
    return result


def _save(db, job, blob, pair):
    _require(type(pair["eligible"]) is bool)
    if not pair["eligible"]:
        return
    primary, trial = pair["primary"], pair["trial"]
    a, b = PRIMARIES.get(primary["coder"]), TRIALS.get(trial["coder"])
    if not a or not b:
        return
    row = (blob, a, _passed(primary), _passed(trial))
    metrics = (_tokens(primary), _tokens(trial), primary["seconds"], trial["seconds"])
    _require(all(n is None or _count(n) for n in metrics))
    previous = db.execute("""SELECT blob, model, p, t, p_tokens, t_tokens, p_seconds, t_seconds, batch
                             FROM scores WHERE job=? AND trial=?""", (job, b)).fetchone()
    if previous:
        _require(previous[:4] == row)
        _require(all(old is None or old == new for old, new in zip(previous[4:8], metrics)))
        # Only fill gaps before the batch is sealed. A replay must never revise a release.
        if previous[8] is None and previous[4:8] != metrics:
            db.execute("""UPDATE scores SET p_tokens=?, t_tokens=?, p_seconds=?, t_seconds=?
                          WHERE job=? AND trial=?""", (*metrics, job, b))
    else:
        db.execute("""INSERT INTO scores (job, trial, blob, model, p, t, p_tokens, t_tokens, p_seconds, t_seconds)
                      VALUES (?,?,?,?,?,?,?,?,?,?)""", (job, b, *row, *metrics))


def _batches(db, visible):
    """Freeze membership so branch switches and retries cannot shift a batch by one job."""
    pending = defaultdict(list)
    latest = {}
    batch_id = db.execute("SELECT coalesce(max(batch), 0) FROM scores").fetchone()[0]
    rows = db.execute("SELECT rowid, blob, model, trial, p, t, batch FROM scores ORDER BY rowid").fetchall()
    for seq, blob, model, trial, p, t, batch in rows:
        _require(model in PRIMARIES.values() and trial in TRIALS.values())
        _require(p in (0, 1) and t in (0, 1))
        key = model, trial
        if batch is not None:
            latest[key] = max(latest.get(key, 0), batch)
        elif blob in visible:
            group = pending[key]
            group.append(seq)
            if len(group) == BATCH:
                batch_id += 1
                db.executemany("UPDATE scores SET batch=? WHERE rowid=?", [(batch_id, i) for i in group])
                latest[key] = batch_id
                group.clear()
    for key, batch in latest.items():
        rows = db.execute("""SELECT blob, p, t, p_tokens, t_tokens, p_seconds, t_seconds
                             FROM scores WHERE batch=? AND model=? AND trial=?""",
                          (batch, *key)).fetchall()
        _require(len(rows) == BATCH and len({r[0] for r in rows}) == BATCH)
        if all(r[0] in visible for r in rows):
            # The five bands include both 0 and 100 without singling either out.
            bands = [min(4, sum(r[i] for r in rows) * 5 // BATCH) for i in (1, 2)]
            tokens, seconds = _means(rows, 3, TOKEN_STEP), _means(rows, 5, TIME_STEP)
            yield key, bands if tokens is None and seconds is None else [*bands, tokens, seconds]


def update(db, public, visible, blob, job, pairs):
    """Keep the private ledger durable before replacing the small, public projection."""
    with db:
        db.execute("BEGIN IMMEDIATE")
        before = _snapshot(public)
        db.execute("""CREATE TABLE IF NOT EXISTS scores (
            job TEXT, trial TEXT, blob TEXT, model TEXT, p INTEGER, t INTEGER, batch INTEGER,
            UNIQUE(job, trial), UNIQUE(blob, trial))""")
        # Upgrade old ledgers in place without rebuilding or renumbering any batches.
        columns = {r[1] for r in db.execute("PRAGMA table_info(scores)")}
        for name in ("p_tokens", "t_tokens", "p_seconds", "t_seconds"):
            if name not in columns:
                db.execute(f"ALTER TABLE scores ADD COLUMN {name} INTEGER")
        # A fresh or partially restored ledger cannot establish disjointness.
        sealed = set(db.execute("SELECT DISTINCT model, trial FROM scores WHERE batch IS NOT NULL"))
        _require(before.keys() <= sealed)
        for pair in pairs:
            _save(db, job, blob, pair)
        after = {**before, **dict(_batches(db, visible))}
    if before == after:
        return
    rows = [[a, b, *values] for (a, b), values in sorted(after.items())]
    temp = tempfile.NamedTemporaryFile(dir=public.parent, delete=False)
    try:
        with temp:
            temp.write((json.dumps(rows, ensure_ascii=False, indent=2) + "\n").encode())
        os.replace(temp.name, public)
    finally:
        Path(temp.name).unlink(missing_ok=True)


def _git(*args):
    return subprocess.run(["git", *args], capture_output=True, check=True).stdout


def report(plugin, wave, assisted):
    """Read only the installed verifier's result and the Git objects it validated."""
    head = _git("rev-parse", "HEAD").decode().strip()
    tool = plugin / "skills/coders/scripts/coders_tool.py"
    verified = subprocess.run([sys.executable, "-I", "-B", tool, "report", "--wave", wave, "--json"],
                              capture_output=True, check=True)
    comparison = json.loads(verified.stdout)["comparison"]
    _require(comparison["version"] == 1 and isinstance(comparison["pairs"], list))
    enabled = subprocess.run(["git", "config", "--local", "--no-includes", "--get",
                              "devtools.comparisonDashboard"], capture_output=True)
    if assisted or enabled.returncode or enabled.stdout != b"true\n":
        return
    folder = wave.parent
    admission = json.loads(_git("show", f"{head}:{folder}-start.json"))
    tracks = [item["track"] for item in admission["assignments"].values()]
    primaries = [track for track in tracks if "trial_of" not in track]
    _require(len(primaries) == 1 and len(tracks) in (2, 3))
    if any("rehearsal" in track for track in tracks):
        return
    identity = [admission["milestone"], admission["phase"], primaries[0]["id"]]
    job = sha256(json.dumps(identity).encode()).hexdigest()
    blob = _git("rev-parse", f"{head}:{wave}").decode().strip()
    tree = _git("ls-tree", "-rz", head, "--", f"{admission['planning_dir']}/milestones")
    visible = {line.split(b"\t", 1)[0].split()[-1].decode() for line in tree.split(b"\0")
               if line.endswith(b"/packet.json")}
    _require(blob in visible and _git("rev-parse", "HEAD").decode().strip() == head)
    common = Path(os.fsdecode(_git("rev-parse", "--path-format=absolute", "--git-common-dir").rstrip(b"\n")))
    private = common / "coder-dashboard.sqlite3"
    _require(not private.is_symlink() and not common.is_relative_to(Path.cwd() / ".planning"))
    os.close(os.open(private, os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600))
    _require(private.stat().st_nlink == 1 and not private.stat().st_mode & 0o077)
    with closing(sqlite3.connect(private)) as db:
        update(db, PUBLIC, visible, blob, job, comparison["pairs"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plugin", type=Path, required=True, help="installed dvtm root")
    parser.add_argument("--wave", type=Path, required=True, help="committed wave packet")
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--assisted", action="store_true", help="exclude the entire repaired wave")
    choice.add_argument("--unassisted", action="store_true", help="original independent attempts")
    args = parser.parse_args()
    try:
        report(args.plugin, args.wave, args.assisted)
    except (ValueError, OSError, KeyError, TypeError, sqlite3.Error, subprocess.CalledProcessError):
        parser.exit(2, "Comparison refused. Check the private wave report and local dashboard state.\n")
    print("Wave verified. Keep individual results private.")


if __name__ == "__main__":
    main()
