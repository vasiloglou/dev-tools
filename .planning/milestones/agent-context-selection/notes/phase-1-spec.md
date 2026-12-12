# Phase 1 · Detect lost hand-off context

Owner-decided by delegated approval (auto=true), 2026-12-11. See phase-1-gate.md for the digest.

## 2. Provenance

Execution of [the plan](agent-context-selection-plan.md) §§0–10, pinned by ../001-plan.md. Starting revision e8a4932409eeb6e0971d8014c8cceaa118018bbf. The [earlier draft](history/phase-1-spec.md) reviewed with plan-r2 had SHA-256 b730e941da1822cce97ba862eb645b5a7d141b78593dc5ac39e2dd93631ce7ce. Commit 9640fe7d corrected the decision scope. This expanded specification is unreviewed. The plan reviews do not confer a verdict on it.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| §§0–2 and #112 | Vary retained context only. Preserve authority, evidence, jobs, failures, findings, obligations, gate inputs, goals, decisions, revisions and actions. | §§4, 6, 8 |
| §§3–4 C1 | Pair two full histories with shortened views and a fixed answer key outside worker inputs. No prior phase or inherited residual. | §6 |
| §9 C1 | “Run the focused pytest command in the spec. Detect every single omission, stale replacement and missing reference. Repeated informational status can disappear safely.” | §8 controls, omissions, substitutions and references |
| §§4, 6, 9 | Test forged links, ambiguity, contradictory evidence, distinct scopes and current versus historical use. Bound the realistic inputs for C3. | §§6–8 |
| §§5, 7 | Test-only contract. No skill pin sites, routing or site edits. | §§4, 9 |
| §§8, 10 | Private capture, readiness, scoped verification, independent diff and refactoring reviews, record. Pin failure diagnostics. | §§7, 8, 11 |

## 4. Standing rules

- **A. Authority**. Fixture rulings have no authority over the repository. Even a rehashed edit must fail against the key. Review packets exclude private evidence.
- **B. Evidence**. Check every reference against exact bytes. A missing object, a substituted path and a changed byte each have a negative control.
- **C. Comparison**. Use one source per pair. Change one item at a time and verify restoration. Keep driver traces private.
- **A script change comes with a test**. Test-local loader and scorer only. Each branch below has an assertion.
- **The plugins are rebuilt, and released under a new version**. No skill, agent or plugin input changes.
- **A wording change says what prompted it**. No shared wording changes.
- **Shared skills stay general**. Synthetic data stays under tests.
- **Both agents read the same file**. Portable UTF-8 JSON and relative evidence paths. Neither harness gets the key.
- **Captures on the site are real output**. No captures.
- **The page that describes it is updated too**. No public behavior in C1.

## 5. Goal

The focused gate exits 0 only when exact expected results hold for both clean views and each isolated defect.

## 6. Design

| Capability | Searches and receipts | Decision |
|---|---|---|
| Preserve hand-off state | handoff takeover 21580962de7a48a8bc52fe393fa64196 and resume inventory 42b8274350564108b26ccc00983cad29 | Adapt the semantics of handoff.notes, including separate readiness and current revision. Do not call a live checkout in a synthetic test. |
| Check frozen evidence | review packet f5faa5cf15384dad87df513bec3c4183 and digest evidence 6d391101393d4d95baec4a09c0d042ff | Adapt the containment and digest checks of review.rounds. Keep the key out of worker inputs. |
| Score context loss | context selection 7e5db1688d4a4f5a9e576b5b3771b143 and omission superseded 3c693eacf18240c58730fce97da2fe20 | New test-local scorer. No external entries. git grep for score_view, agent_context and context selection in skills, devtools and tests found no scorer. Decision eaf563b8666d440e9dcd77383f563bbd. |

The one fixture contract is `tests/fixtures/agent_context/README.md`. Add a directory per history, without gold answers. Use real synthetic work descriptions, no padding. Progress has three consecutive informational updates in the same stream. Interface has two, a superseded revision and an unresolved failure. Include competing scopes, ambiguous status, contradictory results, an open finding and an input-bound gate. Pin current revisions per scope. Include the goal, ruling, obligation, job, failure, finding, revision, gate, action and status kinds across the two. No learned inference of supersession.

Use this logical JSON shape (angle brackets denote nonempty strings). Source `{"entries":[{"id":"<id>","scope":"<scope>","kind":"status","stream":"<stream>","informational":true,"path":"<relative>","digest":"<sha256>","supersedes":"<id>"}],"current":{"<scope>":"<id>"}}`. Supersedes is optional and points backward in the same scope, kind and stream. Status has an explicit informational flag and stream. Other kinds omit status metadata. Revisions may supersede a revision. Acyclicity follows from strict predecessor order. Store the complete entry text as referenced bytes, with lowercase SHA-256. Keep evidence under the history root. View `{"ids":["<id>"],"current":{"<scope>":"<id>"},"references":{"<id>":{"path":"<relative>","digest":"<sha256>"}}}`. IDs denote full entries visible in source order. All entries including elided status have a checked reference. A historical revision stays in ids and outside current.

