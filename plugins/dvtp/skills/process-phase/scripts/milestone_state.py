"""Native milestone progress for phase_tool. Only transitions write a checkpoint.

An explicit committed ruling binds the unit and maps obligations to gate commands.
Read commands as data. Only a numbered record can establish completion.
"""

import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import tempfile


PHASE = r"phase-([1-9][0-9]{0,3})([a-z]?)"
NAME = r"[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}"
RECORD = r"([0-9]{3})-([A-Za-z0-9_.-]+)\.md"
SHA = r"[0-9a-f]{64}"
DECISIONS = ("owner approved", "delegated (auto=true) approved")
ACTIONS = {"start": ("ready", "active"), "pause": ("active", "paused"),
           "resume": ("paused", "active"), "amend": ("amendment_pending", "active")}


class Refusal(ValueError):
    """Domain error returned in the phase tool's envelope."""


def require(condition, code, message):
    if not condition:
        raise Refusal(code, message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate field")
    return result


def document(data, code):
    try:
        value = json.loads(data.decode(), object_pairs_hook=unique)
    except (UnicodeError, ValueError, RecursionError) as exc:
        raise Refusal(code, f"invalid JSON: {exc}") from exc
    require(isinstance(value, dict), code, "expected a JSON object")
    return value


def safe(root, name):
    """Use literal repository paths for Git and the filesystem, including evidence."""
    require(isinstance(name, str) and not re.search(r"[\x00-\x1f\\:*?\[\]]", name)
            and all(p.casefold() not in ("", ".", "..", ".git") for p in name.split("/")),
            "UNSAFE_PATH", f"expected a literal project-relative path: {name!r}")
    path = root / name
    require(path.resolve() == path and not path.is_symlink(), "UNSAFE_PATH", f"redirected path: {name}")
    return path


def git(root, *args):
    result = subprocess.run(["git", "--no-replace-objects", *args], cwd=root, capture_output=True, timeout=30)
    require(result.returncode == 0, "HISTORY", f"cannot verify Git {args[0]} in this checkout")
    return result.stdout


def route(pl, args, tool):
    """Use the invoking installation's existing provider and workflow checks."""
    root = pl.root
    require(root == tool.PROJECT_ROOT and not any(os.environ.get(k) for k in
            ("GIT_DIR", "GIT_COMMON_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_OBJECT_DIRECTORY",
             "GIT_LITERAL_PATHSPECS", "GIT_ICASE_PATHSPECS", "GIT_GLOB_PATHSPECS", "GIT_NOGLOB_PATHSPECS"))
            and Path(os.fsdecode(git(root, "rev-parse", "--show-toplevel").rstrip(b"\n"))).resolve() == root,
            "BAD_PROJECT", "run from the selected Git worktree without Git path overrides")
    safe(root, tool.PLANNING)
    require(tool.PLUGIN is not None, "WORKFLOW", "use the milestone command from an installed plugin")
    for name in (".devtools/phase_tool.settings.json", ".devtools/workflow-routing.json",
                 ".devtools/workflow-routing/hooks.json", ".devtools-receipt.json", ".devtools.toml"):
        path = safe(root, name)
        require(not path.exists() or path.is_file(), "WORKFLOW", f"expected file: {name}")
    if tool.SETTINGS_FILE.is_file():
        document(tool.SETTINGS_FILE.read_bytes(), "SETTINGS")
    require(tool.load_settings() == tool.SETTINGS, "STALE", "phase settings changed during the check")
    script = safe(tool.PLUGIN, "skills/workflow-routing/scripts/setup.py")
    require(script.is_file(), "WORKFLOW", "missing workflow routing companion")
    routing = runpy.run_path(str(script))
    try:
        routing["resolve_workflow"](root, plugin=tool.PLUGIN, harness=args.harness, requested="milestone")
        _, state = routing["saved_route"](root)
        if state and state["planning_dir"] != tool.PLANNING:
            raise ValueError("planning_dir conflicts with the routing receipt")
    except (OSError, ValueError) as exc:
        raise Refusal("WORKFLOW", str(exc)) from exc


class Checkout:
    """One Git snapshot with byte checks independent of filters or assume-unchanged."""

    def __init__(self, root):
        self.root = root
        self.head = git(root, "rev-parse", "--verify", "HEAD").decode().strip()
        roots = git(root, "rev-list", "--max-parents=0", self.head).decode().splitlines()
        require(len(roots) == 1 and git(root, "rev-parse", "--is-shallow-repository").strip() == b"false",
                "HISTORY", "need complete Git history with a single project root")
        self.project = roots[0]
        self.branch = git(root, "branch", "--show-current").decode().strip()
        require(self.branch, "BAD_BRANCH", "detached HEAD cannot own a milestone phase")
        self.files = {}
        self.trees = {}
        self.blobs = {}
        self.changes = {}

    def history(self, path):
        if path not in self.changes:
            self.changes[path] = git(self.root, "log", "--first-parent", "--reverse", "--format=%H",
                                     self.head, "--", path).decode().splitlines()
        return self.changes[path]

    def tree(self, rev, path):
        key = (rev, path)
        if key not in self.trees:
            row = git(self.root, "ls-tree", "-z", rev, "--", path)
            if not row:
                return None
            meta, _, name = row[:-1].partition(b"\t")
            mode, kind, oid = meta.split()
            require(kind == b"blob" and mode in (b"100644", b"100755") and name == os.fsencode(path),
                    "UNSAFE_PATH", f"expected ordinary tracked file: {path}")
            self.trees[key] = (mode, oid)
        return self.trees[key]

    def historical(self, rev, path, code):
        entry = self.tree(rev, path)
        require(entry, code, f"{path} missing at the cited revision")
        if entry[1] not in self.blobs:
            self.blobs[entry[1]] = git(self.root, "cat-file", "blob", entry[1])
        return self.blobs[entry[1]]

    def read(self, path, code="BAD_RECORD", optional=False):
        if path in self.files:
            return self.files[path]
        source = safe(self.root, path)
        entry = self.tree(self.head, path)
        stage = git(self.root, "ls-files", "--stage", "-z", "--", path)
        if not entry and not source.exists() and not stage:
            require(optional, code, f"missing committed {path}")
            self.files[path] = None
            return None
        require(not source.exists() or source.is_file() and source.stat().st_nlink == 1,
                "UNSAFE_PATH", f"expected a single ordinary file: {path}")
        require(entry and source.is_file() and stage == b" ".join((*entry, b"0\t" + os.fsencode(path) + b"\0")),
                "UNCOMMITTED", f"commit or restore {path} before continuing")
        data = source.read_bytes()
        require(data == self.historical(self.head, path, code), "UNCOMMITTED", f"commit or restore {path}")
        require(data.strip(), code, f"empty input: {path}")
        self.files[path] = data
        return data

    def unchanged(self):
        old, self.files = self.files, {}
        for path, data in old.items():
            require(self.read(path, optional=data is None) == data, "STALE", f"{path} changed during the check")
        require(self.head == git(self.root, "rev-parse", "HEAD").decode().strip()
                and self.branch == git(self.root, "branch", "--show-current").decode().strip(),
                "STALE", "the branch or revision changed during the check")


def scalar(text):
    if text.startswith('"'):
        try:
            return json.loads(text)
        except ValueError as exc:
            raise Refusal("BAD_RECORD", "invalid quoted record field") from exc
    require(text.strip() == text and text and text[0] not in "'&*!|>{[#" and " #" not in text,
            "BAD_RECORD", "use a plain or JSON-quoted record field")
    return text


def record_fields(raw, name, scope):
    """Recognize a strict subset of milestone-record-format.md, with no YAML coercion."""
    header, sep, body = raw.decode().removeprefix("\ufeff").replace("\r\n", "\n").partition("\n---\n")
    require(header.startswith("---\n") and sep and body.strip(), "BAD_RECORD", "missing record header or body")
    sections = ["# Claim", "## Gate output (verbatim)", "## Boundary", "## Open questions"]
    if scope != "plan":
        sections.append("## Refactoring review")
    for title in sections:
        matches = re.findall(r"^" + re.escape(title) + r"(?: [^\n]*)?\n((?:(?!^#).)*)", body, re.M | re.S)
        require(len(matches) == 1 and (matches[0].strip() or title == "## Open questions"),
                "BAD_RECORD", f"missing or ambiguous record section: {title}")
    lines = iter(header.splitlines()[1:])
    fields, gates, evidence = {}, [], {}
    section, output = None, False
    for line in lines:
        field = re.fullmatch(r"(milestone|station|skill|scope|date): (.+)", line)
        if field and section is None:
            require(field[1] not in fields, "BAD_RECORD", "duplicate record identity")
            fields[field[1]] = scalar(field[2])
        elif line in ("gate:", "gates:") and section is None:
            section = line
        elif line == "evidence:" and gates and section != line:
            section = line
        elif section == "evidence:":
            path = re.fullmatch(r"  - path: (.+)", line)
            sha = re.fullmatch(r"    sha256: (" + SHA + ")", next(lines, ""))
            require(path and sha, "BAD_RECORD", "expected evidence path and SHA-256")
            key = scalar(path[1])
            require(key not in evidence, "BAD_RECORD", f"duplicate evidence: {key}")
            evidence[key] = sha[1]
        elif section in ("gate:", "gates:"):
            indent = "  " if section == "gate:" else "    "
            prefix = "  command: " if section == "gate:" else "  - command: "
            if line.startswith(indent + "output: ") and gates and not output:
                scalar(line.removeprefix(indent + "output: "))
                output = True
                continue
            require(line.startswith(prefix) and (not gates or section == "gates:"),
                    "BAD_RECORD", "invalid gate or duplicate command field")
            cmd = scalar(line.removeprefix(prefix))
            result = next(lines, "")
            require(result.startswith(indent + "exit: "), "BAD_RECORD", "missing gate exit")
            gates.append((cmd, result.removeprefix(indent + "exit: ")))
            output = False
        else:
            raise Refusal("BAD_RECORD", "unsupported record field or indentation")
    require(fields.get("milestone") == name and fields.get("scope") == fields.get("station") == scope
            and fields.get("date") and fields.get("skill") and evidence,
            "BAD_RECORD", f"missing or conflicting record identity or evidence for {name}/{scope}")
    return gates, evidence


class Milestone:
    def __init__(self, checkout, planning, name, phase):
        self.git, self.name, self.phase = checkout, name, phase
        self.home = f"{planning}/milestones/{name}"
        self.notes = f"{self.home}/notes"
        self.plan = f"{self.notes}/{name}-plan.md"
        self.spec = f"{self.notes}/{phase}-spec.md"
        self.approval = f"{self.notes}/{phase}-approval.json"
        self.progress = f"{self.notes}/{phase}-progress.json"
        number, suffix = re.fullmatch(PHASE, phase).groups()
        self.target = f"{name}/phase-{int(number):02d}{suffix}"
        safe(checkout.root, self.notes)
        project = checkout.read(f"{planning}/PROJECT.md", "NO_PROJECT")
        self.unit = dict(project=checkout.project, planning_dir=planning, milestone=name, phase=phase)
        self.records = self.inventory()
        plan = checkout.read(self.plan, "NO_PLAN")
        record = self.latest("plan", "MISSING_PLAN_GATE")
        gates, citations = self.record(record, "plan")
        expected = f"{self.plan} sha256 {digest(plan)}"
        require(len(gates) == 1 and gates[0][0] in {
            f"ruling: {who} {decision} {expected}" for who in ("owner", "delegated (auto=true)")
            for decision in ("approved", "amended")}
            and gates[0][1] in ('"n/a -- ruling"', "n/a -- ruling") and citations.get(self.plan) == digest(plan),
            "PLAN_GATE", "the latest plan ruling must approve the current plan path and SHA-256")
        self.binding = dict(**self.unit, project_sha256=digest(project), plan_sha256=digest(plan),
                            plan_record=record, plan_record_sha256=digest(checkout.read(f"{self.home}/{record}")))

    def inventory(self):
        """Detect deleted, rewritten, duplicate and out-of-order numbered records."""
        history = git(self.git.root, "log", "--first-parent", "--reverse", "--no-renames", "--format=",
                      "--name-only", "-z", self.git.head, "--", f":(glob){self.home}/[0-9]*-*.md")
        names = [Path(os.fsdecode(p)).name for p in history.split(b"\0") if p]
        folder = safe(self.git.root, self.home)
        current = sorted(p.name for p in folder.glob("[0-9]*-*.md"))
        require(all(re.fullmatch(RECORD, p) and not p.startswith("000-") for p in current)
                and len({p[:3] for p in current}) == len(current) and names == sorted(set(names)),
                "BAD_RECORD", "invalid, duplicate, rewritten or out-of-order numbered record")
        staged = git(self.git.root, "ls-files", "-z", "--", f":(glob){self.home}/[0-9]*-*.md")
        require(names == current == [Path(os.fsdecode(p)).name for p in staged.split(b"\0") if p],
                "UNCOMMITTED", "commit or restore the numbered records")
        for name in names:
            self.git.read(f"{self.home}/{name}")
        return names

    def latest(self, scope, code):
        matches = [r for r in self.records if r[4:] == scope + ".md"]
        require(matches, code, f"missing committed NNN-{scope}.md")
        return matches[-1]

    def record(self, name, scope, *, live=False):
        path = f"{self.home}/{name}"
        gates, citations = record_fields(self.git.read(path), self.name, scope)
        revisions = self.git.history(path)
        require(len(revisions) == 1, "BAD_RECORD", f"expected one committed record: {path}")
        revision = revisions[0]
        for source, sha in citations.items():
            safe(self.git.root, source)
            data = self.git.historical(revision, source, "BAD_RECORD")
            require(data.strip() and digest(data) == sha, "BAD_RECORD", f"stale citation: {source}")
            if live:
                require(self.git.read(source) == data, "BAD_RECORD", f"changed phase evidence: {source}")
        return gates, citations

    def phase_record(self, phase, name):
        """Check a phase record in its own unit, including when used as a prerequisite."""
        gates, evidence = self.record(name, phase, live=True)
        spec = f"{self.notes}/{phase}-spec.md"
        approval = f"{self.notes}/{phase}-approval.json"
        progress = f"{self.notes}/{phase}-progress.json"
        outputs = [p for p in evidence if p.startswith(f"{self.home}/evidence/{phase}/")]
        require({spec, approval, progress} <= evidence.keys() and outputs,
                "BAD_RECORD", "cite the spec, approval, checkpoint and retained phase output")
        receipt = document(self.git.read(approval), "BAD_RECORD")
        checkpoint = document(self.git.read(progress), "BAD_RECORD")
        unit = dict(self.unit, phase=phase)
        commands = receipt.get("requirements")
        observed = {cmd for cmd, _ in gates}
        require(all(receipt.get(k) == checkpoint.get(k) == v for k, v in unit.items())
                and receipt.get("format") == "milestone-phase/1"
                and receipt.get("spec_sha256") == evidence[spec] and receipt.get("decision") in DECISIONS
                and checkpoint.get("approval_sha256") == evidence[approval]
                and checkpoint.get("action") in ("start", "resume", "amend")
                and isinstance(commands, dict) and commands
                and all(isinstance(cmd, str) and cmd in observed for cmd in commands.values())
                and all(code == "0" for _, code in gates),
                "BAD_RECORD", "need the active approved phase and every selected command with exit 0")
        revision = self.git.history(f"{self.home}/{name}")[0]
        require(self.git.tree(revision + "^", progress) == self.git.tree(revision, progress),
                "BAD_RECORD", "commit the active checkpoint before the record")
        # A resume retains earlier runs for this approval. An amendment needs fresh output.
        for rev in reversed(self.git.history(progress)):
            change = document(self.git.historical(rev, progress, "BAD_RECORD"), "BAD_RECORD")
            if change.get("action") in ("start", "amend"):
                require(change.get("approval_sha256") == evidence[approval] and all(
                    not self.git.tree(rev, p) or self.git.tree(rev, p)[1] != self.git.tree(revision, p)[1]
                    for p in outputs),
                    "BAD_RECORD", "retain fresh phase output after start or amendment")
                return
        raise Refusal("BAD_RECORD", "missing phase start")

    def coverage(self, receipt, spec):
        obligations, requirements = receipt["obligations"], receipt["requirements"]
        require(isinstance(obligations, dict) and obligations and isinstance(requirements, dict) and requirements,
                "COVERAGE", "map every obligation to one or more named requirements")
        mentioned = set(re.findall(r"[a-zA-Z0-9]+(?:[_.-][a-zA-Z0-9]+)*", spec))
        covered = set()
        for key, ids in obligations.items():
            require(key in mentioned and isinstance(ids, list) and ids
                    and all(isinstance(i, str) and i in requirements for i in ids) and len(set(ids)) == len(ids),
                    "COVERAGE", f"invalid or unmapped obligation: {key}")
            covered.update(ids)
        require(covered == requirements.keys(), "COVERAGE", "every requirement needs an obligation")
        for key, command in requirements.items():
            require(key in mentioned and isinstance(command, str) and command.strip()
                    and command in spec and "\n" not in command, "COVERAGE", f"missing spec requirement or gate: {key}")
        paths = receipt["paths"]
        require(isinstance(paths, list) and paths, "COVERAGE", "declare the phase's affected paths")
        for path in paths:
            safe(self.git.root, path)
        deps = receipt["dependencies"]
        require(isinstance(deps, dict), "DEPENDENCY", "expected phase to record digest mapping")
        for phase, sha in deps.items():
            require(re.fullmatch(PHASE, phase) and phase != self.phase, "DEPENDENCY", f"invalid dependency: {phase}")
            record = self.latest(phase, "DEPENDENCY")
            require(digest(self.git.read(f"{self.home}/{record}")) == sha,
                    "DEPENDENCY", f"unverified dependency: {phase}")
            self.phase_record(phase, record)

    def approvals(self):
        raw = self.git.read(self.approval, "MISSING_APPROVAL")
        spec = self.git.read(self.spec, "NO_SPEC")
        ruling = self.git.read(f"{self.notes}/{self.phase}-ruling.md", "BAD_APPROVAL")
        binding = dict(self.binding, format="milestone-phase/1", spec_sha256=digest(spec), ruling_sha256=digest(ruling))
        keys = binding.keys() | {"branch", "base_branch", "decision", "delegation_sha256", "hook_exception",
                                 "previous", "dependencies", "paths", "obligations", "requirements"}
        receipt = document(raw, "BAD_APPROVAL")
        require(receipt.keys() == keys and all(receipt[k] == v for k, v in binding.items())
                and digest(spec).encode() in ruling, "BAD_APPROVAL", "wrong unit or stale plan, spec or ruling")
        require(receipt["decision"] in DECISIONS
                and receipt["hook_exception"] in (None, "owner approved"), "BAD_APPROVAL",
                "require an explicit owner or delegated approval and a separate owner hook decision")
        if receipt["decision"] == "owner approved":
            require(receipt["delegation_sha256"] is None, "BAD_APPROVAL", "unexpected delegation")
        else:
            intake = self.git.read(f"{self.notes}/auto-intake.md", "BAD_APPROVAL")
            require(receipt["delegation_sha256"] == digest(intake) and b"auto=true" in intake,
                    "BAD_APPROVAL", "missing or stale delegation")
        require(self.git.branch == receipt["branch"] and isinstance(receipt["base_branch"], str)
                and self.git.branch != receipt["base_branch"], "BAD_BRANCH", "use the approved local topic branch")
        self.coverage(receipt, spec.decode())
        previous, versions = None, {}
        history = self.git.history(self.approval)
        for rev in history:
            data = self.git.historical(rev, self.approval, "BAD_APPROVAL")
            row = document(data, "BAD_APPROVAL")
            require(row.keys() == keys and row["previous"] == previous and digest(data) not in versions
                    and row["format"] == "milestone-phase/1" and row["decision"] in DECISIONS
                    and isinstance(row["obligations"], dict) and isinstance(row["requirements"], dict)
                    and isinstance(row["dependencies"], dict) and isinstance(row["paths"], list)
                    and all(isinstance(ids, list) for ids in row["obligations"].values())
                    and all(row[k] == receipt[k] for k in (*self.unit, "branch", "base_branch")),
                    "BAD_APPROVAL", "approval history must retain the unit and cite the previous receipt")
            if previous:
                old = versions[previous]
                require(all(
                    all(i in row["obligations"].get(key, []) for i in ids)
                    for key, ids in old["obligations"].items())
                    and all(row["requirements"].get(k) == v for k, v in old["requirements"].items())
                    and all(row["dependencies"].get(k) == v for k, v in old["dependencies"].items())
                    and all(p in row["paths"] for p in old["paths"]),
                    "BAD_APPROVAL", "amendments must retain earlier obligations, gates, dependencies and paths")
            previous = digest(data)
            versions[previous] = row
        require(previous == digest(raw), "BAD_APPROVAL", "approval not in the current history")
        # A receipt written in advance cannot approve future files even if their digests were guessed.
        inputs = [self.plan, self.spec, f"{self.home}/{self.binding['plan_record']}",
                  f"{self.unit['planning_dir']}/PROJECT.md", f"{self.notes}/{self.phase}-ruling.md"]
        if receipt["delegation_sha256"]:
            inputs.append(f"{self.notes}/auto-intake.md")
        inputs.extend(f"{self.home}/{self.latest(dep, 'DEPENDENCY')}" for dep in receipt["dependencies"])
        for path in inputs:
            require(self.git.historical(history[-1], path, "BAD_APPROVAL") == self.git.read(path), "BAD_APPROVAL",
                    f"approval predates {path}")
        return versions, previous

    def checkpoint(self, versions, latest):
        data = self.git.read(self.progress, "BAD_PROGRESS", optional=True)
        previous, active, status = None, None, "ready"
        for rev in self.git.history(self.progress):
            raw = self.git.historical(rev, self.progress, "BAD_PROGRESS")
            row = document(raw, "BAD_PROGRESS")
            parent = git(self.git.root, "rev-parse", rev + "^").decode().strip()
            approval = digest(self.git.historical(parent, self.approval, "BAD_PROGRESS"))
            action = row.get("action")
            require(approval in versions and isinstance(action, str) and action in ACTIONS and
                    row == dict(**self.unit, action=action, previous=previous, head=parent, approval_sha256=approval)
                    and raw == encode(row), "BAD_PROGRESS", "checkpoint has stale or foreign inputs")
            if active and approval != active:
                status = "amendment_pending"
            expected, status_after = ACTIONS[action]
            require(expected == status, "BAD_PROGRESS", "checkpoint history contains an invalid transition")
            previous, active, status = digest(raw), approval, status_after
        require(previous == (digest(data) if data else None), "BAD_PROGRESS", "missing checkpoint history")
        if active and latest != active:
            status = "amendment_pending"
        return status, previous

    def completion(self, status):
        name = self.latest(self.phase, "MISSING_RECORD")
        require(status == "active" and len([p for p in self.records if p[4:] == self.phase + ".md"]) == 1,
                "BAD_RECORD", "completion requires a single record after an active checkpoint")
        self.phase_record(self.phase, name)
        return dict(status="complete", record=name, record_sha256=digest(self.git.read(f"{self.home}/{name}")))

    def branches(self, pl, tool, receipt, judge):
        base, branch = receipt["base_branch"], receipt["branch"]
        tips = tool.local_branch_tips(pl, base)
        require(tips.get(branch) == self.git.head, "BAD_BRANCH", "the registered branch moved")
        if not judge:
            return
        paths = {":(literal)" + p for p in [*receipt["paths"], self.spec, self.approval, self.progress,
                                            f"{self.notes}/{self.phase}-ruling.md", f"{self.home}/evidence/{self.phase}"]}
        paths.add(f":(glob){self.home}/[0-9]*-{self.phase}.md")
        facts = tool.scan_branch_paths(pl, self.target, tips, base, {branch}, set(), paths)
        findings = tool.judge_phase_facts(pl, facts, family="branches")
        if findings:
            raise tool.ToolError("UNREGISTERED_BRANCH", f"unregistered local work for {self.target}",
                                 "reconcile local work with the approved branch", data={"issues": findings})

    def publish(self, checkpoint):
        """Serialize cooperating writers and replace only after rechecking the snapshot."""
        target = safe(self.git.root, self.progress)
        stream = tempfile.NamedTemporaryFile(dir=target.parent, prefix=".progress-", delete=False)
        temp = Path(stream.name)
        try:
            with stream:
                stream.write(encode(checkpoint))
                stream.flush()
                os.fsync(stream.fileno())
            self.git.unchanged()
            require(self.inventory() == self.records, "STALE", "numbered record inventory changed")
            if checkpoint["previous"] is None:
                os.link(temp, target)
            else:
                os.replace(temp, target)
        finally:
            temp.unlink(missing_ok=True)


def observe(pl, args, tool):
    checkout = Checkout(pl.root)
    milestone = Milestone(checkout, tool.PLANNING, args.name, args.phase)
    result = dict(**milestone.binding, target=milestone.target, head=checkout.head, branch=checkout.branch)
    if args.action == "setup":
        return dict(result, status="plan_approved")
    versions, latest = milestone.approvals()
    receipt = versions[latest]
    status, previous = milestone.checkpoint(versions, latest)
    result.update(status=status, spec_sha256=receipt["spec_sha256"], approval_sha256=latest,
                  checkpoint=milestone.progress, checkpoint_sha256=previous, decision=receipt["decision"],
                  obligations=receipt["obligations"], requirements=receipt["requirements"],
                  dependencies=receipt["dependencies"], paths=receipt["paths"], base_branch=receipt["base_branch"])
    result["token"] = digest(encode(result))
    recorded = any(r[4:] == args.phase + ".md" for r in milestone.records)
    if recorded or args.action == "complete":
        result.update(milestone.completion(status))
    if args.action in ACTIONS:
        require(args.expect == result["token"], "STALE", "use --expect with the current status token")
        require(result["status"] == ACTIONS[args.action][0] and not any(r.endswith("-close.md") for r in milestone.records),
                "INVALID_TRANSITION", f"cannot {args.action} from {result['status']} or after close")
        if previous is None:
            ignored = subprocess.run(["git", "check-ignore", "-q", "--", milestone.progress],
                                     cwd=pl.root, capture_output=True, timeout=30)
            require(ignored.returncode == 1, "UNTRACKABLE", "the phase checkpoint must be trackable by Git")
    judge = tool.SETTINGS["phase_branch_check"] and args.action not in ("status", "pause")
    milestone.branches(pl, tool, receipt, judge)
    if args.action not in ACTIONS:
        return result

    if args.action != "pause":
        for script in ("commit-checks/scripts/install.py", "components/scripts/ontology_admission.py",
                       "components/scripts/components_index.py"):
            require(safe(tool.PLUGIN, "skills/" + script).is_file(), "MISSING_HELPER", f"missing {script}")
        code, readiness = tool.phase_readiness(pl, receipt)
        if code == 2:
            raise tool.ToolError("READINESS_ERROR", readiness["error"], exit_code=2)
        if code and receipt["hook_exception"] != "owner approved":
            raise tool.ToolError("HOOK_REQUIRED", "install commit checks or record a phase-scoped owner exception",
                                 data={"readiness": readiness})
        result.update(readiness=readiness, readiness_exit=code, hook_exception=receipt["hook_exception"])
        # The approved spec already exists. Confirm that artifact before changing progress.
        tool.require_ontology_start(pl, "phase", milestone.target)
        tool.ontology_call(pl, "confirm", *pl.ontology_confirmation, "--artifact", milestone.spec)
        pl.ontology_confirmation = None
    change = dict(**milestone.unit, head=checkout.head, previous=previous, approval_sha256=latest, action=args.action)
    route(pl, args, tool)
    milestone.publish(change)
    result.update(status=ACTIONS[args.action][1], checkpoint_sha256=digest(encode(change)))
    result.pop("token")
    return result


def run(pl, args, tool):
    """Check or advance exactly the requested milestone unit."""
    try:
        require(re.fullmatch(NAME, args.name) and re.fullmatch(PHASE, args.phase), "BAD_UNIT",
                "use one milestone slug and its canonical phase-N")
        route(pl, args, tool)
        if args.action not in ACTIONS:
            require(args.expect is None, "USAGE", "--expect applies to transitions only")
            return observe(pl, args, tool)
        common = git(pl.root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        lock = Path(os.fsdecode(common.rstrip(b"\n"))) / "dvt-milestone-progress.lock"
        with tool.registration_lock(lock, "BAD_PROGRESS"), tool.ontology_workflow_lock(pl, "init"):
            return observe(pl, args, tool)
    except Refusal as exc:
        raise tool.ToolError(*exc.args) from exc
    except (OSError, UnicodeError, ValueError, subprocess.SubprocessError) as exc:
        raise tool.ToolError("BAD_PROGRESS", str(exc)) from exc
