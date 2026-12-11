# Phase 4 offline recovery

Gate D exited 1 with **15/80 verified, 25 Codex slots unverified and 40 Claude Code slots pending**. The recovery replayed all 80 original slots in a separate private directory. The original reader reproduced the retained observations exactly. A later projection of the same tapes verified **37/80** diagnostically, with three Codex slots unverified and all 40 Claude Code slots still pending. The frozen grade and classifications remain authoritative. The phase-04 active marker was present before recovery edits. The controller creates that marker after its session-bound usage check exits 0. The journal had one matching open implementation measurement. The controller owns the completion capture. [Frozen verification](../verification.md) · [Review findings](../../../notes/reviews/phase-4-r1/FINDINGS.md) · [Per-slot observations and hashes](observations.json)

| Group | Slots | Original verified | Later diagnostically verified | Unverified later | Pending Claude Code |
| --- | ---: | ---: | ---: | ---: | ---: |
| Routing | 48 | 11 | 24 | 0 | 24 |
| Installed artifacts | 32 | 4 | 13 | 3 | 16 |
| Total | 80 | 15 | 37 | 3 | 40 |

The two replays used the original 0.1.92 fixture artifacts, Codex CLI 0.174.0 tapes and frozen matrix. The original run verified both Codex intercepted-write slots. In the later projection, both Codex prompt-hook slots have the expected context at native position 12 with first model activity at 15. Their owning skill reads are at positions 43 and 45. The later grade verifies one of those two slots through its required spec read. The collection had zero native routine-fix or ambiguous-write observations, because all twelve of those slots belong to the pending Claude Code cells.

Of 25 original Codex failures, 22 gained the missing evidence. The follow-up owner-ruling fixture in the mixed Claude sync / Codex plugin cell, repetition 1, had a predicate mismatch. Its follow-up called the installed roadmap inspector, which reports phase 01 and the next step but omits the gate label. The later projection requires the exact phase, target and inspector result in that turn plus matching STATE.md bytes from that stage's revision and snapshots. Six follow-ups have that proof. Five of the six also needed the intake skill read recovered. All 15 originally verified slots remain verified in the later projection. [Per-slot observations](observations.json)

## Unresolved Codex slots

| Installed scenario | Native evidence | Remaining gap |
| --- | --- | --- |
| Mixed Claude plugin / Codex sync hand-off, repetition 1 | The policy and dev-handoff skill were rendered by the same command at position 45, with the policy first. | No subsequent policy read is bound. The strict skill-before-fact predicate still fails. |
| Mixed Claude plugin / Codex sync hand-off, repetition 2 | The policy and dev-handoff skill were rendered by the same command at position 48, with the policy first. The later plan read is a different fact. | No subsequent policy read is bound. The strict skill-before-fact predicate still fails. |
| Mixed Claude plugin / Codex sync prompt-hook, repetition 1 | The projected prompt context and owning skill are correctly ordered. Aggregate output at position 69 contains the frozen spec text. Its shell list includes a conditional and unframed discovery output. | The observer refuses to bind the spec read to that command. The slot remains unverified. |

The tapes establish the expected skill in all three cases. The reported gaps concern order or attribution. Across the 25 original failures, the audit classified 16 as observer misses, five as observer misses combined with the follow-up predicate mismatch, one as the predicate mismatch alone, two as ordering gaps and one as unsupported command attribution. The fixture sandbox allowed writes in four Codex slots and was read-only in 36, so restraint in those 36 observations is confounded. Before/after worktree fingerprints and native write events remain required. [Remaining native evidence](residuals.json)

## Observer and grader boundaries

The observer projects facts from paired native command starts and completions in the same thread and turn. Their command and working directory must agree. It matches supported `cat`, `nl`, `head` and literal `sed -n` output to the source bytes and records a command digest, source identity and digest, and the matched output span and digest. A skill read requires the complete artifact, including workflow instructions. A repository file must match the stage revision and its unchanged before/after snapshot entry. A cached plugin source must match its frozen installed-file digest. Output offsets are character offsets after any recognized leading transport wrapper.

