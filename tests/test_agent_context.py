from copy import deepcopy
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re
import shutil
import stat

import pytest

from test_handoff import commit, fill, git, handoff, repo, run, write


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


# Phase 2 exercises the real CLI and uses the unmodified C1 key to score its output.

@pytest.fixture
def pilot(repo, monkeypatch):
    monkeypatch.setattr(handoff, "SETTINGS", dict(handoff.DEFAULT_SETTINGS, base_branch="base"))
    git(repo, "branch", "main", "base")
    write(repo, ".gitignore", "local-cache/\n")
    write(repo, "local-cache/result", "A required local result.\n")
    commit(repo)
    note = handoff.write_note(repo, base="base", sender="claude", to="codex", machine="same")
    fill(note, handoff.HUMAN_SECTIONS, "Review the unclassified note and run the café tests.")
    commit(repo)
    return repo, note


def _companion(pilot, *, entries=(), current=None):
    repo, note = pilot
    return dict(version=1, branch=git(repo, "branch", "--show-current"), head=git(repo, "rev-parse", "HEAD"),
                note_sha256=sha256(note.read_bytes()).hexdigest(), entries=list(entries), current=current or {})


def _pin(pilot, source):
    _, note = pilot
    data = source if isinstance(source, bytes) else _canonical(source)
    note.with_suffix(".context.json").write_bytes(data)
    return sha256(data).hexdigest()


def _invoke(pilot, pin, *options, json_output=True):
    output = ("--json",) if json_output else ()
    return run(pilot[0], "takeover", *output, "--context-sha256", pin, *options)


def _context(pilot, pin, *options, json_output=True):
    result = _invoke(pilot, pin, *options, json_output=json_output)
    assert result.returncode == 0, result.stderr
    assert not result.stderr
    wire = result.stdout.encode()
    if json_output:
        report = json.loads(wire)
        assert report["ready"]
        assert wire == _canonical(report) + b"\n"
        context = report.pop("context")
    else:
        assert "ready to continue" in result.stdout.lower()
        encoded = wire.split(b"\nContext: ", 1)[1].removesuffix(b"\n")
        context = json.loads(encoded)
        assert encoded == _canonical(context)
    return context, wire


def _refused(result, reason, *private):
    assert result.returncode != 0
    assert not result.stdout
    assert reason in result.stderr
    assert all(value not in result.stderr for value in private)


@pytest.mark.parametrize("report", [{}, {"context": {"mode": "stale"}, "ready": True}])
def test_pilot_context_json_merges_report(report, capsys):
    context = {"note": "café", "mode": "full"}
    handoff._print_context(report, context, True)
    wire = capsys.readouterr().out.encode()
    expected = report | {"context": context}
    assert json.loads(wire, object_pairs_hook=handoff._context_object) == expected
    assert wire == _canonical(expected) + b"\n"


@pytest.mark.parametrize("name", KEYS)
def test_pilot_c1_history(pilot, name):
    source, full, selected, artifacts, score = _scored_history(name)
    entries = [entry | {"text": artifacts[entry["path"]].decode()} for entry in source["entries"]]
    pin = _pin(pilot, _companion(pilot, entries=entries, current=source["current"]))
    repo, note = pilot
    paths = [note, note.with_suffix(".inventory.json"), note.with_suffix(".context.json")]
    before = {path: path.read_bytes() for path in paths}
    default = json.loads(run(repo, "takeover", "--json").stdout)
    assert default["ready"]
    for mode, expected, options in (
        ("full", full, ()), ("selected", selected, ("--context-bytes", "50000")),
    ):
        context, wire = _context(pilot, pin, *options)
        actual = {key: context[key] for key in expected}
        assert actual == expected
        assert score(actual) == []
        assert context["mode"] == mode
        assert context["note"] == before[note].decode()
        assert context["inventory"] == json.loads(before[paths[1]])
        assert context["events"] == {item: artifacts[ref["path"]].decode()
                                     for item, ref in expected["references"].items() if item in expected["ids"]}
        report = json.loads(wire)
        del report["context"]
        assert report == default
        assert _context(pilot, pin, *options)[1] == wire
    history = ("schema-v1", "legacy-failure", "retry-failure") if name == "interface" else ()
    for item in (*ELIDED[name], *history):
        lookup, _ = _context(pilot, pin, "--context-id", item)
        assert lookup == {"mode": "lookup", "event": next(e for e in entries if e["id"] == item),
                          "reference": full["references"][item]}
    assert {path: path.read_bytes() for path in paths} == before
    assert git(repo, "status", "--porcelain") == f"?? {paths[-1].relative_to(repo)}"