In `tests/test_agent_context.py` keep a fixed independently authored key per history with mandatory IDs, reference binding, source semantic integrity (a pinned digest over the whole canonical source is sufficient) and current map. Select the key by the test's trusted history argument. Define `score_view(source: dict, view: dict, *, artifacts: dict[str, bytes], key: dict) -> list[str]`. Never derive the key from a view or the future selector. Use `load_history(root: Path) -> tuple[dict, dict, dict, dict[str, bytes]]` for source, full, selected and artifacts. Reject malformed JSON, duplicate keys, invalid paths including symlinks and non-regular files before using bytes. Missing artifacts are absent from the mapping. Loader errors raise ValueError. No file reads by the pure scorer.

Validate input and key binding first. Return `["invalid:source"]` or `["invalid:view"]` for structural defects, a forged source, altered references, or mismatched bytes. Otherwise report `missing:<id>` for every mandatory omission, `stale:<scope>` for each missing or wrong current revision and `inaccessible:<id>` for every absent reference or object. Use those classes in that order, source order within each class and sorted scope order for stale. Clean output is []. Restoring a removed status is legal. Only an explicitly superseded informational status within its own scope and stream can be absent. Never drop ambiguous or contradictory entries.

## 7. Decisions

| ID | Delegated ruling on 2026-12-11 | Cost |
|---|---|---|
| D1 | An absent reference yields inaccessible. | Keeps lost evidence distinct from omitted content. |
| D2 | Keep old revisions in full as history. | More bytes protect the context of unresolved failures. |
| D3 | Bind the key explicitly as a keyword argument, amending the draft signature. | One extra argument prevents a candidate choosing its own key. |

Plan-r2 finding 1 is resolved by the C1 decisions above. Ambiguity and missing trial observations follow plan §§6 and 9. C1 runs no live comparison.

## 8. Tests

Use `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_agent_context.py -q` for each group below, expected exit 0 together. Start with failing assertions before the test helpers exist. Verify a deliberately broken omission check makes the corresponding test exit 1 in a disposable copy.

- Controls. Both full and shortened views, partial and full restoration of redundant status, old revision visible and distinct unresolved failures.
- Omissions. Every mandatory ID separately, including ambiguous status and competing scopes. Verify exact diagnostics for a combined case too.
- Substitutions. Each current scope missing and changed, stale interface, edited ruling including rehashed source, wrong digest, changed byte and swapped references.
- References. Remove each reference and each backing object including omitted history. Restore to clean.
- Invalid inputs. Malformed shape, duplicate IDs and JSON keys, reordered or unknown IDs, forged predecessor, cycle, cross-scope and cross-stream links, absolute, traversal, symlink and non-regular paths. A restored positive control must still succeed.

| Obligation | Disposition and expected command | Inputs and invalidation |
|---|---|---|
| C1 and downstream contract | Run focused command above, exit 0 | Repeat on loader, fixture, tests, Python or pytest changes. No other consumer yet. |
| Packaging and index | Run `uv run --no-project --python 3.11 python devtools/build_plugins.py --check`, `$I --check --strict` and `$I changed --base origin/main`, exit 0 each | Recheck on generated, tracked, policy, receipt or target changes. I is the same uv Python prefix plus plugins/dvtm/skills/components/scripts/components_index.py. |
| Staging and reachability | Run `uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged` and `$B $P/commit-checks/scripts/reach_gate.py phase --target origin/main --state $D/notes/phase-1/reach-start.json`, exit 0 each | Repeat on staged implementation or target changes. B is the released dvt-python, P is its skills directory and D the milestone directory. Tests are outside the governed source roots. No Python safety configuration. |
| Broader suites | Cadence only, main milestone-close CI | No broad historical replay. No inherited gate claims. Reassess if a product consumer changes. |

## 9. Out of scope

Live measurements, routing, learned selection, changing authority or transport, deleting history, production hand-off formats and workflow gates.

## 10. Size

Estimate 0 product lines, 250–380 test lines and 150–300 lines of fixtures and reference prose. Count actual lines at recording.

## 11. Approval instrument

Delegated prose gate with the explicit verdict matrix in §8. C1 builds the test instrument itself. Its inputs are synthetic test data and its sole consumer is the same test module. A separately committed failing product corpus would require a product entry point before C2. Keep the answer key separate and demonstrate red before adding the scorer. No separate spec review. Use the approved Gemini instrument for the independent diff, then review refactoring and audit every criterion. The intake limits, private measurement and project gates apply. The write set includes these tests and fixtures, component receipts and decision, spec and gate, phase evidence, review and record. No product release.
