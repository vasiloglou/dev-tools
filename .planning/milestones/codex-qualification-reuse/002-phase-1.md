---
milestone: codex-qualification-reuse
station: phase-1
skill: dvtm:process-milestone-phase
scope: phase-1
date: 2026-12-22
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py -k qualification"
    exit: 1
    output: "12 failed, 148 deselected in 2.71s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_reuse"
    exit: 0
    output: "4 passed in 32.22s"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py bump"
    exit: 0
    output: "plugins: 0.2.114 -> 0.2.115; commit devtools/PLUGIN_VERSION and plugins/ with the change"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py tests/test_process_roadmap_dispatch.py tests/test_usage_journey.py"
    exit: 1
    output: "4 failed, 388 passed in 723.20s (0:12:03)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k 'controller or progress or opposite_provider'"
    exit: 1
    output: "2 failed, 23 passed, 350 deselected in 235.81s (0:03:55)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_regression_worker"
    exit: 1
    output: "1 failed, 1 passed in 32.45s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_reuse"
    exit: 0
    output: "4 passed in 29.89s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_concurrency"
    exit: 0
    output: "2 passed in 9.68s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_identity"
    exit: 0
    output: "12 passed in 11.91s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_authority"
    exit: 0
    output: "2 passed in 2.14s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py::test_qualification_status"
    exit: 0
    output: "4 passed in 21.58s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_controller.py"
    exit: 0
    output: "284 passed in 269.45s (0:04:29)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py tests/test_process_roadmap_dispatch.py tests/test_usage_journey.py"
    exit: 0
    output: "392 passed in 699.23s (0:11:39)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_dispatch_qualification_reuse tests/test_process_roadmap.py::test_dispatch_inputs tests/test_process_roadmap.py::test_dispatch_authority tests/test_dispatch_delivery.py::test_isolated_dispatch"
    exit: 0
    output: "71 passed in 575.64s (0:09:35)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_regression_worker"
    exit: 0
    output: "2 passed in 63.77s (0:01:03)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k 'controller or progress or opposite_provider'"
    exit: 0
    output: "25 passed, 350 deselected in 195.10s (0:03:15)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_release_plugins.py::test_parity_behavior_before_tag"
    exit: 0
    output: "13 passed in 177.81s (0:02:57)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_progress.py -k \"refused_invalidation or clear_after_drift or requalification_check or contention or qualification_diagnostic or routing_schema or settle_qualification or qualification_crash or qualification_reuse\""
    exit: 0
    output: "32 passed, 238 deselected in 106.03s (0:01:46)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_regression tests/test_process_roadmap.py::test_selected_phase_readiness tests/test_process_roadmap.py::test_selected_phase_dispatch tests/test_process_roadmap.py::test_phase_manifest_live_parent"
    exit: 0
    output: "22 passed in 55.69s"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/phase_tool.py\" reader-audit --source skills/coders/scripts/usage_controller.py --reader read_account --consumer qualification_identity --body-parameter response --format json"
    exit: 0
    output: "    \"sha256\": \"74aa152da0216b3416375ae727f546dfc29368c5ea72cd26279417e77ac1eae0\""
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/phase_tool.py\" reader-audit --source skills/coders/scripts/usage_controller.py --reader read_qualification --consumer select_qualification --body-parameter body --format json"
    exit: 0
    output: "    \"sha256\": \"74aa152da0216b3416375ae727f546dfc29368c5ea72cd26279417e77ac1eae0\""
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q \"$scratch/replay.py\""
    exit: 0
    output: "21 passed in 76.07s (0:01:16)"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/components/scripts/rules_check.py\" --root . check --repair-evidence .planning/milestones/codex-qualification-reuse/evidence/phase-1/repair.json --format json"
    exit: 0
    output: "{\"ok\": true, \"results\": [], \"bindings\": {\"codex_qualification_reuse\": {\"repair_agrees_original\": 1, \"repair_agrees_changed_input\": 1, \"repair_varies_changed_input\": 1, \"repair_agrees_changed_model\": 1, \"repair_varies_changed_model\": 1}, \"codex_qualification_publication\": {\"repair_agrees_original\": 1, \"repair_agrees_changed_input\": 1, \"repair_varies_changed_input\": 1, \"repair_agrees_changed_model\": 1, \"repair_varies_changed_model\": 1}}}"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main"
    exit: 0
    output: "changed against origin/main (e93181e): 112 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "\"$P/bin/dvt-python\" \"$C\" changed --base d8c9229bbcba14fb56f3f6fe6f3a7460d3bf8887 --strict"
    exit: 0
    output: "changed against d8c9229bbcba14fb56f3f6fe6f3a7460d3bf8887 (d8c9229): 117 file(s) differ; 0 to fix, 0 warning(s), 2 to reread, 2 of them subsystem(s)"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged"
    exit: 0
    output: "regex review exited 0\ncomponent index exited 0\ncomponent search exited 0"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/commit-checks/scripts/reach_gate.py\" phase --target origin/main --state .planning/milestones/codex-qualification-reuse/notes/reach-start.json"
    exit: 0
    output: "\"missing\": []"
  - command: "uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD"
    exit: 0
    output: "regex review exited 0\ncumulative reachability exited 0\ncomponent index exited 0\ncomponent search exited 0\ncomponent index exited 0\ncomponent search exited 0\ncomponent index exited 0\ncomponent search exited 0\ncomponent index exited 0\ncomponent search exited 0\ncomponent index exited 0\ncomponent search exited 0\ncomponent index exited 0\ncomponent search exited 0\ncomponent index exited 0\ncomponent search exited 0\ncomponent index exited 0\ncomponent search exited 0\ncomponent index exited 0\ncomponent search exited 0\ncomponent index exited 0\ncomponent search exited 0\ncomponent index exited 0\ncomponent search exited 0\ncomponent index exited 0\ncomponent search exited 0\ncomponent index exited 0\ncomponent search exited 0"
  - command: "\"$P/bin/dvt-python\" \"$PT\" status --planning --milestone \"$T\" --phase phase-1 --base d8c9229bbcba14fb56f3f6fe6f3a7460d3bf8887 --candidate \"$(git rev-parse HEAD)\" --format json"
    exit: 0
    output: "estimate_actual"
  - command: "uv run --no-project --python 3.11 python devtools/release_plugins.py status"
    exit: 1
    output: "0.2.115 is ready: after the merge, run `release_plugins.py tag` on main"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/process-phase/scripts/review_tool.py\" status \"$M/notes/reviews/phase-1-r1\""
    exit: 1
    output: ".planning/milestones/codex-qualification-reuse/notes/reviews/phase-1-r1: phase review by claude (claude-fable-5-2), done, 13 finding(s) in the ledger"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base d8c9229bbcba14fb56f3f6fe6f3a7460d3bf8887 --pending \"$D/record-message\""
    exit: 1
    output: "check: 6 commit(s) checked after d8c9229bbcba14fb56f3f6fe6f3a7460d3bf8887, 2 refused"
  - command: "\"$P/bin/dvt-python\" \"$P/skills/coders/scripts/coders_tool.py\" check --base 0edc30781defe0e84fba77ddb50ecfc7bc639f6f --pending \"$D/record-message\""
    exit: 0
    output: "check: 1 commit(s) checked after 0edc30781defe0e84fba77ddb50ecfc7bc639f6f, 0 refused"
