---
milestone: structured-prove-parsing
station: phase-1
skill: process-milestone-phase
scope: phase-1
date: 2026-12-15
gates:
  - command: "usage_capture.py check --repo <repo> --milestone structured-prove-parsing --phase phase-1 --harness codex --session <private>"
    exit: 1
    output: |
      The preparatory prompt preceded arming. No parser edits.
  - command: "usage_capture.py check --repo <repo> --milestone structured-prove-parsing --phase phase-1 --harness codex --session <private>"
    exit: 0
    output: |
      Fresh implementation entry verified. Private identifier withheld.
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q"
    exit: 0
    output: |
      387 passed in 181.04s (0:03:01)
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: |
      No output.
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: |
      No output.
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: |
      plugin parity: 8 solo, 12 dual, 194 paths, 56 executable pairs, 0 skipped, sha256=45b89d2437273a4fe503d5eef5e390c2ae36636c4bd20f351dd3c8d6bf6c292b
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py -q"
    exit: 0
    output: |
      316 passed in 936.05s (0:15:36)
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k prove_parser_contract -q"
    exit: 0
    output: |
      1 passed, 380 deselected in 0.67s
  - command: "python -I skills/commit-checks/scripts/reach_gate.py phase --target codex/prove-base-abfbdc00 --state .planning/milestones/structured-prove-parsing/notes/phase-1-REACH-START.json --summary"
    exit: 0
    output: |
      enforced cumulative: 8 obligations, 0 missing
      enforced local: 20 obligations, 0 missing
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base 2a2b0681780d537b6d8469f2ae1f72d27576fbc0 --strict"
    exit: 0
    output: |
      changed against 2a2b0681780d537b6d8469f2ae1f72d27576fbc0 (2a2b068): 27 file(s) differ; 0 to fix, 0 warning(s), 3 to reread, 3 of them subsystem(s)
  - command: "review_tool.py run .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r1 --reviewer agy --wait"
    exit: 0
    output: |
      VERDICT: CHANGES_REQUESTED
  - command: "review_tool.py status .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r1"
    exit: 1
    output: |
      Repair bytes changed since the reviewed head.
  - command: "review_tool.py run .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r2 --reviewer agy --wait"
    exit: 0
    output: |
      VERDICT: CHANGES_REQUESTED
  - command: "review_tool.py status .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r2"
    exit: 1
    output: |
      Repair bytes changed since the reviewed head.
  - command: "usage_capture.py check --repo <repo> --milestone structured-prove-parsing --phase phase-1 --harness codex --session <private> --completed <private-administrative-run>"
    exit: 0
    output: |
      4 observations. No unknown rows or trace issues.
  - command: "usage_capture.py check --repo <repo> --milestone structured-prove-parsing --phase phase-1 --harness codex --session <private> --completed <private-implementation-run>"
    exit: 0
    output: |
      178 observations. No unknown rows or trace issues.
