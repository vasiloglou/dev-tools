---
milestone: agent-quality
station: "milestone close"
skill: process-milestone (dvt-milestone)
scope: close
date: 2026-11-29
gates:
  - command: "uv run --no-project --with pytest python -m pytest tests -q"
    exit: 0
    output: "712 passed, 3 skipped in 311.86s (0:05:11)"
  - command: "python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base d878631 --pending /private/tmp/agent-quality-close.msg"
    exit: 0
    output: "check: 18 commit(s) checked after d878631, 0 refused"
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base d878631 --strict"
    exit: 0
    output: "changed against d878631 (d878631): 141 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)"
  - command: "python3 /private/tmp/agent-quality-close-audit.py"
    exit: 0
    output: "007-phase-6.md at 2e02cdff: 30/30 evidence digests match; record c983ff5d9e60e5a572b4114107a570db7621a6daab9da20186194cae7cc51a77"
  - command: "python3 /private/tmp/agent-quality-phase6-audit.py"
    exit: 0
    output: "Replayed saved patch in a separate scratch checkout. Task tests exited 0."
  - command: "Delegated close ruling under process-milestone agent-quality auto=true"
    exit: "n/a -- ruling"
    output: "Accepted locally with the residuals and owner-controlled delivery actions in this record."
evidence:
  - path: .planning/milestones/agent-quality/001-plan.md
    sha256: ee87ab310aa83619c1336aaef46da7b3e684943fddce876372317dd99a51c77e
  - path: .planning/milestones/agent-quality/002-phase-1.md
    sha256: fc672318c39e77878212fe282c78bd98ca990ce31ce5e18043996d696a169b6e
  - path: .planning/milestones/agent-quality/003-phase-2.md
    sha256: 210cb38f003e05fbfa238b4e889fc6955b385081ad257acbc31a0d92fb3bd8b1
  - path: .planning/milestones/agent-quality/004-phase-3.md
    sha256: 277a64a8c9ceadc52e839c0ffb31646f10510783d15b8e2f7427c3feef94e263
  - path: .planning/milestones/agent-quality/005-phase-4.md
    sha256: 19b87878c1463ecf6d490ebc3ec72a5cb806d65b21ca61eb04d9d5c75e6d8fa0
  - path: .planning/milestones/agent-quality/006-phase-5.md
    sha256: 92fff4914c05a3f14ed09a735918724184d31fb698c8b5413f02346be5fc0204
  - path: .planning/milestones/agent-quality/007-phase-6.md
    sha256: c983ff5d9e60e5a572b4114107a570db7621a6daab9da20186194cae7cc51a77
  - path: .planning/milestones/agent-quality/README.md
    sha256: 1b45a88f3448518f5c2a4f50058c42a4e67002d29a8c9ffb7c0ae9ff97de2cd6
  - path: .planning/milestones/agent-quality/notes/agent-quality-plan.md
    sha256: 522d8fb3cee92c593ee71660f6f522b6b85ac5279ed589f9f7df37172918c8ff
  - path: .planning/milestones/agent-quality/notes/close-sweep.md
    sha256: dee523cf8fe034b9fdb4c7fbaeba57c780fb3ab60457cf2830772421f02e0993
  - path: .planning/milestones/agent-quality/notes/close-review-status.md
    sha256: 29643b2581fbddb792c562862c538ec7a8974c2806e67cdda5a896926616bf9b
  - path: .planning/milestones/agent-quality/notes/phase-6-trial.md
    sha256: b50f02df799fd20a01aa8a7b2d90690938cca51ca285ac70c0e0328c6dd4ecc4
  - path: .planning/milestones/agent-quality/notes/phase-5-prove.md
    sha256: 00d042752e60ba444c8c972fe18c391c635092028d57329d8712a5cd7372409c
  - path: .planning/milestones/agent-quality/notes/reviews/close-r1/BRIEF.md
    sha256: 70ff1eea737251ba6566683637064d94abf292db62860453fb55305cd4de3c0f
  - path: .planning/milestones/agent-quality/notes/reviews/close-r1/brief.json
    sha256: f65fafdef6b348f17305dc4c5534ca51f5868dd051eadac7fa4c5c67341d147c
  - path: .planning/milestones/agent-quality/notes/reviews/close-r1/review.md
    sha256: b6466e942ab5fea757115d332bb516635eff2cdc8d67161e4ff0e5b31a96c83c
  - path: .planning/milestones/agent-quality/notes/reviews/close-r1/run.json
    sha256: a771f75b61fcc72a7c9d5acbfd53db17c0892ed2b482ebc50a9cb9215d37714f
  - path: .planning/milestones/agent-quality/notes/reviews/close-r1/FINDINGS.md
    sha256: eb3af7219fa769f55c9da3768be529928735ba2006daad9f9fc48466f2c66bcc
