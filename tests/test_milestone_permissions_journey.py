"""Installed permission journeys. All owner, client, transport and Git state is disposable."""
from copy import deepcopy
import json
import os
from pathlib import Path
import runpy
import shlex
import shutil
import subprocess
from types import SimpleNamespace

import pytest

from test_capture_upgrade import (
    CAPTURE, CLIENTS, EVENTS, FLAGS, PYTHON, ROUTER, Upgrade, exercise_driver, files, trace,
)
from test_milestone_actions import Actions, CHILD, MESSAGE
from test_milestone_grants import (
    CANARY, ENTRIES, GIT, KEYGEN, Lab, NOW, PROVIDERS, REFS, REFUSAL, ROOT, ROUTE,
    canonical, digest, executable, identity, prior_debit, private, sandbox,
)


INTAKE = "milestone_intake.py"
ACTIONS = ["capture", "review", "commit"]
FIRST = [["worktree", "branch", "capture", "review", "commit"]]
CHOICES = ["once", "standing", "local-only", "never"]
# Same isolated owner and offline sandbox as the action tests. Only the trusted
# parent has the live session. Test neither a CLI switch nor checkout consent.
CALL = CHILD.split("grants = load(script)")[0] + """
def audit(event, args):
    if event in ("os.system", "socket.connect") or (
        event == "subprocess.Popen" and str(args[0]) not in sys.argv[-2:]):
        os._exit(94)
sys.addaudithook(audit)
api = load(script)
session = sys.stdin.buffer.read(32)
try:
    print(json.dumps(api[args[0]](sys.stdin.buffer.read(), session=session)))
except ValueError as error:
    print(error, file=sys.stderr)
    sys.exit(2)
"""


def selection(name, *denied):
    return dict(choice=name, denied=list(denied))


def inventory(lab, repo, milestone, projects):
    scope = dict(repo=str(repo), client=lab.client, milestone=milestone)
    sources = dict(project=list(map(str, projects)), user=[], managed=[], plugin=[], parent=[], other=[])
    private(lab.state / ("capture-" + digest(canonical(scope)) + ".json"), canonical(dict(
        version=1, request=scope, complete=True, quiescent=True, sources=sources, controllers=[], unrelated=[])))


def evaluate(lab, request, *, write=False, refuse=False, now=NOW, session=None, script=None):
    before = files(lab.projects if write else lab.base)
    done = subprocess.run([PYTHON, "-I", "-S", "-B", "-c", CALL, lab.home, str(now), "-",
                           script or lab.script.with_name(INTAKE), "record" if write else "decide", GIT, KEYGEN],
                          cwd=lab.base, env=lab.env, input=(session or lab.secret) + canonical(request),
                          capture_output=True, timeout=30)
    assert files(lab.projects if write else lab.base) == before
    if refuse:
        assert (done.returncode, done.stdout, done.stderr) == (2, b"", REFUSAL)
        return
    assert (done.returncode, done.stderr) == (0, b""), done.stderr
    result = json.loads(done.stdout)
    public = result["receipt"]
    assert public.keys() == {"scope", "date", "source", "actions", "outcome"}
    assert public["scope"] == request["milestone"] and public["date"] == "2030-03-17"
    assert public["source"] in ("repository", "once", "local-only", "never", "declined", "none")
    assert public["outcome"] in ("pending", "ready")
    assert set(public["actions"]) <= set(ACTIONS)
    for secret in (CANARY, str(lab.base), lab.secret.hex(), "PRIVATE-SESSION", "ssh-ed25519"):
        assert secret not in canonical(public).decode()
    return result


def intake(lab, name="first", mode="resume", *, repo=None, terms=None, answer=None, required=ACTIONS, **options):
    repo = repo or lab.a
    request = dict(version=1, id=os.urandom(32).hex(), authority=digest(lab.secret), provider=lab.plugin.name,
                   repo=str(repo), ref=lab.git(repo, "symbolic-ref", "HEAD"), client=lab.client, milestone=name,
                   mode=mode, terms=terms or lab.terms, answer=answer, required=required)
    now = options.get("now", NOW)
    lab.authorize(request, issued_at=now, expires=now+120)
    return evaluate(lab, request, **options)


class Journey(Actions):
    def enroll(self):
        # Begin with a provisioned account but no permission, unlike phase 4.
        if self.client == "claude":
            (self.b / ".claude").mkdir()
            shutil.copyfile(self.hooks, self.b / ".claude/settings.local.json")

    def source(self, repo):
        return self.hooks if self.client == "codex" else repo / ".claude/settings.local.json"

    def prepare_scope(self, repo, name):
        paths = [self.source(repo)]
        routing = repo / (".codex/hooks.json" if self.client == "codex" else ".claude/settings.json")
        if routing.is_file():
            paths.append(routing)
        inventory(self, repo, name, paths)

    def measure(self, repo, name):
        session, turn = "PRIVATE-SESSION-" + name, name + "-turn"
        self.env["DVT_CURRENT_TURN"] = turn
        cli = [PYTHON, *FLAGS, self.plugin / CAPTURE]
        scope = ["--repo", repo, "--journal", self.journal, "--milestone", name, "--phase", "phase-1"]
        check = [*cli, "check", *scope, "--harness", self.client, "--session", session]
        self.tool(*cli, "arm", *scope, "--role", "implementation")
        for event in EVENTS:
            pair = json.loads(self.source(repo).read_bytes())["hooks"][event]
            command, = [h["command"] for group in pair for h in group["hooks"] if CAPTURE in h["command"]]
            assert shlex.split(command) == list(map(str, [*cli, "hook", "--harness", self.client,
                                                          "--journal", self.journal, "--trace-root", self.traces]))
            data = dict(hook_event_name=event, cwd=str(repo), session_id=session, prompt=CANARY,
                        turn_id=turn)
            if event == "Stop":
                data["transcript_path"] = trace(SimpleNamespace(a=repo, traces=self.traces, client=self.client),
                                                 session, turn)
            assert self.tool(*shlex.split(command), data=canonical(data)) == b""
            if event == "UserPromptSubmit":
                run = self.tool(*check).decode().strip()
                self.drivers[repo] = dict(phase="phase-1", session=session, entry=run)
                entry = self.request(repo, "capture", self.terms["actions"]["capture"][0], {}, name)
                self.authorize(entry)
                assert self.invoke(entry, mode="entry") == dict(action="capture", decision="observed")
        completed = json.loads(self.tool(*check, "--completed", run))
        assert completed["observations"] == 1 and completed["id"] == run
        return run

    def commit_request(self, repo, name, number):
        if number == 1:
            return self.staged()
        path = repo / "src/item.py"
        path.parent.mkdir(exist_ok=True)
        path.write_text(f"item = {number}\n")
        self.git(repo, "add", "src/item.py")
        inputs = dict(parent=self.git(repo, "rev-parse", "HEAD"), tree=self.git(repo, "write-tree"),
                      message=MESSAGE, hooks={"pre-commit": executable(self.main / ".git/hooks/pre-commit")},
                      config_sha256=digest((self.main / ".git/config").read_bytes()))
        ref = self.git(repo, "symbolic-ref", "HEAD")
        row, = (r for r in self.terms["actions"]["commit"] if r["branch"] == ref)
        return self.request(repo, "commit", row, inputs, name)


