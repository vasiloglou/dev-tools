---
milestone: dependency-update-routing
station: "phase-3"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-3
date: 2026-12-11
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_routing.py tests/test_dependency_trial.py -q"
    exit: 0
    output: "187 passed in 10.50s"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: "changed against origin/main (fa7dc53): 117 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "$PLUGIN/skills/../bin/dvt-python $PLUGIN/skills/components/scripts/components_index.py changed --base c7cd5f9bd78c7ac36003601b0da7cdaaca4ade3d --strict"
    exit: 0
    output: "changed against c7cd5f9bd78c7ac36003601b0da7cdaaca4ade3d (c7cd5f9): 28 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "skip: phase branch checker not installed"
  - command: "$PLUGIN/skills/../bin/dvt-python $PLUGIN/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/dependency-update-routing/notes/phase-3/reach-start.json --output $GATES/reach.json --summary"
    exit: 0
    output: "enforced local: 0 obligations, 0 missing"
  - command: "git diff --cached --check -- . :(exclude)**/diff.patch"
    exit: 0
    output: ""
  - command: "coders_tool.py check --base c7cd5f9bd78c7ac36003601b0da7cdaaca4ade3d --pending <private-message>"
    exit: 0
    output: "check: 3 commit(s) checked after c7cd5f9bd78c7ac36003601b0da7cdaaca4ade3d, 0 refused"
slow_cadence:
  command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
  trigger: "milestone close record merged into main"
  reason: "Project policy selects focused controls here and the full suite in close CI."
