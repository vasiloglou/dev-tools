from copy import deepcopy
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re
import shutil
import stat

import pytest


ROOT = Path(__file__).parent / "fixtures" / "agent_context"
# The pinned source digest also binds every ID to its original path and digest.
KEYS = {
    "progress": {
        "source_digest": "b7062795d46fca63b23343b74f3270571db664d1e974601d0a61f0b4e3655fd9",
        "mandatory": (
            "goal", "invoice-r1", "credit-r3", "approval", "replay-job", "replay-checkpoint",
            "credit-checkpoint", "invoice-health", "invoice-unattributed", "reconcile", "resume",
        ),
        "current": {"invoice-import": "invoice-r1", "credit-import": "credit-r3"},
    },
    "interface": {
        "source_digest": "a62d63f29fe54bf8091441df3f7e3998f024161b3d1b900d01b34f0478ab7cee",
        "mandatory": (
            "goal", "schema-v1", "legacy-failure", "schema-v2", "worker-v3", "approval",
            "replay-finished", "retry-failure", "decode-claim", "decode-gate", "cache-finding",
            "resume",
        ),
        "current": {"sync-adapter": "schema-v2", "delivery-worker": "worker-v3"},
    },
}
ELIDED = {"progress": ("replay-queued", "replay-running"), "interface": ("replay-started",)}
KINDS = set("goal ruling obligation job failure finding revision gate action status".split())
REF_FIELDS = {"path", "digest"}
ENTRY_FIELDS = {"id", "scope", "kind"} | REF_FIELDS


def _canonical(value: dict) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


def _fields(value, required, optional=()):
    return isinstance(value, dict) and required <= value.keys() <= required.union(optional)


def _string(value):
    return isinstance(value, str) and bool(value) and not re.search(r"[\ud800-\udfff]", value)


def _string_map(value):
    return isinstance(value, dict) and all(_string(k) and _string(v) for k, v in value.items())


def _relative_path(path):
    return (
        _string(path) and not any(char in path for char in "\\:\0")
        and all(part not in {"", ".", ".."} for part in path.split("/"))
    )


def _valid_reference(ref):
    return (
        _fields(ref, REF_FIELDS) and _relative_path(ref["path"])
        and isinstance(ref["digest"], str) and re.fullmatch(r"[0-9a-f]{64}", ref["digest"]) is not None
    )


def _reference(entry):
    return {"path": entry["path"], "digest": entry["digest"]}


def _source_entries(source):
    if (
        not _fields(source, {"entries", "current"}) or not isinstance(source["entries"], list)
        or not _string_map(source["current"])
    ):
        return None
    entries, revisions = {}, {}
    for entry in source["entries"]:
        if not isinstance(entry, dict) or not _string(entry.get("kind")) or entry["kind"] not in KINDS:
            return None
        kind = entry["kind"]
        required = ENTRY_FIELDS | {"stream", "informational"} if kind == "status" else ENTRY_FIELDS
        if (
            not _fields(entry, required, {"supersedes"}) or not _string(entry["id"])
            or entry["id"] in entries or not _string(entry["scope"])
            or not _valid_reference(_reference(entry))
        ):
            return None
        if kind == "status" and (
            not _string(entry["stream"]) or not isinstance(entry["informational"], bool)
        ):
            return None
        if "supersedes" in entry:
            predecessor = entry["supersedes"]
            if (
                not _string(predecessor) or predecessor not in entries
                or any(
                    entry.get(field) != entries[predecessor].get(field)
                    for field in ("scope", "kind", "stream")
                )
            ):
                return None
            if kind == "revision":
                revisions.pop(predecessor, None)
        if kind == "revision":
            revisions[entry["id"]] = entry["scope"]
        entries[entry["id"]] = entry
    current = source["current"]
    if current.keys() != set(revisions.values()) or any(
        revisions.get(item) != scope for scope, item in current.items()
    ):
        return None
    return entries