def _event(item, text=None, *, kind="status", scope="répartition", stream="ジョブ", **fields):
    text = text if text is not None else f"{item} — résultat en attente 🔧\n"
    event = dict(id=item, scope=scope, kind=kind, path=f"evidence/{item}.txt",
                 digest=sha256(text.encode()).hexdigest(), text=text)
    if kind == "status":
        event.update(stream=stream, informational=True)
    return event | fields


def test_pilot_budget_and_competing_evidence(pilot):
    entries = [
        _event("old"), _event("latest", supersedes="old"),
        _event("ambiguous-old", informational=False), _event("after-ambiguous", supersedes="ambiguous-old"),
        _event("before-ambiguous"), _event("ambiguous-new", informational=False, supersedes="before-ambiguous"),
        _event("competing"), _event("left", supersedes="competing"), _event("right", supersedes="competing"),
        _event("left-update", supersedes="left"),
        _event("other-stream", stream="別"), _event("other-scope", scope="région"),
        _event("unlinked"), _event("contradiction", kind="failure"),
    ]
    pin = _pin(pilot, _companion(pilot, entries=entries))
    full, _ = _context(pilot, pin)
    selected, _ = _context(pilot, pin, "--context-bytes", "50000")
    assert selected["ids"] == [entry["id"] for entry in entries[1:]]
    assert full["ids"] == [entry["id"] for entry in entries]
    assert full["references"] == selected["references"] == {e["id"]: _reference(e) for e in entries}
    assert len(_canonical(selected)) < len(_canonical(full))
    size = len(_canonical(selected))
    assert size > len(_canonical(selected).decode())
    for json_output in (True, False):
        exact, wire = _context(pilot, pin, "--context-bytes", str(size), json_output=json_output)
        assert exact == selected and "résultat".encode() in wire
        for limit in (size - 1, 0):
            fallback, _ = _context(pilot, pin, "--context-bytes", str(limit), json_output=json_output)
            assert fallback == full | {"overflow": "selected context exceeds the byte budget"}


@pytest.mark.parametrize("alter,reason", [
    (lambda d: d.update(version=True), "schema"),
    (lambda d: d.update(version=2), "schema"),
    (lambda d: d.update(extra=True), "schema"),
    (lambda d: d.update(entries={}), "schema"),
    (lambda d: d.update(current=[]), "schema"),
    (lambda d: d.update(branch="another"), "binding"),
    (lambda d: d.update(head=d["head"][:12]), "binding"),
    (lambda d: d.update(note_sha256="0" * 64), "binding"),
    (lambda d: d["entries"][0].update(text=3), "event"),
    (lambda d: d["entries"][0].update(text="\ud800"), "event"),
    (lambda d: d["entries"][0].update(text="wrong bytes"), "digest"),
    (lambda d: d["entries"][0].update(digest="not-a-digest"), "digest"),
    (lambda d: d["entries"][0].update(kind=[]), "event"),
    (lambda d: d["entries"][0].update(kind="summary"), "event"),
    (lambda d: d["entries"][0].update(informational=1), "event"),
    (lambda d: d["entries"][0].update(stream=""), "event"),
    (lambda d: d["entries"][0].update(scope=False), "event"),
    (lambda d: d["entries"][0].update(id=""), "event"),
    (lambda d: d["entries"][0].update(extra="unexpected"), "event"),
    (lambda d: d["entries"][0].pop("informational"), "event"),
    (lambda d: d["entries"][1].update(id="first"), "duplicate"),
    (lambda d: d["entries"][1].update(path=d["entries"][0]["path"]), "duplicate"),
    (lambda d: d["entries"][1].update(supersedes="missing"), "link"),
    (lambda d: d["entries"][0].update(supersedes="second"), "link"),
    (lambda d: d["entries"][1].update(scope="another scope"), "link"),
    (lambda d: d["entries"][1].update(stream="another stream"), "link"),
    (lambda d: d["entries"][1].update(supersedes=[]), "link"),
    (lambda d: d["entries"][2].update(supersedes="first"), "link"),
    (lambda d: d.update(current={"répartition": "r0"}), "current"),
    (lambda d: d.update(current={"répartition": ["r1"]}), "current"),
    (lambda d: d["current"].update(other="first"), "current"),
    (lambda d: d["current"].clear(), "current"),
    (lambda d: d["entries"].append(_event("r2", kind="revision", supersedes="r0")), "ambiguous"),
    (lambda d: d["entries"].append(_event("unlinked", kind="revision")), "ambiguous"),
])
def test_pilot_invalid_sources(pilot, alter, reason):
    entries = [_event("first"), _event("second", supersedes="first"),
               _event("r0", kind="revision"), _event("r1", kind="revision", supersedes="r0")]
    doc = _companion(pilot, entries=entries, current={"répartition": "r1"})
    alter(doc)
    pin = _pin(pilot, json.dumps(doc).encode())
    _refused(_invoke(pilot, pin), reason)


