# Phase 6 · Compare implementations of the same brief

Owner-decided by delegation under auto=true on 2026-12-14. Offline corpus only.

## 2. Provenance

Plan bb213bef §§0–10 for #142 proposal 7, agent-quality/008-close.md Q3–Q6, development-token-accounting close sweep and 006-phase-5.md at 6abb8daa. T8 is an owner-accepted residual. Admission under existing grace and phase readiness exited 0. Use the released 0.2.14 procedure.

## 3. Obligations

| Binding source | Obligation | Verification |
|---|---|---|
| O8, P6A | Distinct coders, common base, brief, requirements, locked tests, allowed paths and budget. Isolated candidate evidence through existing trials and milestone tracks | T1–T3 |
| O4, P6B, Q5 | Recompute outcome, additions, deletions, elapsed time, reproduced findings and measured token buckets with coverage | T1–T4 |
| §2, P6C, R6 | Honor local opt-in, sampling, caps, retention, private logs and explicit adoption boundaries | T5–T6 |
| §5, O10, R7 | Shared delivery, paired checks, coders and milestone guidance | T7 |
| §9 G6 | Two offline candidates on identical inputs yield independently recomputed metrics. A missing test, incompatible base, unknown token count or absent consent changes eligibility or reported coverage. No hidden launch or adoption. | T1–T7 |

## 4. Standing rules

Separate policy from observation by distinguishing intent, eligibility and measured results. Preserve existing authority for consent, concurrency, retention and patch adoption. Keep private evidence local using a bounded export and disclosure controls. Reuse the existing verifier for attribution, scope, track and accounting facts. Ship both plugins together with paired positive and refusal controls.

A script change comes with a test for each path. The plugins are rebuilt, and released under a new version through local bump with no publication. A wording change says what prompted it through unpaired or unmeasured comparisons. Shared skills stay general across projects and layouts. Both agents read the same file with verified commands. Captures on the site are real output or omitted. The page that describes it is updated too in coders and milestone documentation and examples.

## 5. Goal

An owner can compare outcomes of two implementations without paying for an experiment or handing over selection. Show what was measured, what failed, what was skipped and which denominators support comparisons.

## 6. Design

| Searches | Decision |
|---|---|
| phase trial / execution trial | Extend coders_tool trial execution and import. Preserve older rows as incomplete where necessary. |
| coder pool / trial_of | Consume existing isolated tracks and their primary links. Respect the current pool admission and reservation rules. |
| token bucket / usage reporting | Reuse coders usage accounting and its missing-value semantics. |
| comparison report / locked tests | Extend the existing report with a versioned evidence path. Use committed locked inputs and independently check results. |

Refresh component searches before definitions. Use one shared, read-only comparison command. Bind the evidence for a primary and each trial to the same approved inputs. Check actual identities and immutable digests, isolation, test coverage, execution budget, attempts and final outcome. Derive changed lines from the candidate changes. Make failures visible. Distinguish absent reviews from a reproduced zero count. Keep observed zero distinct from unknown tokens. Use per-metric coverage and matched denominators. Do not imply cost equivalence. Provide a reproducible offline example with independent expected values and explicit limits of evidence replay.

The comparison cannot run candidate code, modify a ledger, launch or adopt a coder. Existing authorized trial producers can record comparison evidence. Do not add a pool or spend path. Keep historical reports readable. Honor reservations, explicit local consent, concurrency caps, ownership of evidence and existing primary-only adoption rules. Raw commands, prompts, logs, user paths, private session identifiers and patches stay out of public summaries.

## 7. Decisions

Q5 selects matching inputs and independently checked evidence. Exclude incompatible pairs and explain the mismatch. Show missing measurements and narrow the corresponding coverage. Never rank candidates by missing data or select a winner. Synthetic fixtures may invoke controlled local test doubles in disposable copies. No paid trial, actual coder launch for comparison, client activation or consumer change.

## 8. Tests and verification selection

| Test | Expected contract |
|---|---|
| T1 | Two distinct isolated offline implementations on one locked brief produce a matched pair. Independently recompute each metric, outcome and denominator. |
| T2 | Mutate each required binding or remove a test. Refuse invalid evidence or explicitly remove comparability. Reject duplicate identities, cross-linked results and stale digests. |
| T3 | Preserve failed, skipped, incomplete and historical outcomes. No repeated import, retry or duplicate row inflates coverage. |
| T4 | Exercise observed zero, partial and unavailable tokens, missing reviews, reproduced classes, elapsed time and nontrivial line changes. Use matched denominators. |
| T5 | No consent, exhausted capacity, wrong primary, missing eligibility and concurrent reservations cannot launch, adopt or silently score a new pair. Retain existing workflow and pool controls. |
| T6 | No hidden execution or write from report or preview. Test seeded private data, malformed inputs, retention and both workflow producers. |
| T7 | Verify installed examples, both plugin deliveries and mirrored refusal mutations. Check inventory, pins and empty transitional maps. |

V1 covers T1–T6. V2 and additional focused checks exercise existing callers. V3–V6 cover T7. V7–V11 cover component, staged, range and attribution checks. Retain cumulative and phase-local reach and repeat strict comparison against phase start. Hosted matrix stays at close on main.

```bash
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_trial_comparison.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_coders.py tests/test_phase_trials.py tests/test_phase_trial_rules.py tests/test_usage_reporting.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'trial or comparison or coder or usage or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
uv run --no-project --python 3.11 python plugins/dvtm/skills/coders/scripts/coders_tool.py check --base origin/main
```

## 9. Out of scope

No live qualification, private history import, paid comparison, release publication, winner selection, deployment or merge. The final audit uses retained authorized public snapshots only.

## 10. Size

Estimate 500–1000 implementation lines, 450–1000 tests and 100–250 guidance and parity lines excluding generated output. Record differences.

## 11. Approval instrument

Delegated approval binds the isolated T1–T7 corpus before implementation. Establish failing cases first. Use the approved supervised driver and Gemini 4 Neon high reviewer. Retain the two-call gate and 16-call overall ceilings.