slow_gate:
  command: "bash devtools/ci_local.sh parity"
  exit: 0
  output: "plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=722f38c617528796dc26b74926f3add60666a45cc2794b29afb339c60017ae97"
evidence:
  - path: .planning/milestones/codex-qualification-reuse/evidence/phase-1/comparisons.json
    sha256: 4d21b074f2face8fd65c9808b1c9ae217aed9170f63400c9b33392d9f4615eec
  - path: .planning/milestones/codex-qualification-reuse/evidence/phase-1/cost.json
    sha256: e3298f001b3161ae10a824210ed7e9b1ec61510711a07779755ff0825a3eecec
  - path: .planning/milestones/codex-qualification-reuse/evidence/phase-1/reader-audit.json
    sha256: c6d9dedef0949acad79be7f83fa6ffdd81ba1e9b41cb6d50ca48b6c6fa0913c5
  - path: .planning/milestones/codex-qualification-reuse/evidence/phase-1/reach.json
    sha256: cb3443cc5ff072bbd60a1013f1d601c38cd57d08fe1a41469516b9a5c5207243
  - path: .planning/milestones/codex-qualification-reuse/evidence/phase-1/development.json
    sha256: 60dfcf0bb14bf6f33aaaaa236974ad5eea013a899540920f4909a8754eacc679
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-checkpoint.md
    sha256: 3db18fa28b2e9b99425ab47aa6dfd3c8145a1134582909f8e7286cc6e18997d3
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-attribution.md
    sha256: 4c936f6323438e6d67248e6a91b305378b85af1ac878528a02d7eac34adbf584
  - path: .planning/milestones/codex-qualification-reuse/notes/reviews/phase-1-r1/BRIEF.md
    sha256: 93a878731fe83262523609b121d7e06b2c99fc06be2082bc2aa7831a5a02a23e
  - path: .planning/milestones/codex-qualification-reuse/notes/reviews/phase-1-r1/brief.json
    sha256: 9acb495d492dfa1b0b010cb6dface155b4c6db0b40d76bc9b14f83792cf13931
  - path: .planning/milestones/codex-qualification-reuse/notes/reviews/phase-1-r1/diff.patch
    sha256: a2894cebad7fd60e6af0d99ab686f6c3b5fecdccc2a9738a2748d40409ebcd76
  - path: .planning/milestones/codex-qualification-reuse/notes/reviews/phase-1-r1/review.md
    sha256: e6f6d9a9bd821bd6baea51438fe14f9c7f5e67213f0c073400d9da276ec2e56f
  - path: .planning/milestones/codex-qualification-reuse/notes/reviews/phase-1-r1/run.json
    sha256: 3acb9823e1048255f4123f3c9fc5ced072a98f4cd88cebd4ee963eea59b04fc8
  - path: .planning/milestones/codex-qualification-reuse/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 615d97ec212c3af0ddb52f3cbeaef6d844a2721bab9b4b9d8a13510007497e44
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-spec.md
    sha256: e54de44a7e866bf21e9be53f9412e8cef6588cf70fcc5c7dc454c4e3f8d6a4a5
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-gate.md
    sha256: 5523391925bc82a83502cfb22358dac4a8f05cc1251cdea0dc8edd08093ee97f
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-capture.md
    sha256: 1d488769d46e71b21d61e580d4d7de0173986faeb2c76d71f160ab5dc3a6d492
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-corpus/expected.json
    sha256: 1587cb738cf1b51a51983a7a12cb658b9a87669126ce9bcb19477b6cd4a74ec8
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-model/README.md
    sha256: 8c1927e1583ae25bbb327d4ec6b3766e46fdca2b7a27d77cf8af046644561448
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-model/qualification/model.orm.yaml
    sha256: b0cb39c46c182ac5878b7ade4b7a4973715ad608c775bd6665865d4f878875be
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-model/qualification/bindings.txt
    sha256: ad59cbf3d4cf8e31523b4e57200f1c4eefd0ef243e8bd29d085e47f1ca0b0fbc
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-model/qualification/conformance.json
    sha256: 2747939be820ff100efabe26aa711dffce55d82402984d3f0b65d65608041c49
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-model/conformance.json
    sha256: 5efb86a0fcd49b3090bb3373d6d52e4864e31552332a61c2f38b1e48aec83839
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-model/recovery-results.json
    sha256: d2eef07a15ce56b1a61a5bd88c2cbee18d5e0e0313c97382f6441e2d58c5738b
  - path: .planning/milestones/codex-qualification-reuse/notes/phase-1-model/delta.json
    sha256: 2f0ffb0ca673b4aea90cf9e2819de721ccca921b41e4eebe981f9c76c3ee33ec
  - path: .planning/milestones/codex-qualification-reuse/notes/reach-start.json
    sha256: 3f603a5b175f77726c07ed4468cf925b086df23fbc5314716408cb70e23c62c6
  - path: .planning/milestones/codex-qualification-reuse/evidence/phase-1/repair.json
    sha256: b36ab2ad4381db066c18d8bd02468c1026d8e45635e232fa353d2e297c9f04a0
  - path: .planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_reuse-cases.json
    sha256: 17e5ea4de060572336ef87d415fb3103929dfa6c09d70ef56dc318775e9a1806
  - path: .planning/milestones/codex-qualification-reuse/evidence/phase-1/codex_qualification_publication-cases.json
    sha256: 0bf891d7abe3bc6e972ae264f3956860004a4d9d71c82abcfcf9359237455656
  - path: .devtools/components/verification.json
    sha256: 7349493817e5c8b45b3bd76e23f34370b8bac299abc8c5a5caade1b0a4148ae2
  - path: .devtools/components/scope.json
    sha256: 38e95a17532358461237ca777d6e865f7373fd6364ad23e71b3dddc6a45d6168
  - path: .devtools/reach-evidence.json
    sha256: d94a1de4ae77cbc6729756177b783ce332ed6ec4b7fc8993c37079f2a2fa7c5a
