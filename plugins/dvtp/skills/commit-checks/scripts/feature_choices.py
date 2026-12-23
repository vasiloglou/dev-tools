"""Resolve project choices against one explicitly selected release. Only apply writes."""

import argparse
from datetime import date, datetime, timezone
from hashlib import sha1, sha256
import json
import os
from pathlib import Path
import re
import runpy
import stat
import subprocess
import sys
import tempfile
import tomllib
from urllib.parse import quote


HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[1]
AUDIT = runpy.run_path(str(HERE / "audit.py"))
ROUTING = runpy.run_path(str(SKILLS / "workflow-routing/scripts/setup.py"))
GIT = AUDIT["git"]
CLIENTS = ("codex", "claude")
WORKFLOWS = ("phase", "milestone")
PROVIDERS = ("dvtm", "dvtp")
CHOICES = ".devtools/feature-choices.json"
INVENTORY = "skills/commit-checks/references/feature-inventory.json"
OWNERSHIP = ".devtools/ontology-policy.json"
REACH = ".devtools/reachability.json"
PREFERENCE = ".devtools/reach-upgrade.json"
RULES = ".devtools/commit-checks.settings.json"
RECEIPT = ".devtools-receipt.json"
SCOPE = ("workflow", "client")
PRIVATE = AUDIT["PRIVATE"] | {".local", "settings.local.json", "hooks.json", "config.toml"}
UNITS = {
    "skills/components": ("scripts/components_index.py",),
    "skills/commit-checks": ("scripts/check.py", "scripts/install.py", "scripts/feature_choices.py", "scripts/governed.py",
                             "references/feature-inventory.json"),
    "skills/coders": ("scripts/coders_tool.py", "scripts/usage_capture.py"),
    "skills/workflow-routing": ("scripts/setup.py",),
    "skills/phase/process-phase": ("scripts/phase_tool.py",),
    "skills/milestone/process-phase": (),
}


class Refusal(ValueError):
    """Only fixed diagnostics may reach the terminal."""


def require(ok, message="invalid input"):
    if not ok:
        raise Refusal(message)


def fingerprint(data):
    return sha256(data).hexdigest()


