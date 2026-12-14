#!/usr/bin/env python3
"""Bind and retain opt-in local usage for interactive turns and reviews."""

import argparse
from collections import Counter
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
import fcntl
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

import usage_accounting as history


SLUG = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,95}")
PHASE = re.compile(r"phase-[0-9]+[a-z]?")
ROLES = ("implementation", "planning", "verification", "repair", "orchestration", "review", "trial", "subagent")
END_EVENTS = {"Stop": "completed", "Interrupt": "interrupted", "StopFailure": "failed",
              "SessionEnd": "interrupted", "SubagentStop": "completed"}


class JournalSetupError(ValueError):
    """A reviewer has not started because its optional journal could not be opened."""


def now():
    return datetime.now(timezone.utc).isoformat()


def private_path(path, worktree=None):
    path = path.expanduser().absolute()
    if path.is_symlink() or path.parent.resolve() != path.parent:
        raise ValueError("usage journal path must not use a symbolic link")
    if worktree and any(path.is_relative_to(root) for root in history.worktree_roots(worktree)):
        raise ValueError("usage journal must be outside the project's worktrees")
    return path


@contextmanager
def transaction(location, worktree):
    path = private_path(location, worktree)
    path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    if path.parent.stat().st_mode & 0o077:
        raise ValueError("usage journal directory must be private")
    lock_path = path.with_name(path.name + ".lock")
    with os.fdopen(os.open(lock_path, os.O_RDWR | os.O_NOFOLLOW | os.O_CREAT, 0o600), "rb+") as lock:
        if os.fstat(lock.fileno()).st_mode & 0o077:
            raise ValueError("usage journal lock must be private")
        fcntl.flock(lock, fcntl.LOCK_EX)
        state = history.read_capture_state(path)
        yield state
        fd, name = tempfile.mkstemp(prefix=".usage-capture-", dir=path.parent)
        pending = Path(name)
        try:
            with os.fdopen(fd, "wb") as stream:
                stream.write(history.serialize(state))
                stream.flush()
                os.fsync(stream.fileno())
            pending.replace(path)
        finally:
            pending.unlink(missing_ok=True)


def arm(location, repo, milestone, phase, role):
    if not SLUG.fullmatch(milestone) or (phase is not None and not PHASE.fullmatch(phase)) or role not in ROLES:
        raise ValueError("invalid milestone, phase or role")
    worktree = history.git_owner(repo.resolve())
    if worktree is None:
        raise ValueError("arm requires a Git worktree")
    with transaction(location, worktree) as state:
        key = history.digest(str(worktree))
        previous = state["worktrees"].get(key, {})
        binding = {
            "milestone": milestone, "phase": phase, "role": role,
            "project": history.project_identity(worktree),
        }
        same_phase = all(previous.get(k) == binding[k] for k in ("project", "milestone", "phase"))
        activation = previous.get("activation") if same_phase else None
        state["worktrees"][key] = {**binding, "activation": activation or now()}


def driver_coverage(run):
    rows = [row for row in run["observations"] if row.get("role") == "implementation"]
    return {"id": run["id"], "status": run["status"], "observations": len(rows),
            "tokens": history.summarize(rows),
            "trace_issues": {key: count for key, count in run.get("issues", {}).items() if count}}


def _other_worktree_open(state, *, worktree, project, harness, identity) -> bool:
    local_key = history.digest(str(worktree))
    rows = Counter()
    expected = dict(status="open", role="implementation", project=project, harness=harness, session=identity)
    for run in state["runs"]:
        if not isinstance(run, dict) or any(run.get(k) != v for k, v in expected.items()):
            continue
        key = run.get("worktree")
        if not isinstance(key, str) or key == local_key:
            continue
        binding = state["worktrees"].get(key)
        if isinstance(binding, dict) and run.get("activation") and all(
                k in binding and k in run and binding[k] == run[k]
                for k in ("project", "milestone", "phase", "role", "activation")):
            rows[key] += 1
    if not rows:
        return False

    matches = 0
    try:
        for root in history.worktree_roots(worktree):
            try:
                key = history.digest(str(root))
            except UnicodeEncodeError:
                continue  # This path cannot have a journal key.
            count = rows[key]
            if not count or not root.is_dir():
                continue
            owner = history.git_owner(root)
            if owner is None:
                return False
            if owner == root and history.project_identity(root) == project:
                matches += count
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError):
        return False
    return matches == 1


