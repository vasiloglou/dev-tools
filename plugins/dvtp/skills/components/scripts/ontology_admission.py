"""Build and verify a repository's ontology before a governed start."""

from __future__ import annotations

import argparse
from datetime import date, datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import sys

from ontology_snapshot import check_current, check_mapping_review, digest, encode, git, git_environment
from ontology_snapshot import mapping_state, publish, relative_path, selected_checkout, snapshot


POLICY = ".devtools/ontology-policy.json"
FORMAT = "devtools-ontology-admission/1"
MODE_FORMAT = "devtools-ontology-policy/2"


class Pending(ValueError):
    """The start has no current verified ontology."""


class OwnershipFailure(Pending):
    """A valid policy lacks independently verified ownership coverage."""


def object_json(data: bytes) -> dict:
    value = json.loads(data)
    if not isinstance(value, dict):
        raise ValueError("expected an object")
    return value


def unique_object(pairs: list) -> dict:
    result = dict(pairs)
    if len(result) != len(pairs):
        raise Pending("duplicate key in ontology policy")
    return result


def nonblank(value, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise Pending(f"{field} must be a nonblank string")
    return value


def members(value, kind: type, field: str):
    if not isinstance(value, kind):
        raise Pending(f"invalid {field}: expected {kind.__name__}")
    return value


def policy_path(value, *, allow_root: bool = False) -> str:
    path = nonblank(value, "path")
    if "\x00" in path or (path == "." and not allow_root):
        raise Pending(f"invalid repository path: {path!r}")
    relative_path(path)
    return path


def validate_policy(policy: dict) -> None:
    for key in ("repository", "owner", "reason"):
        nonblank(policy.get(key), key)
    if policy.get("mode") not in ("required", "advisory", "disabled"):
        raise Pending("policy/2 mode must be required, advisory or disabled")
    if "valid_until" in policy:
        raise Pending("policy/2 forbids a top-level valid_until")
    for path in members(policy.get("sources", []), list, "sources"):
        policy_path(path, allow_root=True)
    for key in ("exclusions", "manual_sources"):
        for path, value in members(policy.get(key, {}), dict, key).items():
            policy_path(path)
            nonblank(value, key)
    if "mappings" in policy:
        policy_path(policy["mappings"])
    for entry in members(policy.get("reviews", []), list, "reviews"):
        policy_path(members(entry, dict, "review").get("record"))
        if "signature" in entry:
            policy_path(entry["signature"])
    for author, harness in members(policy.get("authors", {}), dict, "authors").items():
        nonblank(author, "author")
        nonblank(harness, "harness")
    for reviewer, rule in members(policy.get("reviewers", {}), dict, "reviewers").items():
        if not re.fullmatch(r"[a-zA-Z0-9_.@-]+", reviewer):
            raise Pending("invalid reviewer ID")
        nonblank(members(rule, dict, "reviewer rule").get("harness"), "harness")
        for author in members(rule.get("authors"), list, "reviewer authors"):
            nonblank(author, "author")
        for key in ("approved_on", "valid_until"):
            date.fromisoformat(nonblank(rule.get(key), key))
    if "zero_source_review" in policy:
        ruling = members(policy["zero_source_review"], dict, "zero-source ruling")
        for key in ("author", "reviewer"):
            nonblank(ruling.get(key), key)
        for path in members(ruling.get("paths"), list, "zero-source paths"):
            policy_path(path)


def tracked_bytes(root: Path, revision: str, name: str, *, evidence: bool = False) -> bytes:
    path = relative_path(name)
    row = git(root, "--literal-pathspecs", "ls-tree", revision, "--", str(path))
    if not row.startswith((b"100644 blob ", b"100755 blob ")):
        if evidence and not row:
            raise OwnershipFailure(f"expected a tracked regular file: {name}")
        raise Pending(f"expected a tracked regular file: {name}")
    return git(root, "show", f"{revision}:{name}")


def state_dir(root: Path) -> Path:
    name = os.fsdecode(git(root, "rev-parse", "--absolute-git-dir").rstrip(b"\n"))
    return Path(name) / "dvt-ontology"


def repository_id(state: Path) -> str:
    path = state / "id"
    if not path.exists():
        publish(path, (secrets.token_hex(32) + "\n").encode())
    return path.read_text().strip()


def selected_scope(root: Path, policy: dict) -> tuple[list[str], set[str], set[str]]:
    if not isinstance(policy.get("sources", []), list) or not isinstance(policy.get("exclusions", {}), dict):
        raise Pending("owner scope requires a source array and an exclusion object")
    prefixes = [relative_path(path) for path in policy.get("sources", [])]
    exclusions = {relative_path(path): reason for path, reason in policy.get("exclusions", {}).items()}
    if Path(".") in exclusions:
        raise Pending("the entire repository cannot be excluded as one path")
    if any(not isinstance(reason, str) or not reason.strip() for reason in exclusions.values()):
        raise Pending("each excluded path needs a scope reason")
    tracked = {os.fsdecode(name) for name in git(root, "ls-files", "--cached", "-z").split(b"\0") if name}
    untracked = git(root, "ls-files", "--others", "--exclude-standard", "-z").split(b"\0")
    if any(name and any(relative_path(os.fsdecode(name)).is_relative_to(prefix) for prefix in prefixes)
           for name in untracked):
        raise Pending("commit or remove untracked source in the governed scope")
    if "sources" not in policy or "exclusions" not in policy:
        raise OwnershipFailure("missing source scope: supply sources and exclusions")
    included = set()
    sources = set(prefixes)
    for name in sorted(tracked):
        path = relative_path(name)
        ancestry = {*path.parents, path}
        excluded = not ancestry.isdisjoint(exclusions)
        in_scope = not ancestry.isdisjoint(sources)
        if excluded == in_scope:
            raise OwnershipFailure(f"census needs exactly one scope disposition for {name}")
        if in_scope:
            included.add(name)
    return [str(prefix) for prefix in prefixes], included, tracked


def require_reviewer(policy: dict, reviewer: str, author: str) -> None:
    """Check the owner-approved reviewer and its validity window."""
    rule = policy.get("reviewers", {}).get(reviewer)
    author_harness = policy.get("authors", {}).get(author)
    if (not rule or not author_harness or reviewer == author or author not in rule["authors"]
            or (rule["harness"] != "human" and rule["harness"] == author_harness)
            or not re.fullmatch(r"[a-zA-Z0-9_.@-]+", reviewer)):
        raise OwnershipFailure(f"no independent reviewer authorization for {reviewer}")
    today = datetime.now(timezone.utc).date()
    if not date.fromisoformat(rule["approved_on"]) <= today <= date.fromisoformat(rule["valid_until"]):
        raise OwnershipFailure(f"reviewer authorization is not current: {reviewer}")


def validate_ruling(ruling: dict) -> None:
    fields = {"format", "author", "reviewer", "ruling", "disposition", "mapping_sha256"}
    if (ruling.keys() != fields or ruling["format"] != "devtools-ontology-review/1"
            or ruling["disposition"] not in ("accepted", "withdrawn")
            or not re.fullmatch("[0-9a-f]{64}", nonblank(ruling["mapping_sha256"], "mapping digest"))):
        raise Pending("invalid committed review schema")
    for key in ("author", "reviewer", "ruling"):
        nonblank(ruling[key], key)


def verify_review(policy: dict, mapping: dict, reviewed: dict[str, bytes]) -> None:
    require_reviewer(policy, mapping["reviewer"], mapping["author"])
    sha = mapping["review_sha256"]
    if sha not in reviewed:
        raise OwnershipFailure(f"missing committed review artifact for {mapping['id']}")
    # The policy/2 reader has already validated the ruling JSON and schema.
    try:
        check_mapping_review(mapping, reviewed[sha])
    except ValueError as exc:
        if policy["format"] == MODE_FORMAT and str(exc) == f"ruling does not bind the selected mapping: {mapping['id']}":
            raise OwnershipFailure(str(exc)) from exc
        raise


def verify(root: Path, state: Path, exporter: Path, identity: str) -> dict:
    """Evaluate the committed policy and return the receipt for this start."""
    revision = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
    if git(root, "status", "--porcelain", "--untracked-files=no"):
        raise Pending("the selected Git checkout has tracked changes")
    policy_raw = tracked_bytes(root, revision, POLICY)
    policy = members(json.loads(policy_raw, object_pairs_hook=unique_object), dict, "owner policy")
    policy_sha = digest(policy_raw)
    if not isinstance(policy.get("repository"), str) or not policy["repository"]:
        raise Pending("missing or incompatible owner policy")
    today = datetime.now(timezone.utc).date()
    grace_format = "devtools-ontology-grace/1"
    if policy.get("format") == grace_format:
        if any(not isinstance(policy.get(key), str) or not policy[key].strip() for key in ("owner", "reason")):
            raise Pending("the ontology grace policy requires an owner and reason")
        valid_until = policy.get("valid_until")
        if not isinstance(valid_until, str) or not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", valid_until):
            raise Pending("the ontology grace policy requires a valid_until date (YYYY-MM-DD)")
        if date.fromisoformat(valid_until) < today:
            raise Pending("the ontology grace has expired")
        return {
            "inputs": {"format": grace_format, "repository": identity, "revision": revision,
                       "policy_sha256": policy_sha},
            "grace": {key: policy[key] for key in ("owner", "reason", "valid_until")},
        }
    inputs = {"format": policy.get("format"), "repository": identity, "revision": revision,
              "policy_sha256": policy_sha}
    if policy.get("format") == MODE_FORMAT:
        validate_policy(policy)
        mode = policy["mode"]
        if mode == "disabled":
            return dict(inputs=inputs, mode=mode, ownership="skipped")
        try:
            verified = verify_ownership(root, state, exporter, policy, inputs, today)
        except OwnershipFailure as exc:
            if mode == "required":
                raise
            return dict(inputs=inputs, mode=mode, ownership="unverified", warning=str(exc))
        return dict(verified, mode=mode, ownership="verified")
    if policy.get("format") != FORMAT:
        raise Pending("missing or incompatible owner policy")
    if policy.get("valid_until") and date.fromisoformat(policy["valid_until"]) < today:
        raise Pending("the owner policy has expired")
    return verify_ownership(root, state, exporter, policy, inputs, today)


def runtime_inputs(root: Path, revision: str, exporter: Path) -> dict:
    script = Path(__file__).resolve()
    release = script.parents[3] / ".claude-plugin/plugin.json" if len(script.parents) > 3 else None

    def installed_bytes(path: Path) -> bytes:
        if path.is_relative_to(root):
            return tracked_bytes(root, revision, path.relative_to(root).as_posix())
        return path.read_bytes()

    runtime = {
        "admission": digest(script.read_bytes()),
        "reconciler": digest(script.with_name("ontology_snapshot.py").read_bytes()),
        "exporter": digest(installed_bytes(exporter)),
        "python": ".".join(map(str, sys.version_info[:3])),
        "release": digest(release.read_bytes()) if release and release.is_file() else "synced",
    }
    adjacent = exporter.with_suffix(".settings.json")
    exporter_release = exporter.parents[3] / ".claude-plugin/plugin.json" if len(exporter.parents) > 3 else None
    settings = root / ".devtools/components_index.settings.json" if exporter_release and exporter_release.is_file() else adjacent
    settings_name = settings.relative_to(root).as_posix() if settings.is_relative_to(root) else None
    if (settings.exists() or settings.is_symlink()
            or (settings_name and git(root, "--literal-pathspecs", "ls-tree", revision, "--", settings_name))):
        settings_bytes = installed_bytes(settings)
        object_json(settings_bytes)
        runtime["exporter_settings"] = digest(settings_bytes)
    elif settings_name and git(root, "ls-tree", revision, "--", ".devtools-receipt.json"):
        delivery = object_json(tracked_bytes(root, revision, ".devtools-receipt.json"))
        files = members(delivery.get("files"), dict, "sync receipt files")
        if settings_name in files:
            raise Pending(f"missing installed exporter settings: {settings_name}")
    return runtime


def read_evidence(root: Path, revision: str, policy: dict) -> tuple[list, dict]:
    """Read every supplied record before a coverage warning can admit this request."""
    missing = []

    def evidence(path: str) -> bytes | None:
        try:
            return tracked_bytes(root, revision, path, evidence=True)
        except OwnershipFailure as exc:
            missing.append(exc)
            return None

    mappings = []
    if "mappings" in policy:
        raw = evidence(policy["mappings"])
        if raw is not None:
            mappings = members(json.loads(raw), list, "mappings")
    reviewed = {}
    for entry in policy.get("reviews", []):
        raw = evidence(entry["record"])
        if raw is not None:
            if policy["format"] == MODE_FORMAT:
                validate_ruling(object_json(raw))
            reviewed[digest(raw)] = raw
    if policy["format"] == MODE_FORMAT:
        identifiers = set()
        # Validate all declared mapping records independently of coverage. mapping_state
        # checks reference membership here. verify_review binds the real committed bytes.
        references = {row["review_sha256"] for row in mappings}
        for row in mappings:
            if not re.fullmatch("[0-9a-f]{64}", row["review_sha256"]):
                raise Pending("invalid review digest")
            for locator in members(row["evidence"], list, "mapping evidence"):
                policy_path(locator["path"])
                nonblank(locator["sha256"], "evidence digest")
            mapping_state(row, set(), {}, references)
            if row["id"] in identifiers:
                raise Pending(f"duplicate mapping ID: {row['id']}")
            identifiers.add(row["id"])
    if missing:
        raise missing[0]
    return mappings, reviewed


def verify_ownership(root: Path, state: Path, exporter: Path, policy: dict, inputs: dict, today: date) -> dict:
    revision = inputs["revision"]
    # Check links before resolving '..', which can hide a link traversed inside the repository.
    exporter = exporter.absolute()
    for part in (*reversed(exporter.parents), exporter):
        if part.is_symlink() and part.parent.resolve().is_relative_to(root):
            raise Pending(f"exporter path traverses a repository symlink: {part}")
    exporter = exporter.resolve(strict=True)
    runtime = runtime_inputs(root, revision, exporter)
    try:
        prefixes, included, tracked = selected_scope(root, policy)
    except OwnershipFailure:
        if policy["format"] == MODE_FORMAT:
            read_evidence(root, revision, policy)
        raise
    inputs = dict(inputs, runtime=runtime, review_day=today.isoformat(),
                  census_sha256=digest(encode([sorted(included), sorted(tracked - included)])))
    receipt_path = state / "verified.json"
    if receipt_path.is_file():
        try:
            receipt = object_json(receipt_path.read_bytes())
            recorded = receipt.get("snapshot_sha256", "")
            if receipt.get("inputs") == inputs and isinstance(recorded, str) and re.fullmatch(r"[a-f0-9]{64}", recorded):
                present = state / f"snapshot-{recorded}.json"
                if present.is_file() and digest(present.read_bytes()) == recorded:
                    return receipt
        except ValueError:
            pass  # A corrupt receipt has no authority; recompute it from the source view.

    if included or policy["format"] == MODE_FORMAT:
        mappings, reviewed = read_evidence(root, revision, policy)
    if not included:
        scope = policy.get("zero_source_review")
        if not isinstance(scope, dict):
            raise OwnershipFailure("the zero-source census needs an independent scope ruling")
        require_reviewer(policy, scope["reviewer"], scope["author"])
        if scope.get("paths") != sorted(tracked):
            raise OwnershipFailure("the zero-source ruling must list every tracked path in sorted order under zero_source_review.paths")
        result = {"format": "devtools-ontology/1", "revision": revision,
                  "tree": git(root, "rev-parse", f"{revision}^{{tree}}").decode().strip(),
                  "inventory": {name: {"disposition": "outside_scope"} for name in sorted(tracked)},
                  "mappings": {}, "history": [], "scope": sorted(set(prefixes))}
    else:
        if not mappings:
            raise OwnershipFailure("source exists and reviewed mappings are missing")
        with selected_checkout(root, False, revision) as view:
            if exporter.is_relative_to(root):
                name = exporter.relative_to(root).as_posix()
                selected_exporter = view / name
            else:
                selected_exporter = exporter
            facts = subprocess.check_output(
                [sys.executable, str(selected_exporter), "--root", str(view), "facts", "--modules"],
                cwd=view, env=git_environment(),
            )
        manual = policy.get("manual_sources", {})
        if not isinstance(manual, dict) or not manual.keys() <= included:
            raise OwnershipFailure("manual source paths must be included in the independent census")
        for mapping in mappings:
            verify_review(policy, mapping, reviewed)
        active = [row for row in mappings if row.get("disposition", "accepted") == "accepted"]
        witnessed = {(locator["path"], row["components"][0]) for row in active if row["relation"] == "owns"
                     for locator in row["evidence"]}
        if set(manual.items()) - witnessed:
            raise OwnershipFailure("manual sources need committed rulings for every declared path")
        try:
            result = snapshot(root, facts, active, prefixes, None, reviewed, manual=manual)
            check_current(result)
        except ValueError as exc:
            # The existing verifier also raises ValueError for schema and Git-view errors.
            # Translate only its explicit ownership diagnostics. Unknown errors stay blocking.
            coverage_errors = {"a source scope prefix has no paths in the selected Git tree",
                               "stale reviewed mappings prevent verified publication",
                               "unresolved source or missing mappings prevent verified publication"}
            coverage_errors.update(f"new mapping has an unknown endpoint or stale evidence: {row['id']}" for row in active)
            coverage_errors.update(f"source locator exceeds file length: {locator['path']}"
                                   for row in active for locator in row["evidence"])
            if str(exc) in coverage_errors:
                raise OwnershipFailure(str(exc)) from exc
            raise
        if set(result["inventory"]) != tracked:
            raise OwnershipFailure("exported inventory disagrees with the tracked census")
        if any(result["inventory"][path]["disposition"] != "indexed" for path in included):
            raise OwnershipFailure("governed source lacks reviewed coverage")
        components = {component for path in included for component in result["inventory"][path]["components"]}
        ownership = {row["components"][0] for row in active if row["relation"] == "owns"}
        if components - ownership:
            raise OwnershipFailure("governed components lack reviewed ownership: " + ", ".join(sorted(components - ownership)))

    check_revision(root, revision)
    data = encode(result)
    receipt = {"inputs": inputs, "snapshot_sha256": digest(data), "source_count": len(included)}
    publish(state / f"snapshot-{receipt['snapshot_sha256']}.json", data)
    publish(receipt_path, encode(receipt))
    return receipt


def check_revision(root: Path, revision: str) -> None:
    current = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
    if current != revision or git(root, "status", "--porcelain", "--untracked-files=no"):
        raise Pending("the Git view changed during admission")


def operate(root: Path, exporter: Path, action: str, kind: str, target: str, *,
            defer_start: bool = False, artifact: str | None = None,
            admit_grace_at_start: bool = False) -> tuple[dict, int]:
    if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._:/-]{0,199}", target):
        raise ValueError("target must be a stable workflow ID")
    state = state_dir(root)
    if not (state / "id").is_file() and action != "start":
        result = dict(kind=kind, target=target, status="absent")
        return result, 0 if action == "status" else 3
    state.mkdir(mode=0o700, exist_ok=True)
    with (state / "lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        identity = repository_id(state)
        identifier = digest(encode([identity, kind, target]))
        path = state / f"request-{identifier}.json"
        request = dict(id=identifier, kind=kind, target=target, action="start")
        try:
            previous = object_json(path.read_bytes()) if path.exists() else {}
            if previous and any(previous.get(key) != value for key, value in request.items() if key != "action"):
                raise ValueError("request identity does not match")
        except ValueError as exc:
            previous = dict(request, status="pending", reason=f"invalid request record: {exc}")
        if defer_start or previous.get("workflow") is True:
            request["workflow"] = True
        if action == "status":
            return (previous if previous else dict(request, status="absent")), 0
        if action == "confirm":
            admitted = previous.get("status") == "admitted"
            attach_artifact = previous.get("workflow") and previous.get("grace") and artifact and "artifact" not in previous
            if admitted and not attach_artifact:
                return dict(previous, reuse=True), 0
            if not admitted and (previous.get("status") != "authorized" or not artifact):
                return dict(request, status="pending", reason="no authorized workflow transition"), 3
            grace = previous.get("grace")
            if not admitted and (grace is not None or "mode" in previous):
                try:
                    if grace is not None and date.fromisoformat(grace["valid_until"]) < datetime.now(timezone.utc).date():
                        raise Pending("the ontology grace has expired")
                    revision = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
                    if digest(tracked_bytes(root, revision, POLICY)) != previous.get("policy_sha256"):
                        raise Pending("the committed ontology policy changed after authorization")
                    if "mode" in previous and revision != previous["revision"]:
                        raise Pending("the committed revision changed after authorization")
                except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
                    reason = str(exc) if isinstance(exc, Pending) else (
                        "cannot verify the authorized grace policy" if grace is not None else "cannot verify the authorized policy")
                    pending = dict(request, status="pending", reason=reason,
                                   next="resume this target with a current committed owner policy")
                    publish(path, encode(pending))
                    return pending, 3
            outcome = root / relative_path(artifact)
            if not outcome.resolve().is_relative_to(root) or not outcome.is_file():
                return dict(request, status="pending", reason="workflow artifact missing"), 3
            result = dict(previous, status="admitted", artifact=artifact)
            publish(path, encode(result))
            return result, 0
        if action == "cancel":
            if not previous:
                return dict(request, status="absent"), 3
            if previous.get("status") == "admitted":
                return previous, 2
            result = dict(request, status="cancelled")
            publish(path, encode(result))
            return result, 0
        if previous.get("status") == "cancelled":
            return previous, 3
        if action == "resume" and (not previous or previous.get("action") != "start"):
            return dict(request, status="absent", next="record a new start for this target"), 3
        if previous.get("status") != "admitted":
            publish(path, encode(dict(request, status="pending", reason="verification in progress")))
        try:
            receipt = verify(root, state, exporter, identity)
            check_revision(root, receipt["inputs"]["revision"])
        except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.CalledProcessError) as exc:
            pending = dict(request, status="pending", reason=str(exc),
                           next="repair the owner policy, source or review inputs and resume this target")
            if previous.get("status") != "admitted":
                publish(path, encode(pending))
            return pending, 3
        receipt_sha = digest(encode(receipt))
        grace = receipt.get("grace")
        if previous.get("status") == "admitted":
            result = dict(previous, reuse=True, current_receipt_sha256=receipt_sha)
            for key in ("mode", "ownership", "warning"):
                if key in receipt:
                    result["current_" + key] = receipt[key]
            if grace:
                result["current_grace"] = grace
            return result, 0
        # A phase command is admitted before its first write. Its later confirmation records the artifact.
        status = "authorized" if request.get("workflow") and not (grace and admit_grace_at_start) else "admitted"
        result = dict(request, status=status, receipt_sha256=receipt_sha)
        if "mode" in receipt:
            result.update(mode=receipt["mode"], ownership=receipt["ownership"],
                          policy_sha256=receipt["inputs"]["policy_sha256"], revision=receipt["inputs"]["revision"])
            if "warning" in receipt:
                result["warning"] = receipt["warning"]
        if grace:
            result["grace"] = grace
            result["policy_sha256"] = receipt["inputs"]["policy_sha256"]
        publish(path, encode(result))
        return result, 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--exporter", type=Path, default=Path(__file__).with_name("components_index.py"))
    parser.add_argument("action", choices=("start", "resume", "status", "cancel", "confirm"))
    parser.add_argument("--kind", choices=("milestone", "phase"), required=True)
    parser.add_argument("--target", required=True)
    parser.add_argument("--defer-start", action="store_true")
    parser.add_argument("--admit-grace-at-start", action="store_true",
                        help="admit grace before a phase command writes; confirm only records its artifact")
    parser.add_argument("--artifact")
    args = parser.parse_args()
    if args.admit_grace_at_start and (args.action != "start" or not args.defer_start):
        parser.error("--admit-grace-at-start requires start --defer-start")
    try:
        root = args.root.resolve()
        result, code = operate(root, args.exporter, args.action, args.kind, args.target,
                               defer_start=args.defer_start, artifact=args.artifact,
                               admit_grace_at_start=args.admit_grace_at_start)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(json.dumps({"status": "error", "reason": str(exc)}))
        raise SystemExit(2) from None
    print(json.dumps(result, sort_keys=True))
    raise SystemExit(code)


if __name__ == "__main__":
    main()