def test_pilot_handoff_reference_forbids_colons_anywhere():
    reference = Path(__file__).resolve().parents[1] / "skills/dev-handoff/references/handoff.md"
    assert b"Colons are invalid anywhere in `path`." in reference.read_bytes()


@pytest.mark.parametrize("path", ["evidence/./file", "evidence/../file", "evidence\\file", "C:/file",
                                 "evidence/2026-12-11T10:00:00Z.txt",
                                 "/file", "evidence//file", "evidence/", "", "evidence/\0file"])
def test_pilot_invalid_logical_path(pilot, path):
    pin = _pin(pilot, _companion(pilot, entries=[_event("first", path=path)]))
    _refused(_invoke(pilot, pin), "path")


@pytest.mark.parametrize("change", ["invalid JSON", "invalid UTF-8", "duplicate", "wrong digest"])
def test_pilot_checks_exact_raw_companion(pilot, change):
    raw = _canonical(_companion(pilot, entries=[_event("first")]))
    if change == "invalid JSON":
        raw = raw[:-1]
    if change == "invalid UTF-8":
        raw = raw[:-1] + b"\xff"
    if change == "duplicate":
        raw = raw.replace(b'"kind":"status"', b'"kind":null,"kind":"status"')
    pin = _pin(pilot, raw)
    if change == "wrong digest":
        pin = "0" * 64
    _refused(_invoke(pilot, pin), "digest" if change == "wrong digest" else "JSON")


@pytest.mark.parametrize("target", ["note", "context", "inventory", "parent"])
@pytest.mark.parametrize("change", ["missing", "symlink", "directory"])
def test_pilot_checks_checkout_files_before_reading(pilot, target, change, tmp_path):
    _, note = pilot
    pin = _pin(pilot, _companion(pilot))
    path = {"note": note, "context": note.with_suffix(".context.json"),
            "inventory": note.with_suffix(".inventory.json"), "parent": note.parent}[target]
    moved = path.rename(tmp_path / "outside")
    if change == "symlink":
        path.symlink_to(moved, target_is_directory=moved.is_dir())
    elif change == "directory":
        path.mkdir()
    _refused(_invoke(pilot, pin, "--context-id", "hidden"), "regular checkout file")


@pytest.mark.parametrize("change", ["note", "head", "branch", "companion", "inventory", "missing ignored"])
def test_pilot_rechecks_sources_at_lookup(pilot, change):
    repo, note = pilot
    entries = [_event("before"), _event("after", supersedes="before")]
    pin = _pin(pilot, _companion(pilot, entries=entries))
    view, _ = _context(pilot, pin, "--context-bytes", "50000")
    assert view["ids"] == ["after"]
    recovered, _ = _context(pilot, pin, "--context-id", "before")
    assert recovered["event"] == entries[0]
    if change == "note":
        note.write_bytes(note.read_bytes() + b"\nNew unclassified note.\n")
    elif change == "head":
        git(repo, "commit", "--allow-empty", "-qm", "New HEAD")
    elif change == "branch":
        git(repo, "switch", "-qc", "successor")
        shutil.copyfile(note, note.with_name("successor.md"))
        shutil.copyfile(note.with_suffix(".context.json"), note.with_name("successor.context.json"))
    elif change == "companion":
        entries[0] = _event("before", "Replacement evidence.\n")
        _pin(pilot, _companion(pilot, entries=entries))
    elif change == "inventory":
        note.with_suffix(".inventory.json").write_bytes(b"{}")
    else:
        (repo / "local-cache/result").unlink()
        (repo / "local-cache").rmdir()
    reason = {"companion": "digest", "inventory": "readiness", "missing ignored": "readiness"}
    _refused(_invoke(pilot, pin, "--context-id", "before"), reason.get(change, "binding"))
    if change in {"note", "head", "companion"}:
        replacement = _pin(pilot, _companion(pilot, entries=entries))
        assert replacement != pin
        assert _context(pilot, replacement, "--context-id", "before")[0]["event"] == entries[0]


