"""Governed phase entry, public completion and independent Git replay.

Run live commands from the complete trusted release. Git readers need only
this file. They read objects as data and never import code from the proposal.
"""

import argparse
from datetime import date, datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
import sys


HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[1]
POLICY = ".devtools/governed-completion.json"
SETTINGS = ".devtools/phase_tool.settings.json"
CHOICES = ".devtools/feature-choices.json"
OWNERSHIP = ".devtools/ontology-policy.json"
ROUTE = ".devtools/workflow-routing.json"
REACH = ".devtools/reachability.json"
PREFERENCE = ".devtools/reach-upgrade.json"
RULES = ".devtools/commit-checks.settings.json"
CODERS = ".devtools/coders_tool.settings.json"
BOUND = (POLICY, SETTINGS, CHOICES, OWNERSHIP, ROUTE, REACH, RULES, PREFERENCE, CODERS,
         ".devtools/review_tool.settings.json", ".devtools/components_index.settings.json")
PHASE = r"phase-[0-9]+[a-z]?"
NUMBER = r"\d{2,}(?:\.\d+){0,3}"
SLUG = r"[A-Za-z0-9][A-Za-z0-9_.-]{0,95}"
RECORD = rf"(.+)/milestones/({SLUG})/\d{{3,}}-({PHASE})\.md"
FEATURES = {"index", "graph", "ownership", "hook", "project_rules", "reachability",
            "capture", "attribution", "comparison"}


class Refusal(ValueError):
    """Only fixed diagnostics and public record names may reach the caller."""


def need(ok, reason="invalid governed completion evidence"):
    if not ok:
        raise Refusal(reason)


def encoded(value):
    return (json.dumps(value, sort_keys=True, allow_nan=False, indent=2) + "\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def document(raw):
    def unique(pairs):
        need(len(pairs) == len(dict(pairs)), "duplicate proof field")
        return dict(pairs)
    value = json.loads(raw, object_pairs_hook=unique)
    need(isinstance(value, dict))
    encoded(value)
    return value


def git(root, *args):
    result = subprocess.run(["git", "--no-replace-objects", "--literal-pathspecs", "-c", "log.showSignature=false",
                             *args], cwd=root, capture_output=True, stdin=subprocess.DEVNULL,
                            env=dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_OPTIONAL_LOCKS="0"))
    need(not result.returncode, "restore complete local Git history and the protected target")
    return result.stdout


def revision(root, ref):
    return git(root, "rev-parse", "--verify", "--end-of-options", ref + "^{commit}").decode().strip()


def ancestor(root, base, tip):
    need(re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", base) and
         git(root, "merge-base", base, tip).decode().strip() == base, "invalid phase base or tested revision")


def public(name):
    path = Path(name)
    need(path.parts and not path.is_absolute() and path.as_posix() == name and ".." not in path.parts
         and not {p.lower() for p in path.parts}.intersection(
             {".git", ".claude", ".codex", ".local", "sessions", "transcripts"})
         and name.isprintable(), "unsafe public path")
    return name


def local(root, name):
    path = root / public(name)
    need(path.resolve() == path and not path.is_symlink(), "refuse linked evidence")
    return path


