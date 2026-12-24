"""Installed action boundaries. All credentials, observations, transports and repositories are fixtures."""
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
import json
import os
from pathlib import Path
import runpy
import shlex
import subprocess
import sys
from types import SimpleNamespace

import pytest

from test_capture_upgrade import CAPTURE, FLAGS, PYTHON, add_pair
from test_milestone_grants import (
    CANARY, ENTRIES, GIT, HARNESS, KEYGEN, Lab, NOW, PROVIDERS, ROOT,
    canonical, digest, executable, private, sandbox,
)
from test_usage_capture import fixture_driver


LOCAL = "local_review.py"
MODEL = "Qwen3.6-35B-A3B-4bit"
ANSWER = b"No findings.\nVERDICT: APPROVE\n"
MESSAGE = "Record fixture\n\nCoded-By: codex/fixture\n"
# Patch only system qualification in the isolated child. The fake sandbox
# counts actual launches and reads stdin. No Python model or client can run.
CHILD = HARNESS.split('if args[0] in ("check", "restrict"):')[0] + r'''
import io
original = runpy.run_path
base = Path(home).parent
def load(path, *a, **kw):
    result = original(path, *a, **kw)
    if Path(path).name == "local_review.py" and fault != "real":
        result["verify_runtime"].__globals__["system_sandbox"] = lambda: base / "sandbox"
    if Path(path).name == "milestone_grants.py" and fault in ("before", "drift"):
        transaction = result["Transaction"]
        save = transaction.save
        def interrupt(tx):
            save(tx)
            if fault == "before":
                os._exit(93)
            Path(json.loads(data)["repo"], ".devtools/milestone-grants.json").write_text(
                '{"version":1,"denied":["review","commit"]}')
        transaction.save = interrupt
    return result
runpy.run_path = load
grants = load(script)
def audit(event, args):
    if event in ("os.system", "socket.connect") or (
        event == "subprocess.Popen" and str(args[0]) not in sys.argv[-4:]):
        os._exit(94)
sys.addaudithook(audit)
store = grants["GrantStore"]()
session = sys.stdin.buffer.read(32)
data = sys.stdin.buffer.read()
try:
    if args[0] == "check":
        req = json.loads(data)
        result = store.check(repo=Path(req["repo"]), client=req["client"],
                             milestone=req["milestone"], action=req["action"])
    elif args[0] == "account":
        with grants["locked"]() as tx:
            req = json.loads(data)
            tx.reserve(req, tx.proof(), req["inputs"]["cost"])
        result = "reserved"
    else:
        if args[0] == "entry":
            result = store.observe_entry(data, session=session)
        elif args[0] == "review":
            helper = load(Path(script).with_name("review_tool.py"))
            with io.BytesIO() as response:
                result = helper["run_automatic"](data, session=session, response=response)
                if fault != "real" and response.getvalue() != (base / "answer").read_bytes():
                    os._exit(95)
        else:
            result = store.dispatch(data, session=session)
    print(json.dumps(result))
except ValueError as error:
    print(error, file=sys.stderr)
    sys.exit(2)
'''