@pytest.fixture(params=list(zip(PROVIDERS, CLIENTS)))
def installed(sandbox, request):
    provider, client = request.param
    entry = ENTRIES[CLIENTS.index(client)]
    assert (ROOT / "plugins" / provider / "skills" / entry / "scripts" / INTAKE).is_file()
    return sandbox, provider, entry, client


def balances(result, local, total):
    assert result["remaining"] == dict(milestone=dict(calls=local, micro_usd=700),
                                       cumulative=dict(calls=total, micro_usd=2000))
    assert result["expires"] == "2030-03-17T18:46:40Z"
    assert result["questions"] == []


@pytest.mark.parametrize("same", [False, True], ids=["linked", "second-ref"])
def test_a1_fresh_delegation_and_real_actions(installed, same):
    lab = Journey(*installed)
    # One intake covers all three review subjects through close.
    lab.review["reviewer"]["subjects"] = ["plan", "phase", "close"]
    prompts, drivers, rulings = [], set(), set()
    first = None
    for number, name in enumerate(("first", "second"), 1):
        repo = lab.a if number == 1 or same else lab.b
        if number == 2 and same:
            lab.git(repo, "switch", "-qc", "future")
        lab.prepare_scope(repo, name)
        if number == 2:
            # Neither the first invocation nor its completed turn transfers.
            lab.authorize(first)
            evaluate(lab, dict(first, milestone=name), refuse=True)
            lab.secret = os.urandom(32)
        preview = intake(lab, name, "fresh", repo=repo)
        prompts.extend(preview["questions"])
        if number == 1:
            assert prompts == FIRST and preview["choices"] == CHOICES
            proposal = lab.prepare()
            lab.apply(proposal, lab.sign(proposal, "other"), refuse=True)
            lab.apply(proposal, lab.sign(proposal))
        else:
            balances(preview, 3, 9)
        result = intake(lab, name, "fresh", repo=repo, write=True, answer=selection("standing"))
        balances(result, 3, 11-number)
        assert result["receipt"] == dict(scope=name, date="2030-03-17", source="repository",
                                         actions=ACTIONS, outcome="ready")
        # A new delegated decision and digest are required for each named plan.
        note = repo / ".planning/milestones" / name / "notes/auto-intake.md"
        note.parent.mkdir(parents=True)
        decision = dict(milestone=name, scope="plan", planning_dir=".planning", decision="owner delegated (auto=true)",
                        project=lab.git(repo, "rev-list", "--max-parents=0", "HEAD"), plan_sha256=digest(name.encode()))
        line = b"dvt-decision " + canonical(decision) + b"\n"
        old = b"Earlier usage evidence.\n" + line
        api = runpy.run_path(str(lab.script.with_name(INTAKE)))
        data, binding = api["append_history"](old, result["receipt"], terminal=line)
        assert data == old + b"dvt-permission " + canonical(result["receipt"]) + b"\n" + line
        assert binding == digest(data) != digest(old)
        note.write_bytes(data)
        state = runpy.run_path(str(lab.plugin / "skills/process-phase/scripts/milestone_state.py"))
        state["decision_note"](note.read_bytes(), decision)
        rulings.add(binding)
        with pytest.raises(ValueError):
            api["append_history"](old, dict(result["receipt"], private=CANARY))
        for mode in ("resume", "nested", "handoff"):
            nested = intake(lab, name, mode, repo=repo)
            balances(nested, 3, 11-number)
            assert "review" in nested["receipt"]["actions"] and not nested["pending"]
            prompts.extend(nested["questions"])
        if number == 1:
            first = dict(version=1, id="a"*64, authority=digest(lab.secret), provider=lab.plugin.name,
                         repo=str(repo), ref=REFS[0], client=lab.client, milestone=name, mode="resume",
                         terms=lab.terms, answer=None, required=ACTIONS)
            lab.authorize(first)
            balances(evaluate(lab, first), 3, 10)
        drivers.add(lab.measure(repo, name))
        balances(intake(lab, name, repo=repo), 3, 11-number)
        review = lab.packet(repo, name, f"reviews/{name}-r1")
        if number == 2:
            old_driver = dict(review, driver=previous)
            lab.authorize(old_driver)
            lab.invoke(old_driver, code=2)
        previous = lab.drivers[repo]
        lab.authorize(review)
        assert lab.invoke(review) == dict(action="review", decision="completed")
        balances(intake(lab, name, repo=repo), 2, 10-number)
        commit = lab.commit_request(repo, name, number)
        lab.authorize(commit)
        assert lab.invoke(commit) == dict(action="commit", decision="completed")
        assert lab.git(repo, "rev-parse", "HEAD^") == commit["inputs"]["parent"]
        assert lab.git(repo, "rev-parse", "HEAD^{tree}") == commit["inputs"]["tree"]
        assert not lab.git(repo, "remote")
        balances(intake(lab, name, repo=repo), 2, 10-number)
        lines = lab.log.read_text().splitlines()
        assert len(lines) == 2*number and lines.count("ran") == number
        assert sum("mlx_lm generate" in row for row in lines) == number
        assert CANARY.encode() not in (lab.base / "input").read_bytes()
        assert b"PRIVATE-SESSION" not in data and str(lab.base).encode() not in data
    assert prompts == FIRST and len(drivers) == len(rulings) == 2
    assert len(json.loads(lab.ledger.read_bytes())["entries"]) == 2
    assert len(json.loads(lab.journal.read_bytes())["runs"]) == 2


