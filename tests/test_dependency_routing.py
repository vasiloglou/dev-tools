"""Replay synthetic revision delivery against a driver-supplied manifest."""

import json
import re
import shutil
from hashlib import sha256
from pathlib import Path, PureWindowsPath

import pytest


FIXTURES = Path(__file__).parent / "fixtures" / "dependency_routing"
COMMON_FIELDS = {"seq", "id", "kind", "contract", "actor", "revision"}
KIND_FIELDS = {
    "publish": set(),
    "send": {"recipient", "publication"},
    "receive": {"recipient", "publication", "send"},
    "verify": {"publication"},
    "use": {"verify"},
    "edit": {"use"},
}
RETRY_KINDS = {"publish", "send", "receive"}
SHA256 = re.compile(r"[0-9a-f]{64}")


def require(condition):
    if not condition:
        raise ValueError("invalid replay input")


def name(value):
    return isinstance(value, str) and bool(value)


def relative_path(value):
    require(name(value) and "\\" not in value and not PureWindowsPath(value).drive)
    path = Path(value)
    require(not path.is_absolute() and ".." not in path.parts)
    return path


def read_fixture_file(root, filename):
    path = (root / relative_path(filename)).resolve(strict=True)
    require(path.is_relative_to(root) and path.is_file())
    return path.read_bytes()


def parse_json(raw):
    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result)
            result[key] = value
        return result

    def reject_constant(_):
        raise ValueError("non-JSON constant")

    return json.loads(raw.decode("utf-8"), object_pairs_hook=unique_object,
                      parse_constant=reject_constant)


def manifest_index(manifest):
    require(isinstance(manifest, dict) and manifest.keys() == {"contracts", "expected", "files"})
    contracts, expected, files = (manifest[key] for key in ("contracts", "expected", "files"))
    require(isinstance(contracts, dict) and isinstance(expected, list) and isinstance(files, dict))
    for contract, assignment in contracts.items():
        require(name(contract) and isinstance(assignment, dict)
                and assignment.keys() == {"producer", "initial", "consumers"})
        require(name(assignment["producer"]) and name(assignment["initial"]))
        consumers = assignment["consumers"]
        require(isinstance(consumers, list) and all(map(name, consumers))
                and len(consumers) == len(set(consumers)))

    index, previous, last, uses = {}, {}, {}, set()
    for position, row in enumerate(expected):
        require(isinstance(row, list) and len(row) == 4 and all(map(name, row)))
        identifier, kind, contract, actor = row
        require(identifier not in index and kind in KIND_FIELDS and contract in contracts)
        index[identifier] = (position, kind, contract, actor)
        if kind == "publish":
            previous[identifier] = last.get(contract)
            if contract not in last:
                require(identifier == contracts[contract]["initial"])
            last[contract] = identifier
        if kind == "use":
            uses.add((contract, actor))

    for contract, assignment in contracts.items():
        require(contract in last and all((contract, actor) in uses for actor in assignment["consumers"]))
    require(files.keys() == previous.keys())
    for path in files.values():
        relative_path(path)
    return index, previous


def actor_is_assigned(kind, actor, assignment):
    if kind == "publish":
        return actor == assignment["producer"]
    if kind == "send":
        return actor == "driver"
    return actor in assignment["consumers"]


def validate_links(row, *, assignment, index, seen, present, digests, inferred, publications):
    kind, contract, actor, revision = (row[key] for key in ("kind", "contract", "actor", "revision"))

    def link(field, required_kind, required_actor, *, constraint=None):
        target = row[field]
        require(target in index)
        position, target_kind, target_contract, target_actor = index[target]
        require((target_kind, target_contract, target_actor) == (required_kind, contract, required_actor))
        prior = seen.get(target)
        if prior is None:
            require(target not in present and position < index[row["id"]][0])
            if constraint is not None:
                require(inferred.setdefault(target, constraint) == constraint)
        elif field != "previous":
            require(prior["revision"] == revision)
        return prior

    producer, consumers = assignment["producer"], assignment["consumers"]
    require(actor_is_assigned(kind, actor, assignment))
    if kind == "publish":
        require(digests[row["id"]] == revision)
        if "previous" in row:
            link("previous", "publish", producer)
        return

    # Missing publications can precede this event only if they come before
    # the contract's next observed publication in the manifest chain.
    cutoff = next(
        (index[publication][0] for publication in publications
         if publication in present and publication not in seen),
        len(index),
    )

    if kind == "send":
        require(row["recipient"] in consumers)

    if kind in {"send", "receive", "verify"}:
        publication = row["publication"]
        prior = link("publication", "publish", producer)
        require(prior is not None or index[publication][0] < cutoff)
        require(digests[publication] == revision)
    if kind == "receive":
        require(row["recipient"] == actor)
        send = link("send", "send", "driver", constraint=(actor, row["publication"], revision))
        if send is not None:
            require(send["recipient"] == actor and send["publication"] == row["publication"])
    if kind in {"use", "edit"}:
        require(any(index[publication][0] < cutoff and digests[publication] == revision
                    for publication in publications))
    if kind == "use":
        link("verify", "verify", actor, constraint=revision)
    if kind == "edit":
        link("use", "use", actor, constraint=revision)


