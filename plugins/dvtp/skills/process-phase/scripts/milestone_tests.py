"""Optional acceptance evidence for a native milestone. Loaded only by milestone_state.

Only an explicit red or green request runs pytest. Committed commands, decisions
and outcomes are data. Replay derives the expected reports from the original trees.
"""

import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # The installed sibling supplies these via run_path, without a sys.path search.
    from milestone_state import decision_note, digest, document, encode, git, require, safe


class Outcomes:
    """Observe actual pytest reports in a fresh interpreter, without importing pytest in the gate."""

    def __init__(self):
        self.selected = []
        self.calls = {}
        self.stages = {}
        self.errors = []

    def pytest_collection_finish(self, session):
        self.selected = [item.nodeid for item in session.items]
        self.roots = [str(session.config.rootpath), session.config.getini("phase_planning_dir"),
                      session.config.getini("phase_acceptance_dir")]

    def pytest_deselected(self, items):
        if items:
            self.errors.append("deselection")

    def pytest_collectreport(self, report):
        if not report.passed:
            self.errors.append("collection")

    def pytest_runtest_makereport(self, item, call):
        if call.when == "call":
            message = None
            if call.excinfo:
                if call.excinfo.type is not AssertionError:
                    self.errors.append("unexpected exception")
                message = str(call.excinfo.value).partition("\n")[0]
            self.calls[item.nodeid] = message

    def pytest_runtest_logreport(self, report):
        self.stages.setdefault(report.nodeid, []).append(report.when)
        failed = report.when == "call" and self.calls.get(report.nodeid) is not None
        if hasattr(report, "wasxfail") or report.outcome != ("failed" if failed else "passed"):
            self.errors.append("unexpected " + report.when + " outcome")


# Use exactly the installed observer. A project's root conftest supplies the selector.
# Do not persist captured output, tracebacks, absolute paths or the environment.
RUNNER = """
import json, pytest, runpy, sys
observer = runpy.run_path(sys.argv[1])["Outcomes"]()
pytest.hookimpl(tryfirst=True)(type(observer).pytest_runtest_makereport)
exit_code = pytest.main(sys.argv[2:], plugins=[observer])
print("\\ndvt-outcomes " + json.dumps(vars(observer)))
sys.exit(exit_code)
"""


def execute(root, unit, contract, directory, expected):
    command = [sys.executable, "-B", "-c", RUNNER, __file__, "-p", "no:cacheprovider",
               "--milestone", unit["milestone"] + "/" + unit["phase"], "./" + directory]
    done = subprocess.run(command, cwd=root, capture_output=True)
    reason = f"pytest exited {done.returncode}. Need the exact selected calls and expected outcomes"
    output = done.stdout.rpartition(b"\ndvt-outcomes ")[2]
    require(output, "TEST_OUTCOME", reason)
    observed = document(output, "TEST_OUTCOME")
    require(done.returncode == expected["exit"] and not observed.get("errors")
            and observed.get("roots") == [str(root), unit["planning_dir"], contract["acceptance_dir"]]
            and sorted(observed["selected"]) == expected["selected"] and observed["calls"] == expected["calls"]
            and observed["stages"] == {node: ["setup", "call", "teardown"] for node in expected["selected"]},
            "TEST_OUTCOME", reason + ". " + ", ".join(sorted(set(observed.get("errors", [])))))


def covered(path, roots):
    return any(path == prefix or path.startswith(prefix + "/") for prefix in roots)