def test_a2_eviction_and_separate_trust(installed):
    base, provider, entry, client = installed
    lab = Upgrade(base, client, provider, entry)
    lab.secret, lab.active = os.urandom(32), lab.state / "active-actions.json"
    lab.authorize = Actions.authorize.__get__(lab)
    private(lab.state / ("capture-" + digest(canonical(lab.request)) + ".json"), canonical(lab.view))
    assert not lab.original_root.exists()
    result = intake(lab)
    assert result["questions"] == [] and result["diagnostics"]["capture"] == "stale"
    plan = lab.preview()
    assert plan["trust"] == "reload-and-review" and plan["stale_path"] == str(lab.original_root / CAPTURE)
    assert plan["old"] == dict.fromkeys(EVENTS, lab.old) and plan["new"] == dict.fromkeys(EVENTS, lab.new)
    lab.invoke("capture-apply", lab.approve(plan, key="other"), refuse=True)
    lab.repair()
    lab.diagnostic("current", "verify-client-trust")
    after = intake(lab)
    assert after["questions"] == [] and "capture" not in after["diagnostics"]
    assert after["pending"] == ["review"] and lab.inspect() == lab.prior
    exercise_driver(lab)  # one pair on disk, missing Stop and usage, fresh entry and completion
    assert lab.inspect() == lab.prior


def test_a3_exact_differences_and_denials(installed):
    lab = Journey(*installed)
    Lab.enroll(lab)
    lab.prepare_scope(lab.a, "first")
    narrower = deepcopy(lab.terms)
    narrower["worktrees"] = [dict(narrower["worktrees"][0], refs=[REFS[0]])]
    narrower["actions"]["commit"] = narrower["actions"]["commit"][:1]
    narrower["expires"] -= 1
    result = intake(lab, terms=narrower)
    assert result["receipt"]["actions"] == ACTIONS and not result["questions"]
    # The actual authenticated model changes while all other fields stay fixed.
    runtime = deepcopy(lab.runtime)
    replacement = shutil.copytree(lab.base / "model", lab.base / "replacement")
    runtime["model"]["path"] = str(replacement)
    private(lab.config, canonical(runtime))
    changed = deepcopy(lab.terms)
    reviewer = changed["actions"]["review"][0]["reviewer"]
    reviewer["model"] = reviewer["model"].split("@")[0] + "@" + digest(canonical(runtime))
    assert intake(lab, terms=changed)["questions"] == [["reviewer"]]
    private(lab.config, canonical(lab.runtime))
    for expected in (["reviewer"], ["budget"], ["data"], ["reviewer", "budget"]):
        terms = deepcopy(lab.terms)
        review, = terms["actions"]["review"]
        if "reviewer" in expected:
            review["reviewer"]["subjects"] = ["phase"]
        if "budget" in expected:
            review["budget"]["cumulative"]["calls"] += 1
        if "data" in expected:
            terms["actions"]["capture"][0]["data"]["retention_days"] += 1
        view = intake(lab, terms=terms)
        assert view["questions"] == [expected]
        if "data" in expected:
            assert view["pending"] == ACTIONS
    policy = lab.b / ".devtools/milestone-grants.json"
    private(policy, canonical(dict(version=1, denied=["review"])))
    blocked = intake(lab, terms=terms)
    assert blocked["questions"] == [] and blocked["pending"] == ["review"]
    assert blocked["diagnostics"] == {"review": "denied"}
    policy.unlink()
    lab.git(lab.a, "switch", "-qc", "extra")
    ref = "refs/heads/extra"
    host = deepcopy(lab.pins)
    host["worktrees"][0]["refs"].append(ref)
    private(lab.host, canonical(host))
    terms = deepcopy(lab.terms)
    terms["worktrees"] = host["worktrees"]
    terms["actions"]["commit"].append(dict(terms["actions"]["commit"][0], branch=ref))
    assert intake(lab, terms=terms)["questions"] == [["branch"]]
    third = lab.projects / "third"
    lab.git(lab.main, "worktree", "add", "-q", "-b", "third", str(third))
    (third / ROUTE).parent.mkdir()
    shutil.copyfile(lab.a / ROUTE, third / ROUTE)
    if lab.client == "claude":
        lab.source(third).parent.mkdir()
        shutil.copyfile(lab.hooks, lab.source(third))
    lab.prepare_scope(third, "first")
    intake(lab, repo=third, refuse=True)  # not independently trusted
    new = "refs/heads/third"
    admin = Path(lab.git(third, "rev-parse", "--absolute-git-dir"))
    tree = dict(root=identity(third), admin=identity(admin), refs=[new])
    host["worktrees"].append(tree)
    private(lab.host, canonical(host))
    terms = deepcopy(lab.terms)
    terms["worktrees"].append(tree)
    terms["actions"]["commit"].append(dict(terms["actions"]["commit"][0], branch=new))
    assert intake(lab, repo=third, terms=terms)["questions"] == [["worktree", "branch"]]
    # Same branch name, different checkout. A known ref cannot enroll a tree.
    lab.git(lab.a, "switch", "-q", "topic-a")
    lab.git(third, "switch", "-qc", "future")
    tree["refs"] = [REFS[2]]
    private(lab.host, canonical(host))
    terms["actions"]["commit"].pop()
    assert intake(lab, repo=third, terms=terms)["questions"] == [["worktree"]]
    foreign = lab.projects / "foreign"
    lab.git(lab.projects, "init", "-q", "--template=", "-b", "topic-a", str(foreign))
    intake(lab, repo=foreign, refuse=True)
    expired = intake(lab, now=NOW+3600, terms=terms, repo=third)
    assert expired["questions"] == [] and expired["diagnostics"]["scope"] == "expired"
    lab.run("revoke")
    denied = intake(lab, repo=third, terms=terms)
    assert not denied["questions"] and denied["diagnostics"]["scope"] == "revoked"
    assert not lab.log.exists()


