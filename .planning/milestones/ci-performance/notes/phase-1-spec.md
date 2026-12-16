# One phase · dev-tools CI performance

## 1. Status
Owner-decided (2026-12-15) under the recorded auto delegation.

## 2. Provenance
[Plan ruling](../001-plan.md) binds r2 §§0–10. Gemini reviewed e52f2f06f5d0f3691aaece94a81ebc89feb58d56182f5501b15f2868c5cabd58 only. Neither this spec nor r2 carries a fresh opinion. Retain the nested pytest isolation in structured-prove-parsing/006-close.md.

## 3. Obligations

| Owner | Source | Discharge |
|---|---|---|
| D1 | §§0–4,6,9,10 | §6 timing replay and §8 real matrix tests before workflow edits (r1) |
| D2 | §§2–4,6,9 | §6 four workers, §8 measurements and refusals (r1) |
| D3 | §§3–5,7–9 | §6 pin order, §8 export and caller tests (o) |

## 4. Standing rules

- A script change comes with a test. Matrix, runner and both callers have success and refusal checks in §8. Keep paired expectations, inventory and empty transitional maps.
- The plugins are rebuilt, and released under a new version. Rebuild and check exports. No shipped skill or agent changes so no bump.
- A wording change says what prompted it. Document the 126-minute job and reproduction in CONTRIBUTING.md.
- Shared skills stay general. Scheduling stays in devtools.
- Both agents read the same file. Neither agent gains an instruction.
- Captures on the site are real output. No site captures.
- The page that describes it is updated too. Local CI instructions live in CONTRIBUTING.md. No public skill behavior changes.

## 5. Goal

Exit 0 on all checks, exact outcomes and zero skips in parity. Require median parity and peak macOS pytest each at most 90% of their matched baseline. No increase in Linux peaks or total compute.

## 6. Design

| Capability | Index searches and git grep | Choice |
|---|---|---|
| Overlap | parity, matrix, installed_probes and ThreadPoolExecutor | Adapt plugins.parity check() |
| Matrix costs | pytest scheduling, matrix timing, selection | New devtools/ci_matrix.py. Phase selection and installation routes have different inputs. See recorded decision. |
| Both callers | parity, matrix, plugin_parity.py | Reuse plugins.build and plugins.release |

First exercise replay and overlap before changing the matrix. In devtools/plugin_parity.py (25–95 lines) submit independent providers and routes to the same four-worker pool. Keep installed_probes(provider, requests) sequential per provider. Validate providers, solo then dual in catalog order. Keep worker-local environments and deadlines, join or cancel on error, reap child processes and remove workspaces. Compare complete observations separately from input digests.

In devtools/ci_matrix.py (100–230 lines) use pytest reports for node, path, phase, outcome, xfail and seconds. Bind each group to platform, Python, suite revision and run. Check the four groups against ungrouped collection with multiplicity. Use replay(training, validation) on independent traces with identical selections. Treat the two test_tools.py groups as indivisible and place intact remaining modules longest first with stable ties. Include collection and repeated cost. Preserve original selectors in gates.yml until evidence qualifies a move. Keep collection order. Document reproduction and limits (15–45 lines). Review the whole workflow before updating WORKFLOW_SHA256, then the complete runner before updating both caller hashes. Keep catalog checks, unconditional parity, trusted base, grant rules and local all-tests mode unchanged.

## 7. Decisions

| Decision | Ruling under delegation · 2026-12-15 |
|---|---|
| D1 | Partial reports could fabricate a gain. Withhold regrouping until the per-platform replay clears §9. |
| D2 | More workers change resource cost. Use four, keep private state and canonical errors. |
| D3 | A missing caller pin must fail. Recheck both against identical runner bytes. |

## 8. Tests

All commands run on beast-3 (o). Exit 0 for positives. Refuse corrupt input, swapped outcomes, a replaced ID or a missing probe even at equal counts.

- D1 first two hours. Run the plan's matrix command against tests/test_ci_local.py. Use six measured modules, one unseen, require lower peak on common costs, zero gain against self, exact membership and rejected overlaps. Compare real collections and outcomes on macOS and both Linux versions per §9. Keep subprocess settings local.
- D2 exercise provider and route overlap before workflow edits. Extend tests/test_plugin_parity.py for forced completion order, timeout cleanup, loss and substitution. Preserve existing unilateral and paired mutation tests. Compare 56 pairs and all 20 routes to baseline and the independent catalog. Alternate three idle baseline/candidate pairs of the plan's parity command with identical tools and caches.
- D3 run both caller suites, build, parity-base, export, strict index, release status, examples and staged/range checks. Run the full 3.11 suite once per plan §9. Hosted confirmation remains separate.

## 9. Out of scope

No new runner, trigger, shared skill, cached result, release or skipped test. No invented platform evidence.

## 10. Size

dvt-estimate {"source":[125,370],"tests":[115,310],"fixtures":[0,0],"generated":[10,400]}

## 11. Approval instrument

Use [the delegated byte-bound ruling](phase-1-gate.md), private measured entry and completion, test first, independent Gemini phase review, refactoring review and manual checks. Close separately after evidence, question sweep and Gemini review.