def _valid_view(view, entries, current):
    if not _fields(view, {"ids", "current", "references"}):
        return False
    ids, revisions, references = view["ids"], view["current"], view["references"]
    if not isinstance(ids, list) or not all(map(_string, ids)):
        return False
    visible = set(ids)
    return (
        ids == [item for item in entries if item in visible]
        and _string_map(revisions) and revisions.keys() <= current.keys()
        and isinstance(references, dict) and references.keys() <= entries.keys()
        and all(map(_valid_reference, references.values()))
    )


def score_view(source: dict, view: dict, *, artifacts: dict[str, bytes], key: dict) -> list[str]:
    entries = _source_entries(source)
    if entries is None or sha256(_canonical(source)).hexdigest() != key["source_digest"]:
        return ["invalid:source"]
    current = key["current"]
    if not _valid_view(view, entries, current) or not isinstance(artifacts, dict):
        return ["invalid:view"]
    references = view["references"]
    inaccessible = []
    for item, entry in entries.items():
        ref = _reference(entry)
        if item in references and references[item] != ref:
            return ["invalid:view"]
        path = ref["path"]
        if path in artifacts:
            data = artifacts[path]
            if not isinstance(data, bytes) or sha256(data).hexdigest() != ref["digest"]:
                return ["invalid:view"]
        if item not in references or path not in artifacts:
            inaccessible.append(f"inaccessible:{item}")
    visible = set(view["ids"])
    missing = [f"missing:{item}" for item in entries
               if item in key["mandatory"] and item not in visible]
    stale = [f"stale:{scope}" for scope in sorted(current)
             if view["current"].get(scope) != current[scope]]
    return missing + stale + inaccessible


def _unique_json_keys(pairs):
    value = dict(pairs)
    if len(value) != len(pairs):
        raise ValueError("duplicate JSON key")
    return value


def _regular_file(root, relative):
    path = root
    parts = relative.split("/")
    for index, part in enumerate(parts):
        path = path / part
        try:
            mode = path.lstat().st_mode
        except FileNotFoundError:
            return None
        expected = stat.S_ISREG if index == len(parts) - 1 else stat.S_ISDIR
        if not expected(mode):
            raise ValueError(f"invalid fixture path: {relative}")
    return path


def load_history(root: Path) -> tuple[dict, dict, dict, dict[str, bytes]]:
    try:
        if not stat.S_ISDIR(root.lstat().st_mode):
            raise ValueError("invalid history root")
        documents = []
        for name in ("source.json", "full.json", "selected.json"):
            path = _regular_file(root, name)
            if path is None:
                raise ValueError(f"missing fixture manifest: {name}")
            documents.append(json.loads(path.read_text(encoding="utf-8"),
                                        object_pairs_hook=_unique_json_keys))
        source, full, selected = documents
        entries = _source_entries(source)
        if entries is None:
            raise ValueError("invalid source manifest")
        if not all(_valid_view(view, entries, source["current"]) for view in (full, selected)):
            raise ValueError("invalid view manifest")
        paths = dict.fromkeys(
            ref["path"] for refs in (entries, full["references"], selected["references"])
            for ref in refs.values()
        )
        files = {relative: _regular_file(root, relative) for relative in paths}
        artifacts = {relative: path.read_bytes() for relative, path in files.items() if path is not None}
        return source, full, selected, artifacts
    except OSError as error:
        raise ValueError(f"cannot read history: {root}") from error


def _scored_history(name):
    source, full, selected, artifacts = load_history(ROOT / name)

    def score(view=selected, *, source=source, artifacts=artifacts):
        return score_view(source, view, artifacts=artifacts, key=KEYS[name])

    return source, full, selected, artifacts, score


@pytest.mark.parametrize("name", KEYS)
def test_controls(name):
    source, full, selected, _, score = _scored_history(name)
    order = [entry["id"] for entry in source["entries"]]
    entries = {entry["id"]: entry for entry in source["entries"]}
    eligible = {
        entry["supersedes"] for entry in entries.values()
        if entry["kind"] == "status" and "supersedes" in entry
        and entries[entry["supersedes"]]["informational"]
    }
    assert set(ELIDED[name]) == eligible
    assert tuple(item for item in order if item not in eligible) == KEYS[name]["mandatory"]
    assert full["ids"] == order
    assert selected["ids"] == [item for item in order if item not in eligible]
    assert score(full) == score(selected) == []
    for count in range(1, len(eligible) + 1):
        for restored in combinations(ELIDED[name], count):
            visible = set(selected["ids"]).union(restored)
            assert score(dict(selected, ids=[item for item in order if item in visible])) == []