def encoded(value):
    return (json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def read_json(data, error="invalid input"):
    try:
        value = json.loads(data, object_pairs_hook=AUDIT["unique"], parse_constant=reject_constant)
        require(isinstance(value, dict), error)
        return value
    except (ValueError, RecursionError):
        raise Refusal(error) from None


def reject_constant(_):
    raise ValueError


def version(text):
    require(isinstance(text, str) and re.fullmatch(r"(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}", text, re.ASCII))
    return tuple(map(int, text.split(".")))


def canonical_day(value):
    day = date.fromisoformat(value)
    require(day.isoformat() == value)
    return day


def positive(value):
    return type(value) is int and value > 0


def scoped(item):
    require(item["workflow"] in WORKFLOWS and item["client"] in CLIENTS)
    return tuple(item[key] for key in SCOPE)


def validate(data, *, proposal_for=None):
    """Validate the whole file before selecting a scope, even for a disabled client."""
    error = "invalid proposal" if proposal_for else "invalid choices"
    try:
        doc = read_json(data)
        keys = {"version", "choices"} if proposal_for else {"version", "choices", "acknowledgements"}
        require(doc.keys() == keys and type(doc["version"]) is int and doc["version"] == 1)
        require(isinstance(doc["choices"], list) and isinstance(doc.get("acknowledgements", []), list))
        seen = set()
        for row in doc["choices"]:
            AUDIT["fields"](row, {*SCOPE, "feature", "decision", "owner", "date", "reason", "requirement"},
                            {"expires"})
            scope = scoped(row)
            require(not proposal_for or scope == proposal_for)
            require(row["feature"] in AUDIT["FEATURES"] and row["decision"] in ("enable", "decline"))
            require(positive(row["requirement"]) and scope + (row["feature"],) not in seen)
            seen.add(scope + (row["feature"],))
            for key in ("reason", "owner"):
                AUDIT["label"](row[key])
            start = canonical_day(row["date"])
            if "expires" in row:
                require(canonical_day(row["expires"]) >= start)
        for row in doc.get("acknowledgements", []):
            AUDIT["fields"](row, {*SCOPE, "delivery", "provider", "release", "inventory"})
            scope = scoped(row)
            require(scope not in seen and positive(row["inventory"]))
            seen.add(scope)
            require((row["delivery"] == "plugin" and row["provider"] in PROVIDERS)
                    or (row["delivery"] == "sync" and row["provider"] is None))
            version(row["release"])
        return doc
    except (KeyError, TypeError, ValueError, OverflowError):
        raise Refusal(error) from None


def path_at(root, name, *, directory=False, optional=True):
    try:
        return AUDIT["checked"](root, name, directory=directory, optional=optional)
    except (ValueError, OSError):
        raise Refusal("unsafe path") from None


def absolute(path, *, directory=True):
    name = Path(path).absolute()
    blocked = PRIVATE - {".codex", ".claude", ".local"}
    require(".." not in name.parts and not blocked.intersection(part.casefold() for part in name.parts),
            "unsafe path")
    return path_at(Path("/"), name.relative_to("/"), directory=directory, optional=False)


def public(name, *, skills=False):
    path = Path(name)
    parts = tuple(p.casefold() for p in path.parts)
    require(parts and not path.is_absolute() and ".." not in parts, "unsafe path")
    if skills and parts[:2] in ((".claude", "skills"), (".codex", "skills")):
        parts = parts[2:]
    require(not PRIVATE.intersection(parts), "unsafe path")
    return path


def load_inventory(release):
    data = path_at(release, INVENTORY, optional=False).read_bytes()
    inventory = read_json(data)
    require(inventory.keys() == {"version", "features"} and positive(inventory["version"]))
    features = inventory["features"]
    require(features.keys() == set(AUDIT["FEATURES"]))
    for spec in features.values():
        require(spec.keys() == {"requirement", "workflows", "units"} and positive(spec["requirement"]))
        require(spec["workflows"].keys() == set(WORKFLOWS)
                and set(spec["workflows"].values()) <= {"required", "optional", "inapplicable"})
        units = spec["units"]
        require(isinstance(units, list) and units and len(set(units)) == len(units) and set(units) <= UNITS.keys())
    for workflow in WORKFLOWS:
        mandatory = {"hook", "attribution", "index"}
        if workflow == "milestone":
            mandatory.add("capture")
        for name in mandatory:
            require(features[name]["workflows"][workflow] == "required")
    return inventory


def release_identity(release):
    manifest = path_at(release, ".claude-plugin/plugin.json")
    if manifest:
        doc = read_json(manifest.read_bytes())
        name = ROUTING["verified_provider"](doc)
        require(name in PROVIDERS)
        version(doc["version"])
        return "plugin", name, doc["version"]
    text = path_at(release, "devtools/PLUGIN_VERSION", optional=False).read_text().strip()
    version(text)
    return "sync", None, text


def dependencies(inventory, workflow):
    units = {unit for spec in inventory["features"].values()
             if spec["workflows"][workflow] != "inapplicable" for unit in spec["units"]}
    units.update(("skills/workflow-routing", f"skills/{workflow}/process-phase"))
    require({"skills/coders", "skills/commit-checks"} <= units)
    return sorted(units)


def planning_folder(root):
    """Permit one relative planning alias to a real public directory in this checkout."""
    settings = path_at(root, ".devtools/phase_tool.settings.json")
    config = read_json(settings.read_bytes()) if settings else {}
    name = public(config.get("planning_dir", ".planning"))
    if name.parent != Path("."):
        path_at(root, name.parent, directory=True)
    folder = root / name
    if folder.is_symlink():
        # Only cancel leading parents against the already checked directory.
        # Collapsing an arbitrary name/.. could hide an intermediate link.
        reader = runpy.run_path(str(HERE / "check.py"))
        try:
            link = reader["skill_target"](root, folder)
        except (ValueError, OSError):
            raise Refusal("unsafe path") from None
        folder = path_at(root, public(link), directory=True, optional=False)
    else:
        path_at(root, name, directory=True)
    for leaf in ("STATE.md", "ROADMAP.md", "phases", "milestones"):
        path_at(folder, leaf, directory=leaf in ("phases", "milestones"))
    return folder


def route(root, workflow, client, delivery, provider, setup_route=None):
    """Read only project routing evidence. Client settings cannot establish a binding here."""
    for name in (".devtools/workflow-routing.json", ".devtools/workflow-routing/hooks.json",
                 ".devtools.toml", RECEIPT):
        path_at(root, name)
    try:
        saved = (ROUTING["saved_route"](root)[0] if setup_route is None
                 else ROUTING["validate_config"](setup_route))
        if saved and saved["delivery"][client] == "disabled":
            return "disabled"
        mode = ROUTING["project_workflow"](root, saved)
        if mode and mode != workflow:
            return "workflow"
        if saved:
            if delivery != saved["delivery"][client]:
                return "delivery"
            if provider and provider != ROUTING["plugin_owner"](saved, client):
                return "provider"
    except ROUTING["Conflict"]:
        return "workflow"
    return None


def installed_unit(release, name):
    folder = {"skills/phase/process-phase": "skills/process-roadmap-phase",
              "skills/milestone/process-phase": "skills/process-phase"}.get(name, name)
    for leaf in ("SKILL.md", *UNITS[name]):
        path = path_at(release, Path(folder) / leaf)
        if path is None or not path.stat().st_size:
            return "missing"
    return "current"


def client_for(dest):
    prefix = Path(dest).parts[:2]
    if prefix in ((".agents", "skills"), (".codex", "skills")):
        return "codex"
    if prefix == (".claude", "skills"):
        return "claude"
    return None


def link_root(target, own, configured, delivered):
    """How sync.link_skills leads from a synced page to another skill, as a function of its path."""
    def relative(path):
        beside = Path(own, path)
        here = any(beside.is_relative_to(folder) for folder in delivered)
        return quote(Path(os.path.relpath(beside if here else Path(configured, path), target.parent)).as_posix())
    return relative if target.suffix == ".md" else None


def desired(origins, entries, client):
    """Project sync's directory, split-file and template rules onto just these origins.

    The release is data. Never import its renderer or follow arbitrary source paths
    from the checkout. A split component script can live outside discovery.
    """
    files = {}
    delivered = [Path(entry["dest"]) for entry in entries]
    for entry in entries:
        source = Path(entry["source"])
        dest = Path(entry["dest"])
        require(not source.is_absolute() and ".." not in source.parts and source.parts)
        if client_for(dest) not in (client, None):
            continue
        for origin in origins:
            if not origin.is_relative_to(source):
                continue
            tail = origin.relative_to(source)
            if tail.as_posix() in entry.get("exclude", []):
                continue
            target = public(dest / tail, skills=True)
            require(target not in files)
            # Match sync.desired_files, including a whole skills tree.
            parent = dest
            for _ in source.parts[2 if source.parts[1:2] in (("phase",), ("milestone",)) else 1:]:
                parent = parent.parent
            root = str(parent) if client_for(parent) else ".claude/skills"
            whole_tree = source == Path("skills") and "skill_root" not in entry.get("values", {})
            values = {"skill_root": root, **entry.get("values", {})}
            files[target] = origin, values, whole_tree, link_root(target, root, values["skill_root"], delivered)
    return files


def unit_files(release, name):
    base = path_at(release, name, directory=True, optional=False)
    for parent, dirs, files in os.walk(base, onerror=AUDIT["raise_error"]):
        if "__pycache__" in dirs:
            dirs.remove("__pycache__")
        for item in dirs + files:
            relative = public((Path(parent) / item).relative_to(release))
            path_at(release, relative, directory=item in dirs, optional=False)
            if item in files:
                yield relative


def rendered(release, origin, values, whole_tree, link=None):
    data = (release / origin).read_bytes()
    try:
        text = data.decode()
    except UnicodeDecodeError:
        return data
    workflow = origin.parts[1]
    if whole_tree and workflow in WORKFLOWS:
        # Workflow peers keep their subdirectory in a whole-tree sync.
        siblings = {p.name for p in (release / "skills" / workflow).iterdir()
                    if not p.is_symlink() and p.is_dir()}
        text = re.sub(r"(\{\{devtools:skill_root\}\}/)([\w-]+)",
                      lambda m: m[1] + workflow + "/" + m[2] if m[2] in siblings
                      else m[0], text)
    if link:
        # Match sync.SKILL_LINK: a Markdown link is relative to its page, a command to the project.
        text = re.sub(r"(\]\(\s*<?|^ {0,3}\[[^\]\n]+\]:\s*<?)\{\{devtools:skill_root\}\}/([^\s)>#]+)",
                      lambda m: m[1] + link(m[2]), text, flags=re.M)
    return re.sub(r"\{\{devtools:([a-z_]+)\}\}", lambda m: str(values[m[1]]), text).encode()


def sync_unit(root, release, client, name, entries, receipt):
    files = desired(list(unit_files(release, name)), entries, client)
    recorded = {Path(dest): row for dest, row in receipt.items()
                if client_for(dest) in (None, client) and Path(row["origin"]).is_relative_to(name)}
    if not files:
        return "omitted"
    origins = {row[0] for row in files.values()}
    if any(Path(name) / key not in origins for key in ("SKILL.md", *UNITS[name])):
        return "missing"
    for dest, (origin, values, whole_tree, link) in files.items():
        row = recorded.get(dest)
        if not row and any(r["origin"] == str(origin) for r in recorded.values()):
            return "moved"
        actual = path_at(root, dest)
        if not actual:
            return "missing"
        expected = rendered(release, origin, values, whole_tree, link)
        mode = stat.S_IMODE((release / origin).stat().st_mode)
        if (not row or row.get("origin") != str(origin) or row.get("mode") != oct(mode)
                or row.get("sha256") != fingerprint(expected)
                or stat.S_IMODE(actual.stat().st_mode) != mode or actual.read_bytes() != expected):
            return "stale"
    return "current" if recorded.keys() == files.keys() else "stale"


def inspect_units(root, release, workflow, client, delivery, inventory):
    names = dependencies(inventory, workflow)
    if delivery == "plugin":
        return [dict(source=name, state=installed_unit(release, name)) for name in names]
    config = path_at(root, ".devtools.toml")
    receipt = path_at(root, RECEIPT)
    entries = tomllib.loads(config.read_text()).get("sync", []) if config else []
    files = read_json(receipt.read_bytes())["files"] if receipt else {}
    require(isinstance(files, dict) and isinstance(entries, list))
    return [dict(source=name, state=sync_unit(root, release, client, name, entries, files)) for name in names]


def tracked_policies(root, revision):
    """Read the two exact policy names from one tree, retaining each regular blob's identity."""
    entries = GIT(root, "ls-tree", "-z", revision, "--", OWNERSHIP, REACH)
    policies = {}
    for entry in entries.split("\0"):
        if not entry:
            continue
        meta, name = entry.split("\t", 1)
        require(name in (OWNERSHIP, REACH) and name not in policies)
        require(meta.startswith(("100644 blob ", "100755 blob ")))
        oid = meta.split()[2]
        policies[name] = oid, read_json(GIT(root, "cat-file", "blob", oid))
    return policies


def verify_policy(policy, today):
    """Use the actual mode validator without importing project settings or starting admission."""
    kind = policy["format"]
    AUDIT["label"](policy["repository"])
    if kind != "devtools-ontology-admission/1":
        AUDIT["label"](policy["owner"])
        AUDIT["label"](policy["reason"])
    if kind == "devtools-ontology-policy/2":
        scripts = SKILLS / "components/scripts"
        result = subprocess.run([sys.executable, "-I", "-B", "-c",
                                 "import sys,json;sys.path.insert(0,sys.argv[1]);"
                                 "from ontology_admission import validate_policy;"
                                 "validate_policy(json.load(sys.stdin))", scripts],
                                cwd=scripts, input=encoded(policy), capture_output=True,
                                env=AUDIT["environment"](), timeout=10)
        require(result.returncode == 0)
        return policy["mode"]
    require(kind in ("devtools-ontology-grace/1", "devtools-ontology-admission/1"))
    if kind == "devtools-ontology-grace/1" or "valid_until" in policy:
        return "expired" if canonical_day(policy["valid_until"]) < today else "grace"
    return "required"


def ownership_authority(root, head, snapshots, today):
    """A working copy must match HEAD exactly. Only commits can supply a mode."""
    policies = {rev: files.get(OWNERSHIP, (None, None)) for rev, files in snapshots.items()}
    modes = {}
    for oid, policy in policies.values():
        if oid is not None and oid not in modes:
            modes[oid] = verify_policy(policy, today)
    head_oid, _ = policies[head]
    path = path_at(root, OWNERSHIP)
    matches = False
    if path:
        data = path.read_bytes()
        # Compare actual bytes, including trailing whitespace, in either Git object format.
        digest = sha256 if head_oid and len(head_oid) == 64 else sha1
        matches = digest(f"blob {len(data)}\0".encode() + data).hexdigest() == head_oid
        if not matches:
            verify_policy(read_json(data), today)
    if not modes:
        if path:
            return dict(source=OWNERSHIP, state="conflicting", decision=None)
        return None
    mode = modes[head_oid] if head_oid else next(iter(modes.values()))
    state = "expired" if mode == "expired" else "current"
    if not matches or ("required" in modes.values() and mode != "required"):
        state = "conflicting"
    return dict(source=OWNERSHIP, mode=mode, state=state,
                decision="decline" if mode == "disabled" else "enable")


def hook_exception(root, folder, phase, decision):
    """Only the native decision reader can recognize a visible phase-scoped exception."""
    if not path_at(folder, "DECISIONS.md"):
        return False
    tool = SKILLS / "process-roadmap-phase/scripts/phase_tool.py"
    if not tool.exists():
        tool = SKILLS / "phase/process-phase/scripts/phase_tool.py"
    require(tool.is_file() and not tool.is_symlink())
    code = """
import runpy, sys
from pathlib import Path
from types import SimpleNamespace
tool = runpy.run_path(sys.argv[1])
try:
    tool["require_dec"](SimpleNamespace(dir=Path(sys.argv[2])), sys.argv[3], hook_phase=sys.argv[4])
except tool["ToolError"]:
    sys.exit(1)
"""
    done = subprocess.run([sys.executable, "-I", "-B", "-c", code, tool, folder, decision, phase],
                          cwd=root, stdin=subprocess.DEVNULL, capture_output=True, timeout=10,
                          env=AUDIT["environment"]())
    return done.returncode == 0


def authorities(root, head, target, workflow, folder, phase, exception, today):
    """Project decisions cannot cancel a requirement effective on the integration base."""
    facts = {}
    # Both inputs have already been resolved to commit IDs. A commit is its own sole merge base.
    bases = [head] if target == head else GIT(root, "merge-base", "--all", target, head).splitlines()
    protected = {target, *bases}
    snapshots = {rev: tracked_policies(root, rev) for rev in dict.fromkeys([target, *bases, head])}
    ownership = ownership_authority(root, head, snapshots, today)
    if ownership:
        facts["ownership"] = ownership
    rules = path_at(root, RULES)
    if rules:
        config = read_json(rules.read_bytes())
        if "project_rules" in config:
            require(type(config["project_rules"]) is bool)
            facts["project_rules"] = dict(source=RULES, decision="enable" if config["project_rules"] else "decline")
    pref = path_at(root, PREFERENCE)
    preferences = read_json(pref.read_bytes()) if pref else {}
    require(all(type(preferences.get(key, False)) is bool for key in ("declined", "standalone")))
    path = path_at(root, REACH)
    working = read_json(path.read_bytes()) if path else None
    policies = {rev: files.get(REACH, (None, None))[1] for rev, files in snapshots.items()}
    for policy in [working, *policies.values()]:
        if policy is not None:
            require(type(policy["version"]) is int and policy["version"] == 1)
    if any(policies.values()) or working:
        inherited = any(policies[rev] for rev in protected)
        facts["reachability"] = dict(source="target" if inherited else REACH, decision="enable",
                                     state="conflicting" if not working or preferences.get("declined") else "current")
    elif preferences.get("declined"):
        facts["reachability"] = dict(source=PREFERENCE, decision="decline")
    if exception:
        require(workflow == "phase" and phase and re.fullmatch(r"DEC-(?:[1-9][0-9]{3}|[0-9]{3})", exception))
        if hook_exception(root, folder, phase, exception):
            facts["hook"] = dict(source=exception, decision="decline", phase=phase)
        else:
            facts["hook"] = dict(source=exception, state="conflicting", decision=None)
    return facts


def decision_row(name, spec, workflow, choice, authority, today):
    applicability = spec["workflows"][workflow]
    row = dict(feature=name, applicability=applicability, requirement=spec["requirement"],
               decision=None, state="missing", source=None)
    if applicability == "inapplicable":
        return dict(row, state="inapplicable")
    exception = name == "hook" and authority and authority.get("phase")
    if authority:
        row.update({"state": "current", **authority})
        # Unversioned preferences attest only to the original requirement.
        if not choice and authority["source"] in (RULES, PREFERENCE) and spec["requirement"] != 1:
            row["state"] = "incompatible"
    if choice:
        if not authority:
            row.update(decision=choice["decision"], source=CHOICES, state="current")
        if authority and choice["decision"] != authority["decision"] and not exception:
            row["state"] = "conflicting"
        elif choice["requirement"] != spec["requirement"] or canonical_day(choice["date"]) > today:
            row["state"] = "incompatible"
        elif "expires" in choice and canonical_day(choice["expires"]) < today:
            row["state"] = "expired"
    if (applicability == "required" and row["decision"] == "decline" and row["state"] == "current"
            and not (exception and (not choice or choice["decision"] == "enable"))):
        row["state"] = "conflicting"
    return row


def merge(doc, updates, acknowledgement=None):
    """A proposal replaces only named choices. Empty proposals reconcile a release."""
    choices = {scoped(row) + (row["feature"],): row for row in doc["choices"]}
    before = choices.copy()
    for row in updates:
        choices[scoped(row) + (row["feature"],)] = row
    acks = {scoped(row): row for row in doc["acknowledgements"]}
    if acknowledgement:
        acks[scoped(acknowledgement)] = acknowledgement
    return dict(version=1, choices=list(choices.values()), acknowledgements=list(acks.values())), choices != before


def preview_key(root, release, scope, raw, proposal, inventory, report, phase, exception, folder):
    """Bind owner approval to this checkout, explicit inputs, resolved revisions and observed state."""
    documents = {}
    for name in (".devtools.toml", RECEIPT, ".devtools/workflow-routing.json",
                 ".devtools/workflow-routing/hooks.json", ".devtools/phase_tool.settings.json",
                 OWNERSHIP, REACH, PREFERENCE, RULES):
        path = path_at(root, name)
        documents[name] = fingerprint(path.read_bytes()) if path else None
    if exception:
        decision = path_at(folder, "DECISIONS.md")
        documents["decision"] = fingerprint(decision.read_bytes()) if decision else None
    inputs = [str(root), str(release), scope, phase, exception, fingerprint(raw) if raw else None,
              fingerprint(proposal), inventory, documents, report]
    return fingerprint(encoded(inputs))


def evaluate(project, workflow, client, target, release, *, proposal=None, phase=None, exception=None,
             setup_route=None):
    # A projected route can inform setup, never authorize a choices proposal.
    require(setup_route is None or proposal is None)
    scope = workflow, client
    require(workflow in WORKFLOWS and client in CLIENTS)
    require(not phase or re.fullmatch(r"\d{2,}(?:\.\d+){0,3}", phase))
    root, release = absolute(project), absolute(release)
    require(not release.is_relative_to(root) or release == root, "unsafe path")
    chosen = path_at(root, CHOICES)
    raw = chosen.read_bytes() if chosen else None
    doc = validate(raw) if raw is not None else dict(version=1, choices=[], acknowledgements=[])
    proposal_bytes = None
    updates = []
    if proposal is not None:
        file = absolute(proposal, directory=False)
        public(file.relative_to("/"))
        require(file != root / CHOICES, "invalid proposal")
        proposal_bytes = file.read_bytes()
        updates = validate(proposal_bytes, proposal_for=scope)["choices"]
    AUDIT["validate_target"](target)
    _, _, head = AUDIT["metadata"](root, with_head=True)
    revision = AUDIT["revision"](root, target, verified_head=head)
    folder = planning_folder(root)
    inventory = load_inventory(release)
    delivery, provider, number = release_identity(release)
    problem = route(root, workflow, client, delivery, provider, setup_route)
    ack = dict(workflow=workflow, client=client, provider=provider, delivery=delivery,
               release=number, inventory=inventory["version"])
    report = dict(version=1, **ack, head=head, target=revision, acknowledged=False,
                  eligible=False, live="unverified", action=None, units=[], features=[])
    if problem == "disabled":
        report.update(delivery="disabled", provider=None, release=None,
                      features=[dict(feature=name, state="inapplicable", decision=None, source=None)
                                for name in inventory["features"]])
        if proposal is not None:
            report["action"] = "Reconcile an enabled client."
    else:
        merged, changed = merge(doc, updates)
        previous = next((row for row in doc["acknowledgements"] if scoped(row) == scope), None)
        downgrade = previous and (version(previous["release"]) > version(number)
                                  or previous["inventory"] > inventory["version"])
        rows = {row["feature"]: row for row in merged["choices"] if scoped(row) == scope}
        today = datetime.now(timezone.utc).date()
        facts = authorities(root, head, revision, workflow, folder, phase, exception, today)
        report["features"] = [decision_row(name, spec, workflow, rows.get(name), facts.get(name), today)
                              for name, spec in inventory["features"].items()]
        report["units"] = inspect_units(root, release, workflow, client, delivery, inventory)
        gaps = [r["feature"] for r in report["features"] if r["state"] not in ("current", "inapplicable")]
        drift = [r["source"] for r in report["units"] if r["state"] != "current"]
        if problem:
            report["action"] = f"Reconcile the {client} {problem} with the saved project route."
        elif downgrade:
            report["action"] = "Refuse downgrade. Select the acknowledged release or a newer one."
        elif drift:
            report["action"] = f"Restore the {client} delivery of {', '.join(drift)} and preview again."
        elif gaps:
            report["action"] = f"Review {', '.join(gaps)} for {workflow} on {client} and preview a proposal."
        else:
            report["acknowledged"] = previous == ack and not changed
            report["eligible"] = report["acknowledged"] or proposal is not None
            if not report["eligible"]:
                report["action"] = f"Preview an empty choices proposal to acknowledge {client} {number}."
    if proposal is not None:
        report["preview_sha256"] = preview_key(root, release, scope, raw, proposal_bytes, inventory,
                                               report, phase, exception, folder)
    result, _ = merge(doc, updates, ack if report["eligible"] else None)
    return report, raw, result


def resolve(project, workflow, client, target, release, **options):
    """Return the same read-only observations as preview. No local setup or live claims."""
    return evaluate(project, workflow, client, target, release, **options)[0]


def publish(root, prior, result):
    import fcntl
    parent = root / ".devtools"
    dest = root / CHOICES
    temporary = None
    try:
        parent.mkdir(exist_ok=True)
        directory = os.open(parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
        try:
            fcntl.flock(directory, fcntl.LOCK_EX)
            old = path_at(root, CHOICES)
            require((old.read_bytes() if old else None) == prior, "stale preview")
            if prior and read_json(prior) == result:
                return
            with tempfile.NamedTemporaryFile(dir=parent, delete=False) as out:
                temporary = Path(out.name)
                out.write(encoded(result))
                out.flush()
                os.fchmod(out.fileno(), stat.S_IMODE(old.stat().st_mode) if old else 0o644)
                os.fsync(out.fileno())
            os.replace(temporary, dest)
        finally:
            os.close(directory)
    except OSError:
        raise Refusal("write failed") from None
    finally:
        if temporary:
            temporary.unlink(missing_ok=True)


def inspect_upgrade(project, workflow, target, releases):
    """Inspect each explicitly named delivery independently without minting an acknowledgement."""
    require(releases and set(releases) <= set(CLIENTS))
    rows = {client: resolve(project, workflow, client, target, root) for client, root in releases.items()}
    return dict(version=1, clients=rows, ok=all(row["action"] is None for row in rows.values()))


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Refusal("invalid arguments")


def main():
    parser = Parser(description=__doc__, allow_abbrev=False)
    parser.add_argument("command", choices=("preview", "apply"))
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--workflow", choices=WORKFLOWS, required=True)
    parser.add_argument("--client", choices=CLIENTS, required=True)
    parser.add_argument("--target", required=True)
    parser.add_argument("--release-root", type=Path, required=True)
    parser.add_argument("--proposal", type=Path)
    parser.add_argument("--approve")
    parser.add_argument("--phase")
    parser.add_argument("--allow-missing-hook")
    try:
        args = parser.parse_args()
        apply = args.command == "apply"
        if apply:
            require(args.proposal and args.approve, "approval required")
        else:
            require(args.approve is None, "invalid arguments")
        report, prior, result = evaluate(args.project, args.workflow, args.client, args.target,
                                         args.release_root, proposal=args.proposal, phase=args.phase,
                                         exception=args.allow_missing_hook)
        if apply:
            require(args.approve == report["preview_sha256"], "stale preview")
            if report["eligible"]:
                publish(absolute(args.project), prior, result)
                report.update(acknowledged=True, action=None)
        print(json.dumps(report))
        return int(report["action"] is not None)
    except Refusal as exc:
        print(f"feature choices: {exc}", file=sys.stderr)
    except AUDIT["ERRORS"]:
        print("feature choices: invalid input", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
