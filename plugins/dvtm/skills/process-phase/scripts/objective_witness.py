"""Collect completed Python calls for approved objective commands, and match them on replay."""
import atexit
import dis
import json
import os
import shlex
import signal
import subprocess
import sys
import tempfile
import threading
from pathlib import Path
from time import monotonic_ns


def watch(target, start, finish, active):
    """Report one start and one terminal event per frame, including resumable frames."""
    monitoring = getattr(sys, "monitoring", None)
    if monitoring is not None:
        def started(code, offset):
            path = target(code)
            if path is None:
                return monitoring.DISABLE
            start(sys._getframe(1), path)

        def returned(code, offset, value):
            # Disable by code, never by frame membership (e.g. a return after a fork).
            if target(code) is None:
                return monitoring.DISABLE
            finish(sys._getframe(1), True)

        def unwound(code, offset, exception):
            if active:
                finish(sys._getframe(1), False)

        for tool in (3, 4):
            try:
                monitoring.use_tool_id(tool, "objective witness")
            except ValueError:
                continue
            events = monitoring.events
            monitoring.register_callback(tool, events.PY_START, started)
            monitoring.register_callback(tool, events.PY_RETURN, returned)
            monitoring.register_callback(tool, events.PY_UNWIND, unwound)
            monitoring.set_events(tool, events.PY_START | events.PY_RETURN | events.PY_UNWIND)
            return

    def profile(frame, event, arg):
        if event == "call" and frame not in active:
            path = target(frame.f_code)
            if path is not None:
                start(frame, path)
        elif event == "return" and frame in active:
            # The profile API reports None for both an unwind and a normal return of None.
            opcode = dis.opname[frame.f_code.co_code[frame.f_lasti]]
            if opcode != "YIELD_VALUE":
                finish(frame, opcode in ("RETURN_VALUE", "RETURN_CONST"))

    threading.setprofile(profile)
    sys.setprofile(profile)


def install(directory, targets):
    """Run inside each Python interpreter started by the command."""
    active = {}
    entries = {entry for _, entry in targets}

    def reopen():
        nonlocal stream, lock
        active.clear()
        if stream is not None:
            stream.close()
        lock = threading.Lock()
        stream = open(os.path.join(directory, f"{os.getpid()}.calls"), "ab", buffering=0)

    stream = lock = None
    reopen()
    atexit.register(lambda: stream.close())
    if hasattr(os, "register_at_fork"):
        os.register_at_fork(after_in_child=reopen)

    def target(code):
        entry = code.co_qualname
        if entry in entries:
            return targets.get((os.path.realpath(code.co_filename), entry))

    def start(frame, path):
        entry = frame.f_code.co_qualname
        ancestor = frame.f_back
        while ancestor is not None:
            if (ancestor in active and ancestor.f_code.co_qualname == entry
                    and target(ancestor.f_code) == path):
                # Keep the frame across yields so a profile resume cannot start a new call.
                active[frame] = None
                return
            ancestor = ancestor.f_back
        active[frame] = dict(entry=entry, path=path, process=os.getpid(),
                             thread=threading.get_ident(), start=monotonic_ns())

    def finish(frame, returned):
        call = active.pop(frame, None)
        if returned and call is not None:
            call["finish"] = monotonic_ns()
            data = (json.dumps(call) + "\n").encode()
            with lock:
                stream.write(data)

    watch(target, start, finish, active)


# Chain the next sitecustomize with its own module identity and file location.
STARTUP = """\
import importlib.machinery
import importlib.util
import os
import runpy
import sys

directory = os.path.dirname(__file__)
if sys.version_info >= (3, 11):
    runpy.run_path({module!r})["install"](directory, {targets!r})
paths = [p for p in sys.path if os.path.realpath(p) != os.path.realpath(directory)]
spec = importlib.machinery.PathFinder.find_spec(__name__, paths)
if spec is not None:
    module = importlib.util.module_from_spec(spec)
    sys.modules[__name__] = module
    spec.loader.exec_module(module)
"""


