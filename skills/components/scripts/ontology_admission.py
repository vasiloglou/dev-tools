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
from tempfile import TemporaryDirectory

from ontology_snapshot import check_current, check_mapping_review, digest, encode, git, git_environment
from ontology_snapshot import publish, relative_path, selected_checkout, snapshot


POLICY = ".devtools/ontology-policy.json"
FORMAT = "devtools-ontology-admission/1"
SIGN_NAMESPACE = "devtools-ontology-review"


class Pending(ValueError):
    """The start has no current verified ontology."""


def object_json(data: bytes) -> dict:
    value = json.loads(data)
    if not isinstance(value, dict):
        raise ValueError("expected an object")
    return value


def tracked_bytes(root: Path, revision: str, name: str) -> bytes:
    path = relative_path(name)
    row = git(root, "--literal-pathspecs", "ls-tree", revision, "--", str(path))
    if not row.startswith((b"100644 blob ", b"100755 blob ")):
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
    if not isinstance(policy["sources"], list) or not isinstance(policy["exclusions"], dict):
        raise Pending("owner scope requires a source array and an exclusion object")
    prefixes = [relative_path(path) for path in policy["sources"]]
    exclusions = {relative_path(path): reason for path, reason in policy["exclusions"].items()}
    if Path(".") in exclusions:
        raise Pending("the entire repository cannot be excluded as one path")
    if any(not isinstance(reason, str) or not reason.strip() for reason in exclusions.values()):
        raise Pending("each excluded path needs a scope reason")
    tracked = {os.fsdecode(name) for name in git(root, "ls-files", "--cached", "-z").split(b"\0") if name}
    included = set()
    sources = set(prefixes)
    for name in sorted(tracked):
        path = relative_path(name)
        ancestry = {*path.parents, path}
        excluded = not ancestry.isdisjoint(exclusions)
        in_scope = not ancestry.isdisjoint(sources)
        if excluded == in_scope:
            raise Pending(f"census needs exactly one scope disposition for {name}")
        if in_scope:
            included.add(name)
    untracked = git(root, "ls-files", "--others", "--exclude-standard", "-z").split(b"\0")
    if any(name and any(relative_path(os.fsdecode(name)).is_relative_to(prefix) for prefix in prefixes)
           for name in untracked):
        raise Pending("commit or remove untracked source in the governed scope")
    return [str(prefix) for prefix in prefixes], included, tracked


def reviewer_key(policy: dict, signer: str, author: str) -> str:
    rule = policy["reviewers"].get(signer)
    author_harness = policy["authors"].get(author)
    if (not rule or not author_harness or signer == author or author not in rule["authors"]
            or (rule["harness"] != "human" and rule["harness"] == author_harness)
            or not re.fullmatch(r"[a-zA-Z0-9_.@-]+", signer)):
        raise Pending(f"no independent reviewer authorization for {signer}")
    today = datetime.now(timezone.utc).date()
    if not date.fromisoformat(rule["approved_on"]) <= today <= date.fromisoformat(rule["valid_until"]):
        raise Pending(f"reviewer authorization is not current: {signer}")
    key = rule["public_key"]
    if not re.fullmatch(r"ssh-ed25519 [A-Za-z0-9+/=]+", key):
        raise Pending("reviewer policy requires a single Ed25519 public key")
    return key


def verify_signature(signer: str, key: str, message: bytes, signature: bytes, workspace: Path) -> None:
    allowed = workspace / "allowed_signers"
    allowed.write_text(f"{signer} {key}\n")
    sig = workspace / "signature"
    sig.write_bytes(signature)
    result = subprocess.run(
        ["ssh-keygen", "-Y", "verify", "-f", str(allowed), "-I", signer,
         "-n", SIGN_NAMESPACE, "-s", str(sig)],
        input=message, capture_output=True,
    )
    if result.returncode:
        raise Pending(f"review signature did not verify: {signer}")