class Tree:
    """An immutable commit or staged tree. A writer can overlay only declared output files."""

    def __init__(self, root, rev):
        self.root, self.rev = root, rev
        self.files = {}
        for row in git(root, "ls-tree", "-rz", rev).split(b"\0"):
            if row:
                meta, name = row.split(b"\t", 1)
                self.files[os.fsdecode(name)] = meta.decode()
        self.overlay = {}

    def read(self, name):
        public(name)
        if name in self.overlay:
            return self.overlay[name]
        meta = self.files.get(name, "")
        need(meta.startswith(("100644 blob ", "100755 blob ")), "restore regular tracked evidence")
        return git(self.root, "cat-file", "blob", meta.split()[2])

    def doc(self, name):
        return document(self.read(name))

    def seal(self, names):
        return digest(encoded({n: self.files.get(n) for n in names}))

    def credited(self, start):
        """Check prior messages even if the current invocation sees only the staged record."""
        for row in git(self.root, "rev-list", "--parents", start + ".." + self.rev).decode().splitlines():
            commit, parent, *others = row.split()
            if not git(self.root, "ls-tree", parent, "--", POLICY):
                continue
            delta = git(self.root, "diff-tree", "-r", "-z", "--no-renames", "--name-only", parent, commit)
            names = {os.fsdecode(p) for p in delta.split(b"\0") if p}
            for other in others:
                delta = git(self.root, "diff-tree", "-r", "-z", "--no-renames", "--name-only", other, commit)
                names.intersection_update(os.fsdecode(p) for p in delta.split(b"\0"))
            attribution(self, commit, names)

    def folder(self):
        settings = self.doc(SETTINGS) if SETTINGS in self.files else {}
        return public(settings.get("planning_dir", ".planning"))

    def enabled(self):
        if POLICY not in self.files:
            return False
        need(encoded(self.doc(POLICY)) == encoded({"version": 1}), "unsupported governed completion policy")
        return True


def completed(tree, folder):
    path = folder + "/STATE.md"
    if path not in tree.files and path not in tree.overlay:
        return set()
    text = tree.read(path).decode().replace("\r\n", "\n")
    fields = text.partition("\n---\n")[0]
    rows = re.findall(r"^completed_phases\s*:(.*)$", fields, re.M)
    need(len(rows) <= 1, "ambiguous completed phases")
    phases = {key.zfill(2) for key in re.findall(r"\d+(?:\.\d+)*", rows[0] if rows else "")}
    if re.search(r"""^phase_status:\s*['"]?complete['"]?\s*$""", fields, re.M):
        number = re.search(r"""^current_phase:\s*['"]?([\d.]+)""", fields, re.M)
        need(number and number[1].zfill(2) in phases, "complete roadmap status needs a completed phase")
    return phases


def roadmap_done(tree, folder):
    path = folder + "/ROADMAP.md"
    if path not in tree.files:
        return set()
    rows = re.split(r"^##\s+Phase\s+([\d.]+)\s*:", tree.read(path).decode(), flags=re.M)
    return {phase.zfill(2) for phase, body in zip(rows[1::2], rows[2::2])
            if re.search(r"^\s*-\s*\*\*Status:\*\*\s*complete\s*$", body, re.M)}


def decision_map(tree, workflow, client, day, exception):
    """Reconstruct dispositions from committed decisions, including inherited settings."""
    choices = tree.doc(CHOICES)
    need(set(choices) == {"version", "choices", "acknowledgements"} and type(choices["version"]) is int
         and choices["version"] == 1, "restore feature choices")
    if ROUTE in tree.files:
        route = tree.doc(ROUTE)
        need(route["workflow"] == workflow and route["delivery"][client] != "disabled")
    selected = {}
    for row in choices["choices"]:
        if (row["workflow"], row["client"]) != (workflow, client):
            continue
        name = row["feature"]
        need(name in FEATURES and name not in selected and row["decision"] in ("enable", "decline")
             and row["owner"].strip() and row["reason"].strip() and type(row["requirement"]) is int
             and row["requirement"] == 1 and date.fromisoformat(row["date"]) <= day
             and ("expires" not in row or day <= date.fromisoformat(row["expires"])), "unresolved choices")
        selected[name] = row["decision"]
    ack, = [r for r in choices["acknowledgements"] if (r["workflow"], r["client"]) == (workflow, client)]
    need(ack["inventory"] == 1 and ack["delivery"] in ("plugin", "sync"), "acknowledge the release")
    if ROUTE in tree.files:
        need(ack["delivery"] == route["delivery"][client] and
             route.get("providers", {}).get(client, ack["provider"]) == ack["provider"])
    fixed = {}
    if OWNERSHIP in tree.files:
        policy = tree.doc(OWNERSHIP)
        mode = policy.get("mode", "required")
        need(mode in ("required", "grace", "advisory", "disabled") and
             ("valid_until" not in policy or date.fromisoformat(policy["valid_until"]) >= day))
        fixed["ownership"] = "decline" if mode == "disabled" else "enable"
    if REACH in tree.files:
        fixed["reachability"] = "enable"
    elif PREFERENCE in tree.files and tree.doc(PREFERENCE).get("declined") is True:
        fixed["reachability"] = "decline"
    if RULES in tree.files and "project_rules" in tree.doc(RULES):
        fixed["project_rules"] = "enable" if tree.doc(RULES)["project_rules"] else "decline"
    need(all(selected.get(k, v) == v for k, v in fixed.items()), "resolve inherited policy conflicts")
    selected.update(fixed)
    if exception:
        need(selected.get("hook", "enable") == "enable")
        selected["hook"] = "decline"
    required = {"index", "attribution"} | ({"capture"} if workflow == "milestone" else set())
    if not exception:
        required.add("hook")
    need(selected.keys() == FEATURES and all(selected[k] == "enable" for k in required),
         "resolve every applicable decision before implementation")
    return selected


