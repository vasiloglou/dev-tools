# Findings ledger for phase-2-r1

Claude Code approved the revised branch at 787f2220020265074619205a31cf1705ec66d079. The original review is retained in [the original ledger](../../../evidence/phase-2/original-review/FINDINGS.md). Four focused probes on beast-3 confirmed the behaviors below. Those probes assert the observed limitations. Their exit 0 does not mean the limitations were repaired.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | External edit to a previously published product path | yes | hardening | deferred | — | Milestone close, writer refresh. A direct change to src/p1/out then an overlapping 17.2 scope reported wait refresh without a launch. Require verified replacement evidence before advancing any product pin. |
| F2 | Preparation returning no candidate holds shared paths | yes | hardening | deferred | — | Milestone close, host failure contract. Returning None for 17.1 kept both reservations. Define how a host proves a clean rejection before narrowing paths. A verified rejection already allows 17.2 to publish. |
| F3 | Stale saved observation reports a hold | yes | hardening | deferred | — | Milestone close, status and resume. A stale head at entry returned exit 1 for both. Distinguish read-only waits from unresolved effects on takeover. |
| F4 | A partial supplied through dynamic lookup fails status | yes | hardening | deferred | — | Milestone close, host compatibility. A proxy returning functools.partial for saved_run received exit 2. An explicit saved_run method or a delegated bound method works. |

## Convergence

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| Original branch | Claude Code | 11 | 0 / 11 | 3 / 11 | blocking | CHANGES_REQUESTED |
| Corrected branch | Claude Code | 4 | 3 / 4 | 0 / 4 | hardening | APPROVE |

F2, F3 and F4 concern the newly added candidate rejection, entry wait and proxy checks. F1 concerns the original exclusive writer refresh rule. Three of four concern repair code, exceeding the review stop threshold. No new blocker was introduced. The owner directed these items to the milestone close.

## Independent check inputs

The following script ran from the project root on beast-3 using the disposable test folder identified in the record.

~~~python
import sys,runpy,pytest
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/"tests"))
from test_process_roadmap import numbered, story, dispatch_api, numbered_supervisor, numbered_integration, NUMBERED, phase_save, git, write, commit, ENTRY

from functools import partial
def test_F1(numbered,dispatch_api):
 s=numbered()
 h=numbered_integration(s,dispatch_api)
 assert h.execute()[0]==0
 git(s.root,"merge","--ff-only","integration")
 git(s.root,"branch","-m","integration","integration-1")
 write(s.root,"src/p1/out","external change")
 s.host["scopes"]["17.2"]=["src/p1/"]
 phase_save(s,"other work")
 h=numbered_integration(s,dispatch_api,("17.2",))
 git(s.root,"branch","-m","integration","integration-2")
 h.run_grant().update(run_id="run-249",integration_ref="refs/heads/integration-2")
 h.binding("17.2").update(run_id="run-249")
 out=h.execute()
 assert out[0]==0 and "wait refresh src/p1/out" in out[1] and not h.tickets,out


def test_F2(numbered,dispatch_api):
 s=numbered()
 h=numbered_integration(s,dispatch_api,("17.1","17.2"))
 h.run_grant()["workers"]=2
 prepare=h.prepare_integration
 h.prepare_integration=lambda t,*args:None if t["phase"]=="17.1" else prepare(t,*args)
 out=h.execute()
 assert out[0]==1 and h.released==[] and not h.accepted,(out,h.released,list(h.accepted))

def test_F3(numbered,dispatch_api):
 s=numbered()
 h=numbered_supervisor(s,dispatch_api)
 h.phase_observation=lambda head:dict(s.host,head=s.project)
 assert h.execute("status")== (1,"held stale phase observation\n")
 assert h.execute("resume")== (1,"held stale phase observation\n")

def test_F4(numbered,dispatch_api):
 s=numbered()
 h=numbered_supervisor(s,dispatch_api)
 class Proxy:
    def __getattr__(self,k):return partial(getattr(h,k)) if k=="saved_run" else getattr(h,k)
 main=runpy.run_path(str(ENTRY))["main"]
 args=["--phases","17.1","status","--run-id","run-248","--harness","codex"]
 assert main(list(args),supervisor=h)==0
 assert main(list(args),supervisor=Proxy())==2,s.cap.readouterr()
~~~