---

# Claim

A trusted supervisor can call `advance` once. On an empty store the controller
uses a measured no-edit turn and a separate work turn. A new process on another branch reuses the
qualification with one work slot when the account, model, version and
compatibility checks match. This
is a supervised workflow feature. Opening a Desktop chat, changing branches
and running `inspect` alone do not trigger it.

## Gate output (verbatim)

Commands, exits and verbatim summaries appear in the front matter. Blank
output means the command was silent. The first two gates are the initial
comparison. After the rebuild the three nonzero pytest summaries show
fixture failures before correction. The subsequent selections on
beast-3 exercised the repairs. The integrated branch used e93181e4.
P points to the released dvtm 0.2.112 root, C to its component
index script, PT to phase_tool.py, T to the milestone name, M to this
milestone, D to the disposable run directory and
scratch to the extracted policy replay. The [development history](evidence/phase-1/development.json)
also retains the earlier selections and corrections. No overlapping test
counts are summed. The [reach results](evidence/phase-1/reach.json) have
eight obligations in each view and no missing evidence. The release
diagnostic returned the expected 1 for an untagged build. The optional
project rules invocation used the released checker with check --base
and the approved base. It exited 2 because the repository has no project
rule file. The component gate and model checks ran separately.

```text
version in the tree: 0.2.115
released: 0.2.114 (plugins-v0.2.114)
14 plugin file(s) changed since plugins-v0.2.114
0.2.115 is ready: after the merge, run `release_plugins.py tag` on main

fail: f6c77d0d0506 Check phase readiness and reuse bounded capture across dvtm and dvtp — no Coded-By trailer ('devtools/PLUGIN_VERSION')
fail: 2614b5b89b4e test(phase-1): expose missing supervised qualification in both plugins — no Coded-By trailer ('tests/test_usage_controller.py')
check: 6 commit(s) checked after d8c9229bbcba14fb56f3f6fe6f3a7460d3bf8887, 2 refused

check: 1 commit(s) checked after 0edc30781defe0e84fba77ddb50ecfc7bc639f6f, 0 refused
```