class Actions(Lab):
    def __init__(self, base, provider="dvtm", entry=ENTRIES[0], client="codex", *, budget=None, runtime=None):
        super().__init__(base, provider, entry, client)
        self.helper = self.script.with_name("review_tool.py")
        self.secret = os.urandom(32)
        self.active = self.state / "active-actions.json"
        self.fake = self.base / "sandbox"
        self.log = self.base / "effects"
        self.traces = self.home / "traces"
        self.traces.mkdir(mode=0o700)
        self.journal = self.home / "journal"
        private(self.journal, canonical(dict(version=1, runs=[], worktrees={})))
        row, = self.terms["actions"]["capture"]
        row["source"]["executable"] = executable(PYTHON)
        row["data"]["private_paths"] = [str(self.journal), str(self.traces)]
        self.hooks = self.main / ".codex/hooks.json" if client == "codex" else self.a / ".claude/settings.local.json"
        self.hooks.parent.mkdir()
        command = shlex.join([str(PYTHON), *FLAGS, str(self.plugin / CAPTURE), "hook", "--harness", client,
                              "--journal", str(self.journal), "--trace-root", str(self.traces)])
        private(self.hooks, canonical(add_pair({}, command)))
        self.config = self.state / "local-review.json"
        if runtime is None:
            self.fake.write_text(f"""#!/bin/sh
set -eu
test "$HOME" = "$PWD"
test "$HF_HUB_OFFLINE$TRANSFORMERS_OFFLINE$HF_HUB_DISABLE_TELEMETRY" = 111
test -z "${{TEST_SECRET-}}"
printf '%s\\n' "$*" >> {shlex.quote(str(self.log))}
cat > {shlex.quote(str(self.base / 'input'))}
cat {shlex.quote(str(self.base / 'answer'))}
""")
            self.fake.chmod(0o700)
            (self.base / "answer").write_bytes(ANSWER)
            pins = {}
            for key, file in (("runtime", "bin/python3.12"), ("model", "config.json")):
                root = self.base / key
                target = root / file
                target.parent.mkdir(parents=True)
                target.write_bytes(b"fixture")
                target.chmod(0o500)
                target.parent.chmod(0o500)
                root.chmod(0o500)
                pins[key] = dict(path=str(root), sha256=digest(canonical({file: digest(b"fixture")})))
            runtime = dict(version=1, uid=os.getuid(), sandbox=executable(self.fake),
                           python=executable(self.base / "runtime/bin/python3.12"), **pins)
        self.runtime = runtime
        private(self.config, canonical(runtime))
        review, = self.terms["actions"]["review"]
        review.update(reviewer=dict(route="mlx-local", recipient=f"uid:{os.getuid()}",
                                    model=MODEL + "@" + digest(canonical(runtime)), effort="fixed", subjects=["plan"]),
                      data=dict(read=["packet"], send=[], private_paths=[], retention_days=0))
        if budget:
            review["budget"] = budget
        self.review = review
        self.enroll()
        self.drivers = {}

    def request(self, repo, action, row, inputs, milestone="first"):
        return dict(version=1, action=action, repo=str(repo), client=self.client, milestone=milestone,
                    id=os.urandom(32).hex(), authority=digest(self.secret), approved=deepcopy(row),
                    inputs=inputs, driver=self.drivers[repo])

    def authorize(self, *requests, **changes):
        ledger = json.loads(self.ledger.read_bytes())
        proof = dict(version=1, uid=os.getuid(), parent=os.getpid(), client=self.client,
                     milestone=requests[0]["milestone"], issued_at=NOW, expires=NOW+120,
                     lineage=ledger["lineage"], generation=ledger["generation"],
                     session_sha256=digest(self.secret), requests=[digest(canonical(r)) for r in requests])
        private(self.active, canonical(proof | changes))

    def invoke(self, req, *, mode=None, fault="-", now=NOW, secret=None, code=0):
        action = mode or req["action"]
        done = subprocess.run([PYTHON, "-I", "-S", "-B", "-c", CHILD, self.home, str(now), fault,
                               self.script, action, PYTHON, GIT, KEYGEN, self.runtime["sandbox"]["path"]],
                              input=(secret or self.secret) + canonical(req), capture_output=True,
                              env=dict(self.env, TEST_SECRET=CANARY), cwd=self.base, timeout=600)
        if code is None:
            return done
        assert done.returncode == code, (done.stdout, done.stderr)
        if code == 2:
            assert (done.stdout, done.stderr) == (b"", b"milestone grant refused\n")
        elif code == 0:
            assert not done.stderr
            return json.loads(done.stdout)

    def driver(self, repo=None, milestone="first", *, observe=True, complete=True):
        repo = repo or self.a
        scope = dict(repo=str(repo), client=self.client, milestone=milestone)
        sources = dict(project=[str(self.hooks)], user=[], managed=[], plugin=[], parent=[], other=[])
        view = dict(version=1, request=scope, complete=True, quiescent=True, sources=sources,
                    controllers=[], unrelated=[])
        private(self.state / ("capture-" + digest(canonical(scope)) + ".json"), canonical(view))
        evidence = fixture_driver(SimpleNamespace(plugin=self.plugin, root=repo), milestone, harness=self.client)
        state = json.loads(self.journal.read_bytes())
        added = json.loads(Path(evidence["journal"]).read_bytes())
        state["worktrees"].update(added["worktrees"])
        row, = added["runs"]
        self.env["DVT_CURRENT_TURN"] = "fixture-turn"
        row.update(turn=digest((self.client + ":fixture-turn").encode()), id=os.urandom(32).hex(), status="open", observations=[], measurement="pending")
        state["runs"].append(row)
        self.drivers[repo] = dict(phase="phase-1", session=evidence["session"], entry=row["id"])
        private(self.journal, canonical(state))
        if observe:
            req = self.request(repo, "capture", self.terms["actions"]["capture"][0], {}, milestone)
            self.authorize(req)
            assert self.invoke(req, mode="entry") == {"action": "capture", "decision": "observed"}
        if complete:
            observed = json.loads(Path(evidence["journal"]).read_bytes())["runs"][0]
            row.update(status="completed", measurement="observed", observations=observed["observations"])
            private(self.journal, canonical(state))

    def packet(self, repo=None, milestone="first", folder="reviews/plan-r1"):
        repo = repo or self.a
        out = repo / folder
        (repo / "item.py").write_text("def add(a, b): return a - b\n")
        subprocess.run([PYTHON, "-I", "-S", "-B", self.helper, "brief", folder, "--subject", "plan",
                        "--question", "Check the addition. Return a final verdict.", "--file", "item.py"],
                       cwd=repo, env=self.env, check=True, capture_output=True)
        tool = runpy.run_path(str(self.helper))
        packet = tool["bound_packet"](repo, out, json.loads((out / "brief.json").read_bytes()))
        inputs = dict(folder=folder, subject="plan", brief_sha256=digest((out / "BRIEF.md").read_bytes()),
                      inventory_sha256=digest((out / "brief.json").read_bytes()), packet_sha256=digest(packet.encode()),
                      settings_sha256=digest(canonical(tool["DEFAULT_SETTINGS"])))
        return self.request(repo, "review", self.review, inputs, milestone)

    def staged(self, hook="exit 0", message=MESSAGE, *, local_hooks=False):
        self.git(self.a, "config", "user.name", "Fixture")
        self.git(self.a, "config", "user.email", "fixture@example.invalid")
        directory = self.main / ".git/hooks"
        if local_hooks:
            self.git(self.a, "config", "core.hooksPath", ".githooks")
            directory = self.a / ".githooks"
        directory.mkdir(exist_ok=True)
        check = directory / "pre-commit"
        check.write_text(f"#!/bin/sh\necho ran >> {shlex.quote(str(self.log))}\n{hook}\n")
        check.chmod(0o700)
        (self.a / "src").mkdir()
        (self.a / "src/item.py").write_text("item = 1\n")
        self.git(self.a, "add", "src/item.py")
        inputs = dict(parent=self.git(self.a, "rev-parse", "HEAD"), tree=self.git(self.a, "write-tree"),
                      message=message, hooks={"pre-commit": executable(check)},
                      config_sha256=digest((self.main / ".git/config").read_bytes()))
        req = self.request(self.a, "commit", self.terms["actions"]["commit"][0], inputs)
        self.authorize(req)
        return req