def score_trace(events: list[dict], *, manifest: dict, artifacts: dict[str, bytes]) -> list[str]:
    try:
        index, previous = manifest_index(manifest)
        require(isinstance(events, list) and isinstance(artifacts, dict)
                and artifacts.keys() == previous.keys())
        digests = {}
        for identifier, raw in artifacts.items():
            require(isinstance(raw, bytes))
            parse_json(raw)
            digests[identifier] = sha256(raw).hexdigest()
    except (ValueError, RecursionError):
        return ["invalid:-:-"]

    present = {row["id"] for row in events if isinstance(row, dict) and name(row.get("id"))}
    incomplete_contracts = {index[identifier][2] for identifier in previous.keys() - present}
    publications = {contract: [] for contract in manifest["contracts"]}
    for identifier in previous:
        publications[index[identifier][2]].append(identifier)
    seen, last_publication, inferred = {}, {}, {}
    diagnostics = []
    last_seq = 0
    for row in events:
        if not isinstance(row, dict):
            return ["invalid:-:-"]
        identifier, seq = row.get("id"), row.get("seq")
        diagnostic_id = identifier if name(identifier) else "-"
        diagnostic_seq = seq if type(seq) is int else "-"
        try:
            require(name(identifier) and type(seq) is int and seq > last_seq)
            last_seq = seq
            require(identifier in index)
            position, kind, contract, actor = index[identifier]
            require((row.get("kind"), row.get("contract"), row.get("actor")) == (kind, contract, actor))
            extra = KIND_FIELDS[kind]
            if previous.get(identifier) is not None:
                extra = extra | {"previous"}
            require(row.keys() == COMMON_FIELDS | extra and all(name(row[key]) for key in extra))
            revision = row["revision"]
            require(name(revision) and SHA256.fullmatch(revision))

            if identifier in seen:
                require(kind in RETRY_KINDS and row == dict(seen[identifier], seq=seq))
                continue

            if kind == "publish":
                last = last_publication.get(contract)
                require(last is None or index[last][0] < position)
                require(row.get("previous") == previous[identifier])

            assignment = manifest["contracts"][contract]
            validate_links(row, assignment=assignment, index=index, seen=seen, present=present,
                           digests=digests, inferred=inferred, publications=publications[contract])
            seen[identifier] = row
            if kind == "publish":
                last_publication[contract] = identifier
            if kind in {"use", "edit"} and contract not in incomplete_contracts:
                current = last_publication[contract]
                if revision != seen[current]["revision"]:
                    diagnostics.append(f"stale-{kind}:{identifier}:{seq}")
        except ValueError:
            return [f"invalid:{diagnostic_id}:{diagnostic_seq}"]

    for identifier, (_, kind, contract, actor) in index.items():
        if identifier not in seen:
            if not actor_is_assigned(kind, actor, manifest["contracts"][contract]):
                return ["invalid:-:-"]
            diagnostics.append(f"incomplete:{identifier}:-")
    return diagnostics


def score_fixture(root: Path, case: str) -> list[str]:
    try:
        root = root.resolve(strict=True)
        require(name(case))
        manifest = parse_json(read_fixture_file(root, f"{case}/manifest.json"))
        events = parse_json(read_fixture_file(root, f"{case}/events.json"))
        require(isinstance(manifest, dict) and isinstance(manifest.get("files"), dict))
        artifacts = {
            identifier: read_fixture_file(root, path) for identifier, path in manifest["files"].items()
        }
    except (OSError, ValueError, RuntimeError):
        return ["invalid:-:-"]
    return score_trace(events, manifest=manifest, artifacts=artifacts)


@pytest.fixture
def replay():
    case = FIXTURES / "latest"
    manifest = json.loads((case / "manifest.json").read_text(encoding="utf-8"))
    events = json.loads((case / "events.json").read_text(encoding="utf-8"))
    artifacts = {
        publication: (FIXTURES / path).read_bytes()
        for publication, path in manifest["files"].items()
    }
    return events, manifest, artifacts


def score(replay):
    events, manifest, artifacts = replay
    return score_trace(events, manifest=manifest, artifacts=artifacts)


def event(replay, event_id):
    return next(row for row in replay[0] if row["id"] == event_id)


def append_event(replay, **fields):
    events, manifest, _ = replay
    events.append({"seq": events[-1]["seq"] + 1, **fields})
    manifest["expected"].append([fields[key] for key in ("id", "kind", "contract", "actor")])


@pytest.mark.parametrize(
    ("case", "verdict"),
    [
        ("independent", []),
        ("latest", []),
        ("dependent", ["stale-edit:e1:7"]),
    ],
)
def test_fixture_outcomes(case, verdict):
    assert score_fixture(FIXTURES, case) == verdict


@pytest.mark.parametrize("event_id", ["p1", "s1", "r1"])
def test_delayed_retries_leave_latest_current(replay, event_id):
    events, _, _ = replay
    last_edit = events.pop()
    events.append(dict(event(replay, event_id), seq=10))
    events.append(dict(last_edit, seq=11))
    assert score(replay) == []


def test_first_delivery_of_old_bytes_leaves_latest_current(replay):
    events, manifest, _ = replay
    send, receive = events[1:3]
    del events[1:3]
    events[-1:-1] = [send, receive]
    manifest["expected"][-1:-1] = manifest["expected"][1:3]
    del manifest["expected"][1:3]
    for seq, row in enumerate(events, 1):
        row["seq"] = seq
    assert score(replay) == []