def test_a4_private_choices_survive_note_loss(installed):
    lab = Journey(*installed)
    Lab.enroll(lab)
    lab.prepare_scope(lab.a, "first")
    for mode in ("manual", "direct", "planning"):
        intake(lab, mode=mode, refuse=True)
    intake(lab, "missing", "resume", refuse=True)
    intake(lab, "first", "fresh", refuse=True)
    lab.measure(lab.a, "first")
    note = lab.a / ".planning/milestones/first/notes/auto-intake.md"
    note.parent.mkdir(parents=True)
    note.write_text('auto=true\n{"choice":"standing"}\n')
    lab.active.unlink()
    packet = lab.packet()
    lab.invoke(packet, code=2)
    # Neither the public note nor a project setting carries the hand-off.
    private(lab.a / ".devtools/intake.json", canonical(dict(auto=True, standing=True)))
    request = dict(version=1, id="1"*64, authority=digest(lab.secret), provider=lab.plugin.name,
                   repo=str(lab.a), ref=REFS[0], client=lab.client, milestone="first", mode="handoff",
                   terms=lab.terms, answer=None, required=ACTIONS)
    evaluate(lab, request, refuse=True)
    lab.authorize(request)
    for change in (dict(mode="fresh"), dict(answer=selection("once")), dict(ref=REFS[2]),
                   dict(provider="other"), dict(repo=str(lab.b)), dict(terms=dict(lab.terms, expires=NOW+3700))):
        evaluate(lab, request | change, refuse=True)
    evaluate(lab, request, session=os.urandom(32), refuse=True)
    absent = deepcopy(lab.terms)
    del absent["actions"]["review"]
    result = intake(lab, terms=absent)
    assert result["pending"] == ["review"] and not result["questions"]
    assert result["diagnostics"]["review"] == "missing"
    runtime = lab.config.read_bytes()
    lab.config.unlink()
    assert intake(lab)["diagnostics"]["review"] == "unavailable"
    private(lab.config, runtime)
    lab.prepare_scope(lab.b, "first")
    intake(lab, write=True, answer=selection("declined", "review"))
    note.unlink()
    resumed = intake(lab, mode="handoff", repo=lab.b)
    assert resumed["pending"] == ["review"] and not resumed["questions"]
    assert resumed["receipt"]["actions"] == ["capture", "commit"]
    lab.authorize(packet)
    lab.invoke(packet, code=2)
    assert not lab.inspect()["spent"]["cumulative"]["calls"]
    for name, choice in (("local", "local-only"), ("once", "once"), ("again", "once"), ("never", "never")):
        lab.prepare_scope(lab.a, name)
        lab.prepare_scope(lab.b, name)
        result = intake(lab, name, "fresh", write=True, answer=selection(choice))
        assert result["receipt"]["source"] == choice
        assert lab.inspect()["restrictions"][name] == selection(choice)
        if choice == "once":
            verified = intake(lab, name, answer=selection("once"))
            assert verified["receipt"]["source"] == "once" and not verified["questions"]
        pending = intake(lab, name, "resume", repo=lab.b)
        assert pending["pending"] == ACTIONS and pending["questions"] == []
        assert pending["receipt"]["actions"] == []
        lab.check("review", repo=lab.b, milestone=name, refuse=True)
    assert lab.inspect()["opt_out"]
    lab.prepare_scope(lab.a, "after")
    proposal = intake(lab, "after", "fresh")
    assert proposal["choices"] == ["once", "local-only", "never"]
    assert proposal["questions"] == FIRST
    intake(lab, "after", "fresh", answer=selection("standing"), write=True, refuse=True)
    intake(lab, "after", "fresh", answer=selection("once"), write=True)
    lab.check("review", refuse=True)
    old = lab.ledger.read_bytes()
    lab.authorize(request)
    lab.ledger.unlink()
    evaluate(lab, request, refuse=True)
    lab.invoke(packet, code=2)
    private(lab.ledger, old)
    lab.script.with_name("milestone_permissions.py").unlink()
    evaluate(lab, request, refuse=True)
    assert not lab.log.exists()


def test_exhaustion_and_whole_amendment(sandbox):
    lab = Journey(sandbox)
    lab.prepare_scope(lab.a, "first")
    # A change to the path on one branch cannot borrow the other branch's path.
    lab.terms["actions"]["commit"][1]["commit_scope"]["paths"] = ["src/second.py"]
    lab.review["budget"]["milestone"]["calls"] = 2
    Lab.enroll(lab)
    prior_debit(lab)
    changed = deepcopy(lab.terms)
    changed["actions"]["review"][0]["reviewer"]["subjects"] = ["phase"]
    result = intake(lab, terms=changed)
    assert result["questions"] == [["reviewer", "budget"]]
    assert result["remaining"]["milestone"] == dict(calls=0, micro_usd=300)
    changed["actions"]["commit"][0]["commit_scope"]["paths"] = ["src/second.py"]
    assert intake(lab, terms=changed)["questions"] == [["reviewer", "budget", "commit_scope"]]
    # A real amendment must still be signed and reread with a fresh active binding.
    changed["actions"]["review"][0]["budget"]["milestone"]["calls"] = 3
    lab.terms = changed
    proposal = lab.prepare("amend")
    lab.apply(proposal, lab.sign(proposal))
    result = intake(lab)
    assert not result["questions"] and result["receipt"]["actions"] == ACTIONS
    assert result["remaining"] == dict(milestone=dict(calls=1, micro_usd=300),
                                        cumulative=dict(calls=8, micro_usd=1600))
    private(lab.b / ".devtools/review_tool.settings.json", canonical(dict(panel_policy="required")))
    assert intake(lab)["diagnostics"] == {"review": "denied"}
    assert not lab.log.exists()


def test_history_rejects_extra_private_fields_and_keeps_terminal_decision():
    api = runpy.run_path(str(ROOT / "plugins/dvtp/skills/process-phase/scripts" / INTAKE))
    public = dict(scope="second", date="2030-03-17", source="repository", actions=ACTIONS, outcome="ready")
    spec = dict(project="a"*40, planning_dir=".planning", milestone="second", phase="phase-2", scope="spec",
                plan_sha256="b"*64, spec_sha256="c"*64, decision="owner delegated (auto=true)")
    line = b"dvt-decision " + canonical(spec) + b"\n"
    prior = b"Usage check exited 0.\n" + line
    for terminal in (b"", b"dvt-decision " + canonical(dict(spec, extra=CANARY)) + b"\n",
                     line + line, line.replace(b"second", b"first")):
        with pytest.raises(ValueError):
            api["append_history"](prior, public, terminal=terminal)
    # Parser exceptions can echo the rejected input. No private byte may
    # leave the host on a failed append, including malformed owner history.
    for receipt, terminal in ((dict(public, date=CANARY), line),
                              (public, b"dvt-decision " + CANARY.encode() + b"\n"),
                              (public, b"dvt-decision " + canonical(dict(spec, project=[CANARY])) + b"\n")):
        with pytest.raises(ValueError) as failure:
            api["append_history"](prior, receipt, terminal=terminal)
        assert str(failure.value) == "milestone grant refused"
    updated, bound = api["append_history"](prior, public, terminal=line)
    assert updated.startswith(prior) and updated.endswith(line) and bound == digest(updated)
    assert CANARY.encode() not in updated


