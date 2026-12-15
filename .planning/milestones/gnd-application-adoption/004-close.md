---
milestone: gnd-application-adoption
station: close
skill: dvtm:process-milestone
scope: close
date: 2026-12-15
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 6 --dist load --maxschedchunk 4 --tb=short --junitxml=../adoption-suite.xml"
    exit: 1
    output: "10 failed, 5886 passed, 4 skipped in 6943.38s (1:55:43)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py tests/test_workflow_routing_guard.py -q --tb=short --junitxml=../adoption-retry.xml"
    exit: 1
    output: "2 failed, 218 passed in 402.42s (0:06:42)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_guard.py::test_c3_stale_or_unknown tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan -q --tb=short --junitxml=../adoption-targeted.xml"
    exit: 1
    output: "1 failed, 17 passed in 54.89s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py tests/test_workflow_routing_guard.py -q --tb=short --junitxml=../adoption-aIsolated.xml"
    exit: 0
    output: "220 passed in 465.71s (0:07:45)"
  - command: "DVT_GND_REPLAY=required uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q"
    exit: 0
    output: "........................................................................ [ 32%]\n........................................................................ [ 65%]\n........................................................................ [ 98%]\n....                                                                     [100%]\n220 passed in 319.68s (0:05:19)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -q"
    exit: 0
    output: "bringing up nodes...\nbringing up nodes...\n\n........................................................................ [  9%]\n........................................................................ [ 19%]\n........................................................................ [ 28%]\n........................................................................ [ 38%]\n........................................................................ [ 47%]\n........................................................................ [ 57%]\n........................................................................ [ 67%]\n........................................................................ [ 76%]\n........................................................................ [ 86%]\n........................................................................ [ 95%]\n................................                                         [100%]\n752 passed in 1533.85s (0:25:33)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "(no output)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "(no output)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=e99857a4de62d4f7667b3aa20745fc516808a8e62e62ffa7dabac8c4172ecb23"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 4 --dist load --maxschedchunk 4 --tb=short --junitxml=../adoption-clean.xml"
    exit: 0
    output: "5896 passed, 4 skipped in 4330.81s (1:12:10)"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "coders_tool.py check --base origin/main"
    exit: 0
    output: "check: 10 commit(s) checked after origin/main, 0 refused"
  - command: "python3 <private>/audit.py .planning/milestones/gnd-application-adoption"
    exit: 0
    output: "001-plan.md cf581af66ceb6ddebc0a1a236ef104db2f304f43 7 digests verified\n002-phase-1.md 7994e6df2c72c63c2afb7d2791eac04363aa848c 44 digests verified\n003-phase-2.md 0dcb51a8b8c1bffe7ab05b517f63984dfb05a3b5 50 digests verified"
  - command: "review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/close-r1"
    exit: 0
    output: "reviewed: skills/gnd-existing-applications/SKILL.md (.planning/milestones/gnd-application-adoption/notes/reviews/close-r1)"
  - command: "review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/plan-r4 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3 .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2 .planning/milestones/gnd-application-adoption/notes/reviews/close-r1"
    exit: 0
    output: "reviewed: tests/test_sync.py (.planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1)"
  - command: "coders_tool.py check --base 0dcb51a8b8c1bffe7ab05b517f63984dfb05a3b5 --pending <private-message>"
    exit: 0
    output: "check: 0 commit(s) checked after 0dcb51a8b8c1bffe7ab05b517f63984dfb05a3b5, 0 refused"
  - command: "ruling: delegated (auto=true) approved .planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md sha256 e1c9253947aabd1cd0a7a2fbc74cb701cedb7d6c037580876d36594e0fa85cc7"
    exit: "n/a -- ruling"
    output: "# Delegated approval (auto=true) · 2026-12-15\n\nThe owner delegated the close of gnd-application-adoption in the execution instruction retained in [auto intake](auto-intake.md) on 2026-12-14. I approve the two completed phases and local close for first adoption and extension compatibility after checking the plan, immutable records, executable gates and answers in the [question sweep](close/verification.md).\n\n- Approved plan SHA-256 `e1c9253947aabd1cd0a7a2fbc74cb701cedb7d6c037580876d36594e0fa85cc7`\n- Close verification SHA-256 `87d179e0689e21a45a0211383c2c5df77ab736c243192a73ce4c0b15e3c3262b`\n- Independent Gemini review SHA-256 `77059f2c1f3f87456aa3f86128b3f1626949f895b5fd0ed6379691f2b67f7d00`\n\nThe owner selected Gemini through Antigravity at high effort. The budget was two substantive rounds per artifact. Gemini approved the close evidence in one round with no findings. No open blocker or question remains within the approved scope. The decision covers offline results at the recorded pin. It grants no authority to push, open a pull request, merge to main, tag or publish."