def comparison(tree, base, revision):
    """Bind the strict component judgment to the actual phase diff, including modes."""
    raw = git(tree.root, "diff-tree", "--no-commit-id", "--no-renames", "--no-abbrev", "-r", "-z", base, revision)
    return dict(base=base, changes_sha256=digest(raw), exit=0)


def attribution(tree, commit, paths):
    settings = tree.doc(CODERS) if CODERS in tree.files else {}
    excludes = settings.get("exclude", [".planning/", ".devtools/components/", "docs/components/"])
    if not any(not any(p.startswith(x) if x.endswith("/") else p == x for x in excludes) for p in paths):
        return
    values = git(tree.root, "log", "-1", "--format=%(trailers:key=Coded-By,valueonly,unfold)", commit).decode()
    rows = values.strip().splitlines()
    tools = settings.get("tools", ["claude", "codex", "agy", "qwen", "kimi"])
    need(rows and all(v == "human" or (v.partition("/")[0] in tools and
         re.fullmatch(r"[a-z][a-z0-9-]*/[A-Za-z0-9][A-Za-z0-9._:/-]*(?:; (?:effort=[a-z]+|cli=[0-9][\w.+-]*)){0,2}", v)
         and v.count("; effort=") <= 1 and v.count("; cli=") <= 1) for v in rows),
         "counted commit needs valid Coded-By attribution")