---

# Claim

The six phases of agent-quality are locally accepted under the delegated close ruling of 2026-11-29. Each phase record identifies its measured gates and reviewed revisions.

## Independent review and delegated ruling

Claude Opus returned CHANGES_REQUESTED after checking all 16 named files, rerunning the 103 focused tests and reproducing the full repository result of 712 passed and 3 skipped. Its original inputs are preserved at 7ec2b62. All five findings were reproduced. Commit 5bfa9aa corrected the scope of the Gemini proof, the provenance of the live Qwen runner, the record of spending authority, the disposition of Q3–Q6 and the status of plan PR #57. Four findings concerned completeness and one concerned evidence retention. The convergence rule ended the review after one round. The final review status exited 1, listing 13 files at their reviewed digests and three changed documents. The [independent opinion](notes/reviews/close-r1/review.md) and [findings ledger](notes/reviews/close-r1/FINDINGS.md) identify the scope and repairs.

Under the delegated close ruling, accept the six completed phases locally with two residuals. C6 is partial for Gemini’s published invocation. Its measured phase 5 invocation produced a working edit before timing out. A future proof of the published invocation requires separate owner authorization. For C7, the single authorized paid Qwen trial tested the runner whose digest appears in record 007. Its exact launch source was not retained. An offline replay tested the final committed runner and reproduced the patch and all three exit codes. The two paid-run authorizations appear verbatim in the [milestone README](README.md).

The plan gate approved SHA-256 663be9fa21b4c797795626be86ebdff620415338ea89b6240e8b9a2a7ea1e20e. The final amended plan has SHA-256 522d8fb3cee92c593ee71660f6f522b6b85ac5279ed589f9f7df37172918c8ff. It preserves the original plan as its prefix. The full repository gate recorded below was measured on product commit a7c8895 with CI-pinned GND and independently reproduced during close. Subsequent changes concern milestone records and notes only.

## Phase records

- [001-plan.md](001-plan.md)
- [002-phase-1.md](002-phase-1.md)
- [003-phase-2.md](003-phase-2.md)
- [004-phase-3.md](004-phase-3.md)
- [005-phase-4.md](005-phase-4.md)
- [006-phase-5.md](006-phase-5.md)
- [007-phase-6.md](007-phase-6.md)

Local acceptance is evaluated against plan criteria C1–C10. The plan gate pinned 663be9fa21b4c797795626be86ebdff620415338ea89b6240e8b9a2a7ea1e20e. The six numbered records bind their own approved inputs, evidence and gates. Each historical checksum is evaluated at the commit adding its record, so a later phase can extend a file without invalidating the earlier observation.