def run_command(root, command, rows, *, timeout=300):
    """Return the untrimmed stdout and calls from one invocation of a distinct command."""
    args = shlex.split(command)
    if not args:
        raise ValueError("supply a nonempty objective command")
    targets = {(str((root / row["path"]).resolve()), row["entry"]): row["path"] for row in rows}
    parent = Path(tempfile.gettempdir()).resolve()
    if parent.is_relative_to(root):
        parent = root.parent
    with tempfile.TemporaryDirectory(prefix="dvt-observe-", dir=parent) as directory:
        hook = STARTUP.format(module=str(Path(__file__).resolve()), targets=targets)
        (Path(directory) / "sitecustomize.py").write_text(hook, encoding="utf-8")
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        env["PYTHONPATH"] = directory + (os.pathsep + env["PYTHONPATH"] if "PYTHONPATH" in env else "")
        with subprocess.Popen(args, cwd=root, env=env, start_new_session=True, stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.PIPE) as process:
            try:
                output, errors = process.communicate(timeout=timeout)
            except subprocess.TimeoutExpired as exc:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                raise ValueError(f"{command} timed out after {timeout}s. Increase --timeout SECONDS.") from exc
        if process.returncode:
            raise ValueError(f"{command} exited {process.returncode}\n"
                             + output.decode(errors="replace") + errors.decode(errors="replace"))
        files = list(Path(directory).glob("*.calls"))
        if not files:
            raise ValueError(f"{command}: enable sitecustomize on Python 3.11 or newer")
        calls = [json.loads(line) for path in files for line in path.read_bytes().splitlines()]
        calls.sort(key=lambda call: call["start"])
        return dict(command=command, exit=0, output=output.decode(), calls=calls)


def matching(options):
    """Augment one item at a time, displacing earlier choices along an alternating path."""
    owner, chosen = {}, {}
    for item in options:
        queue, via = [item], {}
        for current in queue:
            for call in options[current]:
                if call in via:
                    continue
                via[call] = current
                if call in owner:
                    queue.append(owner[call])
                    continue
                while True:
                    target = via[call]
                    owner[call] = target
                    prior = chosen.get(target)
                    chosen[target] = call
                    if prior is None:
                        break
                    call = prior
                break
            else:
                continue
            break
        else:
            return None
    return chosen


def timing_met(row, picked):
    if "constraint" in row:
        return picked[0]["finish"] <= picked[1]["start"]
    return max(c["start"] for c in picked) < min(c["finish"] for c in picked)


def assign(rows, calls):
    """Match all items sharing one command, file and entry, including across outcomes."""
    options, slots = {}, {}
    for key, row in rows.items():
        slots[key] = []
        for index, item in enumerate(row["items"]):
            slot = key, index
            slots[key].append(slot)
            options[slot] = [i for i, call in enumerate(calls)
                             if item["clock"] == "monotonic_ns"
                             and item["start"] <= call["start"] < call["finish"] <= item["finish"]]
        if "constraint" in row and row["items"][0]["work"] != row["constraint"]["producer"]:
            slots[key].reverse()

    def search(choices):
        chosen = matching(choices)
        if chosen is None:
            return None
        for key, group in slots.items():
            picked = [calls[chosen[slot]] for slot in group]
            if timing_met(rows[key], picked):
                continue
            # A feasible intersection contains the latest start. For a dependency
            # the consumer's start separates the calls. Fix that point and rematch.
            points = {calls[i]["start"] for slot in group for i in choices[slot]}
            for point in sorted(points):
                restricted = choices.copy()
                if "constraint" in rows[key]:
                    producer, consumer = group
                    restricted[producer] = [i for i in choices[producer] if calls[i]["finish"] <= point]
                    restricted[consumer] = [i for i in choices[consumer] if calls[i]["start"] >= point]
                else:
                    for slot in group:
                        restricted[slot] = [i for i in choices[slot]
                                            if calls[i]["start"] <= point < calls[i]["finish"]]
                if all(restricted[slot] for slot in group):
                    result = search(restricted)
                    if result is not None:
                        return result
            return None
        return chosen

    # A serial execution still proves calls, never positive overlap.
    chosen = search(options) or matching(options)
    if chosen is None:
        return {}
    return {key: [calls[chosen[slot]] for slot in group] for key, group in slots.items()}
