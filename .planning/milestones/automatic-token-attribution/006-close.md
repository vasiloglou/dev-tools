---
milestone: automatic-token-attribution
station: close
skill: dvtm:process-milestone
scope: close
date: 2026-12-28
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_turn_routing"
    exit: 0
    output: "4 passed in 1.59s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_hook_compatibility"
    exit: 0
    output: "28 passed in 40.27s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_reporting_restoration"
    exit: 0
    output: "52 passed in 59.69s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_branch"
    exit: 0
    output: "4 passed in 7.18s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_planning"
    exit: 0
    output: "26 passed in 29.03s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_model"
    exit: 0
    output: "8 passed in 8.69s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py::test_automatic_attribution_guidance"
    exit: 0
    output: "1 passed in 0.06s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_reviews"
    exit: 0
    output: "4 passed in 9.23s"
  - command: "grep -F -c 'delegated (auto=true) approved' .planning/milestones/automatic-token-attribution/notes/close-ruling.md"
    exit: 0
    output: "1"
slow_cadence:
  command: "bash devtools/ci_local.sh parity"
  trigger: "after installed behavior changes and at close on beast-3"
  reason: "Focused offline parity for the two installed packages"
evidence:
  - path: .planning/milestones/automatic-token-attribution/001-plan.md
    sha256: 529bf8dda5faebf3353a3510054dedd67e4186223edd428df938573ba2e4faf9
  - path: .planning/milestones/automatic-token-attribution/002-phase-1.md
    sha256: 6e055dab8d13ab6bb36d1407d31b6612cbd6edeb0e674def3a9e90ec756047fb
  - path: .planning/milestones/automatic-token-attribution/004-phase-2.md
    sha256: e12a1158c827b654a19c99745b8eb6e506555e54877a62792ed3aba2893a57bc
  - path: .planning/milestones/automatic-token-attribution/005-phase-3.md
    sha256: f12a98d3e8ab19067474890c3ec17be62d4b09f41b2047ef74fdf9c63084ed01
  - path: .planning/milestones/automatic-token-attribution/evidence/close/attestation.json
    sha256: 6b05e5d19a5dbb9c6344f9f9d87cf9036ead80afba4a4b9a3f5cfdabf68f5483
  - path: .planning/milestones/automatic-token-attribution/evidence/close/verification.json
    sha256: 384da81977537b5f43d47a635ba2d5de7553b26361adf10565e05a52429ca8c5
  - path: .planning/milestones/automatic-token-attribution/notes/automatic-token-attribution-plan.md
    sha256: 841d32942bf4fb89826e1a955cd577f7b180309fbbf78e86ddbe578239adcdba
  - path: .planning/milestones/automatic-token-attribution/notes/close-delegation.md
    sha256: c1433fc45c99afc0568d427001e50007ce39713069086dbc6ccc8ec2c148c4d4
  - path: .planning/milestones/automatic-token-attribution/notes/close-ruling.md
    sha256: 0c765be198a72ecb0bdb9fc8be7362b9fa997d0c7497c9d5aaeb1f1c663a80a5
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/close-r1/BRIEF.md
    sha256: ac7003871795c6a186b8cb41b96aad27852a2fab072613fcc8fbc6c260dc3fda
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/close-r1/FINDINGS.md
    sha256: b5fd4727344ed2d9ad64473cf88cecc3062b720b15ffba5f017fbefda8c86e46
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/close-r1/brief.json
    sha256: f4ed6445f3dc5c6bdb96f2e8a5d3932faddea6da0a9522457cbba87c8c3fcbe7
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/close-r1/review.md
    sha256: 400aaddf23a551d979236e405795236c503a65b86cfc6401f2e0b7cc52a2bd9a
  - path: .planning/milestones/automatic-token-attribution/notes/reviews/close-r1/run.json
    sha256: 86eb9f3770d541bafc112a09ce94388b2403b307bee1b376c0fc1bec15ca75b0
---

# Claim