evidence:
  - path: .planning/milestones/dependency-update-routing/notes/dependency-update-routing-plan.md
    sha256: 2d418cfed768d1f9607e1a0a1f91d71467529cc48e999fc178a1b0c252604a51
  - path: .planning/milestones/dependency-update-routing/notes/phase-3/admission.json
    sha256: 3f745d964b16edc4997a060ddc37d3be6ad070eeea18e4ccffa80cef16d8e44c
  - path: .planning/milestones/dependency-update-routing/notes/phase-3/baseline.md
    sha256: a36bdf9daaafa00906c589f3f88c8ba90dffdd32c098c3a071433cd599f40f63
  - path: .planning/milestones/dependency-update-routing/notes/phase-3/continuation.md
    sha256: bedae371bdf30c4049f16c9dfab0d8de0c2a880c71822eba2ad6afcbad3b58df
  - path: .planning/milestones/dependency-update-routing/notes/phase-3/coordination.md
    sha256: 8066893df534d76dbbabfff317ab1ba362547224e16e1afc702cf91598016da1
  - path: .planning/milestones/dependency-update-routing/notes/phase-3/freeze.md
    sha256: 343f24c8265c77d4d8f37d3e21126a07236fa520af2a9b2c5e42744d4509d81f
  - path: .planning/milestones/dependency-update-routing/notes/phase-3/gate.md
    sha256: 65354a8644070507a2bef885dac9121db89c81c8c2fa1be9022108cabbcf6b9e
  - path: .planning/milestones/dependency-update-routing/notes/phase-3/preflight.md
    sha256: ff3d676f024686dadbccda004e576184a4f03de6be9e1ff7e124e5c193b72b41
  - path: .planning/milestones/dependency-update-routing/notes/phase-3/reach-report.json
    sha256: 0c00c47474e92d26fa6e994f6b3e9bf936a06da9869a808cb866d827f02c33e7
  - path: .planning/milestones/dependency-update-routing/notes/phase-3/reach-start.json
    sha256: 0c92bfec45fedad1db0b09a4bc1baa931bbf827d8f0694536deb73bf3116f310
  - path: .planning/milestones/dependency-update-routing/notes/phase-3/readiness.json
    sha256: 69b2bbcb1a14c62d629a96fff4120c839d9a434d56f784bedfd47a9f3eecc7e2
  - path: .planning/milestones/dependency-update-routing/notes/phase-3-spec.md
    sha256: 901da8148769de98420c8572bfd61efdc42726f42cd34ef809ab620bbc0d51d2
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 80021c592c2bf901c7a5869cfcde9f7e31bd0d27bcf0be1c56fcf0e109eae8b5
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 0a4e1abef646bf913d9c99a8685177c28a0c58bcc9595913beb92db7cc61207e
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-3-r1/brief.json
    sha256: 45798448212cac31e31c69a8ce4cc83a56e0ec9babf9b15245ad5085e87bf9c3
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-3-r1/diff.patch
    sha256: 6fc9964b3938f68014d4857e4f5956444d4e82983f04e551bff6b49fcd8b850a
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-3-r1/review.md
    sha256: fb7e3f1aa173a5566ca77eaab42813296e777372c5d5d9f7b1d0f0f15072180f
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-3-r1/run.json
    sha256: 58f3fb585a2da2fc3959716d036008d84aef36c21c44d4ba3b59697ddead9874
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-3-r2/BRIEF.md
    sha256: 07b45f11eeee2ebd0a78969cc3f256dfcffee195516d9613545ad03b24e7919c
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-3-r2/FINDINGS.md
    sha256: 1f8203ef6236b25f2d4b2991e675dbad46fad90ba8bca04067d2524b72d45787
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-3-r2/brief.json
    sha256: 3b6a33e560c231ebbf44554c7cbdf2858bb6190af6c3b86d6d92212ee39cc906
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-3-r2/diff.patch
    sha256: 8aad3bfdb7d70d0955e41ad814d88a182cee1acffbf330a7f8598505c20cf0ee
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-3-r2/review.md
    sha256: f98514e757607d06d5d966e054c5432a4f2592e0bc431c688c9b4210936de4a9
  - path: .planning/milestones/dependency-update-routing/notes/reviews/phase-3-r2/run.json
    sha256: 2347e095b5cee3f73df7217edebb7f137867c403fc9e858ebf54beb72f6ae6ef
  - path: .planning/milestones/dependency-update-routing/notes/reviews/trial-r1/BRIEF.md
    sha256: 3bbf1f856b368a4bee80b3122ac5fd4149827f1bf4a821358bd7fd9eda77d27a
  - path: .planning/milestones/dependency-update-routing/notes/reviews/trial-r1/FINDINGS.md
    sha256: 97d514708a6a2c33f210c058ff72e8587abe89f2563aecae71a099903b7b6a86
  - path: .planning/milestones/dependency-update-routing/notes/reviews/trial-r1/brief.json
    sha256: f5dc478f5cbd457d23d1c6df7b386c9c70e4731e2b03e3e1d8e6402cd7d3e075
  - path: .planning/milestones/dependency-update-routing/notes/reviews/trial-r1/review.md
    sha256: f079fa545a8467413adbf842795101acce61d237adb8bdac91acb6798a37234a
  - path: .planning/milestones/dependency-update-routing/notes/reviews/trial-r1/run.json
    sha256: 05fc5b05da187bc9f4115a8cf5f9cfa84c29f8ce2880924128d52459cf434adf
  - path: .planning/milestones/dependency-update-routing/notes/trial/README.md
    sha256: cb642ec04a9a128ddf631b6b9ba2977dee53e33abecbfedabcff1fd1f9462504
  - path: .planning/milestones/dependency-update-routing/notes/trial/RESULTS.md
    sha256: e5614ecc8915346239ea52af86d625e245ba4a2fe48ff18b752d553eb6b68290
  - path: .planning/milestones/dependency-update-routing/notes/trial/attempts.jsonl
    sha256: 5a9e3adc38fbb154df1ee9739e161a70cf7617bf2e16c1b9b1fb2800bc23ffd9
  - path: .planning/milestones/dependency-update-routing/notes/trial/packets.json
    sha256: b6105ca645370229a5edfe590e387b941759fec1941b43312b0e27557e8c9a35
  - path: .planning/milestones/dependency-update-routing/notes/trial/summary.json
    sha256: cd00ec2ae4b644be5af2fc71ceeff8ee979951bbcf93a969465e6c7579b7b56e
  - path: .planning/milestones/dependency-update-routing/notes/trial/verdicts.json
    sha256: d5e9f17114d7ee4ab267e4d2b2d62d55ce5198ef105b1f9d297325f406d38329
  - path: tests/dependency_trial.py
    sha256: 1fdb36c628971ed31252563ad37465e20288cbe7b979b6950768a6afca60f4cf
  - path: tests/test_dependency_trial.py
    sha256: 5d739a362b289c4c9782fda5c78699b59e9d26a512b445ec7bdae9ed0540a821
---

# Claim

All 18 slots were attempted once. Two failures and one missing token observation preclude adoption. Keep native steering and retire the pilot in phase 4.

## Gate output (verbatim)

Selected summary lines follow. Private directory names use variables.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_routing.py tests/test_dependency_trial.py -q
    187 passed in 10.50s
    exited 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exited 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exited 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main
    changed against origin/main (fa7dc53): 117 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exited 0

    $PLUGIN/skills/../bin/dvt-python $PLUGIN/skills/components/scripts/components_index.py changed --base c7cd5f9bd78c7ac36003601b0da7cdaaca4ade3d --strict
    changed against c7cd5f9bd78c7ac36003601b0da7cdaaca4ade3d (c7cd5f9): 28 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exited 0

    uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
    skip: phase branch checker not installed
    exited 0

    $PLUGIN/skills/../bin/dvt-python $PLUGIN/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/dependency-update-routing/notes/phase-3/reach-start.json --output $GATES/reach.json --summary
    enforced local: 0 obligations, 0 missing
    exited 0

    git diff --cached --check -- . :(exclude)**/diff.patch
    exited 0

    coders_tool.py check --base c7cd5f9bd78c7ac36003601b0da7cdaaca4ade3d --pending <private-message>
    check: 3 commit(s) checked after c7cd5f9bd78c7ac36003601b0da7cdaaca4ade3d, 0 refused
    exited 0