class Unit:
    """Derive scope and paths from the protected layout, never from the companion."""

    def __init__(self, tree, milestone, phase):
        self.tree, self.phase, self.milestone = tree, phase, milestone
        self.folder = folder = tree.folder()
        self.workflow = "milestone" if milestone else "phase"
        if milestone:
            need(re.fullmatch(SLUG, milestone) and re.fullmatch(PHASE, phase))
            home = f"{folder}/milestones/{milestone}"
            self.approval = f"{home}/notes/{phase}-approval.json"
            self.spec = f"{home}/notes/{phase}-spec.md"
            self.progress = f"{home}/notes/{phase}-progress.json"
            self.evidence = f"{home}/evidence/{phase}"
            self.companion = self.evidence + "/completion.json"
        else:
            need(re.fullmatch(NUMBER, phase))
            self.approval = f"{folder}/{phase}-DVT-VERIFICATION.json"
            self.companion = f"{folder}/{phase}-DVT-COMPLETION.json"
            prefix = f"{folder}/phases/{phase}-"
            dirs = {n.split("/", 1)[0] for p in tree.files if p.startswith(prefix)
                    for n in [p[len(prefix):]] if "/" in n}
            need(len(dirs) == 1, "restore the unique approved roadmap phase")
            directory = prefix + dirs.pop()
            self.spec = f"{directory}/{phase}-CONTEXT.md"
            self.evidence = f"{directory}/{phase}-EVIDENCE"
        self.inputs = [self.approval, self.spec]
        self.checks = self.evidence + "/verification.json"
        self.native = self.evidence + "/attestation.json"

    def scope(self, day, exception=None):
        tree = self.tree
        data = tree.doc(self.approval)
        self.procedural = data["format"] == "procedural-phase/1"
        need(data["phase"] == self.phase and data.get("milestone") == self.milestone and
             data.get("planning_dir", self.folder) == self.folder, "wrong approval scope")
        spec = digest(tree.read(self.spec))
        required = data["requirements"].copy()
        need(isinstance(required, dict) and required and all(isinstance(v, str) and v.strip() for v in required.values()))
        if self.procedural:
            need(set(data) == {"format", "milestone", "phase", "requirements", "spec_sha256", "base",
                               "driver", "decision"} and data["decision"] == "owner approved"
                 and data["spec_sha256"] == spec, "restore the approved procedural spec")
            base, client = data["base"], data["driver"]
        elif self.milestone:
            need(data["format"] == "milestone-phase/2" and data["spec_sha256"] == spec)
            client = data["verification"]["driver"]
            ruling = self.approval.removesuffix("approval.json") + "ruling.md"
            self.inputs.append(ruling)
            decision = tree.read(ruling)
            need(data["ruling_sha256"] == digest(decision))
            declared = document(decision.rstrip().split(b"\n")[-1].removeprefix(b"dvt-decision "))
            need(declared["spec_sha256"] == spec and declared["phase"] == self.phase
                 and declared["milestone"] == self.milestone and declared["decision"] == data["decision"]
                 and declared["hook_exception"] == data["hook_exception"], "wrong approval ruling")
            if data.get("hook_exception") == "owner approved":
                need(not exception or exception == "owner approved")
                exception = "owner approved"
            history = git(tree.root, "log", "--reverse", "--format=%H", tree.rev, "--", self.progress).splitlines()
            base = revision(tree.root, history[0].decode() + "^") if history else tree.rev
        else:
            need(data["format"] == "roadmap-verification/1" and data["context_sha256"] == spec)
            required["regression"] = data["regression"]
            base, client = data["base"], data["driver"]
        if exception:
            if self.milestone:
                need(not self.procedural and data.get("hook_exception") == exception == "owner approved")
            else:
                decisions = self.folder + "/DECISIONS.md"
                self.inputs.append(decisions)
                rows = [row.split("|") for row in tree.read(decisions).decode().splitlines()
                        if row.startswith("|") and row.split("|")[1].strip() == exception]
                need(re.fullmatch(r"DEC-\d{3}", exception) and len(rows) == 1 and len(rows[0]) >= 6
                     and re.findall(r"hook-exception ([\d.]+)", rows[0][3]) == [self.phase]
                     and not re.search(r"~~|<|>", rows[0][3]) and "owner" in rows[0][-2].lower(),
                     "unauthorized hook exception")
        need(client in ("codex", "claude"))
        ancestor(tree.root, base, tree.rev)
        self.required = sorted(set(required.values()))
        choices = decision_map(tree, self.workflow, client, day, exception)
        self.capture = choices["capture"] == "enable" or data.get("capture") is True
        return dict(workflow=self.workflow, milestone=self.milestone, phase=self.phase, driver=client,
                    base=base, approval_sha256=digest(tree.read(self.approval)), exception=exception,
                    decisions=choices, policy_sha256=tree.seal([*BOUND, *self.inputs]))

    def proof(self, after, record, scope, usage, day):
        tree = self.tree
        raw = after.read(record)
        need(raw.strip(), "empty phase record")
        if self.milestone:
            match = re.fullmatch(RECORD, record)
            need(match and match.groups() == (self.folder, self.milestone, self.phase))
            header, separator, body = raw.decode().replace("\r\n", "\n").partition("\n---\n")
            need(header.startswith("---\n") and separator and body.strip())
            for field, value in (("scope", self.phase), ("station", self.phase), ("milestone", self.milestone)):
                need(re.findall(rf"^{field}:\s*['\"]?([\w.-]+)['\"]?\s*$", header, re.M) == [value],
                     "record does not match approved scope")
        else:
            need(record == self.folder + "/STATE.md" and
                 completed(after, self.folder) - completed(tree, self.folder) == {self.phase})
        checks = tree.doc(self.checks)
        tested = checks["head"]
        ancestor(tree.root, scope["base"], tested)
        ancestor(tree.root, tested, tree.rev)
        gates = checks["gates"]
        need(checks["approval_sha256"] == scope["approval_sha256"] and
             sorted(g["command"] for g in gates) == self.required and
             all(set(g) == {"command", "exit", "output"} and type(g["exit"]) is int and g["exit"] == 0
                 and isinstance(g["output"], str) and g["output"].strip() for g in gates),
             "retain successful outputs for the approved checks")
        delta = git(tree.root, "diff", "--name-only", "-z", "--no-renames", tested, tree.rev).split(b"\0")
        need(all(not p or os.fsdecode(p).startswith(self.evidence + "/") or
                 os.fsdecode(p).startswith(self.folder + "/milestones/" + (self.milestone or "") + "/notes/reviews/")
                 for p in delta), "product changed after verification")
        native = None
        need(Tree(tree.root, tested).files.get(self.approval) == tree.files[self.approval],
             "approve the scope before the tested revision")
        if self.procedural:
            need(set(checks) == {"head", "approval_sha256", "gates"})
        else:
            attestation = after.doc(self.native)
            fields = {"format", "project", "planning_dir", "phase", "scope", "approval_sha256",
                      "revision", "tested", "base", "policy_base", "evidence", "driver", "reviewer", "panel", "checks"}
            if self.milestone:
                fields.add("milestone")
            if self.capture:
                fields.add("usage")
            need(set(attestation) == fields and attestation["planning_dir"] == self.folder
                 and attestation["scope"] == (self.phase if self.milestone else "phase-" + self.phase))
            need(attestation["format"] == "phase-verification/1" and attestation["revision"] == tree.rev
                 and attestation["tested"] == tested and attestation["base"] == scope["base"]
                 and attestation["driver"] == scope["driver"] and attestation["phase"] == self.phase
                 and attestation.get("milestone") == self.milestone and
                 attestation["approval_sha256"] == scope["approval_sha256"]
                 and attestation["evidence"].get(self.checks) == digest(tree.read(self.checks))
                 and all(digest(tree.read(p)) == h for p, h in attestation["evidence"].items())
                 and (not self.capture or attestation.get("usage") == "observed"),
                 "native attestation does not cover this revision")
            native = digest(after.read(self.native))
            if self.milestone:
                need(native.encode() in raw and digest(tree.read(self.checks)).encode() in raw,
                     "cite the verification and attestation in the numbered record")
        if self.capture:
            need(isinstance(usage, dict) and set(usage) == {"observations", "status"}
                 and usage["status"] == "observed" and type(usage["observations"]) is int
                 and usage["observations"] > 0, "require measured implementation usage")
        else:
            need(usage is None)
        tree.credited(scope["base"])
        proof = dict(format="governed-completion/1", scope=scope, date=day.isoformat(), revision=tree.rev,
                    record=record, record_sha256=digest(raw), verification_sha256=digest(tree.read(self.checks)),
                    attestation_sha256=native, tested=tested, usage=usage,
                    components=comparison(tree, scope["base"], tree.rev))
        # A consistency digest covers the reported counts and date as well.
        # It is public and cannot authenticate the reporter.
        return dict(proof, proof_sha256=digest(encoded(proof)))

    def replay(self, after, record):
        need(self.companion in after.files, f"{record} needs a governed completion attestation")
        raw = after.read(self.companion)
        proof = document(raw)
        day = date.fromisoformat(proof["date"])
        need(day <= datetime.now(timezone.utc).date())
        scope = self.scope(day, proof["scope"]["exception"])
        expected = self.proof(after, record, scope, proof["usage"], day)
        need(encoded(expected) == raw, f"{record} has stale or malformed attestation bindings")
        allowed = {record, self.companion}
        if not self.procedural:
            allowed.add(self.native)
        if not self.milestone:
            allowed.update(self.folder + "/" + n for n in ("ROADMAP.md", "REQUIREMENTS.md"))
        need(changes(self.tree, after) <= allowed, "commit the completion separately on the reviewed parent")
        return self.companion