evidence:
  - path: .planning/milestones/structured-prove-parsing/002-review-ruling.md
    sha256: 79f6bf7479052bb1e86f3cb3f5618d828ffaa7ad9f866b298cb150fefeaf278e
  - path: .planning/milestones/structured-prove-parsing/evidence/phase-1/README.md
    sha256: 5e9d419605b9f06f7aa6a30f6b831c02fa585602060a6e6086a174578af00374
  - path: .planning/milestones/structured-prove-parsing/evidence/phase-1/gates.txt
    sha256: 51fa7d227051139c198e8237343aa56abd2a5625f729799b4fdb28c91075fcf5
  - path: .planning/milestones/structured-prove-parsing/evidence/phase-1/installed-isolation.txt
    sha256: d38154849958169c628bd16c7d565d703ae2c77008dc71a1c46668f91aa24300
  - path: .planning/milestones/structured-prove-parsing/evidence/phase-1/reach.txt
    sha256: c1a70a576b9b1602a7c0260e90a6fa57492351eff03b7e1c3b57c31ef04b9fc6
  - path: .planning/milestones/structured-prove-parsing/evidence/phase-1/verification.json
    sha256: 380657bd9e193197a3ec91d579033d42c3f21b4b54479d12ed113e56523096b8
  - path: .planning/milestones/structured-prove-parsing/notes/phase-1-REACH-START.json
    sha256: 1836db2998946cdaf3c932014a890d8768aa7e47133a0d026c9431444fe67663
  - path: .planning/milestones/structured-prove-parsing/notes/phase-1-approval.json
    sha256: 3c25771b262ccf347947b9373808b02ca47e2ae47ac92d620ccd045c07972534
  - path: .planning/milestones/structured-prove-parsing/notes/phase-1-corpus/README.md
    sha256: 8ff1ca8971ce601c21040df03ade18c71bf36b5741b2fcdb1b89ac5cfb9e5dc6
  - path: .planning/milestones/structured-prove-parsing/notes/phase-1-corpus/answers.json
    sha256: 486dfa81ed1d4ead6dcf370f84b181c6cb2a05c6eb8376cf309e821964b7cc1a
  - path: .planning/milestones/structured-prove-parsing/notes/phase-1-corpus/baseline.md
    sha256: d23dca58ac0b0884343311f6aa47ba93f36378070af82ec5b19db8a256c425ff
  - path: .planning/milestones/structured-prove-parsing/notes/phase-1-corpus/inputs.json
    sha256: ba37ac7262bc0229d7f6e9bb6e00cb06b6cb78d0af4fc825b2515d80f4650566
  - path: .planning/milestones/structured-prove-parsing/notes/phase-1-progress.json
    sha256: 97879175aa596737d62567e67c5543c95dbe679936a0900d459fcff278118d68
  - path: .planning/milestones/structured-prove-parsing/notes/phase-1-readiness.json
    sha256: ef8f485621b6de7f51accd8286e16c8af7c714697284e1ffc593a71736361bdf
  - path: .planning/milestones/structured-prove-parsing/notes/phase-1-ruling.md
    sha256: 9f61f9599b20ed09d5e43edd589b784ec5bed5d79273409e047c6a061fac6bca
  - path: .planning/milestones/structured-prove-parsing/notes/phase-1-spec.md
    sha256: 892bac873e0ed85acdd278d1608f2daeb1bbbe0d3070cff88d1bac6cbd331dd7
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 944e345d2508b76d545c0ca3d1c6bc197afa89d624c20cb303d7d8a04051af17
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: c11f8450c5578caccbee75a410b79a0c92ba70dd4ef9dafe20a87ad70577a1ab
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r1/brief.json
    sha256: cade5ee0b652dc83b6568ab685684806e7a334931ed79fa65c476702d9d8235b
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r1/diff.patch
    sha256: 6e30485415f625e67ceda30c20314136bc576a1ef2c6cc8df9e2240eb3901478
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r1/review.md
    sha256: 3ca93b664bde2fc8d9064659f6bdd38f29db7cb9d3c36eb052851a79c7c3393c
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r1/run.json
    sha256: 3041cfd13f2132b8f4135f6a5200873cf74a113063dda579356791c62f8b8afb
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r2/BRIEF.md
    sha256: a5bdfa3c18197600f11eca69c38f63bc8f83e224553496cb3fb86316177c5d92
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r2/FINDINGS.md
    sha256: c324f6d4582eca68a3c0f059e33b90390ec015470bbae1876afea9a78ce6ee08
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r2/brief.json
    sha256: 56a2876626756bfb69b13fcac7600fda66df3a7b9e28cc733a7a1d32a8439d3d
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r2/diff.patch
    sha256: eef2f6e64592ec31270501cdf1c8e65532ae2716df8fcd34bbcd13fb67279a20
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r2/review.md
    sha256: 296a87f36e3d1cd85a80b9ae4aa90570b34d573ef50b593f7c1ad6f6ee64a3d6
  - path: .planning/milestones/structured-prove-parsing/notes/reviews/phase-1-r2/run.json
    sha256: 30e6afd835e6c9b6f73ab5e142d8f14d58f53e60683b63145738b2e561582297
  - path: .planning/milestones/structured-prove-parsing/notes/structured-prove-parsing-plan.md
    sha256: 39ece888c937e9a3ed93caf806715a8c1947a8422f186dd9e2f8e75f1b495b6b
---

# Phase 1 — Configuration and trial pins

C1 is complete under the [owner ruling](002-review-ruling.md). The approved spec and corpus precede the reader. The [verification notes](evidence/phase-1/README.md) retain red observations, interrupted runs and both rounds. At 7d9bbe98 the six selected gates exited 0 on the designated remote machine. The 387 focused tests include the parser audit. The separate mutation selection executed 316 tests.

## Outcome

Trial registration, close, facts and checking share the same settings interpretation. Quoted required controls expose a wrong allow. A damaged pin prevents support for that trial. When its ID is recoverable the other trial keeps its proposals. The extra two-trial probe exercised both providers and both layouts. The component entries for phase.state, plugins.parity and plugins.release were updated. The release, rule_check and phase_status subsystem flows were reread and remain unchanged.

## Review and measurement

Gemini requested changes twice. Reproduction and repairs cover five findings from round one and two from round two. Round two saw the complete focused material. Both full packets were truncated. Both second-round findings involved the first repair. The two-round limit was reached. The final changes have regression evidence without a later independent review.

The implementation run recorded 148349 fresh input tokens, 25332533 cache reads, zero cache writes, 44586 output tokens and 4263 reasoning output tokens. A separate administrative run recorded 7994 fresh input tokens, 223832 cache reads, zero cache writes, 379 output tokens and 14 reasoning output tokens. Neither had unknown rows or trace issues. The record-writing turn is outside those totals.

## Refactoring review

Refactors EXECUTED. Shared document parsing replaces separate selector scans. Trial identity and digest validation precede pin resolution. Goal selection and measured verdict checks are separate from command dispatch. The generic planning reader remains available to unrelated commands.

## Boundary

The private completed-run checks exited 0. No native milestone attestation is claimed. The tests used the approved phase base abfbdc00. Main advanced to 29d98faf and GitHub reports conflicts. The phase 3 integration check and milestone-close matrix remain outstanding. The owner retains merge and release.

## Open questions

Can formatting hide a method from standalone challenge checks or facts? C2 owns the visible-method matrix. Which delegated validators still use regular expressions? C3 owns the final inventory.

## Refuted premises

A quoted key can close without a separator. Recovery must also distinguish an unclosed name from a complete plain key containing spaces. A good pin from one family does not establish the validity of a pin from the other.
