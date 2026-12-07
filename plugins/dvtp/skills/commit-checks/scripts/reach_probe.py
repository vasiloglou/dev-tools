"""Execute one policy-approved Python scenario and collect file/line observations."""

import sys

if sys.version_info < (3, 11):  # toolchain minimum
    sys.stderr.write(f"{sys.argv[0]} needs Python 3.11 or newer (this is {sys.version_info[0]}.{sys.version_info[1]})\n")
    raise SystemExit(2)

from contextlib import redirect_stdout
import importlib
import inspect
import io
import json
from pathlib import Path
import runpy


def run(request):
    root = Path.cwd().resolve()
    entry, case = request["entry"], request["case"]
    filename = str(root / entry["path"])
    tracked = {str(root / p) for p in request["paths"]} | {filename}
    hits = {p: set() for p in tracked}
    entered = False
    def trace(frame, event, arg):
        nonlocal entered
        code = frame.f_code
        if code.co_filename in tracked:
            owner = request["subject_name"]
            qualname = code.co_qualname.replace(".<locals>.", ".")
            if event == "line" and (not owner or qualname == owner or qualname.startswith(owner + ".")):
                hits[code.co_filename].add(frame.f_lineno)
            if code.co_filename == filename and event == "call" and code.co_qualname == (entry["name"] or "<module>"):
                entered = True
        return trace

    sys.path[:0] = [str(root / d) for d in request["dirs"]]
    output = io.StringIO()
    sys.settrace(trace)
    try:
        with redirect_stdout(output):
            if entry["name"]:
                fn = importlib.import_module(request["module"])
                for name in entry["name"].split("."):
                    fn = getattr(fn, name)
                if inspect.iscoroutinefunction(fn):
                    import asyncio
                    value = asyncio.run(fn(*case.get("args", []), **case.get("kwargs", {})))
                else:
                    value = fn(*case.get("args", []), **case.get("kwargs", {}))
            else:
                sys.argv = [filename, *case.get("argv", [])]
                try:
                    runpy.run_path(filename, run_name="__main__")
                    value = 0
                except SystemExit as exc:
                    value = exc.code or 0
    finally:
        sys.settrace(None)
    observation = {"value":value, "stdout":output.getvalue()}
    metadata = case.get("metadata")
    if metadata:
        module = sys.modules.get(request["subject_module"])
        if module is None or Path(module.__file__).resolve() != root / request["subject_path"]:
            raise ValueError("scenario must load the subject module to observe its metadata")
        value = module
        for part in request["subject_name"].split("."):
            value = getattr(value, part)
        observation["docstring"] = value.__doc__
    return {"observation":observation, "entered":entered,
            "hits":{str(Path(p).relative_to(root)):sorted(v) for p,v in hits.items()}}


if __name__ == "__main__":
    request = json.load(sys.stdin)
    if sys.argv[1:] == ["--retired"]:
        entry = request["entry"]
        sys.path[:0] = [str(Path.cwd() / d) for d in request["dirs"]]
        if entry["name"]:
            try:
                module = importlib.import_module(request["module"])
            except ModuleNotFoundError as exc:
                if not (request["module"] == exc.name or request["module"].startswith(exc.name + ".")):
                    raise
                outcome = "missing module " + request["module"]
            else:
                outcome = "present" if hasattr(module,entry["name"]) else "missing callable " + entry["name"]
        else:
            outcome = "present" if Path(entry["path"]).exists() else "missing script " + entry["path"]
        print(json.dumps({"outcome":outcome}))
    else:
        print(json.dumps(run(request), allow_nan=False))