| Criterion | Measured evidence and boundary |
|---|---|
| C1–C2 | Record 002, its four delivery layouts, failing trailer/history corpus, stamped pending message, history gate and blame output. Attribution is a commit declaration. Component grouping uses the current map. |
| C3 | Record 003, Git diff/blame fixtures, the live history report and documented first-parent convention. Repair counts and removed-line charges measure distinct events. |
| C4 | Record 004, the disposable real version table, then an answer and a fresh silent check. No owner preference or installed software was changed. |
| C5 | Record 005, primary/task join and refused-round corpus, concurrent writers and the measured report. Missing scope and task data are explicit. |
| C6 | Record 006 and notes/phase-5-prove.md. Four of five CLI invocations completed and both gates exited 0 in all five trees. C6 is partial for Gemini. Its measured auto-edit command timed out (124) and the existing published Gemini command uses different flags. The owner retains the decision on a separately funded proof of that exact command before listing it as proven. |
| C7 | Record 007 and notes/phase-6-trial.md. One authorized qwen/qwen4-max round, one patch, both gates 0, identical pre-import primary state, followed by separate import. The live runner is identified by digest only. The final committed runner reproduced the same patch and gate exits in offline replay. |
| C8 | Final full repository, build, index, changed and attribution gates in the phase and close records. CI parity is required before a push. The six topic branches are local; the owner has authorized local commits. |
| C9 | Coders, phase and milestone guides, README and sync examples. Captures for historical attribution, versions, rounds, pool selection and the real trial are labelled. Both generated plugins carry 0.1.15. |
| C10 | The independent close opinion, findings ledger and numbered close record complete this criterion. |


## Open-questions sweep

| Question | Ruling or destination |
|---|---|
| Q1. Charge an addition-only repair to a function's coder? | Resolved under the delegated phase 2 gate by P2.4 and record 003. Count the repair for its author and charge zero removed lines. |
| Q2. Split mixed lines after squash? | Under the delegated attribution gates, retain the joint identity represented by the surviving commit's trailers. The source identities of individual lines cannot be reconstructed from that commit. |
| Q3. Trial an entire milestone phase? | Delegated close ruling: retire from this milestone. Reconsider at the plan gate of a milestone that proposes a whole-phase brief and comparable phase bases. |
| Q4. Measure reviewer quality? | Delegated close ruling: retire from this milestone. Reopen at a reviewer-metrics plan gate if a proposal defines an independent quality outcome. Existing ledgers record reproduction and disposition. |
| Q5. Discover each provider's newest model automatically? | Delegated close ruling: retain the configured-model contract in record 004. Reopen in a coders version-discovery spec if the owner selects a provider catalog and its refresh policy. |
| Q6. Compare provider tokens and costs? | Delegated close ruling: retain elapsed seconds as the cross-vendor measure. Reopen at a provider-cost measurement plan gate once comparable billing units and an authoritative source are chosen. |
| Q7. Is reread-answers closed? | Its README in this milestone's checkout explicitly says no and identifies the outstanding close review, sweep and record. Its owner retains that independent decision. |
| Q8. Who owns lines replaced by a merge repair? | Resolved at the delegated phase 2 gate. Charge the first-parent owner on paths changed by conflict resolution. A different parent order may produce a different attribution. |

## Phase findings carried to close

- Record 002. Git merge takes the prepared message via -F. The fixture and implementation retire the proposed merge-trailer spelling. The released review helper's Claude prompt delimiter is deferred to the review-helper maintainer; this milestone retained the failed invocation and subsequent successful subscription review evidence.
- Records 002–003. Historical identities can be unknown, old attribution can be inferred and an unnamed CLI default is a single group for the tool. A merge resolution uses first-parent ownership. Accepted as documented measurement limits.
- Record 004. Partial tool availability and registry timeouts can leave version cells unknown. A bare repository uses its own shared stamp location. Accepted under the cadence protocol.
- Record 005. Scope JSON provides the added-line count even on refusal. A supervisor takeover is a measured primary round. Checking task trailers in the attribution range also catches completely missing primary ledgers. These clarifications supersede the preliminary workflow wording.
- Record 006. The owner chose qwen4-max and glm-5.2 for the live roster. Kimi prompt mode used the default without interactive flags. Gemini's correct edit and timeout are separate outcomes. The migration rules cover duplicate and malformed model selectors.
- Record 007. A private detached Git working tree has its own refs and index. The public result carries only transcript digests; raw logs are retained privately in the common Git directory and can be archived with phase evidence between tasks. Trials are scoped working directories, not OS permission sandboxes. A crashed reservation consumes its slot to prevent unintended spending. An uncatchable stop can leave temporary files. A test now runs in a copy, infrastructure errors remain distinct from scope refusals, and the success denominator excludes unmeasured legacy runs. The saved live patch replayed on the repaired runner with the same outputs.