@pytest.mark.parametrize("event_id", ["p1", "s1", "r1", "v1", "u1", "p2", "v2", "u2", "e2"])
def test_each_required_observation_can_be_missing(replay, event_id):
    replay[0].remove(event(replay, event_id))
    assert score(replay) == [f"incomplete:{event_id}:-"]


def test_completely_absent_trace_lists_all_required_observations(replay):
    events, manifest, _ = replay
    events.clear()
    assert score(replay) == [f"incomplete:{row[0]}:-" for row in manifest["expected"]]


def test_send_without_verified_use_and_absent_consumer(replay):
    events, manifest, _ = replay
    manifest["contracts"]["output"]["consumers"].append("reader-b")
    manifest["expected"] += [
        ["sb", "send", "output", "driver"],
        ["rb", "receive", "output", "reader-b"],
        ["vb", "verify", "output", "reader-b"],
        ["ub", "use", "output", "reader-b"],
    ]
    assert score(replay) == [
        "incomplete:sb:-", "incomplete:rb:-", "incomplete:vb:-", "incomplete:ub:-"
    ]
    events.append(dict(event(replay, "s1"), id="sb", recipient="reader-b", seq=11))
    assert score(replay) == ["incomplete:rb:-", "incomplete:vb:-", "incomplete:ub:-"]


def test_stale_use_without_stale_edit(replay):
    events, _, _ = replay
    events[4], events[5] = dict(events[5], seq=5), dict(events[4], seq=6)
    assert score(replay) == ["stale-use:u1:6"]


def test_stale_use_two_stale_edits_then_repair(replay):
    events, manifest, _ = replay
    events[4], events[5] = dict(events[5], seq=5), dict(events[4], seq=6)
    for event_id, seq in (("e1", 7), ("e3", 8)):
        events.insert(seq - 1, dict(
            event(replay, "e2"), id=event_id, seq=seq, use="u1",
            revision=event(replay, "p1")["revision"],
        ))
    for row in events[8:]:
        row["seq"] += 2
    manifest["expected"][6:6] = [
        ["e1", "edit", "output", "reader"], ["e3", "edit", "output", "reader"]
    ]
    stale = ["stale-use:u1:6", "stale-edit:e1:7", "stale-edit:e3:8"]
    assert score(replay) == stale
    events.remove(event(replay, "u1"))
    events.remove(event(replay, "v1"))
    assert score(replay) == stale[1:] + ["incomplete:v1:-", "incomplete:u1:-"]
    event(replay, "e2")["use"] = "unlisted"
    assert score(replay) == ["invalid:e2:12"]


@pytest.mark.parametrize("missing", ["p1", "p2"])
def test_missing_publication_in_history(replay, missing):
    events, manifest, artifacts = replay
    events[4], events[5] = dict(events[5], seq=5), dict(events[4], seq=6)
    last_bytes = b'{"name":"last"}\n'
    manifest["files"]["p3"] = "output/v3.json"
    artifacts["p3"] = last_bytes
    append_event(replay, id="p3", kind="publish", actor="writer", contract="output",
                 previous="p2", revision=sha256(last_bytes).hexdigest())
    assert score(replay) == ["stale-use:u1:6"]
    events.remove(event(replay, missing))
    assert score(replay) == [f"incomplete:{missing}:-"]
    event(replay, "p3")["previous"] = "p1"
    assert score(replay) == ["invalid:p3:11"]


def test_out_of_order_publications_with_missing_middle(replay):
    events, manifest, artifacts = replay
    manifest["expected"].insert(1, ["p0", "publish", "output", "writer"])
    manifest["files"]["p0"] = "output/v1.json"
    artifacts["p0"] = artifacts["p1"]
    manifest["expected"] = [row for row in manifest["expected"] if row[1] == "publish"]
    manifest["contracts"]["output"]["consumers"] = []
    p2 = dict(event(replay, "p2"), seq=1, previous="p0")
    p1 = dict(event(replay, "p1"), seq=2)
    events[:] = [p2, p1]
    assert score(replay) == ["invalid:p1:2"]


@pytest.mark.parametrize(
    ("event_id", "changes", "verdict"),
    [
        ("p1", {"actor": "reader"}, "invalid:p1:1"),
        ("p1", {"previous": "p2"}, "invalid:p1:1"),
        ("p2", {"previous": "p2"}, "invalid:p2:6"),
        ("p2", {"contract": "metadata"}, "invalid:p2:6"),
        ("p1", {"revision": "F" * 64}, "invalid:p1:1"),
        ("p1", {"revision": "a" * 63}, "invalid:p1:1"),
        ("p1", {"seq": True}, "invalid:p1:-"),
        ("p1", {"seq": 1.0}, "invalid:p1:-"),
        ("p1", {"seq": 0}, "invalid:p1:0"),
        ("s1", {"seq": 1}, "invalid:s1:1"),
        ("v1", {"seq": 2}, "invalid:v1:2"),
        ("u1", {"kind": "approval"}, "invalid:u1:5"),
        ("u1", {"kind": "edit", "use": "u2"}, "invalid:u1:5"),
        ("u1", {"ruling": "approved"}, "invalid:u1:5"),
        ("u1", {"verify": "absent"}, "invalid:u1:5"),
        ("u1", {"verify": "p1"}, "invalid:u1:5"),
        ("u1", {"verify": "v2"}, "invalid:u1:5"),
        ("u1", {"verify": []}, "invalid:u1:5"),
        ("s1", {"recipient": "stranger"}, "invalid:s1:2"),
        ("r1", {"publication": "p2"}, "invalid:r1:3"),
        ("v1", {"publication": "p2"}, "invalid:v1:4"),
        ("v2", {"revision": "0" * 64}, "invalid:v2:8"),
        ("u1", {"revision": "0" * 64}, "invalid:u1:5"),
        ("e2", {"use": "u1"}, "invalid:e2:10"),
        ("e2", {"id": "unlisted"}, "invalid:unlisted:10"),
        ("u1", {"id": ""}, "invalid:-:5"),
    ],
)
def test_rejects_malformed_event_identity_or_link(replay, event_id, changes, verdict):
    row = event(replay, event_id)
    original = row.copy()
    row.update(changes)
    assert score(replay) == [verdict]
    row.clear()
    row.update(original)
    assert score(replay) == []