def changes(before, after):
    return {p for p in before.files.keys() | after.files.keys() if before.files.get(p) != after.files.get(p)}


def companion(name):
    return bool(re.fullmatch(rf".+/(?:milestones/{SLUG}/evidence/{PHASE}/completion|{NUMBER}-DVT-COMPLETION)\.json", name))


def judge(root, previous, proposed, protected=(), *, staged=False):
    """Use the protected target and every parent, even on divergent branches."""
    refs = list(dict.fromkeys([previous, *protected]))
    if not any(git(root, "ls-tree", rev, "--", POLICY) for rev in [*refs, proposed]):
        return
    after = Tree(root, proposed)
    parents = [Tree(root, r) for r in refs]
    enabled = [t for t in parents if t.enabled()]
    need(after.enabled(), "cannot remove protected governed completion policy")
    if not enabled:
        # Trial the policy separately. Existing historical records need no conversion.
        paths = changes(parents[0], after)
        need(not any(re.fullmatch(RECORD, p) or companion(p) for p in paths)
             and completed(parents[0], after.folder()) == completed(after, after.folder()),
             "trial adoption separately from phase completion")
        return
    before = parents[0]
    paths = changes(before, after)
    folder = enabled[0].folder()
    for authority in enabled:
        need(completed(authority, folder) <= completed(after, folder), "retain protected roadmap history")
        need(authority.folder() == after.folder() == folder, "preserve the protected planning location")
        for name in BOUND:
            if name in authority.files:
                need(authority.files[name] == after.files.get(name), "preserve protected policy and decisions")
        for name in authority.files:
            if (companion(name) or re.fullmatch(RECORD, name) or
                    (name.startswith(folder + "/") and name.endswith("/attestation.json"))):
                need(after.files.get(name) == authority.files[name], "retain prior completion evidence")
            if companion(name):
                scope = authority.doc(name)["scope"]
                unit = Unit(authority, scope["milestone"], scope["phase"])
                for path in [*unit.inputs, unit.checks]:
                    need(after.files.get(path) == authority.files[path], "retain approved scope and verification")
    records = set()
    for path in sorted(paths):
        match = re.fullmatch(RECORD, path)
        if match:
            need(match[1] == folder and path not in before.files, "unexpected or replaced phase record")
            records.add(Unit(before, match[2], match[3]).replay(after, path))
    prior, current = completed(before, folder), completed(after, folder)
    old, new = roadmap_done(before, folder), roadmap_done(after, folder)
    need(old <= new and new - old <= current - prior, "roadmap completion requires the STATE.md attestation")
    need(prior <= current, "retain completed roadmap phases")
    for phase in current - prior:
        records.add(Unit(before, None, phase).replay(after, folder + "/STATE.md"))
    need(records == {p for p in paths if companion(p)}, "orphan completion attestation")
    if not staged:
        attribution(before, proposed, paths)


