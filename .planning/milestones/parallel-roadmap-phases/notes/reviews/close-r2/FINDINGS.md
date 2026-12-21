# Final close review

The independent reviewer approved the local claim. These rows retain follow-up ownership. The supplemental checks are recorded below. The product and reviewed packet are unchanged.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Key | Criterion | Reproducer | Owner | Target | Artifact | Evidence | Impact |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | No unstarted join in the reviewed trace | yes | completeness | deferred | — | On two resumes the unstarted join waited for proof. Five tickets, no 17.6 launch and no change to the integration ref. | unstarted-join | dispatch | Hold 17.6 before launch, change 17.2 proof and resume twice | dev-tools maintainer | Retain this case in the next restart fixture update | .planning/milestones/parallel-roadmap-phases/evidence/close/probes/test_close.py.txt@e3c39e808ca60c73e5f89e7a5db2721ca8fb0dbb9db38782113e4d388226b080 | .planning/milestones/parallel-roadmap-phases/evidence/close/probes/events.json@2acdbf0d3dacbd57f8b1834e19a378a32cdd95ca452675c0590c74d2d27d41f5 | none |
| F2 | Real host decision and catalog proof | yes | completeness | deferred | — | The fixture checks reservation and refusal. Require real decision conflict detection, requirements reconciliation and catalog regeneration before live use. | host-conflict | dispatch | Check shared reservations and return an explicit negative host replay | dev-tools maintainer | Before live supervisor qualification | tests/test_process_roadmap.py@55cf8e99a84ecb7b7035f592c17c4b4f909512b3dece96225e8261a4bbf7fc6c | .planning/milestones/parallel-roadmap-phases/evidence/close/probes/README.md@03b63f86a8ea21e979820c068b4491463f36b2d8ac6704034aca78c389c2c629 | none |
| F3 | Parity comparison predates the current target | yes | completeness | deferred | — | Fresh parity against fd0f2b66 and the strict index both exited 0 on beast-3. No merged tree was tested. | current-parity | compatibility | Compare origin/main at fd0f2b66 with the Phase 2 gate target | dev-tools maintainer | Recheck generated scope and parity on the integrated branch before a PR | .planning/milestones/parallel-roadmap-phases/003-phase-2.md@a5ac37bdb074c1de484dc7b3d5101b0c89e3c2989ee03679aaf4aabfe1bd65cc | .planning/milestones/parallel-roadmap-phases/evidence/close/verification.json@c8055c815303006fd61ee01d27446f1b2e63a2aa1a227cd1d03df36deffc10e9 | none |

## Convergence

| Round | Seats | Per-seat counts | Self-inflicted / total | Blocking / total | Severity ceiling | Verdicts |
|---|---|---|---|---|---|---|
| close-r1 | Claude Code | 5 | 0 / 5 | 2 / 5 | blocking | CHANGES_REQUESTED |
| close-r2 | Claude Code | 3 | 0 / 3 | 0 / 3 | completeness | APPROVE |

The three concerns cover test scope, the host boundary and movement of main. None is a new product regression. No further round.

## Supplemental checks on beast-3

uv run --no-project --python 3.11 --with pytest python -m pytest -q ../close248.uTPaFJsF/test_boundary.py --tb=short exited 0. 2 passed in 74.37s (0:01:14). The two scenarios use disposable workers. The second checks that a host veto prevents publication with all three metadata paths reserved. It does not implement host reconciliation.

~~~python
import sys,json
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/"tests"))
from test_process_roadmap import story,numbered,numbered_integration,dispatch_api,NUMBERED,git

def test_join(numbered,dispatch_api):
 s=numbered()
 h=numbered_integration(s,dispatch_api,NUMBERED)
 z=NUMBERED[-1]
 s.host["gates"][z]="pending"
 first=h.execute()
 assert first[0]==0 and len(h.released)==5 and z not in h.accepted,first
 head=git(s.root,"rev-parse","integration")
 s.host["gates"][z]="clear"
 s.host["proofs"]["17.2"]=dict(h.accepted["17.2"]["proof"],report_sha256="0"*64)
 for _ in range(2):
    code,report=h.execute("resume")
    assert code==1 and "17.3 held stale completion" in report and "17.6 phase-1 wait proof" in report,report
    assert [t["phase"] for t in h.tickets]==list(NUMBERED[:5])
    assert git(s.root,"rev-parse","integration")==head
 Path(__file__).with_name("join.txt").write_text(report)

def test_decision(numbered,dispatch_api):
 s=numbered()
 h=numbered_integration(s,dispatch_api)
 h.binding("17.1")["catalog"]=["guide/catalog/COMPONENTS.md"]
 seen=[]
 def replay(t,parent,topic,merge):
    owner=dispatch_api.companions()[1].roadmap_book(s.root/".git")["owners"][s.project+"/"+t["slug"]]
    assert {".planning/DECISIONS.md",".planning/REQUIREMENTS.md","guide/catalog/COMPONENTS.md"}<=set(owner["paths"])
    seen.append(merge)
    return False
 h.verify_integration=replay
 code,report=h.execute()
 assert code==1 and len(seen)==1 and not h.released,report
 assert git(s.root,"rev-parse","integration")==s.head
~~~