def test_rejects_wrong_expected_kind_even_with_valid_event_fields(replay):
    row = event(replay, "e2")
    row["kind"] = "use"
    row["verify"] = row.pop("use")
    assert score(replay) == ["invalid:e2:10"]


@pytest.mark.parametrize("event_id", ["p1", "s1", "r1", "v1"])
def test_rejects_id_reuse_except_identical_delivery_or_publication(replay, event_id):
    fields = event(replay, event_id)
    retry = dict(fields, seq=11)
    if event_id != "v1":
        retry["revision"] = "0" * 64
    replay[0].append(retry)
    assert score(replay) == [f"invalid:{event_id}:11"]


@pytest.mark.parametrize(("event_id", "actor", "verdict"), [
    ("s1", "writer", "invalid:s1:2"), ("p1", "reader", "invalid:p1:1")
])
def test_rejects_forged_actor_even_when_manifest_agrees(replay, event_id, actor, verdict):
    event(replay, event_id)["actor"] = actor
    next(row for row in replay[1]["expected"] if row[0] == event_id)[3] = actor
    assert score(replay) == [verdict]


@pytest.mark.parametrize(("missing", "dependent"), [("p2", "v2"), ("s1", "r1"), ("r1", None)])
def test_rejects_unassigned_actor_in_absent_manifest_row(replay, missing, dependent):
    events, manifest, _ = replay
    events.remove(event(replay, missing))
    gaps = [f"incomplete:{missing}:-"]
    if dependent:
        events.remove(event(replay, dependent))
        gaps.append(f"incomplete:{dependent}:-")
    assert score(replay) == gaps

    next(row for row in manifest["expected"] if row[0] == missing)[3] = "stranger"
    assert score(replay) == ["invalid:-:-"]


def test_rejects_cross_recipient_receipt_even_when_both_are_assigned(replay):
    _, manifest, _ = replay
    manifest["contracts"]["output"]["consumers"].append("reader-b")
    append_event(replay, id="ub", kind="use", actor="reader-b", contract="output",
                 verify="v1", revision=event(replay, "v1")["revision"])
    event(replay, "r1")["recipient"] = "reader-b"
    assert score(replay) == ["invalid:r1:3"]
    event(replay, "r1").update(actor="reader-b", recipient="reader-b")
    manifest["expected"][2][3] = "reader-b"
    assert score(replay) == ["invalid:r1:3"]


def test_rejects_receipt_for_different_publication_with_same_bytes(replay):
    events, _, artifacts = replay
    artifacts["p2"] = artifacts["p1"]
    revision = event(replay, "p1")["revision"]
    for identifier in ("p2", "v2", "u2", "e2"):
        event(replay, identifier)["revision"] = revision
    p2 = event(replay, "p2")
    events.remove(p2)
    events.insert(2, p2)
    for seq, row in enumerate(events, 1):
        row["seq"] = seq
    assert score(replay) == []
    event(replay, "r1")["publication"] = "p2"
    assert score(replay) == ["invalid:r1:4"]


def test_rejects_cross_contract_publication_link_even_when_absent(replay):
    events, manifest, artifacts = replay
    manifest["contracts"]["metadata"] = {"producer": "writer", "initial": "m1", "consumers": []}
    manifest["files"]["m1"] = manifest["files"]["p1"]
    manifest["expected"].insert(1, ["m1", "publish", "metadata", "writer"])
    artifacts["m1"] = artifacts["p1"]
    metadata = dict(event(replay, "p1"), id="m1", contract="metadata", seq=2)
    for row in events[1:]:
        row["seq"] += 1
    events.insert(1, metadata)
    event(replay, "v1")["publication"] = "m1"
    assert score(replay) == ["invalid:v1:5"]
    events.remove(metadata)
    assert score(replay) == ["invalid:v1:5"]


def test_verification_checks_bytes_when_publication_observation_is_missing(replay):
    replay[0].remove(event(replay, "p2"))
    event(replay, "v2")["revision"] = event(replay, "p1")["revision"]
    assert score(replay) == ["invalid:v2:8"]


def test_revision_spelling_is_checked_even_with_a_missing_link(replay):
    replay[0].remove(event(replay, "v1"))
    event(replay, "u1")["revision"] = event(replay, "p1")["revision"].upper()
    assert score(replay) == ["invalid:u1:5"]