def replay_range(root, start, stop):
    target, tip = revision(root, start), revision(root, stop)
    bases = git(root, "merge-base", "--all", target, tip).decode().split()
    if not (any(git(root, "ls-tree", ref, "--", POLICY) for ref in (target, *bases))
            or git(root, "log", "-1", "--full-history", "--format=%H", target + ".." + tip, "--", POLICY)):
        return
    for row in git(root, "rev-list", "--reverse", "--topo-order", "--parents", target + ".." + tip).decode().splitlines():
        commit, parent, *others = row.split()
        print("checking", commit, flush=True)
        judge(root, parent, commit, [target, *bases, *others])



def observed(unit, scope, private, finishing):
    """Bind the private run to its admitted scope. Never serialize private input in a proof."""
    if not unit.capture:
        need(private is None, "omit unselected capture input")
        return None
    need(private, "supply the private driver binding on stdin")
    location = Path(private["journal"])
    session = private["session"]
    need(location.is_absolute() and set(private) == ({"journal", "session", "completed"} if finishing
                                                     else {"journal", "session"}))
    helper = SKILLS / "coders/scripts/usage_capture.py"
    sys.path.insert(0, str(helper.parent))
    capture = runpy.run_path(str(helper))
    tree = unit.tree
    harness = scope["driver"]
    name = unit.milestone or "roadmap." + unit.phase
    phase = unit.phase if unit.milestone else "phase-" + unit.phase.split(".")[0]
    args = (location, tree.root, name, phase, harness, session)
    completed_id = private.get("completed")
    need(not finishing or re.fullmatch("[0-9a-f]{64}", completed_id))
    stamp = digest(encoded(scope))
    try:
        with capture["transaction"](location, tree.root) as state:
            checked = capture["check_phase"](*args, completed_id, False)
            latest = json.loads(capture["check_phase"](*args, None, True))[-1]
            run = next(r for r in state["runs"] if r["id"] == latest["id"])
            if not finishing:
                need(checked == run["id"])
                run["governed"] = dict(scope=stamp, revision=tree.rev)
                return checked
            need(json.loads(checked) == latest and run.get("governed", {}).get("scope") == stamp)
            ancestor(tree.root, run["governed"]["revision"], tree.rev)
            need(any(v["known"] > 0 for v in latest["tokens"].values()))
            return dict(status="observed", observations=latest["observations"])
    except (ValueError, KeyError, StopIteration, OSError, IndexError, TypeError):
        raise Refusal("verify the measured driver run and enter a fresh launcher turn after arming") from None