@pytest.mark.parametrize("provider,entry,client", [(p, e, c) for p in PROVIDERS
                         for e, c in zip(ENTRIES, ("codex", "claude"))])
def test_local_only_installed_and_replay(sandbox, provider, entry, client):
    lab = Actions(sandbox, provider, entry, client)
    lab.driver()
    req = lab.packet()
    lab.authorize(req)
    assert lab.invoke(req) == dict(action="review", decision="completed")
    lab.invoke(req, code=2)
    assert len(lab.log.read_text().splitlines()) == 1
    assert "(version 1)(allow default)(deny network*)" in lab.log.read_text()
    assert " -I -B -m mlx_lm generate --model " in lab.log.read_text()
    assert " --prompt - --max-tokens 1024 --temp 0 " in lab.log.read_text()
    assert ' --chat-template-config {"enable_thinking":false} --verbose false' in lab.log.read_text()
    assert b"return a - b" in (lab.base / "input").read_bytes()
    assert CANARY.encode() not in (lab.base / "input").read_bytes()
    assert not list(lab.state.glob("*.review"))
    assert sorted(p.name for p in (lab.a / req["inputs"]["folder"]).iterdir()) == [
        "BRIEF.md", "FINDINGS.md", "brief.json"]
    assert lab.inspect()["remaining"]["milestones"]["first"] == dict(calls=2, micro_usd=700)