evidence:
  - path: .planning/milestones/gnd-application-adoption/001-plan.md
    sha256: 6e7d33155e03aba681d786c5474f4d0f5044dfb355ab48bdb3a1e0a3a16a13ed
  - path: .planning/milestones/gnd-application-adoption/002-phase-1.md
    sha256: e0decdf874b42b4c97e2170cfe0b5efb6575e7712650334f0d9498fef921ea98
  - path: .planning/milestones/gnd-application-adoption/003-phase-2.md
    sha256: f10e2d5d08ab89ea8197ac3c325f80218b34d9cc1a008aa8ac9475524735b8b0
  - path: .planning/milestones/gnd-application-adoption/README.md
    sha256: d21f558bca0f24fb060c55cbf90ab8d21ef4ba6f5a692c88d5ae5eb4fe4a8b22
  - path: .planning/milestones/gnd-application-adoption/notes/auto-intake.md
    sha256: dd6bc38c6e314400f5e8fd61c3633ca38df3858d0e9ac9b6be5524e06f6d409a
  - path: .planning/milestones/gnd-application-adoption/notes/close/verification.md
    sha256: 87d179e0689e21a45a0211383c2c5df77ab736c243192a73ce4c0b15e3c3262b
  - path: .planning/milestones/gnd-application-adoption/notes/close-ruling.md
    sha256: 2fc7cad2f0264bb53778d32eb1425ad53990c43552d3a1e50a611efb0b703e06
  - path: .planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md
    sha256: e1c9253947aabd1cd0a7a2fbc74cb701cedb7d6c037580876d36594e0fa85cc7
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/close-r1/BRIEF.md
    sha256: 285fc0e582e1a06331f373ee4de29da5cce781709eb42f93b20fceea2026c0a6
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/close-r1/FINDINGS.md
    sha256: 8d3c97d9de5cf7a74e29ee014100364f5b018a6371d0c50e9dd356f03b690b44
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/close-r1/brief.json
    sha256: 387eb6483785ea5830c3fc285615aabb95c5ce9786a0a2fa62e71c28d5fc83fb
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/close-r1/review.md
    sha256: 77059f2c1f3f87456aa3f86128b3f1626949f895b5fd0ed6379691f2b67f7d00
  - path: .planning/milestones/gnd-application-adoption/notes/reviews/close-r1/run.json
    sha256: f3bad69c411bd9d2558d6d780fdd31d340e530764a57c8c9aa05420e168d4262
---

# Claim

Both phases of gnd-application-adoption are complete locally. The [plan gate](001-plan.md) records the owner's approval. [Phase 1](002-phase-1.md) and [phase 2](003-phase-2.md) retain the observations, independent reviews and verified repairs. The application, delivery and full-suite runs used the phase 2 record revision `0dcb51a8b8c1bffe7ab05b517f63984dfb05a3b5`. See [verification](notes/close/verification.md) for execution settings, trial digests, case counts and any suite skips. All earlier numbered records are unchanged.

## Close review

Gemini reviewed the plan, records, question sweep, installed procedure and trial summary. Gemini approved the close evidence in one round with no findings. See the [findings ledger](notes/reviews/close-r1/FINDINGS.md). The [delegated ruling](notes/close-ruling.md) is distinct from that review and the command gates.

## Refactoring review

Both phase records describe the refactoring decisions. Close introduced no product code. None needed at close.

## Question sweep and refuted premises