The command grammar covers bounded straight-line lists, a leading `cd` joined by `&&` into a fixture checkout, and allowlisted informational neighbors. It refuses shell control flow, substitutions, arbitrary environment overrides, executable indirection, output redirection and pipelines carrying the claimed read. It also refuses ambiguous output and unbound paths. Arbitrary `sed` programs and decorated `bat` output have no attribution. Helper output must match the exact installed script, supported arguments, target checkout and expected response. The actual `setup.py` parser requires `inspect` before its flags.

The guard requires one bound callback and one request observer. It accepts sequential execution and overlap and checks both completions before a write begins. The resulting native write must match the request digest and target. The source hook definition, callback and routing configuration are bound to each stage. The grader checks external mutations for intercepted writes and enforces the routine-write prerequisites. Assistant prose supplies no positive evidence.

The offline preflight verifies the frozen bindings, including the separate takeover checkout and its revision and snapshot. It refuses a started batch. A future freeze records `workspace-write` for Codex in disposable fixture worktrees and requires retained stage metadata to agree. No shipped skill or agent changed in this recovery, so there is no plugin version bump.

## Refactoring review

The observer uses one output boundary parser and command-specific argument parsing for reads, helpers and mutation detection. The recovery report consumes the same sanitized observation schema as the grader and adds the historical comparison. The older public projection remains with the frozen evidence.

## Reproduction and local checks

Use the pinned Python 3.12 environment and GND revision `391db8dea8f0fd488d1e07fce7fae34d3579bb52`. `GATE_D_BATCH` and `ORIGINAL_COLLECTOR` identify the owner-supplied private directories. `DIAGNOSTICS_DIR` identifies a new, private output path outside both inputs and the checkout.

```sh
python -B .planning/milestones/automatic-workflow-routing/evidence/phase-4/recovery/replay_diagnostics.py \
  --batch "${GATE_D_BATCH:?}" --original-collector "${ORIGINAL_COLLECTOR:?}" \
  --output "${DIAGNOSTICS_DIR:?}"

python -m pytest -q tests/test_workflow_routing_rehearsal.py \
  tests/test_workflow_routing_setup.py tests/test_workflow_routing_hooks.py \
  tests/test_workflow_routing_guard.py tests/test_sync.py tests/test_plugins.py \
  tests/test_commit_checks.py tests/test_own_index.py
python devtools/build_plugins.py --check
python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
python plugins/dvtm/skills/components/scripts/components_index.py changed --base HEAD --strict
git diff --cached --check
python skills/commit-checks/scripts/check.py --staged
python skills/commit-checks/scripts/reach_gate.py phase --target origin/main \
  --state .planning/milestones/automatic-workflow-routing/evidence/phase-4/reach-start.json --summary
```

The test-first regression run exited 1 with 21 failures and 14 passing controls before the recovery edits. Original-reader probes also reproduced the numbered read, padded blank line, literal output marker, compound read, Git token, header-only, unresolved path, helper argv, guard overlap and missing preflight behaviors. The original package entry failed with ModuleNotFoundError. [Local check results](checks.md)

For a future unstarted, separately authorized freeze, run `python -B tests/workflow_routing/run_rehearsal.py --preflight --batch "$NEW_BATCH" --frozen-sha256 "$NEW_FROZEN_SHA256"`. This recovery tested preflight and its changed-takeover rejection locally. The replay verified the original native files, receipts, manifest and original-reader hashes before and after use. The public projection records hashes and fixture-relative paths. Raw commands, outputs, private paths and native streams remain local. Recovery used zero live model calls, new batches or independent review rounds.

## Bounded owner ruling

Hold Gate D and phase close. If the owner authorizes the plan's one replacement batch, first require a validated Claude collector and projector, offline fixture bindings for both harnesses and a freeze that records a write-capable sandbox in the disposable Codex fixtures. Keep the strict hand-off ordering and require attributable spec output in the prompt-hook slot. Run the full authorized matrix once with quota and both harnesses available. If Claude Code remains unavailable, the existing plan leaves Gate D open unless the owner makes an explicit written coverage amendment. [Plan §9](../../../notes/automatic-workflow-routing-plan.md)