def test_authority_is_external_bound_and_short_lived(sandbox):
    lab = Actions(sandbox)
    lab.driver()
    req = lab.packet()
    lab.invoke(req, code=2)
    for override in [dict(parent=1), dict(uid=os.getuid()+1), dict(generation=2), dict(client="claude"),
                     dict(milestone="new"), dict(expires=NOW), dict(lineage="1"*64), dict(extra=True)]:
        lab.authorize(req, **override)
        lab.invoke(req, code=2)
    lab.authorize(req)
    lab.invoke(req, now=NOW+120, code=2)
    lab.invoke(req, secret=os.urandom(32), code=2)
    lab.invoke(dict(req, id="2"*64), code=2)
    lab.run("restrict", "second", "standing")
    lab.invoke(dict(req, milestone="second"), code=2)
    lab.run("restrict", "first", "declined", "review")
    lab.invoke(req, code=2)
    assert not lab.log.exists() and lab.inspect()["spent"]["cumulative"]["calls"] == 0


def test_closed_scope_and_no_paid_or_background_fallback(sandbox):
    lab = Actions(sandbox)
    lab.driver()
    req = lab.packet()
    other = deepcopy(lab.review)
    other["reviewer"]["route"] = "claude"
    other["data"]["send"] = ["packet"]
    lab.terms["actions"]["review"].append(other)
    doc = lab.prepare("amend")
    lab.apply(doc, lab.sign(doc))
    for change in (dict(action="controller"), dict(action="unknown"), dict(approved=other),
                   dict(approved=dict(lab.review, data=other["data"])), dict(extra=True),
                   dict(approved=dict(lab.review, reviewer=dict(lab.review["reviewer"], recipient="uid:123456"))),
                   *(dict(inputs=req["inputs"] | {k: v}) for k, v in
                     (("subject", "phase"), ("packet_sha256", "0"*64), ("background", True),
                      ("argv", ["claude"]), ("folder", "../secret")))):
        bad = req | change
        lab.authorize(bad)
        lab.invoke(bad, code=2)
    lab.authorize(req)
    private(lab.a / ".devtools/review_tool.settings.json", canonical(dict(panel_policy="required")))
    lab.invoke(req, code=2)
    assert not lab.log.exists()


@pytest.mark.parametrize("problem", ["entry", "completion", "duplicate", "policy", "expiry", "revoke", "install",
                                     "model", "runtime", "sandbox", "config", "packet", "brief", "settings", "drift"])
