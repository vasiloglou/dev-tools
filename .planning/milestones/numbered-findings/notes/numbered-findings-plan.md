# Numbered plan findings

Draft. Claude Code returned a quota notice without reviewing 627aa0be636869ff8c9b5b3a54d6d62f48cf37f24d867328ea4acb2b86974e50. Independent review pending. A reviewer who numbers two findings can have both accounted for in status and retained plan evidence without changing the answer. Close requires agreement on every accepted and refused case, independent review and the project gates.

dvt-plan-review {"driver":"codex"}
dvt-mvp {"version":1,"outcome":"Match numbered findings to ledger rows in plan status","core":["phase-1"],"requirement":"REQ-178","command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py -q -k numbered_findings","expected":"Two numbered findings match F1 and F2 and a missing row fails","checkpoint":"first focused green run within 30 minutes of implementation entry"}

## 0. Binding design rules

Apply all seven rules in CONTRIBUTING.md and the plugin parity rule. Search the component index before coding, write failing tests first and run gates on beast-3.

## 1. Scope, sources and authority

[Issue 178](https://github.com/vasiloglou/dev-tools/issues/178) reports AGY with dvtm 0.2.45. Owner selected evidence lane and delegated gates on 2026-12-16. See auto-intake.md for limits.

On e218f4fb8d8854fc47954e4c18044f1fd2a58fbd, beast-3 Python 3.11 ran review_tool.check_ledger with two open agy rows, the issue's numbered answer and CHANGES_REQUESTED. It reported “agy: require unique finding IDs and one terminal verdict” and “unexpected or repeated finding” for both rows. Substituting explicit F1 and F2 removed those errors. This isolates parsing without a live provider call.

## 2. Contract proposal and product behavior

Interpret each seat independently. Accept a single uninterrupted sequence of column-zero decimal markers 1., 2., … with bold nonempty finding titles, allowing severity headings between items. Map ordinal N to FN. Indented fixes and fenced examples supply no ordinals. Preserve existing explicit declarations including numbered F labels and summary tables. Refuse mixed implicit and explicit findings, repeats, gaps, restarts, malformed candidates or competing top-level lists, including under APPROVE. Keep genuine empty APPROVE valid. Retain existing verdict, row and disposition checks.

## 3. Dependencies and artifact homes

Component review.rounds owns declarations and plan_rows in skills/milestone/process-phase/scripts/review_tool.py. Status and retained plan_ledger both use check_ledger. Derive IDs there in memory. Preserve review.md, run hashes, verdicts and prior records. Use existing test fixtures and notes/reviews. No roadmap dependency.

## 4. Phases and obligations

### Phase 1

| ID and source | Obligation | Evidence |
|---|---|---|
| O1 #178 reproduction | REQ-178 match two items and twelve across headings | status accepts complete rows and names missing IDs |
| O2 #178 integrity and edge cases | REQ-179 reject ambiguity and preserve explicit and empty cases | retained evidence and status agree, hashes unchanged, tampering refused |
| O3 CONTRIBUTING.md and project gates | REQ-180 ship the documented contract in both plugins | paired success and refusal, build, parity, index, reachability and commit checks |

dvt-obligation {"id":"REQ-178","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"REQ-179","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"REQ-180","producer":"phase-1","consumer":"phase-1"}

No inherited residuals identified.

## 5. Documentation and compatibility

Update docs/milestone.html and the plan ledger reference. Keep requesting explicit IDs. Explain supported fallback and rejection using the issue example. Check Claude Code and Codex paths, inventory and parity cases. Bump and rebuild both plugins and refresh the index.

## 6. Risks and controls

Test nested fixes, examples, duplicates across headings, mixed declarations in either order, multiple seats, repeated or missing rows and malformed verdicts. Compare retained and live results on identical bytes. Preserve rejection of unresolved blocking findings.

## 7. Out of scope

No provider changes, ledger migration, synthesized verdicts, general Markdown parser, retrospective evidence edits or publication.

## 8. Execution and review

Commit draft, review independently with the authorized reviewer, classify and reproduce findings, then record delegated plan and spec gates against exact digests. Require live capture before implementation, reachability evidence, focused red and green, diff and refactoring review, completed capture and phase record. Review close independently, sweep questions and record residuals. Keep within five calls and convergence limits.

## 9. Verification

First run the MVP command, then all of tests/test_review_tool.py, retained plan checks and project gates in .devtools/project.md. Record commands and exits. Require both packaged workflows to agree. Reserve full CI for close on beast-3 and check required GitHub checks when applicable.

dvt-close {"phases":["phase-1"],"questions":["Do status and retained evidence agree for numbered and ambiguous reviews?"],"requirements":{"exit":"bash devtools/ci_local.sh parity","build":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check"},"slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}

## 10. Owner decisions and open questions

Propose the narrow numbered form in section 2. Resolve ambiguous cases by refusal. No outstanding scope decision. Delegated ruling awaits independent review.