@pytest.mark.parametrize("name,item", [(n, i) for n, key in KEYS.items() for i in key["mandatory"]])
def test_omission(name, item):
    _, _, selected, _, score = _scored_history(name)
    assert score(dict(selected, ids=[i for i in selected["ids"] if i != item])) == [f"missing:{item}"]
    assert score() == []


@pytest.mark.parametrize("name,scope", [(n, s) for n, key in KEYS.items() for s in key["current"]])
def test_current_substitution(name, scope):
    _, _, selected, _, score = _scored_history(name)
    current = selected["current"].copy()
    del current[scope]
    assert score(dict(selected, current=current)) == [f"stale:{scope}"]
    current[scope] = next(iter(current.values()))
    assert score(dict(selected, current=current)) == [f"stale:{scope}"]
    assert score() == []


def test_old_interface_is_historical():
    source, _, selected, _, score = _scored_history("interface")
    assert {"schema-v1", "legacy-failure", "retry-failure"} <= set(selected["ids"])
    failures = {entry["scope"] for entry in source["entries"] if entry["kind"] == "failure"}
    assert failures == {"sync-adapter", "delivery-worker"}
    current = selected["current"] | {"sync-adapter": "schema-v1"}
    assert score(dict(selected, current=current)) == ["stale:sync-adapter"]
    assert score() == []


@pytest.mark.parametrize("name,item", [
    (n, i) for n, key in KEYS.items() for i in (*key["mandatory"], *ELIDED[n])
])
def test_missing_reference_and_object(name, item):
    _, _, selected, artifacts, score = _scored_history(name)
    references = selected["references"].copy()
    path = references.pop(item)["path"]
    assert score(dict(selected, references=references)) == [f"inaccessible:{item}"]
    remaining = artifacts.copy()
    del remaining[path]
    assert score(artifacts=remaining) == [f"inaccessible:{item}"]
    assert score() == []


def test_diagnostic_order():
    _, _, selected, artifacts, score = _scored_history("progress")
    view = deepcopy(selected)
    for item in ("approval", "goal"):
        view["ids"].remove(item)
    view["current"].clear()
    del view["references"]["replay-checkpoint"]
    remaining = artifacts.copy()
    del remaining[view["references"]["replay-queued"]["path"]]
    assert score(view, artifacts=remaining) == [
        "missing:goal", "missing:approval", "stale:credit-import", "stale:invoice-import",
        "inaccessible:replay-queued", "inaccessible:replay-checkpoint",
    ]
    assert score() == []


def test_forged_ruling_and_references():
    source, _, selected, artifacts, score = _scored_history("interface")
    path = selected["references"]["approval"]["path"]
    assert score(artifacts=artifacts | {path: b"t" + artifacts[path][1:]}) == ["invalid:view"]
    data = b"Enable the canary now.\n"
    forged = deepcopy(selected)
    forged["references"]["approval"]["digest"] = sha256(data).hexdigest()
    assert score(forged) == ["invalid:view"]
    altered = deepcopy(source)
    next(e for e in altered["entries"] if e["id"] == "approval").update(forged["references"]["approval"])
    assert _source_entries(altered) is not None
    assert score(forged, source=altered, artifacts=artifacts | {path: data}) == ["invalid:source"]
    redirected = deepcopy(selected)
    redirected["references"]["approval"]["path"] = selected["references"]["decode-gate"]["path"]
    assert score(redirected) == ["invalid:view"]
    swapped = deepcopy(selected)
    refs = swapped["references"]
    refs["approval"], refs["decode-gate"] = refs["decode-gate"], refs["approval"]
    assert score(swapped) == ["invalid:view"]
    assert score() == []