def test_refuse_before_transport(sandbox, problem):
    lab = Actions(sandbox)
    lab.driver(observe=problem != "entry", complete=problem != "completion")
    req = lab.packet()
    lab.authorize(req)
    if problem == "duplicate":
        original = json.loads(lab.hooks.read_bytes())
        original["hooks"]["Stop"] *= 2
        private(lab.hooks, canonical(original))
    elif problem == "policy":
        private(lab.b / ".devtools/milestone-grants.json", canonical(dict(version=1, denied=["review"])))
    elif problem == "revoke":
        lab.run("revoke")
    elif problem in ("model", "runtime"):
        target = lab.base / ("model/config.json" if problem == "model" else "runtime/bin/python3.12")
        target.chmod(0o600)
        target.write_bytes(b"replaced")
        target.chmod(0o500)
    elif problem == "sandbox":
        lab.fake.write_bytes(b"#!/bin/sh\nexit 0\n")
    elif problem == "config":
        private(lab.config, canonical(dict(lab.runtime, endpoint="remote")))
    elif problem == "install":
        lab.script.with_name(LOCAL).write_bytes(b"raise RuntimeError()")
    elif problem == "packet":
        (lab.a / "item.py").write_bytes(b"changed")
    elif problem == "brief":
        (lab.a / req["inputs"]["folder"] / "BRIEF.md").write_bytes(b"moved")
    elif problem == "settings":
        private(lab.a / ".devtools/review_tool.settings.json", canonical(dict(timeout_minutes=1)))
    lab.invoke(req, code=2, fault=problem, now=NOW+3600 if problem == "expiry" else NOW)
    assert not lab.log.exists()
    if problem != "install":
        assert lab.inspect()["spent"]["cumulative"]["calls"] == int(problem == "drift")


@pytest.mark.parametrize("provider", PROVIDERS[:1])
def test_local_verdict_preserves_line_endings_and_requires_one_marker(provider):
    adapter = ROOT / "plugins" / provider / "skills" / ENTRIES[0] / "scripts" / LOCAL
    verdict = runpy.run_path(str(adapter))["verdict"]
    for raw in (ANSWER, b"VERDICT: APPROVE", b"No findings.\r\nVERDICT: APPROVE\r\n",
                b"F1. Wrong sum.\r\nVERDICT: CHANGES_REQUESTED\r\n"):
        assert verdict(raw).encode() == raw
    for raw in (b"Check VERDICT: handling.\r\nVERDICT: CHANGES_REQUESTED\r\n",
                b"VERDICT: APPROVE\r", b"VERDICT: APPROVE\r\n\r\n"):
        with pytest.raises(ValueError, match="local review refused"):
            verdict(raw)


@pytest.mark.parametrize("answer", [b"", b"VERDICT: APPROVE\nmore", b"**VERDICT: APPROVE**",
                                    b"VERDICT: APPROVE\nVERDICT: CHANGES_REQUESTED", b"x"*65537 + ANSWER, b"\xff"])
def test_bad_output_is_charged_once(sandbox, answer):
    lab = Actions(sandbox)
    lab.driver()
    req = lab.packet()
    lab.authorize(req)
    (lab.base / "answer").write_bytes(answer)
    lab.invoke(req, code=2)
    lab.invoke(req, code=2)
    assert len(lab.log.read_text().splitlines()) == 1
    assert not (lab.state / (req["id"] + ".review")).exists()
    assert lab.inspect()["spent"]["cumulative"] == dict(calls=1, micro_usd=0)


def test_interrupted_after_debit_no_reissue_or_single_store_restore(sandbox):
    lab = Actions(sandbox)
    lab.driver()
    req = lab.packet()
    lab.authorize(req)
    before = {p: p.read_bytes() for p in (lab.head, lab.ledger)}
    lab.invoke(req, fault="before", code=93)
    lab.invoke(req, code=2)
    assert lab.inspect()["spent"]["milestones"]["first"] == dict(calls=1, micro_usd=0)
    for path, old in before.items():
        current = path.read_bytes()
        private(path, old)
        lab.invoke(req, code=2)
        private(path, current)
    doc = lab.prepare("amend")
    lab.apply(doc, lab.sign(doc))
    lab.authorize(req)
    lab.invoke(req, code=2)
    assert not lab.log.exists()