def test_pilot_lookup_uses_inline_evidence(pilot, tmp_path):
    repo, _ = pilot
    event = _event("inline")
    private = tmp_path / "private.txt"
    private.write_text("unrelated private content")
    rel = repo / event["path"]
    rel.parent.mkdir()
    rel.symlink_to(private)
    pin = _pin(pilot, _companion(pilot, entries=[event]))
    context, wire = _context(pilot, pin, "--context-id", "inline")
    assert context["event"] == event
    assert private.read_bytes() not in wire


@pytest.mark.parametrize("field", [b'"facts": {},', b'"extra": NaN,', b'"extra": "\\ud800",'])
def test_pilot_refuses_malformed_inventory_even_with_a_matching_pin(pilot, field):
    _, note = pilot
    inventory = note.with_suffix(".inventory.json")
    before = inventory.read_bytes()
    # Keep the original facts last so the ordinary readiness parser accepts duplicate facts.
    changed = before.replace(b"{", b"{" + field, 1)
    inventory.write_bytes(changed)
    note.write_bytes(note.read_bytes().replace(sha256(before).hexdigest().encode(), sha256(changed).hexdigest().encode()))
    pin = _pin(pilot, _companion(pilot, entries=[_event("first")]))
    _refused(_invoke(pilot, pin, "--context-id", "first"), "invalid context inventory JSON")


@pytest.mark.parametrize("target", ["note", "context", "inventory", "head"])
def test_pilot_refuses_substitution_during_readiness(pilot, target, monkeypatch, capsys):
    repo, note = pilot
    pin = _pin(pilot, _companion(pilot, entries=[_event("first")]))
    ordinary = handoff._takeover_report

    def checked(*args, **kwargs):
        report = ordinary(*args, **kwargs)
        assert report["ready"]
        if target == "head":
            git(repo, "commit", "--allow-empty", "-qm", "New HEAD during readiness")
        else:
            path = {"note": note, "context": note.with_suffix(".context.json"),
                    "inventory": note.with_suffix(".inventory.json")}[target]
            path.write_bytes(path.read_bytes() + b"\n")
        return report

    monkeypatch.setattr(handoff, "_takeover_report", checked)
    assert handoff.main(["takeover", "--repo", str(repo), "--context-sha256", pin, "--context-id", "first"]) == 1
    output = capsys.readouterr()
    assert not output.out
    reason = {"note": "binding", "head": "binding", "context": "digest", "inventory": "readiness"}
    assert reason[target] in output.err


@pytest.mark.parametrize("option", [(), ("--context-bytes", "0"), ("--context-id", "private")])
def test_pilot_redacts_note_and_inline_text(pilot, option):
    _, note = pilot
    fake = "sk-ant-api03-" + "q" * 30
    note.write_bytes(note.read_bytes() + f"\nprivate note: {fake}\n".encode())
    entry = _event("private", f"inline evidence: {fake}\n")
    pin = _pin(pilot, _companion(pilot, entries=[entry]))
    context, wire = _context(pilot, pin, *option)
    assert fake.encode() not in wire
    assert handoff.REMOVED.encode() in wire
    if option[:1] == ("--context-id",):
        assert context["event"]["digest"] == entry["digest"]
    _refused(_invoke(pilot, pin, "--context-id", fake), "unknown", fake)
    _refused(_invoke(pilot, fake), "SHA-256", fake)
    _refused(_invoke(pilot, pin, "--context-bytes", fake), "integer", fake)
    for field in ("id", "scope", "stream", "path"):
        bad = _pin(pilot, _companion(pilot, entries=[entry | {field: fake}]))
        _refused(_invoke(pilot, bad), "sensitive", fake)