def test_no_standing_choice_without_owner_signature(sandbox):
    lab = Journey(sandbox)
    lab.prepare_scope(lab.a, "first")
    intake(lab, mode="fresh", write=True, answer=selection("standing"), refuse=True)
    assert not lab.inspect()["restrictions"]
    result = intake(lab, mode="fresh", write=True, answer=selection("once"))
    assert result["receipt"]["actions"] == ACTIONS and not result["questions"]
    assert lab.inspect()["terms"] is None and lab.inspect()["restrictions"] == {"first": selection("once")}
    lost = intake(lab)
    assert lost["pending"] == ACTIONS and lost["diagnostics"] == {"scope": "owner-proof-required"}
    lab.check(refuse=True)
    assert not lab.log.exists()


def test_decline_cancels_pending_amendment_without_opening_any_scope(sandbox):
    lab = Journey(sandbox)
    lab.prepare_scope(lab.a, "first")
    Lab.enroll(lab)
    # A read must never report a previous positive result over a new refusal.
    intake(lab, answer=selection("declined", "review"), refuse=True)
    proposed = lab.prepare("amend")
    signature = lab.sign(proposed)
    intake(lab, refuse=True)
    intake(lab, "second", "fresh", write=True, answer=selection("standing"), refuse=True)
    result = intake(lab, write=True, answer=selection("declined", "review"))
    assert result["pending"] == ["review"] and not result["questions"]
    lab.apply(proposed, signature, refuse=True)
    assert lab.inspect()["restrictions"] == {"first": selection("declined", "review")}
    lab.check("review", repo=lab.b, refuse=True)
    lab.check("capture", repo=lab.b)
    assert not lab.log.exists()


def test_fresh_decline_does_not_open_unselected_rights(sandbox):
    lab = Journey(sandbox)
    lab.prepare_scope(lab.a, "first")
    result = intake(lab, mode="fresh", write=True, answer=selection("declined", "review"))
    assert result["pending"] == ACTIONS and not result["questions"]
    # A later enrollment for another milestone cannot turn a first refusal
    # into standing use of any other action in this scope.
    proposal = lab.prepare()
    lab.apply(proposal, lab.sign(proposal))
    assert intake(lab)["pending"] == ACTIONS
    for action in ACTIONS:
        lab.check(action, repo=lab.b, refuse=True)
    assert not lab.log.exists()


def test_r1_total_decline_of_a_subset_closes_the_fresh_scope(installed):
    lab = Journey(*installed)
    Lab.enroll(lab)
    subset = dict(lab.terms, actions={"review": [lab.review]})
    result = intake(lab, "second", "fresh", terms=subset, required=["review"],
                    write=True, answer=selection("declined", "review"))
    for action in ACTIONS:
        lab.check(action, repo=lab.b, milestone="second", refuse=True)
    assert lab.inspect()["restrictions"]["second"] == selection("local-only")
    assert result["receipt"]["source"] == "local-only" and not result["receipt"]["actions"]
    assert intake(lab, "second", "handoff", repo=lab.b)["pending"] == ACTIONS
    intake(lab, "second", "fresh", refuse=True)
    lab.check("capture")
    assert not lab.log.exists()


def test_r1_all_project_denied_cannot_hide_a_changed_ref(installed):
    lab = Journey(*installed)
    Lab.enroll(lab)
    extra = "refs/heads/extra"
    host = deepcopy(lab.pins)
    host["worktrees"][0]["refs"].append(extra)
    private(lab.host, canonical(host))
    lab.git(lab.a, "switch", "-qc", "extra")
    terms = dict(lab.terms, worktrees=host["worktrees"], actions={"capture": lab.terms["actions"]["capture"]})
    lab.prepare_scope(lab.a, "second")
    policy = lab.b / ".devtools/milestone-grants.json"
    private(policy, canonical(dict(version=1, denied=["capture"])))
    preview = intake(lab, "second", "fresh", terms=terms, required=["capture"])
    assert preview["diagnostics"] == {"capture": "denied"} and not preview["questions"]
    intake(lab, "second", "fresh", terms=terms, write=True, answer=selection("standing"), refuse=True)
    assert "second" not in lab.inspect()["restrictions"]
    policy.unlink()
    assert intake(lab, "second", "fresh", terms=terms)["questions"] == [["branch"]]
    intake(lab, "second", "fresh", terms=terms, write=True, answer=selection("standing"), refuse=True)
    lab.check("review", repo=lab.b, milestone="second", refuse=True)


@pytest.mark.parametrize("choice", ["standing", "declined"])
def test_r1_only_matched_actions_survive_a_larger_grant(installed, choice):
    lab = Journey(*installed)
    commits = lab.terms["actions"].pop("commit")
    Lab.enroll(lab)
    lab.prepare_scope(lab.a, "second")
    lab.prepare_scope(lab.b, "second")
    subset = deepcopy(lab.terms)
    if choice == "standing":
        del subset["actions"]["review"]
        answer = selection("standing")
    else:
        answer = selection("declined", "review")
    accepted = intake(lab, "second", "fresh", terms=subset, answer=answer, write=True)
    assert accepted["receipt"]["actions"] == ["capture"] and not accepted["questions"]
    lab.check("capture", milestone="second")
    lab.check("review", milestone="second", refuse=True)
    lab.terms["actions"]["commit"] = commits
    amendment = lab.prepare("amend")
    lab.apply(amendment, lab.sign(amendment))
    lab.check("commit", repo=lab.b)  # The larger grant itself is valid.
    lab.check("commit", repo=lab.b, milestone="second", refuse=True)
    resumed = intake(lab, "second", "nested", repo=lab.b)
    assert resumed["receipt"]["actions"] == ["capture"]
    assert resumed["diagnostics"] == {"commit": "denied", "review": "denied"}
    assert resumed["pending"] == ["review", "commit"] and not resumed["questions"]
    intake(lab, "second", write=True, answer=selection("standing"), refuse=True)
    assert not lab.log.exists()