@pytest.mark.parametrize("provider", PROVIDERS[:1])
def test_zero_balance_resume_requires_verified_local_review(sandbox, provider):
    lab = Actions(sandbox, provider, budget=dict.fromkeys(("milestone", "cumulative"), dict(calls=1, micro_usd=0)))
    scope = dict(repo=str(lab.a), client=lab.client, milestone="first", action="review")
    before = lab.inspect()
    assert lab.invoke(scope, mode="check") == lab.terms
    assert lab.inspect() == before and not lab.log.exists()
    # Route text alone cannot qualify an unverified runtime, or another alternative.
    private(lab.config, canonical(dict(lab.runtime, endpoint="remote")))
    lab.invoke(scope, mode="check", code=2)
    private(lab.config, canonical(lab.runtime))
    other = deepcopy(lab.review)
    other["reviewer"]["route"] = "fixture"
    lab.terms["actions"]["review"].append(other)
    lab.terms["actions"]["controller"] = [dict(lab.terms["actions"]["capture"][0],
        budget=lab.review["budget"], commands=[dict(executable=executable(lab.producer), argv=["observe"])])]
    doc = lab.prepare("amend")
    lab.apply(doc, lab.sign(doc))
    lab.invoke(scope, mode="check", code=2)
    lab.invoke(dict(scope, action="controller"), mode="check", code=2)
    assert not lab.log.exists()


def test_last_free_call_across_worktrees(sandbox):
    lab = Actions(sandbox, budget=dict.fromkeys(("milestone", "cumulative"), dict(calls=1, micro_usd=0)))
    lab.driver(lab.a)
    lab.driver(lab.b)
    requests = [lab.packet(repo) for repo in (lab.a, lab.b)]
    lab.authorize(*requests)
    with ThreadPoolExecutor(max_workers=2) as pool:
        done = list(pool.map(lambda r: lab.invoke(r, code=None), requests))
    assert sorted(r.returncode for r in done) == [0, 2], [r.stderr for r in done]
    assert len(lab.log.read_text().splitlines()) == 1
    assert lab.inspect()["remaining"]["cumulative"] == dict(calls=0, micro_usd=0)
    lab.invoke(requests[0], mode="check", code=2)


def test_integer_accounting_exact_over_and_both_levels(sandbox):
    lab = Actions(sandbox, budget=dict(milestone=dict(calls=2, micro_usd=5), cumulative=dict(calls=3, micro_usd=7)))
    lab.drivers[lab.a] = {}
    lab.run("restrict", "second", "standing")
    for milestone, cost, code in [("first", None, 2), ("first", True, 2), ("first", -1, 2), ("first", 6, 2),
                                  ("first", 5, 0), ("first", 1, 2), ("first", 0, 0), ("first", 0, 2),
                                  ("second", 3, 2), ("second", 2, 0), ("second", 0, 2)]:
        req = lab.request(lab.a, "review", lab.review, {"cost": cost}, milestone)
        lab.invoke(req, mode="account", code=code)
        if cost == 5:
            assert lab.invoke(req, mode="check") == lab.terms
        if cost == 0:
            lab.invoke(req, mode="check", code=2)
    assert lab.inspect()["remaining"] == dict(cumulative=dict(calls=0, micro_usd=0),
        milestones=dict(first=dict(calls=0, micro_usd=0), second=dict(calls=1, micro_usd=3)))
    lab.terms["actions"]["review"][0]["budget"] = dict.fromkeys(("milestone", "cumulative"),
                                                              dict(calls=10, micro_usd=5))
    doc = lab.prepare("amend")
    lab.apply(doc, lab.sign(doc))
    lab.invoke(lab.request(lab.a, "review", lab.review, {"cost": 0}, "second"), mode="account", code=2)
    second = lab.request(lab.a, "review", lab.review, {}, "second")
    lab.invoke(second, mode="check", code=2)
    # After raising the cumulative ceiling to exactly the spend, only the first
    # milestone has an overrun. Both have calls left under the amended terms.
    lab.review["budget"] = dict(milestone=dict(calls=10, micro_usd=4), cumulative=dict(calls=10, micro_usd=7))
    doc = lab.prepare("amend")
    lab.apply(doc, lab.sign(doc))
    lab.invoke(dict(second, milestone="first"), mode="check", code=2)
    assert lab.invoke(second, mode="check") == lab.terms