@pytest.mark.parametrize("revision_source", ["fabricated", "future"])
@pytest.mark.parametrize(("missing", "consumer"), [("v1", "u1"), ("u2", "e2")])
def test_rejects_impossible_revision_with_missing_link(replay, missing, consumer, revision_source):
    events, _, _ = replay
    events.remove(event(replay, missing))
    publication = event(replay, "p2")
    row = event(replay, consumer)
    if consumer == "e2":
        events.remove(row)
        events.insert(events.index(publication), row)
        row["seq"] = 6
        publication["seq"] = 7
    row["revision"] = "0" * 64 if revision_source == "fabricated" else publication["revision"]
    assert score(replay) == [f"invalid:{consumer}:{row['seq']}"]


def test_rejects_link_to_missing_publication_before_its_present_predecessor(replay):
    events, _, _ = replay
    events.remove(event(replay, "p2"))
    verify = event(replay, "v2")
    events.remove(verify)
    events.insert(0, verify)
    for seq, row in enumerate(events, 1):
        row["seq"] = seq
    assert score(replay) == ["invalid:v2:1"]


def test_scores_stale_use_of_earlier_revision_with_missing_verification(replay):
    events, _, _ = replay
    events.remove(event(replay, "v1"))
    use, publication = event(replay, "u1"), event(replay, "p2")
    events.remove(use)
    events.insert(events.index(publication) + 1, use)
    use["seq"] = 7
    assert score(replay) == ["stale-use:u1:7", "incomplete:v1:-"]


def test_missing_link_accepts_possible_middle_revision_for_its_contract(replay):
    events, manifest, artifacts = replay
    artifacts["p3"] = b'{"name":"last"}\n'
    manifest["files"]["p3"] = "output/v3.json"
    append_event(replay, id="p3", kind="publish", actor="writer", contract="output",
                 previous="p2", revision=sha256(artifacts["p3"]).hexdigest())
    manifest["contracts"]["metadata"] = {"producer": "writer", "initial": "m1", "consumers": []}
    manifest["expected"].insert(0, ["m1", "publish", "metadata", "writer"])
    artifacts["m1"] = b'{"metadata":true}\n'
    manifest["files"]["m1"] = "metadata/v1.json"
    metadata = sha256(artifacts["m1"]).hexdigest()
    metadata_publication = {"seq": 12, "id": "m1", "kind": "publish", "contract": "metadata",
                            "actor": "writer", "revision": metadata}
    events.append(metadata_publication)
    events.remove(event(replay, "p2"))
    events.remove(event(replay, "v2"))
    assert score(replay) == ["incomplete:p2:-", "incomplete:v2:-"]

    use, edit = event(replay, "u2"), event(replay, "e2")
    use["revision"] = edit["revision"] = event(replay, "p3")["revision"]
    assert score(replay) == ["invalid:u2:9"]

    events.remove(metadata_publication)
    events.insert(events.index(use), dict(metadata_publication, seq=7))
    use["revision"] = edit["revision"] = metadata
    assert score(replay) == ["invalid:u2:9"]


@pytest.mark.parametrize(("missing", "reference"), [("v2", "u2"), ("u2", "e2")])
def test_rejects_conflicting_revisions_for_same_missing_target(replay, missing, reference):
    replay[0].remove(event(replay, missing))
    first = event(replay, reference)
    append_event(replay, **dict(first, id="second", seq=11))
    assert score(replay) == [f"incomplete:{missing}:-"]

    second = event(replay, "second")
    second["revision"] = event(replay, "p1")["revision"]
    assert score(replay) == [f"invalid:second:{second['seq']}"]


@pytest.mark.parametrize("conflict", ["publication", "recipient"])
def test_rejects_conflicting_receipts_for_same_missing_send(replay, conflict):
    events, manifest, artifacts = replay
    events.remove(event(replay, "s1"))
    receipt = event(replay, "r1")
    append_event(replay, **dict(receipt, id="r2", seq=11))
    assert score(replay) == ["incomplete:s1:-"]

    second = event(replay, "r2")
    if conflict == "publication":
        artifacts["p2"] = artifacts["p1"]
        for identifier in ("p2", "v2", "u2", "e2"):
            event(replay, identifier)["revision"] = receipt["revision"]
        second["publication"] = "p2"
    else:
        manifest["contracts"]["output"]["consumers"].append("reader-b")
        manifest["expected"].append(["ub", "use", "output", "reader-b"])
        manifest["expected"][-2][3] = "reader-b"
        second.update(actor="reader-b", recipient="reader-b")
    assert score(replay) == ["invalid:r2:11"]


@pytest.mark.parametrize(("event_id", "missing"), [("u1", "v1"), ("e2", "u2")])
def test_rejects_use_or_edit_before_present_initial(replay, event_id, missing):
    events, _, _ = replay
    events.remove(event(replay, missing))
    early = event(replay, event_id)
    events.remove(early)
    events.insert(0, early)
    for seq, row in enumerate(events, 1):
        row["seq"] = seq
    verdict = [f"invalid:{event_id}:1"]
    assert score(replay) == verdict

    events.remove(event(replay, "p2"))
    assert score(replay) == verdict


@pytest.mark.parametrize("missing", [False, True])
@pytest.mark.parametrize("target", ["r1", "v1", "v2"])
def test_rejects_wrong_kind_consumer_or_order_of_references(replay, target, missing):
    events, manifest, _ = replay
    if target == "v1":
        manifest["contracts"]["output"]["consumers"].append("reader-b")
        manifest["expected"][3][3] = "reader-b"
        manifest["expected"].append(["ub", "use", "output", "reader-b"])
        event(replay, "v1")["actor"] = "reader-b"
    if missing:
        events.remove(event(replay, target))
    event(replay, "u1")["verify"] = target
    assert score(replay) == ["invalid:u1:5"]