def peers(state, run):
    """Other sessions can take over only within the same implementation activation."""
    keys = ("project", "worktree", "milestone", "phase", "activation", "role")
    return (other for other in state["runs"] if other is not run
            and not other.get("replaced") and all(other.get(k) == run[k] for k in keys))


def admit(state, run, scope, revision):
    """Replace the implementation admission, even on a change of driver session."""
    if run.get("replaced"):
        raise ValueError("start a fresh implementation turn after takeover")
    for other in peers(state, run):
        if "governed" in other or other["status"] == "open":
            other["replaced"] = True
    run["governed"] = dict(scope=scope, revision=revision)


def check_phase(location, repo, milestone, phase, harness, session, completed, list_runs, *, final=None, current_turn=None):
    worktree = history.git_owner(repo.resolve())
    if worktree is None:
        raise ValueError("phase check requires a Git worktree")
    path = private_path(location, worktree)
    if path.parent.exists() and path.parent.stat().st_mode & 0o077:
        raise ValueError("usage journal directory must be private")
    state = history.read_capture_state(path)
    key = history.digest(str(worktree))
    binding = state["worktrees"].get(key, {})
    expected = {"project": history.project_identity(worktree), "milestone": milestone,
                "phase": phase, "role": "implementation"}
    if not binding.get("activation") or any(binding.get(k) != v for k, v in expected.items()):
        raise ValueError("arm the implementation worktree for this milestone and phase before its next prompt")
    identity = identifier(harness, session)
    if identity is None:
        raise ValueError("supply the implementation driver's session ID")
    candidates = [run for run in state["runs"]
                  if run.get("worktree") == key and run.get("harness") == harness
                  and run.get("session") == identity
                  and all(run.get(k) == v for k, v in binding.items())]
    if list_runs:
        return json.dumps([driver_coverage(run) for run in candidates])
    if completed is None:
        active = [run for run in candidates if run["status"] == "open"]
        if len(active) == 1:
            current = identifier(harness, os.environ.get("DVT_CURRENT_TURN") if current_turn is None else current_turn)
            if current is None or active[0].get("turn") != current:
                raise ValueError("missing or different current turn. Start a fresh prompt with a trusted "
                                 "launcher supplying DVT_CURRENT_TURN and matching submit and stop events")
            return active[0]["id"]
        if active:
            raise ValueError("Multiple open runs match this driver. Inspect --runs before resuming.")
        if _other_worktree_open(state, worktree=worktree, project=expected["project"],
                                harness=harness, identity=identity):
            raise ValueError("This driver has an open run in another worktree. "
                             "Reopen the requested worktree as the driver's checkout.")
        raise ValueError("No matching open run in this worktree. Check the driver's submit location, hook and journal.")
    for run in candidates:
        if run["id"] == completed:
            # Historical --completed reads remain available. Native legacy finalization
            # still requires the latest prompt, governed finalization the admitted one.
            if final == "governed" and (not run.get("governed") or run.get("replaced")
                                        or any("governed" in other for other in peers(state, run))):
                raise ValueError("use the current admitted implementation run")
            if final == "legacy" and run is not candidates[-1]:
                raise ValueError("stale driver run")
            if (run["status"] == "completed" and run["measurement"] == "observed"
                    and any(row.get("role") == "implementation" for row in run["observations"])):
                return json.dumps(driver_coverage(run))
            if run["status"] in {"failed", "interrupted", "superseded"}:
                raise ValueError(f"driver run {run['status']}. Inspect --runs, record the gap and "
                                 "re-verify affected work in a new measured implementation turn.")
            reasons = ", ".join(sorted(k for k, count in run.get("issues", {}).items() if count))
            detail = reasons or "no completed driver observation"
            raise ValueError(
                f"driver run {run['status']}, usage {run['measurement']}: {detail}. "
                "Verify the stop hook, trace root and supported writer version."
            )
    raise ValueError("no matching driver run for this activation; use the ID printed at entry")