def snapshot(checkout, rev, roots, live):
    """Enumerate Git membership, including modes. Check the index and actual directory entries too."""
    root = checkout.root
    paths = [":(literal)" + name for name in sorted(roots)]
    rows = git(root, "ls-tree", "-r", "-z", rev, "--", *paths).split(b"\0")
    files = {}
    for row in filter(None, rows):
        meta, name = row.split(b"\t", 1)
        mode, kind, oid = meta.split()
        path = name.decode()
        require(kind == b"blob" and mode in (b"100644", b"100755") and covered(path, roots),
                "UNSAFE_PATH", f"expected a regular tracked input: {path}")
        files[path] = mode.decode() + " " + oid.decode()
        checkout.trees[rev, path] = mode, oid
    if not live:
        return files
    stage = git(root, "ls-files", "-z", "--stage", "--", *paths)
    require(stage == b"".join(f"{files[name]} 0\t{name}\0".encode() for name in sorted(files)),
            "UNCOMMITTED", "commit or restore the selected index entries")
    seen = set()
    pending = [name for name in roots if not covered(name, roots - {name})]
    while pending:
        name = pending.pop()
        path = safe(root, name)
        if not path.exists():
            continue
        if path.is_dir():
            members = list(path.iterdir())
            require(members, "UNCOMMITTED", f"empty untracked directory: {name}")
            pending.extend(name + "/" + child.name for child in members)
            continue
        info = path.lstat()
        require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
                "UNSAFE_PATH", f"expected a single ordinary file: {name}")
        require(name in files, "UNCOMMITTED", f"untracked acceptance input: {name}")
        mode, oid = files[name].split()
        data = path.read_bytes()
        blob = hashlib.new("sha1" if len(oid) == 40 else "sha256", b"blob %d\0" % len(data) + data)
        require(bool(info.st_mode & stat.S_IXUSR) == (mode == "100755") and
                (blob.hexdigest() == oid or checkout.crlf_checkout(name, checkout.historical(rev, name, "BAD_LOCK"), data)),
                "UNCOMMITTED", f"commit or restore {name}")
        seen.add(name)
    require(seen == files.keys(), "UNCOMMITTED", "restore missing acceptance inputs")
    return files