All three phases completed locally. On b3a56bb4b8cc503abd5a4192d27dcc7acbc88023 the installed hooks routed the named example to other/phase-2, preserved supported journal history, and restored prior reporting after eligible manual completion. Review credit requires explicit scope. The change is prepared in the local 0.3.14 plugin builds.

## Milestone records

- [001-plan.md](001-plan.md) records the plan gate and original draft review.
- [002-phase-1.md](002-phase-1.md) records submit-time routing and the Claude output amendment.
- [004-phase-2.md](004-phase-2.md) records version compatibility and the hash of the rejected record on the local evidence branch.
- [005-phase-3.md](005-phase-3.md) records restoration, explicit reviews and the governed repair.
- [Close verification](evidence/close/verification.json) contains the integrated proof selection and dispositions.
- [Independent review](notes/reviews/close-r1/review.md) and [ledger](notes/reviews/close-r1/FINDINGS.md) retain the opinion and its disposition.
- [Close ruling](notes/close-ruling.md) binds the [attestation](evidence/close/attestation.json) under [delegated authority](notes/close-delegation.md).

## Gate output (verbatim)

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_turn_routing
4 passed in 1.59s
exit 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_hook_compatibility
28 passed in 40.27s
exit 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_reporting_restoration
52 passed in 59.69s
exit 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_branch
4 passed in 7.18s
exit 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_planning
26 passed in 29.03s
exit 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_model
8 passed in 8.69s
exit 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugins.py::test_automatic_attribution_guidance
1 passed in 0.06s
exit 0

uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_attribution_reviews
4 passed in 9.23s
exit 0

grep -F -c 'delegated (auto=true) approved' .planning/milestones/automatic-token-attribution/notes/close-ruling.md
1
exit 0

bash devtools/ci_local.sh parity
plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=6ce77ee4066d17100b63b7f8ee74eb171c8c26fc67052f29f4b1711588a1912c
exit 0
```

The eight selected commands ran again on beast-3. No full suite or CI dispatch. Generated outputs, export comparison, strict component index, reachability, coder attribution and replay of main..HEAD exited 0 on the integrated candidate. The earlier staged gates are cited in each phase record.

## Refuted premises

An exact named request could lose to an unrelated approval. An old hook could record unreadable scope while import still exited 0. A final check alone left manual mode active. The fixes freeze scope on submit, keep the marker out of the manual map and use a guarded final operation. A completed administrative prompt does not replace a governed admission. The original plan’s five-output assumption is retired for Claude transcript data by the explicit phase 1 amendment.

## Independent review

Claude Code Fable 5.2 at high effort returned APPROVE on efe2319b. The driver verified six hashes for the approved plan, four numbered records and close verification. The tenth execution review found three completeness items and no wrong result on a supported path. The findings ledger binds each item to its evidence. These dispositions supplement the reviewed verification without altering its bytes.

**F1. Mixed-version coverage.** The permanent matrix did not combine a saved marker and a 0.3.10 manual writer. At efe2319b on beast-3, python -B ../close-mixed.py exited 0 in the disposable fixture. To repeat, take each installed package and each harness. Arm the candidate automatically. Arm fixture/phase-9 for implementation with each of the candidate and 245bee81 pairs. Feed the old pair a measured submit and stop. Compare the automatic map to its saved value after both operations. Restore using the candidate with the completed ID, submit the named example, then replay and reopen by digest. All eight combinations preserved the marker and returned to unknown. Each report had exactly the manual and resumed observations and one driver observation. The owner carries permanent matrix coverage to the next compatibility fixture update.

**F2. Citation and scope.** The reviewed sweep incorrectly attributes the amendment to the first replay note. That note records the failure. The authority is [the owner’s reply](notes/auto-intake.md#L17), [the phase 1 ruling](notes/phase-1-ruling.md) and [the amended spec](notes/phase-1-spec.md). They require five known output tokens only for Codex, with one unknown output row for Claude. Both have 30 fresh and 10 cached input tokens. The original MVP sentence is retired to that extent. The plan named eight operations. Phase 3 repair fd11009a added a ninth, renew_activation, in response to F2 of phase-3-r1. It preserves manual-only recovery and renews the activation on a role switch when automatic reporting was previously selected. The second phase 3 review covered it.

| Transition | Observed result |
|---|---|
| Legacy completion and no intervening prompt | Guarded restore succeeds. The next ordinary row is unknown. |
| Governed admission followed by completed administrative work | Wait for stop. Restore the admitted proof after acceptance. Administrative rows remain manual. |
| No prior opt-in | Keep manual mode. |
| Pending driver | Refuse until no driver remains open. An abandoned row can block indefinitely. |
| Failed or interrupted turn | Keep the current assignment. |
| Intervening assignment or role switch with saved opt-in | Old proof cannot release the current assignment. |
| Later driver, replacement or later admission | Superseded proof refused. |
| Later failure or interruption | No release with the earlier proof. |
| Retry after release or re-arm | Old check and release remain unavailable. Public attestation still replays. |
| Automatic, legacy null, unarmed or implementation-only optional review | Answer retained without measurement. Required setup still refuses. |
| Explicit review assignment | Measured review row, zero additional driver rows. |

**F3. Post-record and integration checks.** All the following commands exited 0 on beast-3 at efe2319b, which adds only the reviewed close verification to the integrated head. The three phase records left post-commit checks pending. At db90ec6b, 9ffb10e8 and b3a56bb4 respectively both the strict index and coder commands exited 0 with 6, 1 and 2 counted commits. At efe2319b the same commands counted 9, 3 and 2 respectively, with zero refused and no outstanding index entries. The full range here is a per-commit replay of focused checks.

```sh
S=$HOME/dvt-gnd08.Zqk3gA/provider039/dvtm/skills
for b in 901b424b435684d9e2c6f0f1aa478eb061439419 8270ae6783deb7db72b48670960f0c4a2db15900 33ee4de01c8c9e9965ed61c5ba137a8659026517
do
  python plugins/dvtm/skills/components/scripts/components_index.py changed --base "$b" --strict
  python "$S/coders/scripts/coders_tool.py" check --base "$b"