**Which behavior moved into GND and which stayed in the host?** The original library had no model. [Phase 1](002-phase-1.md) verified the recovery claims and showed equivalent public behavior before changing policy. The original host validates input, dispatches, formats the result and supplies the independent summary. The model owns renewal eligibility and the renewal effect. Both input flags are available as native facts. There is no fallback decision. Changing the model changed the answer. With the model removed, renewal was unavailable and summary still worked. This resolves A1 and A2.

[Phase 2](003-phase-2.md) began from the clean, verified [two-parent integration](notes/phase-2/integration.md) and 184 executed baseline cases. The old operation and caller still work against the evolved model. The public caller now uses renew_available. Only a current reserved loan changes to denial. An overdue loan still yields the overdue message even if reserved and the verdict order is reversed. The real failed transition refuted the premise that its computed post-state must be empty. No denied call publishes the hypothetical renewal. Strict report rejection, contrary policy, missing model, changed request and both denial reasons have separate controls. This resolves A3.

**Can a second run recognize the adopted model without overwriting it?** Yes for both verified integrations. The [installed trials](notes/phase-2/trials.md) bind each installation to its own inputs and actual commands. A repeat checks the target on an isolated copy and reports extension applies without a writer call. The initial assumption that one exact tree identifies a working connection was refuted. The revised checks recognize the earlier equivalent integration and an unrelated file addition. They stop on partial or ambiguous adoption. A collision, missing baseline, unsupported ID, regression and target drift also produced zero writer calls. Eleven badge cases per plugin matched the extension evidence including the original new-app guard. This resolves A4.

**Review and prior questions.** Both predecessor revisions and all phase records were checked. The plan review follow-up on baseline failures, reservation sources, compatible references and drift is covered by phase 1 controls and the phase 2 preview and trials. Gemini approved both repaired phases. The first phase's truncated repair packet was retried with its repair diff in scope. The full delivery diff and separate repairs received independent review. No plan amendment or undisposed question remains.

**Limits.** No general migration guarantee is inferred from a pinned fixture. Untested models need their own conformance and public-call evidence. Protocol trials used local disposable copies and packaged procedures. No live client, live target, merge to main or publication is included.

**Full-suite environment.** The full invocation supplies worker and JUnit options directly to the top-level pytest command so that child processes can run their own selection checks. I supplied ripgrep 16.0.0 in the temporary test environment for the native routing cases. These controls do not alter the selected tests.

**Prior attempts and resource limits.** The first full run at this commit used six workers while another full suite ran on beast-3. Of 5,900 collected cases, ten failed. Six of the eight controller failures reported a deadline directly. Two workflow-routing guards also failed. All ten succeeded on the first serial rerun of both files. Two different routing cases failed during that rerun, then both succeeded while a third case failed on the narrower selection. A clean serial run in a separate temporary directory executed all 220 tests in both files with zero skips and zero failures. The report IDs match the first serial run exactly. No timeout, source, expectation or test selection was changed to get that result. Both files and the corresponding controller and routing code are unchanged from origin/main. The behavior is consistent with sensitivity to machine load. The exact cause of each guard refusal was not established. The full gate was then repeated at the same revision, with fewer workers and separate temporary storage. These 220 diagnostic cases are distinct from the 220 application cases.

