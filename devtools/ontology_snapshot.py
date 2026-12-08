"""Build a review-bound architecture snapshot from component facts and Git."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import subprocess
from tempfile import NamedTemporaryFile


FORMAT = "devtools-ontology/1"


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def encode(data: object) -> bytes:
    return (json.dumps(data, sort_keys=True, ensure_ascii=True, indent=2) + "\n").encode()


def git(root: Path, *args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(root), *args])


def relative_path(value: str) -> PurePosixPath:
    path = PurePosixPath(value)
    if not value or path.is_absolute() or ".." in path.parts or str(path) != value:
        raise ValueError(f"invalid repository path: {value!r}")
    return path


def build_inventory(root: Path, revision: str, prefixes: list[str], owners: dict) -> dict:
    scope = [relative_path(prefix) for prefix in prefixes]
    entries = git(root, "ls-tree", "-rz", "--full-tree", revision)
    inventory = {}
    matched = set()
    for entry in entries.rstrip(b"\0").split(b"\0") if entries else ():
        metadata, name = entry.split(b"\t", 1)
        mode, _, blob = metadata.decode().split()
        path = relative_path(os.fsdecode(name))
        selected = {prefix for prefix in scope if path.is_relative_to(prefix)}
        matched.update(selected)
        components = owners.get(str(path), [])
        row = {"disposition": "outside_scope"}
        if components:
            row["components"] = components
        if selected:
            row.update(disposition="unsupported", object=blob)
            if mode in {"100644", "100755"}:
                raw = git(root, "cat-file", "blob", blob)
                row["sha256"] = digest(raw)
                row["lines"] = len(raw.splitlines())
                if path.suffix == ".py":
                    row["disposition"] = "indexed" if components else "unresolved"
                    row["components"] = components
        inventory[str(path)] = row
    if set(scope) - matched - {PurePosixPath(".")}:
        raise ValueError("a source scope prefix has no paths in the selected Git tree")
    if owners.keys() - inventory.keys():
        raise ValueError("component facts name paths absent from the selected Git tree")
    return inventory


def mapping_state(mapping: dict, components: set[str], inventory: dict,
                  reviews: set[str]) -> str:
    for field in ("id", "author", "reviewer", "ruling", "assertion", "responsibility", "review_sha256"):
        if not isinstance(mapping[field], str) or not mapping[field].strip():
            raise ValueError(f"mapping {field} must be a nonblank string")
    if mapping["review_sha256"] not in reviews:
        raise ValueError("the referenced review artifact is missing or changed")
    reviewer = mapping["reviewer"]
    if reviewer.strip() == mapping["author"].strip():
        raise ValueError("accepted mappings require a distinct reviewer")
    names = mapping["components"]
    if not isinstance(names, list) or not all(isinstance(name, str) and name for name in names):
        raise ValueError("mapping components must be a list of component IDs")
    endpoints = set(names)
    relation = mapping["relation"]
    if relation == "owns":
        if len(mapping["components"]) != 1 or not mapping["responsibility"]:
            raise ValueError("ownership requires one component and a responsibility ID")
    elif relation != "delegates" or len(mapping["components"]) != 2 or len(endpoints) != 2:
        raise ValueError("delegation requires two distinct ordered component endpoints")
    evidence = mapping["evidence"]
    if not endpoints or not evidence:
        raise ValueError("accepted mappings require component endpoints and source evidence")
    current = endpoints <= components
    for locator in evidence:
        path = str(relative_path(locator["path"]))
        start, end = locator["start"], locator["end"]
        sha256 = locator["sha256"]
        if not (type(start) is int and type(end) is int and 1 <= start <= end):
            raise ValueError(f"invalid source locator: {path}")
        if len(sha256) != 64 or any(digit not in "0123456789abcdef" for digit in sha256):
            raise ValueError(f"invalid evidence digest: {path}")
        source = inventory.get(path, {})
        indexed_owners = set(source.get("components", []))
        if (source.get("sha256") != sha256 or source.get("disposition") != "indexed"
                or (indexed_owners and not endpoints & indexed_owners)):
            current = False
        elif end > source["lines"]:
            raise ValueError(f"source locator exceeds file length: {path}")
    return "active" if current else "stale"


def snapshot(root: Path, facts_bytes: bytes, mappings: list, prefixes: list,
             previous: dict | None, reviews: set[str]) -> dict:
    facts = json.loads(facts_bytes)
    revision = git(root, "rev-parse", "HEAD").decode().strip()
    if git(root, "status", "--porcelain", "--untracked-files=no"):
        raise ValueError("selected Git checkout has tracked changes")
    if facts["format"] != "devtools-facts/1" or facts["revision"] != revision:
        raise ValueError("component facts must describe the selected HEAD revision")

    rows = facts["facts"]
    components = {row["component"] for row in rows["component_is_listed"]}
    owners = {}
    for row in rows["component_has_module"]:
        if row["component"] not in components:
            raise ValueError("component module fact has an unknown endpoint")
        owners.setdefault(row["path"], set()).add(row["component"])
    owners = {path: sorted(names) for path, names in owners.items()}
    inventory = build_inventory(root, revision, prefixes, owners)

    if previous is not None:
        if not isinstance(previous, dict) or previous.get("format") != FORMAT:
            raise ValueError("unsupported previous snapshot format")
        if previous["scope"] != sorted(set(prefixes)):
            raise ValueError("previous snapshot uses a different scope")
        prior_revision = previous["revision"]
        if not isinstance(prior_revision, str) or len(prior_revision) != len(revision) or any(
            digit not in "0123456789abcdef" for digit in prior_revision
        ):
            raise ValueError("invalid previous snapshot revision")
        git(root, "merge-base", "--is-ancestor", prior_revision, revision)
    if not isinstance(mappings, list):
        raise ValueError("mappings must be a list")
    previous = previous or {"mappings": {}, "history": []}
    last = previous["mappings"]
    history = {encode(item): item for item in previous["history"]}
    accepted = {}
    for mapping in mappings:
        state = mapping_state(mapping, components, inventory, reviews)
        identifier = mapping["id"]
        if identifier in accepted:
            raise ValueError(f"duplicate mapping ID: {identifier}")
        prior = last.get(identifier)
        if not prior or prior["mapping"] != mapping:
            rulings = [item["mapping"] for item in history.values()]
            if prior:
                rulings.append(prior["mapping"])
            if any(item["id"] == identifier and item["ruling"] == mapping["ruling"]
                   for item in rulings):
                raise ValueError(f"changed or superseded mapping needs a new review ruling: {identifier}")
            if state == "stale":
                raise ValueError(f"new mapping has an unknown endpoint or stale evidence: {identifier}")
        accepted[identifier] = {"state": state, "mapping": mapping}
    for identifier, row in last.items():
        if identifier not in accepted:
            accepted[identifier] = {"state": "stale", "mapping": row["mapping"]}
        if accepted[identifier] != row:
            history[encode(row)] = row
    return {
        "format": FORMAT,
        "revision": revision,
        "tree": git(root, "rev-parse", f"{revision}^{{tree}}").decode().strip(),
        "facts_sha256": digest(facts_bytes),
        "scope": sorted(set(prefixes)),
        "inventory": inventory,
        "structure": facts,
        "mappings": accepted,
        "history": [history[key] for key in sorted(history)],
    }


def publish(path: Path, data: bytes) -> None:
    stream = NamedTemporaryFile(dir=path.parent, prefix=f".{path.name}.", delete=False)
    temporary = Path(stream.name)
    try:
        with stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="Git checkout for the fact revision")
    parser.add_argument("--facts", type=Path, required=True, help="components_index.py facts --modules JSON")
    parser.add_argument("--mappings", type=Path, required=True, help="JSON list of reviewed mappings")
    parser.add_argument("--source", action="append", required=True, help="Git-relative source path or directory")
    parser.add_argument("--previous", type=Path, help="previous snapshot to reconcile")
    parser.add_argument("--review", type=Path, action="append", default=[],
                        help="review artifact referenced by mapping digest")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--require-current", action="store_true",
                        help="refuse publication while any mapping has lost its reviewed evidence")
    args = parser.parse_args()
    try:
        if args.output.is_symlink():
            raise ValueError("snapshot output must not be a symlink")
        if args.output.exists() and (args.previous is None or args.previous.resolve() != args.output.resolve()):
            raise ValueError("replacing a snapshot requires passing it as --previous")
        previous = json.loads(args.previous.read_bytes()) if args.previous else None
        reviews = {digest(path.read_bytes()) for path in args.review}
        result = snapshot(args.root, args.facts.read_bytes(), json.loads(args.mappings.read_bytes()),
                          args.source, previous, reviews)
        if args.require_current and any(row["state"] == "stale" for row in result["mappings"].values()):
            raise ValueError("stale reviewed mappings prevent verified publication")
        if args.require_current:
            dispositions = {row["disposition"] for row in result["inventory"].values()}
            if "unresolved" in dispositions or ("indexed" in dispositions and not result["mappings"]):
                raise ValueError("unresolved source or missing mappings prevent verified publication")
        publish(args.output, encode(result))
    except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        parser.exit(2, f"ontology snapshot: {exc}\n")


if __name__ == "__main__":
    main()