@pytest.mark.parametrize("option", [(), ("--context-bytes", "50000"), ("--context-bytes", "0"),
                                    ("--context-id", "entry")], ids=["full", "selected", "overflow", "lookup"])
@pytest.mark.parametrize("location", ["note", "event"])
@pytest.mark.parametrize("body", ["%71" * 30, "q" * 30 + "%71" * 30], ids=["encoded", "mixed"])
def test_pilot_refuses_encoded_secret_in_required_prose(pilot, option, location, body):
    _, note = pilot
    secret = "sk-ant-api03-" + body
    text = f"Preserve this required instruction. {secret}\n"
    if location == "note":
        note.write_bytes(note.read_bytes() + b"\n" + text.encode())
    entry = _event("entry", text if location == "event" else "Required action.\n", kind="action")
    pin = _pin(pilot, _companion(pilot, entries=[entry]))
    _refused(_invoke(pilot, pin, *option), "percent-encoded key", secret, "%71")


@pytest.mark.parametrize("json_output", [True, False], ids=["json", "text"])
def test_pilot_redacts_mixed_encoded_secrets_in_report(pilot, monkeypatch, capsys, json_output):
    repo, _ = pilot
    pin = _pin(pilot, _companion(pilot))
    plain = "sk-ant-api03-" + "q" * 30
    encoded = "sk-ant-api03-" + "%72" * 30
    safety = {"status": "unverified", "reason": f"{plain} and {encoded}"}
    monkeypatch.setattr(handoff, "inspect_python_safety", lambda *args: safety)
    args = ["takeover", "--repo", str(repo), "--context-sha256", pin, "--safety-state", "state"]
    assert handoff.main(args + (["--json"] if json_output else [])) == 0
    output = capsys.readouterr()
    assert not output.err
    assert plain not in output.out and encoded not in output.out
    assert handoff.REMOVED in output.out


def test_pilot_does_not_echo_encoded_secrets_in_errors(pilot):
    fake = "sk-ant-api03-" + "q" * 30 + "%71" * 30
    entry = _event("entry")
    pin = _pin(pilot, _companion(pilot, entries=[entry]))
    for options, reason in [(("--context-id", fake), "unknown"), (("--context-bytes", fake), "integer")]:
        _refused(_invoke(pilot, pin, *options), reason, fake, "%71")
    _refused(_invoke(pilot, fake), "SHA-256", fake, "%71")
    bad = _pin(pilot, _companion(pilot, entries=[entry | {"id": fake}]))
    _refused(_invoke(pilot, bad), "sensitive", fake, "%71")


def test_pilot_preserves_prose_with_plain_keys_and_benign_escapes(pilot):
    _, note = pilot
    plain = "sk-ant-api03-" + "q" * 30
    text = f"Keep the mandatory instruction and the literal %E2%98%83. Remove {plain}.\n"
    note.write_bytes(note.read_bytes() + b"\n" + text.encode())
    pin = _pin(pilot, _companion(pilot, entries=[_event("entry", text)]))
    context, _ = _context(pilot, pin, json_output=False)
    expected = text.replace(plain, handoff.REMOVED)
    assert context["note"].endswith(expected)
    assert context["events"]["entry"] == expected


def test_pilot_rejects_conflicting_and_unbacked_flags(pilot):
    pin = _pin(pilot, _companion(pilot))
    for args, reason in (
        (("takeover", "--context-bytes", "0"), "requires --context-sha256"),
        (("takeover", "--context-id", "x"), "requires --context-sha256"),
        (("takeover", "--context-sha256", pin, "--context-bytes", "-1"), "nonnegative"),
        (("takeover", "--context-sha256", pin, "--context-sha256", pin), "only once"),
        (("takeover", "--context-sha256", pin, "--context-bytes", "0", "--context-id", "x"), "mutually exclusive"),
        (("doctor", "--context-sha256", pin), "only with takeover"),
        (("list", "--context-id", "x"), "only with takeover"),
    ):
        _refused(run(pilot[0], *args), reason)