## Obligations

| ID | Evidence |
|---|---|
| O1 | [First comparison](notes/phase-1-checkpoint.md) and test_qualification_reuse. A separate process switches provider, checkout, branch and ledger. The first two rows are qualified and completed. The next ledger has only one completed row. The three sessions are distinct. Both startup policies are exercised. |
| O2 | test_qualification_concurrency, wait_deadline, storage, private_record, crash, status and clear_during_prepare cover contention, loss of the producer, authenticated evidence and clear. The originating ledger can finish publication after verified durable success. Another ledger cannot claim it. |
| O3 | test_qualification_versions, identity, peer_switch, binding, variants and retry_limit. A user, workspace, CLI version or exact model change selects another combination. Binary, policy, plan or routing changes invalidate compatibility. The effective inventory is tested against all variants. A→B→A pays once for B. |
| O4 | test_qualification_authority, denials, after_hit, budget, bound_recovery, work_recovery and test_dispatch_qualification_reuse. No shared observation authorizes a worker, pays for its effects or substitutes for its measured completion. |
| O5 | The installed Desktop example, four guides, paired probes, negative controls, component verification, plugin builds and release checks cover both installations. No new installed path or transitional mapping was required. |

## What shipped

- The shared controller extends the existing protocol probe and App Server peer. Discovery converts one reservation to either qualification or work. The approved preview must equal actual work. Direct drive and prior version 1 state retain their local contract.
- The OS-user store authenticates its combination, binary and policy binding, variants and generation. Only the current head can select a proof. The original producer and observed ledger supply publication evidence. The controller checks identity again on the connected peer. Clear requires independent discovery and clear authority.
- The milestone and roadmap adapters defer input creation until the controller holds an approved launch. The work journal and its last row still supply private completion evidence. The reviewed product, parity runner and case pins are rebuilt in both plugins at 0.2.115.

## Charges and invalidation

First use spends two launches and two turns. A match spends one of each.
A refused discovery or clear spends a startup on split caps and a slot on
combined caps. A safe inventory change can use the separately authorized
three-startup path for refusal, requalification and work. A refusal in one
checkout, including denied work, missing capacity or an unverifiable identity,
does not erase a compatible success in another checkout. Clear invalidates
only the observed combination. No permission, deadline, cost, private
transcript, work receipt or review is shared.