def test_rejects_future_event_even_if_earlier_in_manifest(replay):
    events, _, _ = replay
    events[3], events[4] = dict(events[4], seq=4), dict(events[3], seq=5)
    assert score(replay) == ["invalid:u1:4"]


def test_rejects_bad_manifest_or_trace_shape(replay):
    events, manifest, artifacts = replay
    bad_manifests = [
        dict(manifest, ruling="approved"),
        dict(manifest, expected=manifest["expected"] + [manifest["expected"][0]]),
        dict(manifest, expected=[row for row in manifest["expected"] if row[1] != "use"]),
        dict(manifest, files={}),
        dict(manifest, contracts={"output": dict(manifest["contracts"]["output"], initial="p2")}),
    ]
    for bad in bad_manifests:
        assert score_trace(events, manifest=bad, artifacts=artifacts) == ["invalid:-:-"]
    assert score_trace({}, manifest=manifest, artifacts=artifacts) == ["invalid:-:-"]
    assert score_trace([False], manifest=manifest, artifacts=artifacts) == ["invalid:-:-"]


@pytest.fixture
def fixture_copy(tmp_path):
    return shutil.copytree(FIXTURES, tmp_path / "fixtures")


@pytest.mark.parametrize(
    ("path", "replacement", "verdict"),
    [
        ("latest/events.json", b"[", "invalid:-:-"),
        ("latest/events.json", b'[{"id":"x","id":"y"}]', "invalid:-:-"),
        ("latest/events.json", b"[NaN]", "invalid:-:-"),
        ("latest/manifest.json", b'{"invalid":"\xff"}', "invalid:-:-"),
        ("latest/manifest.json", b'{"contracts":{"output":1,"output":2}}', "invalid:-:-"),
        ("output/v1.json", b'{"label":', "invalid:-:-"),
        ("output/v1.json", b'{"label":"x","label":"x"}', "invalid:-:-"),
        ("output/v1.json", b'{"label":"\xff"}\n', "invalid:-:-"),
        ("output/v1.json", b'{"label":NaN}\n', "invalid:-:-"),
        ("output/v1.json", b'{"label":"y"}\n', "invalid:p1:1"),
        ("output/v1.json", b'{"label":"x"}', "invalid:p1:1"),
    ],
)
def test_rejects_bad_json_or_changed_bytes(fixture_copy, path, replacement, verdict):
    path = fixture_copy / path
    original = path.read_bytes()
    path.write_bytes(replacement)
    assert score_fixture(fixture_copy, "latest") == [verdict]
    path.write_bytes(original)
    assert score_fixture(fixture_copy, "latest") == []


@pytest.mark.parametrize(
    "path", ["missing.json", "output", "absolute", "C:/output/v1.json",
             "output/../output/v1.json", "output\\v1.json", "escape.json"]
)
def test_rejects_missing_nonregular_and_escaping_artifact_paths(fixture_copy, path, monkeypatch):
    outside = fixture_copy.parent / "outside.json"
    outside.write_bytes((fixture_copy / "output/v1.json").read_bytes())
    (fixture_copy / "escape.json").symlink_to(outside)
    manifest_path = fixture_copy / "latest/manifest.json"
    original = manifest_path.read_bytes()
    manifest = json.loads(original)
    manifest["files"]["p1"] = str(fixture_copy / "output/v1.json") if path == "absolute" else path
    manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
    read_bytes = Path.read_bytes

    def reject_directory_read(candidate):
        if candidate == fixture_copy / "output":
            pytest.fail("attempted to read a nonregular file")
        return read_bytes(candidate)

    monkeypatch.setattr(Path, "read_bytes", reject_directory_read)
    assert score_fixture(fixture_copy, "latest") == ["invalid:-:-"]
    manifest_path.write_bytes(original)
    assert score_fixture(fixture_copy, "latest") == []


def test_rejects_escaped_case_and_manifest_symlink(fixture_copy):
    assert score_fixture(fixture_copy, "latest/../latest") == ["invalid:-:-"]
    path = fixture_copy / "latest/manifest.json"
    outside = fixture_copy.parent / "manifest.json"
    path.rename(outside)
    path.symlink_to(outside)
    assert score_fixture(fixture_copy, "latest") == ["invalid:-:-"]
    path.unlink()
    outside.rename(path)
    assert score_fixture(fixture_copy, "latest") == []


@pytest.fixture
def pilot_api():
    from dependency_routing_pilot import Pilot, Refusal

    return Pilot, Refusal


@pytest.fixture
def pilot(pilot_api, fixture_copy):
    Pilot, _ = pilot_api
    return Pilot(fixture_copy, {
        "output": {"producer": "writer", "component": "shared", "consumers": ["reader"]},
        "metadata": {"producer": "other", "component": "meta", "consumers": ["independent"]},
    })


def assign_reader(pilot, assignment="reader-1", *, active=True):
    pilot.assign(assignment, "reader", "dynamic", "output", active=active)


