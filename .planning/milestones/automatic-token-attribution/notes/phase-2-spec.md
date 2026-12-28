# Keep journals replayable

## 1. Status
owner-decided (2026-12-28)

## 2. Basis
Plan 841d3294 §§0–10 and 001-plan.md, phase 1 record 002-phase-1.md at db90ec6b. The original draft alone had a plan review. This spec has no independent opinion. Phase 1 verified routing and preserved unknown Claude output. Its cost-source question points to 323 reach lines and 266 model lines in the 1034 additions. Narrow this change to binding selection in the paired capture script and reuse accounting, release helpers, review fallback and the installed replay fixture.

## 3. Obligations
|Source|Requirement|Discharge|
|---|---|---|
|§4 F2, §0|compatibility|§6 storage and public reversal|
|§§2,3,5,6|compatibility|§8 manual, automatic, probe, installation and privacy|
|§§7–10|compatibility|§8 old pair, rollback, review fallback and coverage|
|002-phase-1, desktop-usage-capture close and enforce-phase-token-tracking §6|compatibility|Preserve named scope, activation and unknown counters. No live claim.|

## 4. Standing rules
- A script change comes with a test. Run the installed pair via the public commands in §8.
- The plugins are rebuilt, and released under a new version. Bump and rebuild both packages, check inventory, digests and parity. Publication stays separate.
- A wording change says what prompted it. F2 exposed replay failure on fallback.
- Shared skills stay general. Explain the journal protocol in coders.
- Both agents read the same file. Inspect both skills, both harnesses and the review fallback. No transitional exceptions.
- Captures on the site are real output. Add prose only.
- The page that describes it is updated too. Update docs/coders.html and docs/token-accounting.html.

Incremental extension in .devtools/automatic-usage/model.orm.yaml. Define automatic_binding over opt-in, binding kind and supported journal state before consumer edits. Positive example, automatic request writes no manual entry and a new submit credits other/phase-2. Opposite, a manual assignment remains authoritative. arm and hook in usage_capture.py use the model via SCOPE_RULES. Reverse the rule in disposable installed copies, require a changed public outcome, restore and repeat, verify generated behavior and table equality with pinned GND.

## 5. Goal
Preserve exact identities and totals for all valid measured observations through supported transitions. Document omitted turns and isolate the known unsafe control.

## 6. Design
|Capability|Index queries|Decision|
|---|---|---|
|Storage|measure tokens from a live trace / automatic manual binding hook|Adapt coders.capture. Reuse its locking and coders.usage version 1 reader found by usage journal report unassigned phase.|
|Fallback|review subprocess journal / launch independent reviewer|Reuse review.rounds setup failure and required refusal.|
|Distribution|installed plugin parity / build plugins / GND rule decisions|Reuse plugins.build and plugins.parity, extend the existing projection.|

In skills/coders/scripts/usage_capture.py add a bounded binding lookup for a single key in the locked journal (about 65 lines). Store an opted-in project and activation under a separate automatic map keyed by worktree digest. Remove the manual key only on explicit automatic arm. Preserve unrelated keys, manual precedence, activation checks, historical rows and frozen open runs. Read the 3702285b null form as automatic without moving it during hooks. Do not infer intent from missing values in malformed bindings. Resolve under lock for submit, stop and orphan handling. Retain probe eligibility. Manual and automatic re-arms affect future submits. No inferred review binding. Keep manual-only consumers on their existing path.

## 7. Decisions
|ID|Question and cost|Ruling|
|---|---|---|
|D1|Separate automatic map. Older paired scripts skip automatic turns, a documented coverage gap preferable to unreadable history. | delegated (auto=true) approved 2026-12-28 |
|D2|Require explicit candidate re-arm before rollback from a null entry. No rewrite of stored runs. | delegated (auto=true) approved 2026-12-28 |
|D3|Use existing optional review fallback with visible setup_unavailable. Required setup still refuses. | delegated (auto=true) approved 2026-12-28 |

## 8. Tests
Use disposable repositories on beast-3 with notes/inputs/turn.json. For each package exercise 3 starting states × 2 paired clients × 2 harnesses per §4. Use Git objects at 245bee81 for old code and 3702285b for the null state. Preserve a prior measured manual turn, a new turn under the selected pair, and a measured turn after recovery. Reopen by digest, assert identities, exact totals, frozen labels, explicit manual continuity and no inconsistent bindings. Keep Claude transcript output unknown. Explicitly migrate before rollback and prove omission by the old hook. Separately require replay refusal for the raw old-on-null collision. Check optional review result, setup status and required refusal without real reviewers. Check guidance, GND reversal and restoration. Rerun phase 1 controls including concurrent and repeated events, probes and activation safeguards.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_usage_capture.py::test_automatic_hook_compatibility
```

dvt-verification {"driver":"codex","slow":{"command":"bash devtools/ci_local.sh parity","trigger":"after installed behavior changes and at close on beast-3","reason":"Focused offline parity for the two installed packages"}}

Require exit 0 with nonempty assertions, generated checks, export comparison, installed parity, strict index and workflow, staged and range replay, local and cumulative reachability, independent diff review and refactoring review.

## 9. Out of scope
No manual restoration or explicit review policy until phase 3. No live activation, release, launcher changes, native delivery claims or rewriting private history.

## 10. Size
dvt-estimate {"source":[100,550],"tests":[130,480],"fixtures":[1,30],"generated":[100,720]}

## 11. Approval instrument
Gate on this prose and the independent outcomes in §8. No comparison trials configured.
