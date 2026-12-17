# Phase 1 · Match numbered findings

Implementable once the delegated ruling and driver entry are verified. Implementation requires measured entry.

## Provenance

Plan sections 0–10, revision e8ae8553, SHA-256 e9568757fa0d2b137b8ca286581fcf9742a21033a8e1aedf9b59f08126a92c0d. Kimi reviewed those exact plan bytes in plan-r1. No findings. Record 001-plan.md binds that plan. No independent spec review claimed.

## Obligations

| Source | Requirement | Discharge |
|---|---|---|
| §4 O1, #178 | REQ-178 | Two findings through status, then twelve across headings. Missing rows fail. |
| §§2,4,6 O2 | REQ-179 | Live and retained checks, ambiguity, integrity and explicit compatibility tests below |
| §§0,3,5,8,9 O3 | REQ-180 | Both exports, docs and project gates below |
| §§7,10 and 001-plan.md | Boundaries | Same answer bytes, no outstanding carryover. Reconcile at close. |

## Standing design rules

- A script change comes with a test. Exercise review.rounds declarations and plan_rows through tests/test_review_tool.py and installed parity probes. Verify any changed build checks with tests/test_plugin_parity.py and tests/test_release_plugins.py.
- The plugins are rebuilt, and released under a new version. Run release_plugins.py bump, rebuild and check. Leave publication to the owner.
- A wording change says what prompted it. Cite the #178 numbered review accepted by collection.
- Shared skills stay general. Apply the same rule per seat in all projects.
- Both agents read the same file. Verify the two exported review helpers with fixture answers and existing path checks for both clients.
- Captures on the site are real output. No new terminal capture planned.
- The page that describes it is updated too. Update docs/milestone.html and the review-tool reference. Refresh reviewed document and parity pins per CONTRIBUTING.md.

## Goal

A complete, resolved ledger for the issue example exits 0. Missing F2 exits 1 identifying F2. A legitimate open blocker remains open.

## Design

Use the shared validator in skills/milestone/process-phase/scripts/review_tool.py. Keep explicit declarations and class summaries. Derive implicit labels per seat from column-zero sequential positive decimal dot markers beginning at 1 with nonempty bold titles. Allow severity headings, continuation prose and nested fixes. Ignore fenced examples. Detect malformed or competing candidates independently of whether the verdict allows zero findings. Preserve numbered explicit F declarations, suffixes, code mentions and class summaries. Return an ambiguity problem on mixed declarations, gaps, repeated or restarted numbering. Keep hashes and verdict validation upstream intact. Never infer labels from the ledger.

## Decisions

Use the existing component and ledger format. No migration. Keep test and product edits separate until observing red. Include parity probes in devtools/plugin_parity.py and corresponding reviewed pins in devtools/ci_local.sh, devtools/release_plugins.py and tests/fixtures/plugin-parity/cells.json. Include generated plugins, marketplace metadata, refreshed .devtools/components and required reachability evidence. Record only public workflow evidence.

## Tests

First run REQ-178 red and green within the plan budget. Include two and twelve items, valid and missing rows, and byte/hash comparisons around status. REQ-179 covers plan_ledger replay, tamper rejection, both orders of mixed IDs, duplicate ordinals, gaps, indented fixes, fences, explicit labels, empty APPROVE, malformed verdict and two seats. FOCUSED runs the affected test files. BUILD verifies generated outputs. REQ-180 repeats success and refusal in both installations. Run on beast-3 with the project runtime.

~~~sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py -q -k numbered_findings
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py tests/test_tools.py -q -k plan_triage
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py tests/test_plugin_parity.py tests/test_release_plugins.py -q
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
~~~

Apply project index, reachability, commit and release gates. Require independent diff review, refactoring review and completed driver evidence before the phase record.

dvt-verification {"driver":"codex","slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}

## Out of scope for this phase

Provider behavior, ledger migration, general Markdown support, historical rewrites, GitHub writes and release publication.

## Size

One parser and its validation caller, focused tests, one parity probe, two documentation surfaces and derived artifacts.

## Approval instrument

Spec prose with the exact commands above. Keep the first-result checkpoint at 30 minutes from measured entry. Three Kimi calls remain for diff, any necessary authorized follow-up and close.

## Amendment on 2026-12-16 · Native Kimi reviews

The owner requested “Fix the native verifier to accept Kimi for phase and close reviews, then finish #178 with auto=true.” This adds O4 to the phase after the first review attempt at feb17202. The original plan review covered the numbered finding contract. This amendment has its own ruling. Keep earlier O1–O3, release, verification, documentation and review obligations. The owner extends the provider boundary only for native Kimi review. The existing plan and close requirements stay in force.

**O4 / KIMI**. A real Kimi plan review succeeded. Native Verification.review and review_round in phase.state instead require the opposite harness even for a configured independent Kimi run. Use review.rounds validation for Kimi only when permitted by the protected policy. Require the recorded Kimi transport, configured and observed model, high effort with its control, exact read-only command and output destination, successful completion, bound brief and answer hashes. Preserve Full panel enforcement, other harness defaults and refusals, each round’s independent checks, ledger and revision identity. Report the actual final reviewer during live verification and historical replay. Keep close inputs complete.

The original phase packet included over two megabytes of files. Kimi returned no verdict on that attempt. A separate spec review accepted the full patch but could not attest the phase. For clean Kimi phase packets, keep the full checked inventory and send the exact diff and spec with changed file digests. Verify every input before delivery. Keep other providers and subjects intact. Never count a spec review as phase evidence.

Test first through the installed exports and native evidence paths, including acceptance for phase and close, rejected substitutions and damaged proof. Cover the exact Kimi packet, including unchanged checks for files represented by digest. Update the review reference, milestone page and installed parity tests, rebuild both packages under a new patch release and refresh reviewed pins and the index. Reuse existing component and parity checks. No changes to project settings or the global plugin cache.

~~~sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py tests/test_tools.py -q -k native_kimi
~~~