def live(unit, scope, args):
    """Use the release's resolver and installer. Read no client configuration."""
    root, tree = unit.tree.root, unit.tree
    for name in (*BOUND, *unit.inputs):
        path = local(root, name)
        need((path.read_bytes() if path.exists() else None) ==
             (tree.read(name) if name in tree.files else None), "commit or restore the effective policy and approval")
    choices = runpy.run_path(str(HERE / "feature_choices.py"))
    target = revision(root, args.target)
    for ref in {target, *git(root, "merge-base", "--all", target, tree.rev).decode().split()}:
        protected = Tree(root, ref)
        if protected.enabled():
            need(all(tree.files.get(n) == protected.files[n] for n in BOUND if n in protected.files),
                 "reconcile the protected target first")
    need(scope["driver"] == args.harness, "use the approved implementation harness")
    report = choices["resolve"](root, unit.workflow, args.harness, target, SKILLS.parent,
                                phase=None if unit.milestone else unit.phase, exception=args.exception)
    need(report["eligible"] and report["acknowledged"], "resolve current feature choices and delivery first")
    resolved = {r["feature"]: r["decision"] for r in report["features"]}
    if unit.milestone and scope["exception"]:
        resolved["hook"] = "decline"
    need(resolved == scope["decisions"], "resolve conflicting decisions")
    active = Path(git(root, "rev-parse", "--path-format=absolute", "--git-path", "hooks").decode().strip())
    if not active.is_relative_to(root) or active.resolve() != active:
        need(scope["exception"], "install the managed hook or obtain a scoped owner exception")
        return
    ready = subprocess.run([sys.executable, "-I", "-B", HERE / "install.py", "--root", root,
                            "--phase-readiness", "--target", target], cwd=root,
                           input=b"", capture_output=True, timeout=30)
    need(ready.returncode == 0 or (ready.returncode == 1 and scope["exception"]),
         "install the managed hook or obtain a scoped owner exception")
    if ready.returncode == 0 and document(ready.stdout)["hook"]["state"] == "managed":
        scripts = active.parent / "scripts"
        need(all(local(root, (scripts / name).relative_to(root).as_posix()).read_bytes() == (HERE / name).read_bytes()
                 for name in ("check.py", "governed.py")), "refresh the installed managed checker")