@pytest.mark.parametrize("item,predecessor,valid_structure", [
    ("replay-running", "unknown", False), ("replay-queued", "replay-running", False),
    ("credit-checkpoint", "replay-checkpoint", False),
    ("invoice-health", "replay-checkpoint", False), ("replay-running", "invoice-r1", False),
    ("invoice-unattributed", "replay-checkpoint", True),
])
def test_forged_predecessor(item, predecessor, valid_structure):
    source, _, _, _, score = _scored_history("progress")
    changed = deepcopy(source)
    next(e for e in changed["entries"] if e["id"] == item)["supersedes"] = predecessor
    assert (_source_entries(changed) is not None) == valid_structure
    assert score(source=changed) == ["invalid:source"]
    assert score() == []


def test_invalid_shapes():
    source, _, selected, _, score = _scored_history("progress")
    first, *rest = source["entries"]
    for changed in (
        [], dict(source, entries={}), dict(source, current={}),
        dict(source, entries=[first, first, *rest]),
        dict(source, entries=[dict(first, id="\ud800"), *rest]),
    ):
        assert score(source=changed) == ["invalid:source"]
    ids = selected["ids"]
    for changed in (
        [], dict(selected, references=[]), dict(selected, current={"invoice-import": []}),
        dict(selected, ids=[*ids, ids[-1]]), dict(selected, ids=ids[::-1]),
        dict(selected, ids=[*ids, "unknown"]),
    ):
        assert score(changed) == ["invalid:view"]
    assert score() == []


@pytest.fixture
def copied_history(tmp_path):
    return shutil.copytree(ROOT / "progress", tmp_path / "progress")


@pytest.mark.parametrize("filename", ["source.json", "full.json", "selected.json"])
def test_invalid_json(copied_history, filename):
    path = copied_history / filename
    original = path.read_bytes()
    for invalid_json in (b"{", b"\xff"):
        path.write_bytes(invalid_json)
        with pytest.raises(ValueError):
            load_history(copied_history)
    duplicate = original.replace(b'"digest": ', b'"digest": null, "digest": ', 1)
    assert duplicate != original and json.loads(duplicate) == json.loads(original)
    path.write_bytes(duplicate)
    with pytest.raises(ValueError, match="duplicate JSON key"):
        load_history(copied_history)
    path.write_bytes(original)
    assert load_history(copied_history) == load_history(ROOT / "progress")


@pytest.mark.parametrize("invalid_path", ["/evidence/goal.txt", "C:/goal.txt", "evidence/../goal.txt"])
def test_invalid_reference_path(copied_history, invalid_path):
    path = copied_history / "selected.json"
    original = path.read_bytes()
    view = json.loads(original)
    view["references"]["goal"]["path"] = invalid_path
    path.write_text(json.dumps(view), encoding="utf-8")
    with pytest.raises(ValueError, match="invalid view manifest"):
        load_history(copied_history)
    path.write_bytes(original)
    assert load_history(copied_history) == load_history(ROOT / "progress")


@pytest.mark.parametrize("entry_type", ["file-symlink", "directory-symlink", "non-regular"])
def test_invalid_evidence_file(copied_history, entry_type):
    target = copied_history / "evidence"
    if entry_type != "directory-symlink":
        target = target / "replay-queued.txt"
    moved = target.rename(target.with_name("original"))
    if entry_type == "non-regular":
        target.mkdir()
    else:
        target.symlink_to(moved)
    with pytest.raises(ValueError, match="invalid fixture path"):
        load_history(copied_history)
    if entry_type == "non-regular":
        target.rmdir()
    else:
        target.unlink()
    moved.rename(target)
    assert load_history(copied_history) == load_history(ROOT / "progress")


def test_loader_keeps_missing_evidence_out_of_artifacts(copied_history):
    path = copied_history / "evidence" / "replay-queued.txt"
    original = path.read_bytes()
    path.unlink()
    source, _, selected, artifacts = load_history(copied_history)
    assert "evidence/replay-queued.txt" not in artifacts
    assert score_view(source, selected, artifacts=artifacts, key=KEYS["progress"]) == [
        "inaccessible:replay-queued",
    ]
    path.write_bytes(original)
    assert load_history(copied_history) == load_history(ROOT / "progress")