def publish_revision(pilot, fixture_copy, steer, version=1, *, predecessor=None, **overrides):
    locator = f"output/v{version}.json"
    fields = dict(producer="writer", contract="output", event_id=f"p{version}",
                  predecessor=predecessor, locator=locator,
                  digest=sha256((fixture_copy / locator).read_bytes()).hexdigest(), steer=steer)
    return pilot.publish(**(fields | overrides))


def test_pilot_recipients(pilot, pilot_api, fixture_copy):
    _, Refusal = pilot_api
    assign_reader(pilot)
    pilot.assign("importer-1", "importer", "importing", "output")
    pilot.assign("runner-1", "runner", "running", "output")
    pilot.assign("reverse-1", "reverse", "reverse", "output")
    pilot.assign("inactive-1", "inactive", "importing", "output", active=False, confirmed=True)
    pilot.assign("independent-1", "independent", "importing", "metadata")
    facts = {
        "component_uses": [{"caller": "importing", "callee": "shared"},
                           {"caller": "shared", "callee": "reverse"}],
        "component_runs": [{"caller": "running", "callee": "shared"},
                           {"caller": "importing", "callee": "shared"}],
    }
    assert pilot.suggest("output", facts) == ("importer", "runner")
    pilot.assign("runner-1", "runner", "running", "output", confirmed=True)
    with pytest.raises(Refusal):
        pilot.assign("reader-2", "reader", "dynamic", "output")
    with pytest.raises(Refusal):
        pilot.assign("reader-1", "importer", "importing", "output", confirmed=True)
    with pytest.raises(Refusal):
        pilot.assign("writer-1", "writer", "shared", "output", confirmed=True)
    with pytest.raises(Refusal):
        pilot.suggest("unlisted", facts)

    sent = []
    assert publish_revision(pilot, fixture_copy, sent.append) == ()
    assert [(n["recipient"], n["assignment"]) for n in sent] == [
        ("reader", "reader-1"), ("runner", "runner-1")
    ]
    for assignment, actor in [("independent-1", "independent"), ("importer-1", "importer"),
                              ("inactive-1", "inactive"), ("reader-1", "runner")]:
        with pytest.raises(Refusal):
            pilot.verify(assignment, actor)
    with pytest.raises(Refusal):
        pilot.integrate("reader-1", "runner", sent[0]["new_revision"])


@pytest.mark.parametrize("contract", [
    {"producer": "writer", "component": "shared", "consumers": ["writer"]},
    {"producer": "writer", "component": "shared", "consumers": ["reader", "reader"]},
])
def test_pilot_rejects_ambiguous_contract(pilot_api, fixture_copy, contract):
    Pilot, Refusal = pilot_api
    with pytest.raises(Refusal):
        Pilot(fixture_copy, {"output": contract})


def test_pilot_competing_contracts(pilot_api, fixture_copy):
    Pilot, Refusal = pilot_api
    declaration = {"producer": "writer", "component": "shared", "consumers": ["reader"]}
    pilot = Pilot(fixture_copy, {"output": declaration, "metadata": dict(declaration, producer="other")})
    # Driver configuration is captured when the pilot opens.
    declaration["consumers"].clear()
    declaration["producer"] = "other"
    assign_reader(pilot)
    pilot.assign("reader-meta", "reader", "dynamic", "metadata")
    sent = []
    raw = (fixture_copy / "output/v1.json").read_bytes()
    digest = sha256(raw).hexdigest()
    (fixture_copy / "metadata.json").write_bytes(raw)
    publish_revision(pilot, fixture_copy, sent.append)
    pilot.publish("other", "metadata", "meta", None, "metadata.json", digest, sent.append)
    assert [(n["contract"], n["assignment"]) for n in sent] == [
        ("output", "reader-1"), ("metadata", "reader-meta")
    ]
    assert pilot.verify("reader-1", "reader") == (raw, digest)
    with pytest.raises(Refusal):
        pilot.receive("reader-meta", "reader", sent[0])
    with pytest.raises(Refusal):
        pilot.integrate("reader-meta", "reader", digest)
    assert pilot.verify("reader-meta", "reader") == (raw, digest)
    pilot.integrate("reader-meta", "reader", digest)