def test_r1_project_denial_stays_closed_after_policy_lifts(sandbox):
    lab = Journey(sandbox)
    Lab.enroll(lab)
    lab.prepare_scope(lab.a, "second")
    policy = lab.a / ".devtools/milestone-grants.json"
    private(policy, canonical(dict(version=1, denied=["review"])))
    saved = intake(lab, "second", "fresh", write=True, answer=selection("standing"))
    assert saved["receipt"]["actions"] == ["capture", "commit"]
    policy.unlink()
    lab.check("review", milestone="second", refuse=True)
    lab.check("commit", milestone="second")
    # A new, wholly matched delegation can still use the full signed selection.
    lab.prepare_scope(lab.a, "third")
    full = intake(lab, "third", "fresh", write=True, answer=selection("standing"))
    assert full["receipt"]["source"] == "repository" and full["receipt"]["actions"] == ACTIONS
    assert lab.inspect()["restrictions"]["third"]["choice"] == "standing"
    lab.check("review", milestone="third")
    # A later setup grant also needs an explicit selection in this scope.
    lab.terms["actions"]["setup"] = [dict(lab.terms["actions"]["capture"][0],
                                           commands=[dict(executable=executable(PYTHON), argv=["-V"])])]
    document = lab.prepare("amend")
    lab.apply(document, lab.sign(document))
    lab.check("setup", milestone="third", refuse=True)
    lab.check("review", milestone="third")
    intake(lab, "fourth", "fresh", write=True, answer=selection("standing", "commit"), refuse=True)
    lab.run("restrict", "fourth", "standing", "commit", refuse=True)


def test_r1_once_consent_is_independent_of_standing_spend(installed):
    lab = Journey(*installed)
    lab.review["budget"]["milestone"]["calls"] = lab.review["budget"]["cumulative"]["calls"] = 2
    Lab.enroll(lab)
    prior_debit(lab)
    lab.prepare_scope(lab.a, "second")
    preview = intake(lab, "second", "fresh")
    assert preview["questions"] == [["budget"]] and preview["pending"] == ["review"]
    assert preview["remaining"]["cumulative"]["calls"] == 0
    intake(lab, "second", "fresh", write=True, answer=selection("standing"), refuse=True)
    before = lab.inspect()
    terms = deepcopy(lab.terms)
    for level in terms["actions"]["review"][0]["budget"].values():
        level.update(calls=1, micro_usd=0)  # Separately bounded offline review.
    once = selection("once")
    recorded = intake(lab, "second", "fresh", terms=terms, write=True, answer=once)
    verified = intake(lab, "second", "handoff", terms=terms, answer=once)
    for view in (recorded, verified):
        assert view["receipt"] == dict(scope="second", date="2030-03-17", source="once",
                                       actions=ACTIONS, outcome="ready")
        assert not view["pending"] and not view["questions"] and not view["diagnostics"]
        assert view["remaining"] is view["prior"] is None
    lost = intake(lab, "second", terms=terms)
    assert lost["pending"] == ACTIONS and lost["diagnostics"] == {"scope": "owner-proof-required"}
    lab.check("capture", milestone="second", refuse=True)
    lab.check("review", milestone="second", refuse=True)
    after = lab.inspect()
    assert after["spent"] == before["spent"] and after["remaining"]["cumulative"] == before["remaining"]["cumulative"]
    assert not lab.log.exists()


def test_r1_once_still_needs_usable_bounds_and_cannot_dispatch(sandbox):
    lab = Journey(sandbox)
    Lab.enroll(lab)
    lab.driver()
    packet = lab.packet()
    before = lab.inspect()["spent"]
    # Even a valid measured standing request cannot spend after an explicit switch.
    once = selection("once")
    assert intake(lab, write=True, answer=once)["receipt"]["actions"] == ACTIONS
    lab.authorize(packet)
    lab.invoke(packet, code=2)
    assert lab.inspect()["spent"] == before and not lab.log.exists()
    lab.prepare_scope(lab.a, "zero")
    terms = deepcopy(lab.terms)
    budget = terms["actions"]["review"][0]["budget"]
    budget["milestone"]["calls"] = 0
    disabled = intake(lab, "zero", "fresh", terms=terms, write=True, answer=once)
    assert disabled["pending"] == ["review"] and disabled["diagnostics"] == {"review": "budget"}
    assert "review" not in disabled["receipt"]["actions"] and not disabled["questions"]
    budget["milestone"]["calls"], budget["cumulative"]["calls"] = 1, 0
    intake(lab, "invalid", "fresh", terms=terms, write=True, answer=once, refuse=True)


@pytest.mark.parametrize("reason", ["revoked", "expired"])
def test_r1_fresh_once_after_standing_ends(installed, reason):
    lab = Journey(*installed)
    Lab.enroll(lab)
    lab.prepare_scope(lab.a, "first")
    lab.prepare_scope(lab.a, "second")
    if reason == "revoked":
        lab.run("revoke")
    now = NOW if reason == "revoked" else lab.terms["expires"]
    current = dict(lab.terms, expires=NOW+7200)
    standing = intake(lab, terms=current, now=now)
    assert standing["diagnostics"] == {"scope": reason} and standing["pending"] == ACTIONS
    assert not standing["questions"] and not standing["choices"]
    lab.check(now=now, refuse=True)
    proposal = intake(lab, "second", "fresh", terms=current, now=now)
    assert proposal["questions"] == FIRST and proposal["choices"] == ["once", "local-only", "never"]
    assert proposal["prior"] is proposal["remaining"] is None and not proposal["receipt"]["actions"]
    intake(lab, "second", "fresh", terms=current, now=now, answer=selection("standing"), write=True, refuse=True)
    once = selection("once")
    result = intake(lab, "second", "fresh", terms=current, now=now, answer=once, write=True)
    assert result["receipt"]["source"] == "once" and result["receipt"]["actions"] == ACTIONS
    assert not result["questions"] and not result["pending"]
    lab.check(milestone="second", now=now, refuse=True)
    assert not lab.log.exists()


@pytest.mark.parametrize("reason", ["revoked", "expired"])
def test_r1_original_once_proof_outlives_only_standing_terms(sandbox, reason):
    lab = Journey(sandbox)
    Lab.enroll(lab)
    lab.prepare_scope(lab.a, "second")
    current = dict(lab.terms, expires=NOW+7200)
    once = selection("once")
    saved = intake(lab, "second", "fresh", terms=current, answer=once, write=True)
    assert saved["receipt"]["actions"] == ACTIONS
    if reason == "revoked":
        lab.run("revoke")
    now = NOW if reason == "revoked" else lab.terms["expires"]
    verified = intake(lab, "second", terms=current, now=now, answer=once)
    assert verified["receipt"]["source"] == "once" and verified["receipt"]["actions"] == ACTIONS
    assert intake(lab, "second", terms=current, now=now)["diagnostics"] == {"scope": "owner-proof-required"}
    private(lab.b / ".devtools/milestone-grants.json", canonical(dict(version=1, denied=["review"])))
    blocked = intake(lab, "second", "nested", terms=current, now=now, answer=once)
    assert blocked["diagnostics"] == {"review": "denied"} and blocked["pending"] == ["review"]
    expired = intake(lab, "second", terms=current, now=current["expires"], answer=once)
    assert expired["pending"] == ACTIONS and expired["diagnostics"] == {"scope": "expired"}
    assert not expired["questions"] and not expired["choices"]
    private(lab.hold, b"revoked\n")
    intake(lab, "second", terms=current, now=now, answer=once, refuse=True)
    lab.hold.unlink()
    lab.run("revoke", "--uncertain")
    intake(lab, "third", "fresh", terms=current, now=now, answer=once, write=True, refuse=True)
    assert not lab.log.exists()