@pytest.mark.parametrize("provider,entry", list(zip(PROVIDERS, ENTRIES)))
@pytest.mark.parametrize("local_hooks", [False, True])
def test_exact_commit_with_hooks_and_no_replay(sandbox, provider, entry, local_hooks):
    lab = Actions(sandbox, provider, entry)
    lab.driver()
    req = lab.staged(local_hooks=local_hooks)
    if local_hooks:
        effective = lab.git(lab.a, "rev-parse", "--path-format=absolute", "--git-path", "hooks")
        assert Path(effective) == lab.a / ".githooks"
    assert lab.invoke(req) == dict(action="commit", decision="completed")
    lab.invoke(req, code=2)
    assert lab.log.read_text() == "ran\n"
    assert lab.git(lab.a, "rev-parse", "HEAD^") == req["inputs"]["parent"]
    assert lab.git(lab.a, "rev-parse", "HEAD^{tree}") == req["inputs"]["tree"]
    assert lab.git(lab.a, "log", "-1", "--format=%B") == MESSAGE.strip()
    assert not lab.git(lab.a, "remote")
    assert lab.inspect()["spent"]["cumulative"] == dict(calls=0, micro_usd=0)


@pytest.mark.parametrize("problem", ["tree", "extra", "branch", "parent", "detached", "operation", "policy",
                                     "attribution", "hook", "failed", "drift", "message"])
def test_commit_drift(sandbox, problem):
    lab = Actions(sandbox)
    lab.driver()
    req = lab.staged("exit 1" if problem == "failed" else "exit 0",
                     "Missing credit\n" if problem == "attribution" else MESSAGE)
    if problem == "branch":
        lab.git(lab.a, "switch", "-qc", "future")
    elif problem == "detached":
        lab.git(lab.a, "switch", "-q", "--detach")
    elif problem == "parent":
        lab.git(lab.a, "commit", "-qm", "prior", "--allow-empty", "--only")
        lab.log.unlink()
    elif problem in ("extra", "tree"):
        path = "unexpected" if problem == "extra" else "src/item.py"
        (lab.a / path).write_text("other")
        lab.git(lab.a, "add", path)
        if problem == "extra":
            req["inputs"]["tree"] = lab.git(lab.a, "write-tree")
            lab.authorize(req)
    elif problem == "operation":
        req["approved"]["commit_scope"]["operation"] = "push"
        lab.authorize(req)
    elif problem == "policy":
        private(lab.a / ".devtools/milestone-grants.json", canonical(dict(version=1, denied=["commit"])))
    elif problem == "hook":
        Path(req["inputs"]["hooks"]["pre-commit"]["path"]).unlink()
    elif problem == "message":
        req["inputs"]["message"] = "other\n" + MESSAGE
    tip = lab.git(lab.a, "rev-parse", "HEAD")
    lab.invoke(req, fault=problem, code=2)
    assert lab.git(lab.a, "rev-parse", "HEAD") == tip
    assert lab.log.exists() == (problem == "failed")
    assert not lab.git(lab.a, "remote")


def test_watcher_cannot_reconstruct_dispatch_from_checkout(sandbox):
    lab = Actions(sandbox)
    lab.drivers[lab.a] = {}
    req = lab.packet()
    out = lab.a / req["inputs"]["folder"]
    for reviewer in ("mlx-local", "claude"):
        record = dict(reviewer=reviewer, state="starting", argv=[str(lab.fake)], timeout_minutes=1,
                      stdout="review.md", brief_sha256=req["inputs"]["brief_sha256"])
        if reviewer == "claude":
            record["automatic"] = True
        private(out / "run.json", canonical(record))
        result = subprocess.run([PYTHON, "-I", "-S", "-B", lab.helper, "_watch", out],
                                cwd=lab.a, env=lab.env, capture_output=True, input=b"")
        assert result.returncode == 2 and not lab.log.exists()
        assert CANARY.encode() not in result.stderr