## Component review

Adapted coders.controller, milestone.preview, plugins.parity and plugins.release.
Reread subsystem.measured_turn and subsystem.release. The suggested hand-off
inventory match only enumerates ignored files. The grant
dispatcher cannot settle a controller journal. The component cache reader
does not decode authenticated native evidence. Reused the shared capture,
accounting and protocol readers in both providers. The owner authorized only
the refreshed ci_local.sh exclusion pinned by scope
`38e95a17532358461237ca777d6e865f7373fd6364ad23e71b3dddc6a45d6168`.
The two repository approvals were extended. No GitHub setting changed.
The phase-base check also named subsystem.rule_check and subsystem.phase_status
because #266 changed their members. Rereading both showed unchanged flows
from the checker to phase and index facts and from status to the coder pool.
There was no component-level reread left. The project has no rules.json
and its optional project rules command exited 2 without running. The modeled
repair check is independent of that configuration.

## Decision and independent review

The [owner gate](notes/phase-1-gate.md) approved b650cf3e and D1–D7.
D1 and D6 bind discovery, intent and the exact work to one reservation.
D2 and D3 keep proof private and leave an uncertain producer pending.
D4 requires both IDs. D5 bounds the retry. D7 retains both policy models
and checks both installations. The owner skipped the optional spec review.

[Claude Code 2.1.354](notes/reviews/phase-1-r1/run.json) read 104 inputs
at 7fe63b5f using claude-fable-5-2 at high effort. The
[review](notes/reviews/phase-1-r1/review.md) returned CHANGES_REQUESTED.
The limit here is that one reviewer is one reviewer. The reviewer confirmed
the two-workflow trace, manual isolation, distinct identity checks, charge
limits and restricted qualification tool set by inspection. The brief
excluded execution. All [13 findings](notes/reviews/phase-1-r1/FINDINGS.md)
were reproduced by inspection or execution. F1 and F2 were addressed in
6633ce3d. The owner authorized integration of e93181e4. Merge 0edc3078
preserved #266's scope and capacity checks and rebuilt both providers at
0.2.115. Commit 0497293d addressed F3–F13.

The status command exited 1. It found the completed ledger and reported
51 changed inputs without a current opinion. The review covered the earlier
diff only. No reviewer read the repairs or integration. The retained diff
includes the disposable entry path in the original model inventory.
Development used no sampled coder comparison.

## Model and input evidence

The [checkpoint](notes/phase-1-checkpoint.md) retains the extraction,
validation and conformance commands and the first measured comparison.
It took at most 8 minutes 49 seconds against a 60 minute threshold.
The read_account and read_qualification audits inspected the
[listed functions](evidence/phase-1/reader-audit.json) at controller SHA-256
`74aa152da0216b3416375ae727f546dfc29368c5ea72cd26279417e77ac1eae0`.
The two [policy decisions](evidence/phase-1/repair.json) consume the
generated bindings. Admission checks fresh authority, the peer, generation,
integrity and recovery. Publication rereads the local row and measured run,
including observation count, model agreement and journal issues.
The Python controller orders I/O, locks, reconciliation and retries.

C2 and native zero usage can stop before the modeled predicate.
The [replay](notes/phase-1-model/README.md) now observes that C4 changes
the inventory at reuse and that B4 injects an empty observation list at
publication. The synthetic journal on disk is unchanged. In both providers
a changed input and a changed rule separately prevented success. A forced
bypass disagreed with the expected refusal. Restoration recovered success.
The installed controls also cover absent identity and native missing usage.

## Measured cost

The planning reader exited 0 for approved base `d8c9229bbcba14fb56f3f6fe6f3a7460d3bf8887`
and implementation candidate `0497293d611a8739c24c98773ca2ef2b85fa58b6`.
The only approval was the base. Both original_sha256 and estimate_sha256
are `e54de44a7e866bf21e9be53f9412e8cef6588cf70fcc5c7dc454c4e3f8d6a4a5`.
There were no revised approvals, unknown paths or generated questions.
The reason was null. [Actuals and paths](evidence/phase-1/cost.json)
separate planning from counted changes.