def identifier(harness, value):
    return history.digest(harness + ":" + value) if isinstance(value, str) and value else None


def start_run(state, key, harness, session, turn, at, role=None):
    config = state["worktrees"].get(key)
    if not config:
        return None
    run_id = history.digest(json.dumps([key, harness, session, turn, at if turn is None else None]))
    if any(row["id"] == run_id for row in state["runs"]):
        return None
    run = {"id": run_id, "worktree": key, **config, "harness": harness,
           "session": session, "turn": turn, "started": at, "status": "open",
           "ended": None, "measurement": "unavailable", "observations": [], "summary": False, "issues": {}}
    if role:
        run["role"] = role
    state["runs"].append(run)
    return run


def annotate(row, run, role=None):
    return {**row, "milestone": run["milestone"], "phase": run["phase"],
            "scope": "phase" if run["phase"] else "milestone", "scope_basis": "explicit_binding", "role": role or run["role"], "run": run["id"]}


def measure_trace(harness, raw_path, root, worktree, run, ended, event, child=False):
    if not isinstance(raw_path, str) or not raw_path:
        return [], {"missing_transcript": 1}
    if root is None:
        return [], {"unconfigured_trace_root": 1}
    path, allowed = Path(raw_path), root.expanduser().resolve()
    if not path.is_absolute() or path.resolve() != path or not path.is_relative_to(allowed):
        return [], {"outside_trace_root": 1}
    parent, agent = event.get("session_id"), event.get("agent_id")
    if child:
        if parent == agent or not all(isinstance(value, str) and SLUG.fullmatch(value)
                                      for value in (parent, agent)):
            return [], {"unconfirmed_child": 1}
        if harness == "claude" and (path.name != f"agent-{agent}.jsonl" or
                path.parent.name != "subagents" or path.parent.parent.name != parent):
            return [], {"unconfirmed_child": 1}
        if harness == "codex" and run["turn"] is None:
            return [], {"unconfirmed_child": 1}
    start_date = datetime.fromisoformat(run["started"]).date()
    end_date = datetime.fromisoformat(ended).date() + timedelta(days=1)
    issues = history.Counter()
    _, rows = history.read_file(harness, path, {worktree}, {}, start_date, end_date, issues)
    matched = [
        annotate(row, run, "subagent" if child else None)
        for row in history.select_evidence(rows, issues)
        if run["started"] <= row["timestamp"] <= ended
        and (row["session"] == run["session"] if not child else
             harness == "claude" or row["session"] == identifier(harness, agent))
        and (harness != "codex" or run["turn"] is None or row.get("turn") == run["turn"])
    ]
    if not matched and not any(issues.values()):
        issues["no_matching_native_rows"] += 1
    return matched, dict(issues)