def verify_review(policy: dict, policy_sha: str, mapping: dict,
                  reviewed: dict[str, tuple[bytes, bytes]], workspace: Path) -> None:
    signer = mapping["reviewer"]
    key = reviewer_key(policy, signer, mapping["author"])
    sha = mapping["review_sha256"]
    if sha not in reviewed:
        raise Pending(f"missing signed review artifact for {mapping['id']}")
    raw, signature = reviewed[sha]
    check_mapping_review(mapping, raw)
    # The signature cannot be moved to a policy with different delegated authority.
    message = encode({"format": FORMAT, "policy_sha256": policy_sha,
                      "repository": policy["repository"], "review_sha256": sha})
    verify_signature(signer, key, message, signature, workspace)


def verify(root: Path, state: Path, exporter: Path, identity: str) -> dict:
    revision = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
    if git(root, "status", "--porcelain", "--untracked-files=no"):
        raise Pending("the selected Git checkout has tracked changes")
    policy_raw = tracked_bytes(root, revision, POLICY)
    policy = object_json(policy_raw)
    policy_sha = digest(policy_raw)
    if policy.get("format") != FORMAT or not isinstance(policy.get("repository"), str) or not policy["repository"]:
        raise Pending("missing or incompatible owner policy")
    today = datetime.now(timezone.utc).date()
    if policy.get("valid_until") and date.fromisoformat(policy["valid_until"]) < today:
        raise Pending("the owner policy has expired")
    prefixes, included, tracked = selected_scope(root, policy)
    script = Path(__file__).resolve()
    release = script.parents[3] / ".claude-plugin/plugin.json" if len(script.parents) > 3 else None
    runtime = {
        "admission": digest(script.read_bytes()),
        "reconciler": digest(script.with_name("ontology_snapshot.py").read_bytes()),
        "exporter": digest(exporter.read_bytes()),
        "python": ".".join(map(str, sys.version_info[:3])),
        "release": digest(release.read_bytes()) if release and release.is_file() else "synced",
    }
    adjacent = exporter.with_suffix(".settings.json")
    exporter_release = exporter.parents[3] / ".claude-plugin/plugin.json" if len(exporter.parents) > 3 else None
    settings = root / ".devtools/components_index.settings.json" if exporter_release and exporter_release.is_file() else adjacent
    if settings.is_file():
        raw = (tracked_bytes(root, revision, settings.relative_to(root).as_posix())
               if settings.is_relative_to(root) else settings.read_bytes())
        runtime["exporter_settings"] = digest(raw)
    inputs = {"format": FORMAT, "repository": identity, "revision": revision,
              "policy_sha256": policy_sha, "runtime": runtime, "review_day": today.isoformat(),
              "census_sha256": digest(encode([sorted(included), sorted(tracked - included)]))}
    receipt_path = state / "verified.json"
    if receipt_path.is_file():
        try:
            receipt = object_json(receipt_path.read_bytes())
            recorded = receipt.get("snapshot_sha256", "")
            if receipt.get("inputs") == inputs and isinstance(recorded, str) and re.fullmatch(r"[a-f0-9]{64}", recorded):
                present = state / f"snapshot-{recorded}.json"
                if present.is_file() and digest(present.read_bytes()) == recorded:
                    return receipt
        except (OSError, ValueError):
            pass  # A corrupt receipt has no authority; recompute it from the source view.

    if not included:
        scope = policy.get("zero_source_review")
        if not isinstance(scope, dict):
            raise Pending("the zero-source census needs an independent scope signature")
        signer = scope["reviewer"]
        key = reviewer_key(policy, signer, scope["author"])
        signature = tracked_bytes(root, revision, scope["signature"])
        message = encode({"format": FORMAT, "policy_sha256": policy_sha, "repository": policy["repository"],
                          "zero_source": sorted(tracked)})
        with TemporaryDirectory(prefix="ontology-signatures-") as folder:
            verify_signature(signer, key, message, signature, Path(folder))
        result = {"format": "devtools-ontology/1", "revision": revision,
                  "tree": git(root, "rev-parse", f"{revision}^{{tree}}").decode().strip(),
                  "inventory": {name: {"disposition": "outside_scope"} for name in sorted(tracked)},
                  "mappings": {}, "history": [], "scope": sorted(set(prefixes))}
    else:
        mappings = json.loads(tracked_bytes(root, revision, policy["mappings"]))
        if not isinstance(mappings, list) or not mappings:
            raise Pending("source exists and reviewed mappings are missing")
        with selected_checkout(root, False, revision) as view:
            if exporter.is_relative_to(root):
                name = exporter.relative_to(root).as_posix()
                tracked_bytes(root, revision, name)
                selected_exporter = view / name
            else:
                selected_exporter = exporter
            facts = subprocess.check_output(
                [sys.executable, str(selected_exporter), "--root", str(view), "facts", "--modules"],
                cwd=view, env=git_environment(),
            )
        reviewed = {}
        for entry in policy["reviews"]:
            raw = tracked_bytes(root, revision, entry["record"])
            reviewed[digest(raw)] = (raw, tracked_bytes(root, revision, entry["signature"]))
        manual = policy.get("manual_sources", {})
        if not isinstance(manual, dict) or not manual.keys() <= included:
            raise Pending("manual source paths must be included in the independent census")
        with TemporaryDirectory(prefix="ontology-signatures-") as folder:
            for mapping in mappings:
                verify_review(policy, policy_sha, mapping, reviewed, Path(folder))
        active = [row for row in mappings if row.get("disposition", "accepted") == "accepted"]
        witnessed = {(locator["path"], row["components"][0]) for row in active if row["relation"] == "owns"
                     for locator in row["evidence"]}
        if set(manual.items()) - witnessed:
            raise Pending("manual sources need signed evidence for every declared path")
        result = snapshot(root, facts, active, prefixes, None,
                          {sha: data[0] for sha, data in reviewed.items()}, manual=manual)
        check_current(result)
        if set(result["inventory"]) != tracked:
            raise Pending("exported inventory disagrees with the tracked census")
        if any(result["inventory"][path]["disposition"] != "indexed" for path in included):
            raise Pending("governed source lacks reviewed coverage")
        components = {component for path in included for component in result["inventory"][path]["components"]}
        ownership = {row["components"][0] for row in active if row["relation"] == "owns"}
        if components - ownership:
            raise Pending("governed components lack reviewed ownership: " + ", ".join(sorted(components - ownership)))

    data = encode(result)
    receipt = {"inputs": inputs, "snapshot_sha256": digest(data), "source_count": len(included)}
    publish(state / f"snapshot-{receipt['snapshot_sha256']}.json", data)
    publish(receipt_path, encode(receipt))
    return receipt


