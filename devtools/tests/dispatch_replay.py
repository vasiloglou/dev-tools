"""Focused reachability replay for the dispatcher's stalled-worker intervention."""
from contextlib import nullcontext
from importlib import import_module
from types import SimpleNamespace


def stalled_worker():
    dispatch = import_module("milestone.process-roadmap.scripts.dispatch")
    notices = []
    ticket = dict(project="demo", slug="build", attempt="one")
    launch = SimpleNamespace(ticket=ticket, handle="worker")
    host = SimpleNamespace(
        binding=lambda slug: None,
        poll_workers=lambda handles, seconds: None,
        progress=lambda handle: dict(stage="coding", idle_seconds=1200),
        intervene=lambda worker, reason, progress: notices.append(reason),
    )
    ctx = SimpleNamespace(
        host=host, selected=["build"], grant=dict(workers=1),
        observe=lambda: None, locked=lambda: nullcontext(dict(owners={})),
        pending_unit=lambda *args: ("phase-1", [], None),
        admit=lambda *args: launch,
    )
    status, report = dispatch.coordinate(ctx)
    return [status, report, notices]