## Gate output (verbatim)

    uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 6 --dist load --maxschedchunk 4 --tb=short --junitxml=../adoption-suite.xml
    10 failed, 5886 passed, 4 skipped in 6943.38s (1:55:43)
    exit 1

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py tests/test_workflow_routing_guard.py -q --tb=short --junitxml=../adoption-retry.xml
    2 failed, 218 passed in 402.42s (0:06:42)
    exit 1

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_guard.py::test_c3_stale_or_unknown tests/test_workflow_routing_guard.py::test_approval_survives_metadata_but_never_rebinds_a_changed_plan -q --tb=short --junitxml=../adoption-targeted.xml
    1 failed, 17 passed in 54.89s
    exit 1

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_controller.py tests/test_workflow_routing_guard.py -q --tb=short --junitxml=../adoption-aIsolated.xml
    220 passed in 465.71s (0:07:45)
    exit 0

    DVT_GND_REPLAY=required uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
    ........................................................................ [ 32%]
    ........................................................................ [ 65%]
    ........................................................................ [ 98%]
    ....                                                                     [100%]
    220 passed in 319.68s (0:05:19)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -q
    bringing up nodes...
    bringing up nodes...
    
    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 28%]
    ........................................................................ [ 38%]
    ........................................................................ [ 47%]
    ........................................................................ [ 57%]
    ........................................................................ [ 67%]
    ........................................................................ [ 76%]
    ........................................................................ [ 86%]
    ........................................................................ [ 95%]
    ................................                                         [100%]
    752 passed in 1533.85s (0:25:33)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    (no output)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    (no output)
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=e99857a4de62d4f7667b3aa20745fc516808a8e62e62ffa7dabac8c4172ecb23
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 4 --dist load --maxschedchunk 4 --tb=short --junitxml=../adoption-clean.xml
    5896 passed, 4 skipped in 4330.81s (1:12:10)
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    coders_tool.py check --base origin/main
    check: 10 commit(s) checked after origin/main, 0 refused
    exit 0

    python3 <private>/audit.py .planning/milestones/gnd-application-adoption
    001-plan.md cf581af66ceb6ddebc0a1a236ef104db2f304f43 7 digests verified
    002-phase-1.md 7994e6df2c72c63c2afb7d2791eac04363aa848c 44 digests verified
    003-phase-2.md 0dcb51a8b8c1bffe7ab05b517f63984dfb05a3b5 50 digests verified
    exit 0

    review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/close-r1
    reviewed: skills/gnd-existing-applications/SKILL.md (.planning/milestones/gnd-application-adoption/notes/reviews/close-r1)
    exit 0

    review_tool.py status .planning/milestones/gnd-application-adoption/notes/reviews/plan-r4 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3 .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r2 .planning/milestones/gnd-application-adoption/notes/reviews/close-r1
    reviewed: tests/test_sync.py (.planning/milestones/gnd-application-adoption/notes/reviews/phase-2-r1)
    exit 0

    coders_tool.py check --base 0dcb51a8b8c1bffe7ab05b517f63984dfb05a3b5 --pending <private-message>
    check: 0 commit(s) checked after 0dcb51a8b8c1bffe7ab05b517f63984dfb05a3b5, 0 refused
    exit 0

    ruling: delegated (auto=true) approved .planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md sha256 e1c9253947aabd1cd0a7a2fbc74cb701cedb7d6c037580876d36594e0fa85cc7
    # Delegated approval (auto=true) · 2026-12-15
    
    The owner delegated the close of gnd-application-adoption in the execution instruction retained in [auto intake](auto-intake.md) on 2026-12-14. I approve the two completed phases and local close for first adoption and extension compatibility after checking the plan, immutable records, executable gates and answers in the [question sweep](close/verification.md).
    
    - Approved plan SHA-256 `e1c9253947aabd1cd0a7a2fbc74cb701cedb7d6c037580876d36594e0fa85cc7`
    - Close verification SHA-256 `87d179e0689e21a45a0211383c2c5df77ab736c243192a73ce4c0b15e3c3262b`
    - Independent Gemini review SHA-256 `77059f2c1f3f87456aa3f86128b3f1626949f895b5fd0ed6379691f2b67f7d00`
    
    The owner selected Gemini through Antigravity at high effort. The budget was two substantive rounds per artifact. Gemini approved the close evidence in one round with no findings. No open blocker or question remains within the approved scope. The decision covers offline results at the recorded pin. It grants no authority to push, open a pull request, merge to main, tag or publish.
    exit n/a -- ruling

## Boundary -- what this result did NOT establish

One reviewer is one reviewer. Gemini reviewed evidence read-only. The supervisor ran the offline gates on beast-3. The private capture checks cover the designated implementation and repair turns. The full suite covers Python 3.11 on that machine. No hosted matrix, live agent session, production data change, external publication or merge to main was performed.

## Residuals

No outstanding acceptance item in the approved offline scope. The release and hosted checks remain subject to the owner's separate GitHub workflow.

## Open questions

None.
