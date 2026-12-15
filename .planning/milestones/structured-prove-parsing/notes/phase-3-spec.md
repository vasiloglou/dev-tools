# Phase 3 — Prove validators and distribution

## 1. Status

Proposed under delegated approval after C2. The owner waived phase-specific usage gates. Use Gemini evidence under ruling 002.

## 2. Provenance

[Plan](structured-prove-parsing-plan.md) §§1–9, the two preceding phase records, the earlier prove-experiments close, PR 163 installation findings and the project rules. Use the integrated main revision and recheck drift before close.

## 3. Obligations

Cover trial registration and close, branch names, decision facts, digest and revision readers, inherited phase order, reduced event replay, fixture promotion and the fictional lending oracle. Compare exact detected scores as well as the verdict and exercise inheritance with both enforcement modes. Preserve invalid JSON rejection, frozen evidence, GND interfaces and existing public envelopes.

## 4. Standing rules

- **One interpretation.** Reuse the pin reader for SHA-256 and the phase normalizer for ordering. Leave general planning and premise parsing outside the Prove grammar.
- **No regular expressions.** Use exact ASCII productions in Prove. Inspect the source inventory and local callees with AST and exercise the live command paths with a runtime guard. Check compiled objects, aliases and forbidden fallbacks. A dynamic or external dispatch needs a recorded boundary.
- **Visible failures.** Exercise malformed and missing values. Preserve refusal signals and advisory notes. Do not silently coerce malformed values.
- **Compatibility.** Keep the public API, generated layouts, both synced clients, locked fixture format, measurement priority, coverage gaps and lending domain.
- **A script change comes with a test.** Run the negative controls on the prior revision first.
- **The plugins are rebuilt, and released under a new version.** Use the release tool for generated mirrors and proposed version only. Keep the reviewed runner pins synchronized.

## 5. Harvest and reuse

Reuse _trial_id, _pin_digest, norm_phase, phase_key, _execution_require and the existing installed phase probes. The general decision register pattern belongs to planning. Use a literal first-column parser for trial facts. Review four generated layouts, the upgrade and sync cases and the walkthrough. Confirm the component index after changes.

## 6. Grammar

Parse numeric phase segments separated by literal dots. Require one to four nonempty decimal fields. Preserve CLI normalization and require canonical prior spelling for inheritance. Branches have exactly trial, the requested phase and three ASCII digits separated by slashes. Decision rows start with a leading pipe and a complete DEC- plus three ASCII digits in the first cell. Require 64 lowercase hexadecimal characters for pins and 40 or 64 for revisions. Event deletion accepts remove-event- followed by zero or a positive ASCII decimal with no leading zero, bounded by the current list. Preserve remove-note. Apply the same decimal text production in the standalone lending oracle, preserving the integer policy.

## 7. Decisions

Use only the standard library. Restrict this audit to Prove-owned syntax and its direct and delegated validators. Shared command routing, subprocess adapters, generic planning files, GND internals and JSON decoding are outside the grammar. Independent review must check the boundaries. Reuse the authorized two-round limit.

## 8. Frozen cases and expected outcomes

| Production | Accept | Refuse |
|---|---|---|
| Trial | EXP-001-a | EXP-٠٠١-a, EXP-001--a |
| Branch for 04 | trial/04/007 | trial/04/７７７, trial/04/007/, trial/4/007 |
| Decision facts | DEC-007 in first cell | DEC-07, DEC-００７, missing closing separator |
| SHA-256 | 64 lower hex | 63, 65, uppercase, wrong type |
| Revision | 40 or 64 lower hex | 41, 63, Unicode lookalikes |
| Prior phase of 04 | 03, 03.1 | 3, 03.01, 03., 04, five fields |
| Delete from two events | 0, 1 | 2, 00, -1, １, blank, non-string, 5000 digits |
| Lending desk text | 0, 12 | 00, +1, １ |
| Installed measurement | actual numerator and denominator for all three outcomes | alter just the displayed count |
| Inheritance | covered, changed, damaged link under both modes | remove advisory evidence alone |
| Audit | live inventory, one parse per role | imported alias, compiled matcher, delegated call, extra parse, legacy reader |

Run mutations separately on each provider. Require the intended diagnostic, preserve unchanged registrations and replay fixtures during read-only checks and keep the fictional example's inadequate measurement visible.

## 9. Outside scope

No GND changes, owner policy changes, negative integer rule, clock boundary work, broad Markdown support, release, tag or merge.

## 10. Size

Estimated 80–140 implementation lines and 120–230 test lines before generated files and index changes.

## 11. Approval instrument

Use §8 as the frozen corpus. Delegated owner gate before production edits. Keep the existing review and publication boundaries.

## 12. Verification

Run the following commands on the designated remote machine with the pinned GND. Require exit 0, nonempty test selections and no required skips. Check reach evidence, changed components, the PR commit range and GitHub checks. Full CI only at milestone close.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py -k prove_parser_contract -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py::test_wave_accept_alternate_review_receipt_override_and_replay -q
```