## Owner-controlled actions

No push, PR update, merge or release tag was performed for the implementation. [Plan PR #57](https://github.com/vasiloglou/dev-tools/pull/57) was open at close on the phase 1 branch. D16's stacked delivery remains available on the six local topic branches. Before any authorized push the project requires a fresh fetch and devtools/ci_local.sh on the exact branch head. Any release publication and merge remain owner actions.

## Boundary

The live result covers one brief on this host. The independent opinion covers the bytes listed in its brief. Publication, pre-push CI and merges remain owner actions.

## Refuted premises

The dated amendment to the plan identifies each phase record, the premise it changed and the final disposition. The evidence table above binds the plan and those records.

## Refactoring review

Records 002 through 007 describe the refactors executed or why none were needed. The pool owns configuration, the scope gate owns path and line checks, and the standalone attribution script calls the other scripts through their CLI interfaces. Deferred product proposals and the review-helper delimiter repair have named destinations in the sweep.

## Gate output

```text
$ uv run --no-project --with pytest python -m pytest tests -q
712 passed, 3 skipped in 311.86s (0:05:11)
exit 0
```

```text
$ python3 plugins/dvt-milestone/skills/coders/scripts/coders_tool.py check --base d878631 --pending /private/tmp/agent-quality-close.msg
check: 18 commit(s) checked after d878631, 0 refused
exit 0
```

```text
$ python3 devtools/build_plugins.py --check

exit 0
```

```text
$ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict

exit 0
```

```text
$ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base d878631 --strict
reread: subsystem.release (entry not edited): its members changed: plugins.build
changed against d878631 (d878631): 141 file(s) differ; 0 to fix, 0 warning(s), 1 to reread, 1 of them subsystem(s)
exit 0
```

```text
$ python3 /private/tmp/agent-quality-close-audit.py
001-plan.md at c7ca6290: 8/8 evidence digests match; record ee87ab310aa83619c1336aaef46da7b3e684943fddce876372317dd99a51c77e
002-phase-1.md at c2f6fc2e: 57/57 evidence digests match; record fc672318c39e77878212fe282c78bd98ca990ce31ce5e18043996d696a169b6e
003-phase-2.md at 43a691d2: 29/29 evidence digests match; record 210cb38f003e05fbfa238b4e889fc6955b385081ad257acbc31a0d92fb3bd8b1
004-phase-3.md at 46a68352: 39/39 evidence digests match; record 277a64a8c9ceadc52e839c0ffb31646f10510783d15b8e2f7427c3feef94e263
005-phase-4.md at a30a23d4: 30/30 evidence digests match; record 19b87878c1463ecf6d490ebc3ec72a5cb806d65b21ca61eb04d9d5c75e6d8fa0
006-phase-5.md at 0a818f2f: 29/29 evidence digests match; record 92fff4914c05a3f14ed09a735918724184d31fb698c8b5413f02346be5fc0204
007-phase-6.md at 2e02cdff: 30/30 evidence digests match; record c983ff5d9e60e5a572b4114107a570db7621a6daab9da20186194cae7cc51a77
exit 0
```

```text
$ python3 /private/tmp/agent-quality-phase6-audit.py
Before and after maps are identical; protected files: 4
Verified patch: 75eed59e2099c46dcf3e94b5773d74124d264edab99257fa64ac1681d096a7a3
Verified transcript: 5e54ca9e83e8d2b37dea3bc5ff218725b8566812c5272e0a590aaddc7cb6ad60
Replayed saved patch in a separate scratch checkout. Task tests exited 0.
exit 0
```

```text
$ Delegated close ruling under process-milestone agent-quality auto=true
Accepted locally with the residuals and owner-controlled delivery actions in this record.
exit n/a -- ruling
```