done
python "$S/coders/scripts/coders_tool.py" check --base 3702285b1cf5ff3ebc5819a6b93378f0f0b07bfc
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base main HEAD)"
python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
python plugins/dvtm/skills/components/scripts/components_index.py workflow-check --workflow milestone --target automatic-token-attribution/phase-03 --verify-stdin --scope-from-index < ../queries.json
python "$S/commit-checks/scripts/reach_gate.py" phase --target main --state .planning/milestones/automatic-token-attribution/notes/phase-3-REACH-START.json
python skills/commit-checks/scripts/check.py --range main..HEAD
bash devtools/ci_local.sh parity
```

The parity output quoted above matched on both revisions. The gate covers 208 installed paths and 61 executable pairs, with zero skipped. Delivery remains outside that observation.

## Open-questions sweep

**Which hook versions can safely record automatic usage?**

Resolved. In 004-phase-2 and the compatibility gate the candidate paired scripts support the separate marker and the PR null binding. Explicit candidate arm migrates the null form before rollback. The 0.3.10 hook skips the new marker, with an omission, and must never write against an unmigrated null entry. The isolated negative control proved replay refusal. Use the matching supporting pair for both events.

**Which live delivery assumptions remain unverified?**

Accepted residual for the owner. Live desktop submit, stop and fallback delivery, actual command prompt spelling, historical repair and retroactive measurement remain unverified. The synthetic replay in 002-phase-1 and 004-phase-2 does not establish them. Deployment needs separate selection and a released pair.

**What assignments survived finalization and why?**

Resolved. The restoration gate and phase 3 record show a prior opt-in resumes only on accepted matching manual work with no pending driver. Manual-only sessions, competing assignments, failed turns and stale evidence leave the current state in place. Restoring never reopens a prior driver check. The workflow calls restore after proof consumption and excludes supervisor state.

**cost-source — next planning decision or close. Source grew by 1034 lines against 460. Reach dispositions contributed 323 lines, GND data 266, the hook 356 and the remaining metadata, pages and guidance 89. Limit later additions to the existing binding and review consumers, reuse the same installed replay fixture and retain the required version matrix.**

Resolved. 002-phase-1 accounts for the 1034 additions including 323 reach and 266 model lines. Phase 2 reused the paired reader and review launcher, limiting additions to 398 source lines against 550. Phase 3 reused the same hook and public replay fixtures.

**At close reconcile the first example's output expectations with the owner amendment for Claude transcripts.**

Resolved. The owner amendment in notes/auto-intake.md and notes/phase-1-ruling.md controls. The first replay note records the failed assumption. Both harnesses reported 30 fresh and 10 cached. Codex reports five output tokens and Claude transcript output remains unknown. See routing and 002-phase-1.

**Phase 2 F1 — Owner at close to decide treatment of manually edited bindings with missing project or unknown keys. No supported writer produced these.**

Carried to the owner. No examined arm writer through 245bee81 produced these hand-edited states. Missing project or extra fields cause refusal. Do not synthesize identity or repair live data. Target — A separately authorized historical journal recovery decision if imports of nonstandard manual state are needed.

**Phase 2 F2 — Phase 3 reviews must retain the installed null-binding review guard regression for both harnesses.**

Resolved. The reviews gate uses both synthetic clients in both packages with the exact 3702285b arming pair. Optional answers survive without measurement and the journal is unchanged. Explicit review arming restores measured review credit.

**Phase 2 F3 — At close account for the correlated automatic_binding inputs. Phase 3 must independently exercise prior opt-in and current manual state.**

Resolved. Phase 2 F3 is a limitation of the evidence. Reversing opt_in changes behavior but redundant facts are not independently necessary for valid markers. Phase 3 separately exercised an implementation with and without prior automatic state, a stale activation, a competing assignment and an open driver through the public restore command.

**Phase 3 r1 F4 — At close distinguish the installed rule reversals from requirements already enforced by earlier guards.**

Resolved. 005-phase-3 reports the deletion control. Four requirements were redundant over the prior 44 cases. The installed rule reversals for saved opt-in, role change and explicit review assignment change behavior. Other conditions may be guaranteed upstream.

**Phase 3 r2 F1 and F2 — Owner to consider separate recovery for abandoned drivers and interrupted administrative prompts. Both can retain manual credit.**

Carried to the owner. An orphaned open driver or later interruption leaves manual attribution active. The approved contract prevents an automatic switch after ambiguous or incomplete work. Stop before ordinary prompts and check active work. Never discard a pending turn. Target — Separate manual journal recovery policy before any automatic cleanup.

**Phase 3 r2 F3 — At close check all delivered terminal instructions and assign permanent regression coverage.**

Carried to the owner. All 15 files contain the terminal and separate review journal instructions at close. Removing a paragraph escaped the focused guidance test in 005-phase-3. File parity still detects changed delivered bytes. Target — Next guidance coverage change for manual workflow finalization.

**Phase 3 r2 F4 — Record the simulated unsupported Git option and its diagnostic boundary before a first commit.**

Accepted residual for the owner. On a simulated unsupported show-ref option before a first commit, restore refused and stderr included the worktree path. No actual old Git version was tested. The manual guide requires a committed record before restoration.

## Refactoring review

None needed at close. The phase work consolidated lookup, proof reads and review validation in the existing paired scripts. The integrated checks found no additional duplication requiring a change at close. The two installation exports stay generated.

The phase records name the bounded evidence readers, shared binding lookup and locked restoration. The retained limitations and follow-up owners appear in the sweep above. No unresolved structural change is required for the accepted outcomes.

## Close ruling

The owner delegated close under auto=true. Codex applied that authority separately from the tests and review. The ruling accepts these replay results and the listed residuals. It grants no publication or deployment authority.

## Boundary

The verified launcher and existing settings were left intact. A stale hook can omit automatic turns. Never roll back an unmigrated null binding. A failed restoration can leave implementation credit active. Use a separate review journal, finalize outside hooked prompts and check the result before ordinary work. No live delivery, historical relabeling, PR acceptance, merge or release is claimed.

## Open questions

None.