def produce(unit, scope, day, usage, record):
    tree, root = unit.tree, unit.tree.root
    record = record if unit.milestone else unit.folder + "/STATE.md"
    need(record and (not unit.milestone or re.fullmatch(RECORD, record)), "supply the numbered record path")
    index = SKILLS / "components/scripts/components_index.py"
    result = subprocess.run([sys.executable, "-I", "-B", index, "--root", root, "--no-cache",
                             "changed", "--base", scope["base"], "--strict"], cwd=root,
                            capture_output=True, input=b"")
    need(result.returncode == 0, "restore strict component comparison against the phase base")
    after = Tree(root, tree.rev)
    for path in [record] + ([] if unit.procedural else [unit.native]):
        after.overlay[path] = local(root, path).read_bytes()
    proof = unit.proof(after, record, scope, usage, day)
    path = local(root, unit.companion)
    need(revision(root, "HEAD") == tree.rev, "reviewed revision moved")
    with path.open("xb") as stream:
        stream.write(encoded(proof))
    print(unit.companion)


ERRORS = (ValueError, TypeError, AttributeError, KeyError, OSError, IndexError, OverflowError,
          RecursionError, subprocess.SubprocessError)


def diagnostic(error):
    return "governed completion: " + (str(error) if isinstance(error, Refusal) else "invalid inputs or evidence")


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.error = lambda _: parser.exit(2, "invalid governed completion arguments\n")
    parser.add_argument("action", choices=["enter", "confirm", "attest", "verify", "pr"])
    parser.add_argument("--root", type=Path, default=Path.cwd())
    parser.add_argument("--milestone")
    parser.add_argument("--phase")
    parser.add_argument("--harness", choices=["codex", "claude"])
    parser.add_argument("--target")
    parser.add_argument("--exception")
    parser.add_argument("--record")
    parser.add_argument("--usage-stdin", action="store_true")
    parser.add_argument("--range", dest="revisions")
    args = parser.parse_args()
    try:
        root = args.root.resolve()
        need(not git(root, "rev-parse", "--show-prefix").strip(), "run at the checkout root")
        if args.action in ("verify", "pr"):
            need(not any((args.target, args.harness, args.phase, args.record, args.exception,
                          args.usage_stdin, args.milestone)), "range replay takes public revisions only")
            start, stop = args.revisions.split("..")
            need(start and stop and "..." not in args.revisions)
            if args.action == "pr":
                need(Tree(root, revision(root, start)).enabled(), "install and trial governance on the target first")
            replay_range(root, start, stop)
            print("governed range checked")
            return 0
        need(not args.revisions and (args.action == "attest" or not args.record))
        need(args.target and args.phase and args.harness, "supply target, phase and harness")
        tree = Tree(root, revision(root, "HEAD"))
        need(tree.enabled(), "commit governed adoption separately first")
        day = datetime.now(timezone.utc).date()
        unit = Unit(tree, args.milestone, args.phase)
        scope = unit.scope(day, args.exception)
        raw = sys.stdin.buffer.read(65537) if args.usage_stdin else None
        need(raw is None or len(raw) <= 65536, "private input is too large")
        private = document(raw) if raw is not None else None
        live(unit, scope, args)
        usage = observed(unit, scope, private, args.action != "enter")
        if args.action == "enter":
            print(usage or "entry verified")
        elif args.action == "attest":
            produce(unit, scope, day, usage, args.record)
        return 0
    except ERRORS as error:
        print(diagnostic(error), file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