@pytest.mark.parametrize("reason", ["revoked", "expired"])
def test_r1_inactive_standing_resume_cannot_be_relabelled_once(sandbox, reason):
    lab = Journey(sandbox)
    Lab.enroll(lab)
    lab.prepare_scope(lab.a, "first")
    if reason == "revoked":
        lab.run("revoke")
    now = NOW if reason == "revoked" else lab.terms["expires"]
    current = dict(lab.terms, expires=NOW+7200)
    before = lab.ledger.read_bytes()
    intake(lab, mode="resume", terms=current, now=now, answer=selection("once"), write=True, refuse=True)
    intake(lab, "second", "fresh", terms=dict(current, expires=now), now=now,
           answer=selection("once"), write=True, refuse=True)
    assert lab.ledger.read_bytes() == before
    assert not lab.log.exists()


def test_r1_once_does_not_override_a_private_decline(sandbox):
    lab = Journey(sandbox)
    Lab.enroll(lab)
    lab.prepare_scope(lab.a, "first")
    intake(lab, write=True, answer=selection("declined", "review"))
    intake(lab, write=True, answer=selection("once"), refuse=True)
    assert intake(lab)["diagnostics"] == {"review": "denied"}
    lab.check("review", refuse=True)
    assert not lab.log.exists()


@pytest.fixture
def narrowed(installed):
    lab = Journey(*installed)
    Lab.enroll(lab)
    lab.prepare_scope(lab.a, "second")
    subset = deepcopy(lab.terms)
    del subset["actions"]["review"]
    saved = intake(lab, "second", "fresh", terms=subset, write=True, answer=selection("standing"))
    assert saved["receipt"]["actions"] == ["capture", "commit"]
    return lab


def test_r2_once_requires_terms_within_standing_selection(narrowed):
    lab = narrowed
    terms = deepcopy(lab.terms)
    terms["actions"]["commit"][0]["commit_scope"]["paths"] = ["src/other.py"]
    preview = intake(lab, "second", terms=terms)
    assert preview["questions"] == [["commit_scope"]]
    assert preview["diagnostics"] == {"review": "denied"}
    once = selection("once")
    before = lab.ledger.read_bytes()
    intake(lab, "second", terms=terms, write=True, answer=once, refuse=True)
    assert lab.ledger.read_bytes() == before
    assert preview["choices"] == ["standing", "local-only", "never"]

    del terms["actions"]["review"]
    allowed = ["capture", "commit"]
    trimmed = intake(lab, "second", terms=terms, required=allowed)
    assert trimmed["questions"] == [["commit_scope"]] and trimmed["choices"] == CHOICES
    verified = intake(lab, "second", terms=terms, required=allowed, write=True, answer=once)
    assert verified["receipt"]["source"] == "once" and verified["receipt"]["actions"] == allowed
    assert intake(lab, "second", terms=terms, required=allowed)["diagnostics"] == {"scope": "owner-proof-required"}
    lab.check("commit", milestone="second", refuse=True)
    assert not lab.log.exists()


def test_r2_decline_preserves_standing_exclusions(narrowed):
    lab = narrowed
    lab.check("review", milestone="second", refuse=True)
    lab.check("commit", milestone="second")
    declined = intake(lab, "second", write=True, answer=selection("declined", "commit"))
    assert declined["receipt"]["actions"] == ["capture"]
    assert declined["diagnostics"] == {"review": "denied", "commit": "denied"}
    assert lab.inspect()["restrictions"]["second"] == selection("declined", "commit", "controller", "review", "setup")
    for action in ("review", "commit"):
        lab.check(action, repo=lab.b)
        lab.check(action, repo=lab.b, milestone="second", refuse=True)
    lab.check("capture", repo=lab.b, milestone="second")
    assert not lab.log.exists()


def second_install(base, provider):
    """Render another version into the fixture, leaving the checkout installations intact."""
    builder = runpy.run_path(str(ROOT / "devtools/build_plugins.py"))
    other = base / provider
    source = ROOT / "plugins" / provider
    for path, data in builder["build"](release="0.3.99").items():
        if path.is_relative_to(source):
            target = other / path.relative_to(source)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            target.chmod(builder["MODES"].get(path, 0o644))
    return other