| Category | Original | Estimate | Added | Ratio to upper estimate |
|---|---:|---:|---:|---:|
| source | 1050–2050 | 1050–2050 | 3117 | 1.520 |
| tests | 750–1350 | 750–1350 | 963 | 0.713 |
| fixtures | 100–500 | 100–500 | 48 | 0.096 |
| generated | 1550–3400 | 1550–3400 | 2486 | 0.731 |

The [parent comparisons](evidence/phase-1/comparisons.json) isolate
#266's 1,543 additions across 45 paths. The comparison against e93181e4
alone has 1,015 other source additions, 1,497 in the component index and
reach evidence, 787 tests, 45 fixtures and 1,774 generated additions.
Overlapping edits make the two parent counts nonadditive. The original
source count includes 1,782 lines under .devtools, including 535 generated
module inventory lines and 612 reach evidence lines. That subgroup exceeded
twice its estimated 600-line ceiling. The four top-level categories each
remained below twice their upper estimate.

## Refuted premises

- An immediate usage event in the synthetic installed peer can precede the
  native submit hook. The first healthy probe failed to find observed usage.
  Waiting for the actual open run makes the fixture model the event order.
- Isolated concurrency reruns alone concealed a lock creation race. The
  ordered runs reproduced a missing-file error when opening the initialization
  lock. The controller creates exclusively or opens the peer's existing
  inode, then verifies the locked descriptor. Two repetitions of the
  reproducing selection each exited 0 with 23 cases.
- Removing a feature already outside the local allowlist did not mutate
  the policy. The negative control now removes a present entry. Both
  corrected cases exited 0.
- A fresh qualification after an interrupted attempt could make the
  pending unit disappear before recovery work. Requiring the host to clear
  recovery before it could verify completion also failed. Four examples
  reproduced these errors. The controller carries local gaps through
  qualification and lets the host acknowledge measured recovery.
- A true clear callback could change the supplied model. Two negative
  controls exposed the missing comparison. Both the supplied and source
  routes now have to agree with the original request.

- An unconditional result that cannot compile says nothing about reuse.
  The first executable control also left the independent binding check
  intact. Both probes accepted it. The final mutation compiles, forces
  admission and inventory hits and is detected in each installation.
- A worker fixture assumed a debit authorization must carry implementation
  files even for qualification. Its automatic case returned held. The
  corrected fixture checks the exact no-edit request and all six debits.
- #266 requires the manual qualification and work to agree on milestone
  scope. The general fixture used the default milestone for roadmap work.
  The four captured roadmap selections refused it. Qualifying the selected
  roadmap unit keeps the product check intact.

## Refactoring review

What did this phase's work reveal about existing structure that should change?
**Refactors EXECUTED.** The existing manual path combined peer initialization, account selection,
thread checks and dispatch. Extracted the common initialization and retained
one verified-thread and measured-turn implementation. Delayed the uncertain
dispatch marker until the final authorization checks succeed. Moved the
prepare and ready effects into one callback so the manual and supervised
walks use the same workflow order. Reused the existing digest and private
journal readers. The distinct version 1 and version 2 reservation rules
are intentional. No additional structural work is deferred.

## Boundary

The [owner exception](notes/phase-1-capture.md) covers development only.
The entry check exited 1 before implementation. There is no measured
development total, driver stop or native attestation. No completed driver
check or re-verification was possible under that binding. The owner
[excepted attribution](notes/phase-1-attribution.md) for the missing
trailers on 2614b5b8 and the imported f6c77d0d. The full attribution check
remains refused and neither historical commit was rewritten.
Product checks remain mandatory. The fixtures used no live Codex account. There was no unattended
Claude driver, capture settings change, full suite or GitHub run. No release or publication occurred. The peer, accounts
and rollout events are synthetic. This does not establish live field
availability or diagnose the earlier inventory refusals. The authenticated
store is local to one machine and OS user. It assumes trusted same-user
processes and cannot detect restoration of an entire old directory. A lost
originating ledger can leave a producer pending. No migration or automatic
promotion of old measurements, automatic upgrade, expanded work authority
or reset of spending limits is provided.


## Open questions

- **cost-index** for the next milestone planner and the close sweep. How much of the index and reach evidence can be forecast from the changed components, search receipts and both parent comparisons before approval? Estimate inventory and reach rows separately.
- **live-identity** for the owner before any live pilot. Do supported clients actually return both identifiers on each check, and when do they emit account changes? Continue to refuse uncertain identity. No pilot was authorized.
