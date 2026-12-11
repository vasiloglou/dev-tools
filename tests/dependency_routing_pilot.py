"""Process-local revision authority for the dependency routing pilot."""

import re
from collections.abc import Mapping
from hashlib import sha256
from pathlib import Path, PureWindowsPath
from typing import NamedTuple


class Refusal(ValueError):
    """The driver could not establish the requested operation's authority or bytes."""


class Assignment(NamedTuple):
    worker: str
    component: str
    contract: str
    active: bool
    confirmed: bool


class Publication(NamedTuple):
    producer: str
    contract: str
    predecessor: str | None
    locator: str
    digest: str


def _identifier(value):
    return type(value) is str and bool(value.strip())


class Pilot:
    def __init__(self, root, contracts):
        try:
            self._root = Path(root).resolve(strict=True)
        except (OSError, RuntimeError, TypeError, ValueError) as exc:
            raise Refusal("invalid artifact root") from exc
        if not self._root.is_dir() or not isinstance(contracts, Mapping):
            raise Refusal("invalid artifact root or contract mapping")
        self._contracts = {}
        for name, declaration in contracts.items():
            if (not _identifier(name) or not isinstance(declaration, Mapping)
                    or declaration.keys() != {"producer", "component", "consumers"}):
                raise Refusal("invalid contract declaration")
            producer, component, consumers = (declaration[key] for key in
                                               ("producer", "component", "consumers"))
            if (not _identifier(producer) or not _identifier(component)
                    or not isinstance(consumers, (list, tuple)) or not all(map(_identifier, consumers))
                    or len(consumers) != len(set(consumers)) or producer in consumers):
                raise Refusal("invalid or ambiguous contract identities")
            self._contracts[name] = (producer, component, frozenset(consumers))
        self._assignments = {}
        self._events = {}
        self._current = {}
        self._notices = {}
        self._verified = {}

    def _contract(self, contract):
        if not _identifier(contract) or contract not in self._contracts:
            raise Refusal("unknown contract")
        return self._contracts[contract]

    def assign(self, assignment_id, worker, component, contract, *, active=True, confirmed=False):
        producer, _, _ = self._contract(contract)
        if (not all(map(_identifier, (assignment_id, worker, component))) or worker == producer
                or type(active) is not bool or type(confirmed) is not bool):
            raise Refusal("invalid assignment")
        assignment = Assignment(worker, component, contract, active, confirmed)
        prior = self._assignments.get(assignment_id)
        if prior is not None and (prior[:3] != assignment[:3] or (active and not prior.active)):
            raise Refusal("assignment ID is already bound or retired")
        if active and any(
            key != assignment_id and item.active and (item.worker, item.contract) == (worker, contract)
            for key, item in self._assignments.items()
        ):
            raise Refusal("ambiguous active assignment")
        if prior != assignment:
            self._verified.pop(assignment_id, None)
            self._assignments[assignment_id] = assignment

    def suggest(self, contract, facts):
        _, component, _ = self._contract(contract)
        callers = {row["caller"] for kind in ("component_uses", "component_runs")
                   for row in facts.get(kind, ()) if row["callee"] == component}
        return tuple(sorted({item.worker for item in self._assignments.values()
                             if item.active and item.contract == contract and item.component in callers}))

    def _affected(self, assignment):
        _, _, declared = self._contracts[assignment.contract]
        return assignment.active and (assignment.confirmed or assignment.worker in declared)

    def _artifact(self, locator, digest):
        relative = Path(locator)
        if (relative.is_absolute() or ".." in relative.parts or "\\" in locator
                or PureWindowsPath(locator).drive):
            raise Refusal("artifact locator must be relative to the root")
        path = self._root / relative
        try:
            pinned = path.resolve(strict=True) == path and path.is_file()
        except (OSError, RuntimeError, ValueError) as exc:
            raise Refusal("artifact unavailable at its pinned path") from exc
        if not pinned:
            raise Refusal("artifact must be a regular file at its pinned path")
        try:
            raw = path.read_bytes()
        except OSError as exc:
            raise Refusal("artifact unavailable at its pinned path") from exc
        if sha256(raw).hexdigest() != digest:
            raise Refusal("artifact digest mismatch")
        return raw

    def publish(self, producer, contract, event_id, predecessor, locator, digest, steer):
        expected_producer, _, _ = self._contract(contract)
        if (not _identifier(producer) or producer != expected_producer
                or not all(map(_identifier, (event_id, locator, digest)))
                or not re.fullmatch(r"[0-9a-f]{64}", digest)
                or (predecessor is not None and not _identifier(predecessor))
                or not callable(steer)):
            raise Refusal("invalid publication")
        event = Publication(producer, contract, predecessor, locator, digest)
        # An exact retry stays a no-op after the contract advances.
        prior = self._events.get(event_id)
        if prior is not None:
            if prior != event:
                raise Refusal("conflicting publication ID")
            return ()
        current = self._current.get(contract)
        if predecessor != (current.digest if current else None):
            raise Refusal("publication does not extend the current revision")
        if any((item.contract == contract and item.digest == digest)
               or Path(item.locator) == Path(locator) for item in self._events.values()):
            raise Refusal("revision digest or immutable path already used")
        self._artifact(locator, digest)
        # Steering can fail after publication. Workers recover from current state.
        self._events[event_id] = self._current[contract] = event

        failed = []
        for key, item in self._assignments.items():
            if item.contract != contract or not self._affected(item):
                continue
            notice = dict(id=event_id, contract=contract, recipient=item.worker, assignment=key,
                          old_revision=predecessor, new_revision=digest, locator=locator, action="verify")
            self._notices[event_id, key] = notice
            try:
                steer(notice.copy())
            except Exception:
                failed.append(key)
        return tuple(failed)

    def _assignment(self, assignment_id, actor):
        assignment = self._assignments.get(assignment_id) if _identifier(assignment_id) else None
        if (assignment is None or not _identifier(actor) or assignment.worker != actor
                or not self._affected(assignment)):
            raise Refusal("actor lacks an active affected assignment")
        return assignment

    def receive(self, assignment_id, actor, notice):
        self._assignment(assignment_id, actor)
        event_id = notice.get("id") if type(notice) is dict else None
        if not _identifier(event_id) or self._notices.get((event_id, assignment_id)) != notice:
            raise Refusal("notice does not match an attempted delivery for this assignment")

    def verify(self, assignment_id, actor):
        assignment = self._assignment(assignment_id, actor)
        current = self._current.get(assignment.contract)
        if current is None:
            raise Refusal("no current publication")
        raw = self._artifact(current.locator, current.digest)
        self._verified[assignment_id] = current.digest
        return raw, current.digest

    def integrate(self, assignment_id, actor, reported_digest):
        assignment = self._assignment(assignment_id, actor)
        current = self._current.get(assignment.contract)
        if (current is None or not _identifier(reported_digest) or reported_digest != current.digest
                or self._verified.get(assignment_id) != current.digest):
            raise Refusal("reported revision lacks current verification for this assignment")
        self._artifact(current.locator, current.digest)