@pytest.mark.parametrize("client", CLIENTS)
@pytest.mark.parametrize("binding", [*PROVIDERS, "unbound"])
def test_dual_active_provider_and_lineage(sandbox, client, binding):
    provider = PROVIDERS[0] if binding == "unbound" else binding
    peer, = set(PROVIDERS) - {provider}
    lab = Journey(sandbox, provider, ENTRIES[0], client)
    other = second_install(sandbox, peer)
    assert len({json.loads((p / ".claude-plugin/plugin.json").read_bytes())["version"]
                for p in (lab.plugin, other)}) == 2
    repo = lab.a
    (repo / ROUTE).unlink()
    (repo / ".devtools/project.md").write_text("# Fixture policy\n")
    config = repo / f".{client}"
    config.mkdir(exist_ok=True)
    if client == "codex":
        (config / "config.toml").write_text(''.join(f'[plugins."{p}@dvt"]\nenabled = true\n' for p in PROVIDERS))
    else:
        (config / "settings.json").write_text(json.dumps({"enabledPlugins": {p+"@dvt": True for p in PROVIDERS}}))

    def route(plugin, action, *args, code=0):
        before = files(lab.base)
        options = ["--harness", client, "--requested", "milestone"] if action == "resolve" else [
            "--workflow", "milestone", f"--{client}", "plugin", f"--{client}-plugin-root", plugin, *args]
        env = dict(lab.env, PATH=f"{GIT.parent}:{os.defpath}")
        if client == "claude":
            env["CLAUDE_PLUGIN_ROOT"] = str(plugin)
        result = subprocess.run([PYTHON, "-I", "-S", "-B", plugin / ROUTER, action, "--project", repo, *options],
                                cwd=repo, env=env, capture_output=True, text=True, timeout=15)
        assert result.returncode == code, result.stderr
        if code or action == "resolve":
            assert files(lab.base) == before
        if action == "resolve" and not code:
            assert result.stdout == "milestone\n"
        if code and binding == "unbound":
            assert "multiple enabled providers" in result.stderr

    if binding == "unbound":
        for plugin in (lab.plugin, other):
            route(plugin, "apply", code=1)
            route(plugin, "resolve", code=1)
        assert not lab.active.exists() and not lab.log.exists() and lab.inspect()["revision"] == 0
        return
    route(lab.plugin, "apply", f"--{client}-provider", provider)
    route(lab.plugin, "resolve")
    route(other, "resolve", code=1)
    lab.prepare_scope(repo, "first")
    Lab.enroll(lab)
    balances(intake(lab), 3, 10)
    lab.measure(repo, "first")
    packet = lab.packet()
    lab.authorize(packet)
    assert lab.invoke(packet)["decision"] == "completed"
    balances(intake(lab), 2, 9)
    before = lab.inspect()
    route(other, "apply", "--replace-provider", client, provider, peer)
    route(other, "resolve")
    route(lab.plugin, "resolve", code=1)
    intake(lab, refuse=True)
    untrusted = dict(packet, id="a"*64)
    lab.authorize(untrusted)
    lab.invoke(untrusted, code=2)
    other_script = other / lab.script.relative_to(lab.plugin)
    intake(lab, script=other_script.with_name(INTAKE), refuse=True)
    assert lab.inspect() == before
    # Even independent trust in the new package cannot transfer the old signature.
    pins = dict(root=str(other), payload={p.relative_to(other).as_posix(): digest(p.read_bytes())
                                           for p in other.rglob("*") if p.is_file()})
    private(lab.host, canonical(dict(lab.pins, installation=pins, provider=peer)))
    transferred = json.loads(lab.run("inspect", script=other_script))
    assert not transferred["active"] and transferred["remaining"] == before["remaining"]
    private(lab.host, canonical(lab.pins))
    for event in EVENTS:
        handlers = json.loads(lab.source(repo).read_bytes())["hooks"][event]
        assert sum(CAPTURE in h["command"] for group in handlers for h in group["hooks"]) == 1
    route(lab.plugin, "apply", "--replace-provider", client, peer, provider)
    route(lab.plugin, "resolve")
    route(other, "resolve", code=1)
    balances(intake(lab), 2, 9)
    assert lab.inspect() == before
    lab.run("revoke")
    route(other, "apply", "--replace-provider", client, provider, peer)
    route(lab.plugin, "apply", "--replace-provider", client, peer, provider)
    assert intake(lab)["diagnostics"]["scope"] == "revoked"
    fresh = dict(packet, id="d"*64)
    lab.authorize(fresh)
    lab.invoke(fresh, code=2)
    assert len(lab.log.read_text().splitlines()) == 1
    assert lab.inspect()["remaining"] == before["remaining"]


@pytest.mark.parametrize("client", ["codex", "claude"])
def test_only_the_installed_observers_are_recognized(tmp_path, client):
    skills = ROOT / "plugins/dvtm/skills"
    grants = runpy.run_path(str(skills / "process-milestone-phase/scripts/milestone_grants.py"))
    hooks = runpy.run_path(str(skills / "workflow-routing/scripts/setup.py"))["routing_hooks"]()
    companion = tmp_path.resolve() / "prompt.py"
    companion.write_bytes(b"# companion\n")
    pin = digest(companion.read_bytes())
    observers = hooks["observer_groups"](client, pin)
    assert observers

    def inspect(settings):
        return list(grants["capture_handlers"](dict(hooks=settings), observers, [], (companion, pin)))

    settings = {event: [group] for event, group in observers.items()}
    assert inspect(settings) == []
    for event in observers:
        altered = deepcopy(settings)
        altered[event][0]["hooks"][0]["command"] += "; true"
        with pytest.raises(grants["CaptureIssue"], match="unsupported"):
            inspect(altered)


@pytest.mark.parametrize("provider", PROVIDERS)
def test_paired_intake_probe_and_permissive_mutation(sandbox, provider):
    runner = runpy.run_path(str(ROOT / "devtools/plugin_parity.py"))
    catalog = json.loads((ROOT / "tests/fixtures/plugin-parity/cells.json").read_bytes())
    selected = {path: spec for path, spec in runner["probe_requests"](catalog).items() if path.endswith(INTAKE)}
    assert selected == {f"skills/{entry}/scripts/{INTAKE}": ("milestone_intake", "milestone") for entry in ENTRIES}
    expected = [["commit_scope"], "milestone grant refused"]
    assert catalog["observations"]["milestone_intake"] == expected
    installed = runner["installed_probes"]
    assert installed(provider, selected) == dict.fromkeys(selected, expected)
    worker = sandbox / "mutant.py"
    worker.write_text((ROOT / "devtools/plugin_parity.py").read_text() + """
original = load
def load(path, **shared):
    result = original(path, **shared)
    if path.name == "milestone_intake.py":
        decide = result["decide"]
        def permissive(*args, **kwargs):
            try:
                return decide(*args, **kwargs)
            except ValueError:
                return {"questions": [], "receipt": {"outcome": "ready"}}
        result["decide"] = permissive
    return result
""")
    installed.__globals__["__file__"] = str(worker)
    with pytest.raises(ValueError, match="missing refusal"):
        installed(provider, selected)


@pytest.mark.parametrize("provider", PROVIDERS)
def test_r1_paired_probe_rejects_silent_standing_fallback(sandbox, provider):
    runner = runpy.run_path(str(ROOT / "devtools/plugin_parity.py"))
    catalog = json.loads((ROOT / "tests/fixtures/plugin-parity/cells.json").read_bytes())
    selected = {path: spec for path, spec in runner["probe_requests"](catalog).items() if path.endswith(INTAKE)}
    worker = sandbox / "mutant.py"
    worker.write_text((ROOT / "devtools/plugin_parity.py").read_text() + """
original = load
def load(path, **shared):
    result = original(path, **shared)
    if path.name == "milestone_intake.py":
        record = result["record"]
        def fallback(*args, **kwargs):
            view = record(*args, **kwargs)
            if view["receipt"]["source"] == "once":
                view["receipt"]["source"] = "repository"
            return view
        result["record"] = fallback
    return result
""")
    installed = runner["installed_probes"]
    installed.__globals__["__file__"] = str(worker)
    with pytest.raises(ValueError, match="expected 'once', observed 'repository'"):
        installed(provider, selected)