class Acceptance:
    def __init__(self, milestone):
        self.m = milestone
        self.db = milestone.git
        self.tool = self.db.tool
        self.root = self.db.root
        stem = f"{milestone.notes}/{milestone.phase}-"
        self.red, self.green = stem + "red.json", stem + "green.json"
        self.lock, self.ruling = stem + "testlock.json", stem + "tests.md"
        self.register = milestone.unit["planning_dir"] + "/DECISIONS.md"
        self.key = f"{milestone.name}/{milestone.phase}"
        self.snapshots = {}

    def directory(self, contract):
        return contract["acceptance_dir"] + "/milestones/" + self.key

    def paths(self, contract):
        return {self.directory(contract), *contract["fixtures"], *contract["goldens"],
                self.lock, self.red, self.ruling, self.green}

    def validate(self, receipt):
        """Require a literal specification of the selected cases and their expected failure messages."""
        contract = receipt["acceptance"]
        code = "BAD_ACCEPTANCE"
        require(contract.keys() == {"cases", "base", "fixtures", "goldens", "acceptance_dir", "golden_dir"}
                and isinstance(contract["base"], str)
                and re.fullmatch("[0-9a-f]{%d}" % len(self.db.head), contract["base"]),
                code, "bind the complete acceptance contract and native base commit")
        paths = [contract["acceptance_dir"], contract["golden_dir"], self.m.unit["planning_dir"]]
        for name in paths:
            safe(self.root, name)
            require("::" not in name, code, "use literal test roots")
        require(not any(covered(name, paths[:i] + paths[i + 1:]) for i, name in enumerate(paths)),
                code, "planning, acceptance and golden roots must be separate")
        for key in ("fixtures", "goldens"):
            entries = contract[key]
            require(isinstance(entries, list) and all(isinstance(p, str) for p in entries)
                    and len(set(entries)) == len(entries), code, "list unique " + key)
            for path in entries:
                safe(self.root, path)
                if key == "goldens":
                    require(path.startswith(contract["golden_dir"] + "/"), code, "name each golden under golden_dir")
                else:
                    require(not covered(path, paths) and not any(covered(p, [path]) for p in paths),
                            code, "declare external fixtures separately from managed roots")
        cases = contract["cases"]
        require(isinstance(cases, dict) and cases, code, "select the exact pytest node IDs")
        for node, case in cases.items():
            file, _, test = node.partition("::")
            safe(self.root, file)
            require(file.startswith(self.directory(contract) + "/") and file.endswith(".py") and test
                    and isinstance(case, dict) and case.keys() == {"requirement", "red"}
                    and isinstance(case["requirement"], str) and case["requirement"] in receipt["requirements"]
                    and (case["red"] is None or isinstance(case["red"], str) and case["red"].strip()
                         and len(case["red"].splitlines()) == 1), code, f"invalid selected case: {node}")
        require(any(case["red"] for case in cases.values()), code, "at least one selected assertion must fail red")

    def required_files(self, contract, files):
        require(all(any(covered(p, [path]) for p in files) for path in contract["fixtures"])
                and all(p in files for p in contract["goldens"])
                and all(node.partition("::")[0] in files for node in contract["cases"]),
                "BAD_ACCEPTANCE", "commit all selected cases, declared fixtures and golden files")

    def inputs(self, state, rev, *, retained=False):
        """Separate frozen tests and fixtures from the product snapshot bound by a single execution."""
        receipt = state.receipt
        contract = receipt["acceptance"]
        directory = self.directory(contract)
        golden = contract["golden_dir"]
        live = rev == self.db.head
        frozen = {directory, *contract["fixtures"], *contract["goldens"]}
        product = set() if retained else set(receipt["paths"])
        # Root selection and inherited fixtures/configuration affect the same cases.
        frozen.update(["pytest.ini", ".pytest.ini", "pytest.toml", ".pytest.toml", "pyproject.toml",
                       "tox.ini", "setup.cfg", "phase_selection.py", ".devtools/phase_tool.settings.json"])
        frozen.update((ancestor / "conftest.py").as_posix() for ancestor in Path(directory).parents)
        roots = frozen | product
        if not retained:
            roots.add(golden)
        key = (rev, frozenset(roots))
        if live or key not in self.snapshots:
            self.snapshots[key] = snapshot(self.db, rev, roots, live)
        files = self.snapshots[key]
        if not retained:
            base = contract["base"]
            require(git(self.root, "merge-base", base, state.start).decode().strip() == base,
                    "BAD_ACCEPTANCE", "base must precede the native phase")
            original = snapshot(self.db, base, {golden}, False)
            changed = {p for p in files.keys() | original.keys()
                       if covered(p, [golden]) and files.get(p) != original.get(p)}
            require(changed <= set(contract["goldens"]), "GOLDENS_CHANGED", "declare each changed golden in the spec")
        return dict(files={p: v for p, v in files.items() if covered(p, frozen)},
                    product={p: v for p, v in files.items() if covered(p, product)})

    def proof(self, state, rev, color, previous, inputs):
        cases = state.receipt["acceptance"]["cases"]
        return dict(self.m.unit, format="milestone-pytest/1", approval_sha256=state.approval,
                    checkpoint_sha256=state.checkpoint, head=rev, lock_sha256=previous,
                    selected=sorted(cases), calls={node: case["red"] if color == "red" else None
                                                   for node, case in cases.items()},
                    exit=1 if color == "red" else 0, **inputs)

    def check_proof(self, state, rev, color, previous, inputs):
        """Replay the exact test commit. Never accept a copied report or a later product edit."""
        path = self.red if color == "red" else self.green
        code = "MISSING_" + color.upper()
        raw = self.m.read(rev, path, code)
        commit = self.db.history(rev, path)[-1]
        head = self.db.parent(commit, "STALE_PROOF")
        require(self.m.matches_previous(head, self.lock, previous)
                and self.m.matches_previous(head, self.m.progress, state.checkpoint)
                and self.m.matches_previous(head, self.m.approval, state.approval)
                and raw == encode(self.proof(state, head, color, previous, inputs))
                and self.inputs(state, head) == inputs and self.inputs(state, commit) == inputs,
                "STALE_PROOF", f"need a fresh {color} run on these committed inputs")
        return digest(raw)

    def decision(self, rev, state, red, previous, dec):
        raw = self.m.read(rev, self.ruling, "MISSING_RULING")
        verdict = document(raw.rstrip().split(b"\n")[-1].removeprefix(b"dvt-decision "), "BAD_APPROVAL")
        decision = verdict.get("decision")
        require(decision == "owner approved" or not previous and decision == state.receipt["decision"],
                "BAD_APPROVAL", "re-locks always require a separate human ruling")
        decision_note(raw, dict(self.m.unit, scope="testlock", decision=decision, approval_sha256=state.approval,
                                red_sha256=red, previous=previous, dec=dec))
        return digest(raw)

    def dec_row(self, rev, dec, previous, red):
        code = "NEEDS_DEC"
        require(isinstance(dec, str) and self.tool.DEC_ID.fullmatch(dec), code, "expected DEC-NNN")
        register = self.m.read(rev, self.register, code).decode()
        rows = [line for line in register.splitlines() if self.tool.DEC_ROW.findall(line) == [dec]]
        cells = [s.strip() for s in self.tool.decision_cells(rows[0])] if len(rows) == 1 else []
        marker = f"relock {self.key} {previous} {red}"
        require(len(cells) == 6 and cells[1] and cells[2] == marker and cells[3]
                and cells[4:] == ["owner approved", ""], code, f"need one human-approved {dec} row for {marker}")
        return rows[0]

    def proposal(self, state, rev, previous, dec, inputs):
        self.required_files(state.receipt["acceptance"], inputs["files"])
        red = self.check_proof(state, rev, "red", previous, inputs)
        ruling = self.decision(rev, state, red, previous, dec)
        row = self.dec_row(rev, dec, previous, red) if previous else None
        return dict(self.m.unit, format="milestone-testlock/1", previous=previous, dec=dec, decision_row=row,
                    approval_sha256=state.approval, ruling_sha256=ruling, red_sha256=red, files=inputs["files"])

    def history(self, rev):
        """Validate every lock at its creation, including the old and new sides of every DEC."""
        previous = lock = None
        decisions = set()
        for commit in self.db.history(rev, self.lock):
            parent = self.db.parent(commit, "BAD_LOCK")
            data = self.db.historical(commit, self.lock, "BAD_LOCK")
            lock = document(data, "BAD_LOCK")
            dec = lock.get("dec")
            require(lock.get("previous") == previous and self.m.matches_previous(parent, self.lock, previous)
                    and all(lock.get(k) == v for k, v in self.m.unit.items())
                    and (isinstance(dec, str) and dec not in decisions if previous else dec is None),
                    "BAD_LOCK", "invalid unit, previous lock or replacement decision")
            state = self.m.state(parent)
            require(state.status == "active" and "acceptance" in state.receipt,
                    "BAD_LOCK", "lock requires an active approved acceptance contract")
            inputs = self.inputs(state, parent)
            proposal = self.proposal(state, parent, previous, dec, inputs)
            require(data == encode(proposal) and self.inputs(state, commit) == inputs
                    and all(self.db.tree(parent, p) == self.db.tree(commit, p)
                            for p in (self.red, self.ruling, self.m.approval, self.m.progress)),
                    "BAD_LOCK", "the committed lock differs from its approved inputs")
            if previous:
                decisions.add(dec)
                for revision in {commit, rev, self.db.head}:
                    require(self.dec_row(revision, dec, previous, lock["red_sha256"]) == lock["decision_row"],
                            "NEEDS_DEC", "preserve each committed re-lock decision")
            previous = digest(data)
        if rev == self.db.head:
            raw = self.db.read(self.lock, "BAD_LOCK", optional=True)
            require(previous == (digest(raw) if raw else None), "BAD_LOCK", "inconsistent lock history")
        return previous, lock

    def check_lock(self, rev, state, lock, inputs):
        require(lock and lock["approval_sha256"] == state.approval and lock["files"] == inputs["files"]
                and digest(self.m.read(rev, self.red, "MISSING_RED")) == lock["red_sha256"]
                and digest(self.m.read(rev, self.ruling, "MISSING_RULING")) == lock["ruling_sha256"],
                "LOCK_DRIFT", "restore locked tests, fixtures, goldens and approvals or obtain a human DEC")

    def complete(self, state, rev, landing, evidence):
        """Replay at the record and retain the lock. Later unrelated product changes are allowed."""
        paths = {self.lock, self.red, self.ruling, self.green}
        require(paths <= evidence.keys(), "BAD_RECORD", "cite the test lock, ruling, red and focused green")
        require(all(self.db.history(self.db.head, p) == self.db.history(landing, p) for p in paths),
                "BAD_RECORD", "changed acceptance history after completion")
        previous, lock = self.history(rev)
        require(lock, "MISSING_LOCK", "no committed test lock")
        inputs = self.inputs(state, rev)
        self.check_lock(rev, state, lock, inputs)
        self.check_proof(state, rev, "green", previous, inputs)
        if landing != rev:
            require(inputs == self.inputs(state, landing), "HISTORY", "squash changed acceptance inputs")
        if self.db.head != rev:
            self.check_lock(self.db.head, state, lock, self.inputs(state, self.db.head, retained=True))

    def perform(self, state, args, reroute):
        action = args.action
        rev = self.db.head
        # Check the local base while the phase is active. Once landed, the branch
        # can point at the record itself. Replay uses the approved commit alone.
        contract = state.receipt["acceptance"]
        branch = state.receipt["base_branch"]
        base = git(self.root, "merge-base", "--all", "refs/heads/" + branch, state.start)
        require(base.decode().splitlines() == [contract["base"]], "BAD_ACCEPTANCE", "wrong native merge base")
        require(all(contract[k] == self.tool.SETTINGS[k] for k in ("acceptance_dir", "golden_dir")),
                "BAD_ACCEPTANCE", "configured acceptance and golden roots differ from approval")
        previous, lock = self.history(rev)
        if action == "lock":
            require(not previous, "LOCK_EXISTS", "use relock with a separate human ruling and DEC")
        elif action != "red":
            require(previous, "MISSING_LOCK", "commit the initial test lock first")
        inputs = self.inputs(state, rev)
        if action in ("green", "verify", "check-lock"):
            self.check_lock(rev, state, lock, inputs)
            if action == "check-lock":
                return dict(lock_sha256=previous)
            if action == "verify":
                green = self.check_proof(state, rev, "green", previous, inputs)
                return dict(lock_sha256=previous, green_sha256=green)
        if action == "red":
            self.required_files(contract, inputs["files"])
        path = {"red": self.red, "green": self.green}.get(action, self.lock)
        create = self.db.read(path, optional=True) is None
        if create:
            ignored = subprocess.run(["git", "check-ignore", "-q", "--", path], cwd=self.root, timeout=30)
            require(ignored.returncode == 1, "UNTRACKABLE", f"cannot track {path}")
        if action in ("red", "green"):
            value = self.proof(state, rev, action, previous, inputs)
            execute(self.root, self.m.unit, contract, self.directory(contract), value)
            result = {action + "_sha256": digest(encode(value)), "selected": value["selected"],
                      "calls": value["calls"], "exit": value["exit"]}
        else:
            value = self.proposal(state, rev, previous, args.dec, inputs)
            result = dict(lock_sha256=digest(encode(value)))
        reroute()
        require(self.inputs(state, rev) == inputs, "STALE", "acceptance inputs changed during the check")
        self.m.publish_note(path, value, create)
        return dict(result, path=path)