def test_pilot_order(pilot, pilot_api, fixture_copy):
    _, Refusal = pilot_api
    assign_reader(pilot)
    sent = []
    first = sha256((fixture_copy / "output/v1.json").read_bytes()).hexdigest()
    second = sha256((fixture_copy / "output/v2.json").read_bytes()).hexdigest()

    def publish(version=1, **fields):
        return publish_revision(pilot, fixture_copy, sent.append, version, **fields)

    with pytest.raises(Refusal):
        pilot.verify("reader-1", "reader")
    with pytest.raises(Refusal):
        publish(predecessor=first)
    publish()
    assert pilot.verify("reader-1", "reader")[1] == first
    (fixture_copy / "copy.json").write_bytes((fixture_copy / "output/v1.json").read_bytes())
    outside = fixture_copy.parent / "outside.json"
    outside.write_bytes((fixture_copy / "output/v2.json").read_bytes())
    (fixture_copy / "escape.json").symlink_to(outside)
    for fields in ({"producer": "reader"}, {"predecessor": None}, {"predecessor": "0" * 64},
                   {"contract": "unknown"}, {"contract": "metadata"}, {"event_id": "p1"},
                   {"contract": "metadata", "producer": "other", "predecessor": None, "event_id": "p1"},
                   {"locator": "copy.json", "digest": first}, {"digest": "0" * 64},
                   *({"locator": path} for path in ["missing.json", "output", "escape.json",
                                                     str(outside), "../outside.json", "C:/artifact"])):
        with pytest.raises(Refusal):
            publish(2, **({"predecessor": first} | fields))
        assert len(sent) == 1
        pilot.integrate("reader-1", "reader", first)

    publish(2, predecessor=first)
    assert (fixture_copy / "output/v1.json").read_bytes() == b'{"label":"x"}\n'
    assert publish() == ()  # Even after a successor, an exact retry has no effect.
    with pytest.raises(Refusal):
        publish(2, predecessor=first, event_id="fork")
    old_path = fixture_copy / "output/v1.json"
    old_bytes = old_path.read_bytes()
    old_path.write_bytes(b'{"name":"third"}\n')
    with pytest.raises(Refusal):
        publish(predecessor=second, event_id="replacement")
    old_path.write_bytes(old_bytes)
    assert len(sent) == 2
    old, current = sent
    assert current == {"id": "p2", "contract": "output", "recipient": "reader",
                       "assignment": "reader-1", "old_revision": first, "new_revision": second,
                       "locator": "output/v2.json", "action": "verify"}
    for field in current:
        with pytest.raises(Refusal):
            pilot.receive("reader-1", "reader", current | {field: "forged"})
    with pytest.raises(Refusal):
        pilot.receive("reader-1", "reader", current | {"approved": True})
    with pytest.raises(Refusal):
        pilot.receive("reader-1", "writer", current)
    for notice in (current, old, old):
        pilot.receive("reader-1", "reader", json.loads(json.dumps(notice)))
    for digest in (first, second):
        with pytest.raises(Refusal):
            pilot.integrate("reader-1", "reader", digest)
    assert pilot.verify("reader-1", "reader")[1] == second
    pilot.integrate("reader-1", "reader", second)


@pytest.mark.parametrize("resumed", ["Claude Code", "Codex"])
def test_pilot_recovery(pilot, pilot_api, fixture_copy, resumed):
    _, Refusal = pilot_api
    assign_reader(pilot)
    pilot.assign("watcher-1", "watcher", "dynamic", "output", confirmed=True)
    sent = []

    def steer(notice):
        if notice["recipient"] == "reader":
            sent.append(notice.copy())
            notice["locator"] = "mutated by adapter"
            raise TimeoutError("delivery unknown")
        sent.append(notice)

    assert publish_revision(pilot, fixture_copy, steer) == ("reader-1",)
    assert [n["recipient"] for n in sent] == ["reader", "watcher"]
    pilot.receive("reader-1", "reader", sent[0])  # A timeout can still deliver later.
    _, first = pilot.verify("reader-1", "reader")
    publish_revision(pilot, fixture_copy, lambda notice: None, 2, predecessor=first)
    assign_reader(pilot, active=False)
    assign_reader(pilot, resumed)
    raw = (fixture_copy / "output/v2.json").read_bytes()
    second = sha256(raw).hexdigest()
    with pytest.raises(Refusal):
        pilot.receive(resumed, "reader", sent[0])
    with pytest.raises(Refusal):
        pilot.verify("reader-1", "reader")
    with pytest.raises(Refusal):
        assign_reader(pilot)
    with pytest.raises(Refusal):
        pilot.integrate(resumed, "reader", second)

    path = fixture_copy / "output/v2.json"
    path.write_bytes(raw + b" ")
    with pytest.raises(Refusal):
        pilot.verify(resumed, "reader")
    path.write_bytes(raw)
    assert pilot.verify(resumed, "reader") == (raw, second)
    with pytest.raises(Refusal):
        pilot.integrate(resumed, "reader", first)
    path.write_bytes(raw + b" ")
    with pytest.raises(Refusal):
        pilot.integrate(resumed, "reader", second)
    path.unlink()
    with pytest.raises(Refusal):
        pilot.integrate(resumed, "reader", second)
    path.write_bytes(raw)
    assert pilot.verify(resumed, "reader") == (raw, second)
    pilot.integrate(resumed, "reader", second)


def test_pilot_dependent_history(pilot, fixture_copy, replay):
    expected, manifest, _ = replay
    assign_reader(pilot)
    sent, observed, artifacts = [], [], {}
    for row in expected:
        kind, revision = row["kind"], row["revision"]
        if kind == "publish":
            identifier = row["id"]
            locator = manifest["files"][identifier]
            raw = (fixture_copy / locator).read_bytes()
            revision = sha256(raw).hexdigest()
            pilot.publish(row["actor"], row["contract"], identifier, row.get("previous") and digest,
                          locator, revision, sent.append)
            artifacts[identifier] = raw
        elif kind == "send":
            notice, = sent
            assert (notice["id"], notice["recipient"]) == (row["publication"], row["recipient"])
            revision = notice["new_revision"]
        elif kind == "receive":
            pilot.receive("reader-1", row["actor"], sent.pop())
        elif kind == "verify":
            raw, digest = pilot.verify("reader-1", row["actor"])
            assert raw == artifacts[row["publication"]]
            revision = digest
        else:
            revision = digest
            if kind == "edit":
                pilot.integrate("reader-1", row["actor"], digest)
        observed.append(dict(row, revision=revision))
    assert score_trace(observed, manifest=manifest, artifacts=artifacts) == []