def operate(root: Path, exporter: Path, action: str, kind: str, target: str, *,
            defer_start: bool = False, artifact: str | None = None) -> tuple[dict, int]:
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
        except (OSError, ValueError) as exc:
            previous = dict(request, status="pending", reason=f"invalid request record: {exc}")
        if defer_start or previous.get("workflow") is True:
            request["workflow"] = True
        if action == "status":
            return (previous if previous else dict(request, status="absent")), 0
        if action == "confirm":
            if previous.get("status") == "admitted":
                return dict(previous, reuse=True), 0
            if previous.get("status") != "authorized" or not artifact:
                return dict(request, status="pending", reason="no authorized workflow transition"), 3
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
            current = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
            if current != receipt["inputs"]["revision"] or git(root, "status", "--porcelain", "--untracked-files=no"):
                raise Pending("the Git view changed during admission")
        except (OSError, ValueError, KeyError, TypeError, AttributeError, subprocess.CalledProcessError) as exc:
            pending = dict(request, status="pending", reason=str(exc),
                           next="repair the owner policy, source or review inputs and resume this target")
            if previous.get("status") != "admitted":
                publish(path, encode(pending))
            return pending, 3
        if previous.get("status") == "admitted":
            return dict(previous, reuse=True, current_receipt_sha256=digest(encode(receipt))), 0
        status = "authorized" if request.get("workflow") else "admitted"
        result = dict(request, status=status, receipt_sha256=digest(encode(receipt)))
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
    parser.add_argument("--artifact")
    args = parser.parse_args()
    try:
        result, code = operate(args.root.resolve(), args.exporter.resolve(), args.action, args.kind, args.target,
                               defer_start=args.defer_start, artifact=args.artifact)
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(json.dumps({"status": "error", "reason": str(exc)}))
        raise SystemExit(2) from None
    print(json.dumps(result, sort_keys=True))
    raise SystemExit(code)


if __name__ == "__main__":
    main()