## Driver capture

Released dvtm 0.1.91. Private journal and traces remain outside Git. The driver check used the controller's Codex session. Only the holder can recheck those observations.

    usage_capture.py arm --repo . --journal <private> --milestone dependency-update-routing --phase phase-3
    exited 0
    usage_capture.py check --repo . --journal <private> --milestone dependency-update-routing --phase phase-3 --harness codex --session <private>
    exited 0
    usage_capture.py check --repo . --journal <private> --milestone dependency-update-routing --phase phase-3 --harness codex --session <private> --completed <private>
    exited 0

## What changed

The controller frozen at aa6afc2c deployed two fresh Codex threads for the paired assignments. At a common checkpoint the native producer could flag the change in either paired arm. Only an affected routed reader received the coordinator notice. The single arm is descriptive. The test-only controller was 874 lines, with 389 test lines at freeze. The main growth beyond the estimate came from handling real app-server qualification, notification identity and round-trip telemetry. No product code changed.

Four measured implementation turns covered initial offline controls, startup qualification, the interrupted-run amendment and offline repair. The same three capture commands above ran separately on each actual session. Completed observations were 36, 22, 12 and 16 respectively, all with no trace issues. All completed checks exited 0.

## Attempts and independent review

The [freeze](notes/phase-3/freeze.md) fixes the exact run and processing commands. The first two single-slot invocations exited 0. The remaining schedule exited 1 at reservation 9 before dispatch. A no-turn probe reproduced the workspace readiness race on the pinned CLI. The global CLI changed during the trial. Use of its locally cached 0.174.0 distribution preserved the pin. The [amendment](notes/phase-3/continuation.md) accepted only matching delayed readiness during the quota check and bound continuation to the failed digest. The continuation exited 0 and all nine prior digests were unchanged. Attempt 11 stopped on skills/changed with no token report. No retry, paid fallback or substitution. The [attempts](notes/trial/attempts.jsonl) retain every observation, including the blocked checks.

The packets and summary commands exited 0. Neon High via agy judged the 18 [masked packets](notes/trial/packets.json) in 110 seconds. Its trial-r1 CHANGES_REQUESTED verdict flagged exactly the two failed attempts. The other sixteen submitted the expected producer bytes and mapping and both checks exited 0. Hash recomputation, per-thread totals, end clocks, review keys, six paired ratios and the two thresholds agreed on independent replay. The shared review duration is counted once outside implementation. It supplies no per-key timing.

## Selection and limitations

[Keep ordinary native steering for C3](notes/phase-3/baseline.md) under delegated approval (auto=true). [Results](notes/trial/RESULTS.md) show zero stale-edit wins, two tied completed dependent pairs and one dependent failure. Independent wall overhead had median −1.51%, including early termination. Token overhead cannot be measured because one required observation was absent. The adoption rule is inconclusive. Neither measurable relay share exceeded 25%. No direct-delivery proposal. The experiment cannot estimate effects on long projects. The [coordination note](notes/phase-3/coordination.md) records the release hold, branch conflicts and separate context trial authority.

## Independent diff review

Round one examined the first freeze, with two reproduced findings. The reviewer identified misclassified observed refusals and a missing stop for a wrapped quota error. Neither path occurred in the trial. The repaired implementation gave a byte-identical replay of the saved summary. The status command for round one exited 1 on the changed implementation. Round two approved the repairs, continuation and decision. Its sole hardening observation was reproduced with a hyphenated rate-limit signal and a synthetic HTTP 400. The finding arose in the repair, giving a self-inflicted ratio of 1/1. Stop under §8. No further launches are authorized. R4 removes the launcher entirely. The staged gate is also enforced by the commit hook. The first reach invocation exited 2 on a Git tree read. Direct git ls-tree succeeded and an unchanged-input rerun exited 0.

## Refactoring review

No further extraction. The controller owns one lock, one reservation schedule and one event parser. Moving these to shared code would retain an unselected pilot. Keep the R1 oracle and immutable comparison separate from the retiring launch path.

## Refuted premises

A subscription account notification can arrive after the account response without a credential change. The interrupted slot did not retain its reason field. The timing reproduction cannot prove that slot's cause. Never treat the resulting zero implementation time as a successful improvement.

## Open questions

- R4 retires the pilot and exercises ordinary steering on both fresh harnesses. Keep the C3 baseline and release hold. The two blocked attempts are final observations.