def hook(location, harness, event, trace_root):
    raw_cwd = event.get("cwd")
    name = event.get("hook_event_name")
    if not isinstance(raw_cwd, str) or not Path(raw_cwd).is_absolute():
        return
    if name != "UserPromptSubmit" and name not in END_EVENTS:
        return
    worktree = history.git_owner(Path(raw_cwd).resolve())
    session = identifier(harness, event.get("session_id"))
    turn = identifier(harness, event.get("turn_id"))
    if worktree is None or session is None:
        return
    key, at = history.digest(str(worktree)), now()
    if key not in history.read_capture_state(location)["worktrees"]:
        return
    with transaction(location, worktree) as state:
        if key not in state["worktrees"]:
            return
        open_runs = [row for row in state["runs"] if row["worktree"] == key
                     and row["harness"] == harness and row["session"] == session and row["status"] == "open"]
        if name == "UserPromptSubmit":
            for row in open_runs:
                if turn is None or row["turn"] != turn:
                    row.update(status="superseded", ended=at)
                    row["issues"] = {**row.get("issues", {}), "ambiguous_start": 1}
            start_run(state, key, harness, session, turn, at)
            return
        # A delayed stop without a turn cannot identify a newer numbered run.
        # Unnumbered events remain usable for historical accounting only.
        candidates = [row for row in open_runs if row["turn"] == turn]
        if len(candidates) != 1:
            previous = [row for row in state["runs"] if row["worktree"] == key
                        and row["harness"] == harness and row["session"] == session
                        and (turn is None or row["turn"] == turn)]
            last = previous[-1] if previous else None
            if last and name != "SubagentStop" and last["status"] == END_EVENTS[name]:
                return
            reason = "late_child" if last and name == "SubagentStop" else "unmatched_lifecycle"
            if last:
                counts = history.Counter(last.get("issues", {}))
                counts[reason] += 1
                last["issues"] = dict(counts)
            else:
                state.setdefault("orphan_events", []).append({
                    "worktree": key, "project": state["worktrees"][key].get("project"),
                    "timestamp": at, "reason": reason,
                })
            return
        run = candidates[0]
        child = name == "SubagentStop"
        path = event.get("agent_transcript_path" if child else "transcript_path")
        rows, issues = measure_trace(harness, path, trace_root, worktree, run, at, event, child)
        measurements = history.Counter(run.get("issues", {}))
        measurements.update(issues)
        run["issues"] = dict(measurements)
        observed = {row["id"]: row for row in run["observations"]}
        for row in rows:
            observed.setdefault(row["id"], row)
        run["observations"] = list(observed.values())
        run["measurement"] = "observed" if observed else "unavailable"
        if not child:
            run.update(status=END_EVENTS[name], ended=at)


def review_argv(argv, harness):
    if harness == "codex":
        return [*argv[:2], "--json", *argv[2:]]
    index = argv.index("--")
    return [*argv[:index], "--output-format", "stream-json", "--verbose", *argv[index:]]


def stream_events(stream):
    stream.seek(0)
    for raw in stream:
        try:
            yield history.decode(raw)
        except (ValueError, UnicodeError):
            continue


def review_result(events, run, declared_model, sink):
    harness = run["harness"]
    records, session = [], None
    if harness == "codex":
        for item in events:
            if item.get("type") == "thread.started":
                session = item.get("thread_id")
            elif (item.get("type") == "turn.completed" and session
                  and isinstance(item.get("usage"), dict)):
                usage = item["usage"]
                fresh, cache, output, reasoning = (
                    history.counter(usage, key) for key in
                    ("input_tokens", "cached_input_tokens", "output_tokens", "reasoning_output_tokens")
                )
                if fresh is not None and cache is not None and output is not None and fresh >= cache:
                    if reasoning is not None and reasoning > output:
                        continue
                    model = None if declared_model == "codex default" else declared_model
                    records.append((model, "declared",
                                    (fresh - cache, cache, None, output, reasoning)))
    else:
        result = None
        for item in events:
            if item.get("type") == "result":
                result = item
        if result:
            text = result.get("result")
            if isinstance(text, str):
                sink.write(text.encode() + b"\n")
            session = result.get("session_id")
            usage = result.get("modelUsage") or {}
            if session and isinstance(usage, dict):
                for model, record in sorted(usage.items()):
                    if not isinstance(record, dict):
                        continue
                    amounts = tuple(history.counter(record, key) for key in (
                        "inputTokens", "cacheReadInputTokens", "cacheCreationInputTokens", "outputTokens"
                    ))
                    if any(amount is not None for amount in amounts):
                        records.append((model, "review_result_model", (*amounts, None)))
    rows = [
        annotate(history.normalized(harness, (run["id"] + ":" + str(index), session, model,
                                             basis, None, amounts), run["ended"], "review_launch"), run)
        for index, (model, basis, amounts) in enumerate(records)
    ]
    shape = "codex-exec-json-v1" if harness == "codex" else "claude-stream-result-v1"
    for row in rows:
        row["source_version"] = shape
    return identifier(harness, session), rows