@pytest.mark.parametrize("provider", PROVIDERS[:1])
@pytest.mark.parametrize("mutation,diagnostic", [
    ("lambda raw: raw.decode()", "missing refusal"),
    (r"lambda raw: verdict(raw).replace('\r\n', '\n')", "expected"),
])
def test_paired_probe_rejects_permissive_verdict(sandbox, provider, mutation, diagnostic):
    """Keep both installations identical. The installed verdict checks must catch both edits."""
    runner = runpy.run_path(str(ROOT / "devtools/plugin_parity.py"))
    probes = runner["probe_requests"](json.loads((ROOT / "tests/fixtures/plugin-parity/cells.json").read_bytes()))
    local = {key: value for key, value in probes.items() if value[0] == "local_review"}
    assert len(local) == 2
    worker = sandbox / "probe.py"
    worker.write_text((ROOT / "devtools/plugin_parity.py").read_text() + """
original = load
def load(path, **shared):
    namespace = original(path, **shared)
    if path.name == "local_review.py":
        verdict = namespace["verdict"]
        namespace["verdict"] = """ + mutation + """
    return namespace
""")
    installed = runner["installed_probes"]
    installed.__globals__["__file__"] = str(worker)
    with pytest.raises(ValueError, match=diagnostic):
        installed(provider, local)


def test_real_adapter_refuses_unqualified_sandbox(sandbox):
    lab = Actions(sandbox)
    lab.driver()
    req = lab.packet()
    lab.authorize(req)
    lab.invoke(req, fault="real", code=2)
    assert not lab.log.exists()
    assert not lab.inspect()["spent"]["cumulative"]["calls"]


def test_commit_reports_unexpected_effect_without_retry(sandbox):
    lab = Actions(sandbox)
    lab.driver()
    req = lab.staged('echo "changed" > src/item.py\ngit add src/item.py')
    assert lab.invoke(req) == dict(action="commit", decision="uncertain")
    lab.invoke(req, code=2)
    assert lab.log.read_text() == "ran\n"


def test_durable_local_action_across_milestones(sandbox):
    budget = dict(milestone=dict(calls=1, micro_usd=0), cumulative=dict(calls=2, micro_usd=0))
    lab = Actions(sandbox, budget=budget)
    lab.driver()
    req = lab.packet()
    lab.authorize(req)
    assert lab.invoke(req)["decision"] == "completed"
    lab.run("restrict", "second", "standing")
    lab.driver(milestone="second")
    second = lab.packet(milestone="second", folder="reviews/plan-r2")
    duplicate = dict(second, id=req["id"])
    lab.authorize(duplicate, second)
    lab.invoke(duplicate, code=2)
    assert lab.invoke(second)["decision"] == "completed"
    assert lab.inspect()["remaining"]["cumulative"] == dict(calls=0, micro_usd=0)


def test_private_reply_not_retained_by_zero_day_route(sandbox):
    lab = Actions(sandbox)
    lab.driver()
    request = lab.packet()
    lab.authorize(request)
    assert lab.invoke(request) == dict(action="review", decision="completed")
    assert not list(lab.state.glob("*.review"))
    assert ANSWER not in lab.ledger.read_bytes()
    assert CANARY.encode() not in (lab.base / "input").read_bytes()


def test_direct_watcher_refuses_even_a_reconstructed_legacy_digest(sandbox):
    lab = Actions(sandbox)
    lab.drivers[lab.a] = {}
    req = lab.packet()
    out = lab.a / req["inputs"]["folder"]
    tool = runpy.run_path(str(lab.helper))
    settings = tool["DEFAULT_SETTINGS"]
    argv, stdout = tool["command"]("claude", settings)
    record = dict(state="starting", reviewer="claude", argv=argv, stdout=stdout, model="opus",
                  effort="", timeout_minutes=60, brief_sha256=req["inputs"]["brief_sha256"], started="fixture")
    private(out / "run.json", canonical(record))
    reconstructed = tool["_launch_digest"](lab.a, out, record, None, settings)
    fake = lab.base / "claude"
    fake.write_text(f"#!/bin/sh\necho launch > {shlex.quote(str(lab.log))}\n")
    fake.chmod(0o700)
    (lab.base / "git").symlink_to(GIT)
    done = subprocess.run([PYTHON, "-I", "-S", "-B", lab.helper, "_watch", out],
                          cwd=lab.a, input=reconstructed, capture_output=True, env=dict(lab.env, PATH=str(lab.base)))
    assert done.returncode == 2 and not lab.log.exists()