def capture_review(argv, cwd, journal, harness, declared_model, sink, log, timeout):
    """Run the opted-in reviewer without passing its free-form stream into the journal."""
    key = history.digest(str(cwd.resolve()))
    try:
        with transaction(journal, cwd) as state:
            run = start_run(state, key, harness, None, None, now(), "review")
            if run is None:
                raise ValueError("review worktree is unarmed")
    except (OSError, ValueError) as error:
        raise JournalSetupError("review usage journal unavailable at setup") from error
    code, failure = None, None
    with tempfile.TemporaryFile(dir=private_path(journal, cwd).parent) as stream:
        try:
            code = subprocess.run(review_argv(argv, harness), cwd=cwd, stdin=subprocess.DEVNULL,
                                  stdout=stream, stderr=log, timeout=timeout, check=False).returncode
        except (OSError, subprocess.TimeoutExpired) as error:
            failure = error
        run["ended"] = now()
        try:
            session, records = review_result(stream_events(stream), run, declared_model, sink)
            issues = {} if records else {"missing_review_usage": 1}
        except ValueError:
            session, records, issues = None, [], {"invalid_review_usage": 1}
        try:
            with transaction(journal, cwd) as state:
                target = next(row for row in state["runs"] if row["id"] == run["id"])
                target.update(ended=run["ended"], session=session, summary=bool(session and records),
                              observations=records, measurement="observed" if records else "unavailable",
                              status="completed" if code == 0 else
                              "interrupted" if isinstance(failure, subprocess.TimeoutExpired) else "failed",
                              issues=issues)
            capture_status = "observed" if records else "measurement_unavailable"
        except (OSError, ValueError, StopIteration):
            capture_status = "write_unavailable"
    if failure:
        raise failure
    return code, capture_status


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    armer = sub.add_parser("arm")
    default_journal = Path.home().resolve() / ".local/state/dev-tools-usage/journal.json"
    armer.add_argument("--journal", type=Path, default=default_journal)
    armer.add_argument("--repo", type=Path, default=Path.cwd())
    armer.add_argument("--milestone", required=True)
    armer.add_argument("--phase", help="omit for work spanning the milestone")
    armer.add_argument("--role", choices=ROLES, default="implementation")
    checker = sub.add_parser("check")
    checker.add_argument("--journal", type=Path, default=default_journal)
    checker.add_argument("--repo", type=Path, default=Path.cwd())
    checker.add_argument("--milestone", required=True)
    checker.add_argument("--phase", required=True)
    checker.add_argument("--harness", choices=history.HARNESSES, required=True)
    checker.add_argument("--session", required=True)
    mode = checker.add_mutually_exclusive_group()
    mode.add_argument("--completed", metavar="RUN_ID")
    mode.add_argument("--runs", action="store_true", help="list scoped runs for recovery")
    observer = sub.add_parser("hook")
    observer.add_argument("--journal", type=Path, default=default_journal)
    observer.add_argument("--harness", choices=history.HARNESSES, required=True)
    observer.add_argument("--trace-root", type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "arm":
            arm(args.journal, args.repo, args.milestone, args.phase, args.role)
        elif args.command == "check":
            print(check_phase(args.journal, args.repo, args.milestone, args.phase, args.harness,
                              args.session, args.completed, args.runs))
        else:
            event = history.decode(sys.stdin.buffer.read())
            hook(args.journal, args.harness, event, args.trace_root)
    except (ValueError, OSError, TypeError, subprocess.CalledProcessError) as error:
        print(f"usage capture: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
