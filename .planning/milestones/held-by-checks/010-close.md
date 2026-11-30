---
milestone: held-by-checks
station: milestone close
skill: process-milestone (dvt-milestone)
scope: close
date: 2026-11-29
gates:
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: ""
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-2-corpus/check.py"
    exit: 0
    output: "writer and receiver match the corpus"
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-3-corpus/check.py"
    exit: 0
    output: "search recorded once; ordinary search remained read-only; unbound brief refused"
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-4-corpus/check.py"
    exit: 0
    output: "registered one local trial under its declared home; branch list and checkout preserved"
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-5-corpus/check.py"
    exit: 0
    output: "registered an existing phase branch twice; registration was idempotent and the checkout stayed on main"
  - command: "python3 .planning/milestones/held-by-checks/notes/phase-6-corpus/check.py"
    exit: 0
    output: "phase-project.devtools.toml: hook reported no component for src/myapp/unassigned.py, preserved HEAD, then accepted the assignment\nmilestone-project.devtools.toml: hook reported no component for src/myapp/unassigned.py, preserved HEAD, then accepted the assignment"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --handoff --require"
    exit: 0
    output: "listed_present_or_waived: fails example judged\nlisted_present_or_waived: passes example judged\nfolder_count_matches: fails example judged\nfolder_count_matches: passes example judged\nwaiver_names_listed: fails example judged\nwaiver_names_listed: passes example judged"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --search --require"
    exit: 0
    output: "dded_assignment: fails example judged\nadded_assignment: passes example judged\ngrown_assignment: fails example judged\ngrown_assignment: passes example judged\nbrief_names_decision: fails example judged\nbrief_names_decision: passes example judged\nbrief_search: fails example judged\nbrief_search: passes example judged\nbrief_files: fails example judged\nbrief_files: passes example judged\ncited_receipt_exists: fails example judged\ncited_receipt_exists: passes example judged"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --trials --require"
    exit: 0
    output: "mple judged\nlaunch_step_authorized: passes example judged\nrehearsal_request: fails example judged\nrehearsal_request: passes example judged\nrehearsal_digest: fails example judged\nrehearsal_digest: passes example judged\nrehearsal_mode: fails example judged\nrehearsal_mode: passes example judged\nrehearsal_assets: fails example judged\nrehearsal_assets: passes example judged\nrehearsal_matching_receipt: fails example judged\nrehearsal_matching_receipt: passes example judged"
  - command: "python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --branches --require"
    exit: 0
    output: "phase_work_branch_registered: fails example judged\nphase_work_branch_registered: passes example judged"
evidence:
  - path: .planning/milestones/held-by-checks/001-plan.md
    sha256: 1c150d69c2cf32e69cb5a53309512c30237b01cb9b6a90a34459703c0117a468
  - path: .planning/milestones/held-by-checks/002-phase-1.md
    sha256: e3d9216ae27366eeafa1fc041a4ac7abba806cdd2591d68ad5143bb79724b4d5
  - path: .planning/milestones/held-by-checks/003-phase-2.md
    sha256: 53162810647fc55cb611fe83878a50927e14a773d1336a241828a8d17998b81c
  - path: .planning/milestones/held-by-checks/004-phase-3.md
    sha256: 091e2dbba2b8bb959a687e1265f15109045cc84b015c5eb861513d342fba1275
  - path: .planning/milestones/held-by-checks/005-phase-4.md
    sha256: dacb88cea0b13ed7d62c783b94ab36b9174428f3a90857ae68860341a15f5f02
  - path: .planning/milestones/held-by-checks/006-phase-5.md
    sha256: a53ee1e7a7d29020acc054be8aba7911c1c4dc26c775db11b8b5765a99e24508
  - path: .planning/milestones/held-by-checks/007-phase-5-ci.md
    sha256: 99858635df9e180a04e2f5202a5708589dfdcded210347dbe6e2e8adf08ed2c2
  - path: .planning/milestones/held-by-checks/008-phase-5-integration.md
    sha256: 043dbe7b8e5e161044be3ab4e547d2a8ee5b9e8497eda36f746ebd670195d2aa
  - path: .planning/milestones/held-by-checks/009-phase-6.md
    sha256: becf78a3c97388abc2c431bd3c31e5d31ad698cdd6fc5ad47ce653db0c0d05ee
  - path: .planning/milestones/held-by-checks/notes/close-evidence.md
    sha256: e7f6ee2106026f9bc3cd707fd7dd957793505a55ef36f6adddb84f8ae5127dd5
  - path: .planning/milestones/held-by-checks/notes/held-by-checks-plan.md
    sha256: df2b03529e42b16c46dcdc177cbd12df4fbe7244df33ca9a359be74d115ef8a6
  - path: .planning/milestones/held-by-checks/notes/reviews/close-r1/FINDINGS.md
    sha256: 21c45e3c845b8f39c4618f5857d5aae03a926a48fc79174acb8d410fa363e63b
  - path: .planning/milestones/held-by-checks/notes/reviews/close-r1/brief.json
    sha256: 6ed4ca51edac7c55cdfac0313f46b9419e0644f24d0aaa0265dfab5b85bdb596
  - path: .planning/milestones/held-by-checks/notes/reviews/close-r1/review.md
    sha256: 1f5198bc11a753a20558302d0fbb0a39cee772fc8099fd96f386e86bc8ce650c
  - path: .planning/milestones/held-by-checks/notes/reviews/close-r1/run.json
    sha256: ce37ea23ddd580fbf84788614d1d79ebbbded8ae14d4238f532e08f450cf17c8
---

# Close of held-by-checks

The six phase PRs merged into main. PR 67 delivered phase 6 at `8d5cad5`. Its single phase job exited 0 in 43 seconds. The owner requested close and publication of the prepared dvt release, 0.1.21. The full platform matrix runs on the main commit that contains this numbered close record. Release publication follows that gate.

## Obligation sweep

Each row gives the merged delivery and the phase criteria used to verify it. Phase records contain the command outputs and limits.

| Obligation | Merged evidence | Scope and criteria |
|---|---|---|
| O39.1 — Read `spec_from_file_location`, `runpy.run_path` and a `subprocess` call that names a sibling `.py`, where the path is built from literals (issue 39) | [1ce90b8](002-phase-1.md) | 1: P1.1 |
| O39.2 — Record each as an edge marked as a run-time load, counted by `uses`, `used_by` and the flow check, and told apart by `review` (issue 39) | [1ce90b8](002-phase-1.md) | 1: P1.3, P1.5. As the spec's D3 proposes, the edge is in two lines of its own, `runs` and `run_by`, and `uses` and `used_by` stay imports: a narrowing of the issue's wording that D3 rules |
| O39.3 — A path computed at run time stays invisible, and the docs say so (issue 39) | [1ce90b8](002-phase-1.md) | 1: P1.2, P1.6, section 5; X1 |
| O39.4 — A change to the product, for every project that keeps an index (issue 39) | [1ce90b8](002-phase-1.md) | 1: P1.3, P1.4 |
| O40.1 — The whole inventory in a form a parser reads, with each path's kind (issue 40) | [7ade622](003-phase-2.md) | 2: P2.1. The form is a facts file beside the note, not a line in it: a narrowing of the issue's wording ("a single machine-readable block in the note") that D12 rules |
| O40.2 — `takeover` reads only that; the bullets stay for the reader (issue 40) | [7ade622](003-phase-2.md) | 2: P2.2, P2.3, P2.8 |
| O40.3 — A note from an older version reads as not ready, with a count (issue 40) | [7ade622](003-phase-2.md) | 2: P2.4, D11 |
| O40.4 — Settle first whether a hand-edited line is trusted or checked (issue 40) | [7ade622](003-phase-2.md) | D12, before the phase 2 spec; P2.4 |
| O40.5 — The evidence lane: the note's format is one other projects' branches hold (issue 40; `.devtools/project.md`) | [7ade622](003-phase-2.md) | D2; S0.6; P2.5 |
| O54.1 — A brief guard for delegation (issue 54) | [a2d6389](004-phase-3.md) | 3: P3.5; D6 |
| O54.2 — Search receipts, and a commit or pull request that asks for one (issue 54) | [a2d6389](004-phase-3.md) | 3: P3.1 to P3.3; D7 |
| O54.3 — A check before the commit: a new or grown module is assigned in the same commit, and `--check` runs then (issue 54) | [a2d6389](004-phase-3.md), [8d5cad5](009-phase-6.md) | 3: P3.2 (the staged form); 6: P6.2 |
| O54.4 — A duplicate detector at commit time (issue 54) | [a2d6389](004-phase-3.md) | 3: P3.6, as a lead |
| O54.5 — `adopt-devtools` installs the hooks by default (issue 54) | [8d5cad5](009-phase-6.md) | 6: P6.1, P6.7; D9 |
| O54.A — Acceptance: no delegated capability change without a search in the brief, and no committed new module without an assignment and a receipt, short of a recorded override (issue 54) | [a2d6389](004-phase-3.md), [8d5cad5](009-phase-6.md) | 3: P3.4; 6: P6.5; C3, C6. Under D6 as proposed, the first half is held at the coder's commit, not at the launch. What a commit can establish is that a decision and its receipts exist for the files; it cannot establish which brief reached a coder. So "no delegated change without a search in the brief" is held only on the command lines of `implement.md` (P3.5, first send and resume), and for a coder started another way it is advice (S0.5), whatever the size of the change. The record of phase 3 says so |
| O55.1 — A spend gate with receipts: declared paid entry points; a rehearsal of the same request and code on declared assets, resume paths included; the phase and step named; allowed at Verify or with a decision id; `rehearsal --record` and `--check` (issue 55) | [4ccb224](005-phase-4.md) | 4: P4.1 to P4.3 (the minimum of assets, each mode); D10. "At no cost" and "recorded provider replies" are the adopter's command's to honour (section 2) |
| O55.2 — Branch registration; `status` reports branches with commits to the phase's paths; the gates refuse an unregistered one (issue 55) | [fef2b15](006-phase-5.md) | 5: P5.1 to P5.5; on by a setting (D21) |
| O55.3 — Checks at each commit on a phase branch; a critical finding blocks unless a decision id is given (issue 55) | [8d5cad5](009-phase-6.md) | 6: P6.2 to P6.5, P6.8, P6.9, P6.11; X5. The decision id is D8's override record (D20, P6.4). The branch check is held in the clone and not by the pull-request job (P6.12) |
| O55.4 — Discuss names where prototypes and rehearsals live and how they are rerun at no cost; `check --prove` holds the evidence to it (issue 55) | [4ccb224](005-phase-4.md) | 4: P4.4, and the rerun command of each trial row |
| OO.1 — The prove step encourages experiments, and a skill organizes all the trials (owner, 2026-11-28) | [4ccb224](005-phase-4.md) | 4: P4.4, P4.6 to P4.8; D16, D17; C4b |
| OO.2 — Every trial suggested in the prove step is registered (owner, 2026-11-28, ruled) | [4ccb224](005-phase-4.md) | 4: P4.9, P4.11 for what a check holds; the act of registering a suggested trial is advice (S0.5), in the text D16 rules |
| OO.3 — A request to try something does not end in stray branches (owner, 2026-11-28) | [4ccb224](005-phase-4.md), [fef2b15](006-phase-5.md) | 4: P4.9 to P4.12, P4.14; 5: P5.2, P5.3; D18 |
| OO.4 — The constraint workflow is implemented in GND (owner, 2026-11-28 and 2026-11-29: "amend the plan") | [7ade622](003-phase-2.md), [a2d6389](004-phase-3.md), [4ccb224](005-phase-4.md), [fef2b15](006-phase-5.md), [8d5cad5](009-phase-6.md) | 2 to 5: S0.8; C3b; P2.9, P3.8 to P3.11, P4.17, P5.8; 6: P6.10; D22. Not moved to rules: the checks that exist today (section 7, Q9), and the gathering, which stays in scripts |
| OO.5 — GND gathers facts from text (owner, 2026-11-28) | [7ade622](003-phase-2.md) | 2: P2.9, P2.10; D24. Used for prose only (S0.8, X9); its fidelity is unmeasured (Q7) |
| OO.8 — The latest GND tagged on GitHub is used (owner, 2026-11-29, ruled) | [7ade622](003-phase-2.md), [a2d6389](004-phase-3.md), [4ccb224](005-phase-4.md), [fef2b15](006-phase-5.md), [8d5cad5](009-phase-6.md) | D26; 2: the pins of dev-tools' CI and gate table; every phase's spec |
| OO.6 — An issue for the gaps of `gnd exp` (owner, 2026-11-29) | [4ccb224](005-phase-4.md) | Done: GR-D13, gnd-public issue 357. 4: P4.18; Q6 |
| OO.7 — The trials of the prove step are organized by "that skill" (owner, 2026-11-28, second message) | [4ccb224](005-phase-4.md) | 4: P4.15, P4.16; D25, if it is ruled that the skill is GND's experiments |
| O55.5 — The supervisor reads the diff of a delegated fix and records that the commit checks ran (issue 55) | [fef2b15](006-phase-5.md), [8d5cad5](009-phase-6.md) | 5: P5.6, P5.7, and the wording of `implement.md`. Neither reading a diff nor recording before acceptance has an enforcement point: under S0.5 both are advice. What a check holds is that the round command, when run, fails on the round's diff, and that the coder's commit is checked |
| OS.1 — A script change comes with a test (standing rule) | [1ce90b8](002-phase-1.md), [7ade622](003-phase-2.md), [a2d6389](004-phase-3.md), [4ccb224](005-phase-4.md), [fef2b15](006-phase-5.md), [8d5cad5](009-phase-6.md) | 1 to 6: each change's test, seen to fail first (S0.3) |
| OS.2 — Rebuild and release under a new version (standing rule) | [1ce90b8](002-phase-1.md), [7ade622](003-phase-2.md), [a2d6389](004-phase-3.md), [4ccb224](005-phase-4.md), [fef2b15](006-phase-5.md), [8d5cad5](009-phase-6.md) | 1 to 6: D5 |
| OS.3 — A wording change says what prompted it (standing rule) | [1ce90b8](002-phase-1.md), [7ade622](003-phase-2.md), [a2d6389](004-phase-3.md), [4ccb224](005-phase-4.md), [fef2b15](006-phase-5.md), [8d5cad5](009-phase-6.md) | 1 to 6: the issue, and the baseline row, behind each changed sentence |
| OS.4 — Shared skills stay general (standing rule) | [1ce90b8](002-phase-1.md), [7ade622](003-phase-2.md), [a2d6389](004-phase-3.md), [4ccb224](005-phase-4.md), [fef2b15](006-phase-5.md), [8d5cad5](009-phase-6.md) | 1 to 6: X5; each added sentence describes a setting or a line of a tool, for any project |
| OS.5 — Both agents read the same file (standing rule) | [1ce90b8](002-phase-1.md), [7ade622](003-phase-2.md), [a2d6389](004-phase-3.md), [4ccb224](005-phase-4.md), [fef2b15](006-phase-5.md), [8d5cad5](009-phase-6.md) | D6; section 5, last row |
| OS.6 — Captures on the site are real output (standing rule) | [1ce90b8](002-phase-1.md), [7ade622](003-phase-2.md), [a2d6389](004-phase-3.md), [4ccb224](005-phase-4.md), [fef2b15](006-phase-5.md), [8d5cad5](009-phase-6.md) | 1 to 6: section 5 |
| OS.7 — The page that describes it is updated too (standing rule) | [1ce90b8](002-phase-1.md), [7ade622](003-phase-2.md), [a2d6389](004-phase-3.md), [4ccb224](005-phase-4.md), [fef2b15](006-phase-5.md), [8d5cad5](009-phase-6.md) | 1 to 6: C8 |
| OS.8 — The component index stays current (`.devtools/project.md`, "Gates") | [1ce90b8](002-phase-1.md), [7ade622](003-phase-2.md), [a2d6389](004-phase-3.md), [4ccb224](005-phase-4.md), [fef2b15](006-phase-5.md), [8d5cad5](009-phase-6.md) | 1 to 6: C7 |
| OC.1 — Which of 39 and 40 comes next (`issue-sweep` close, Q1) | [1ce90b8](002-phase-1.md), [7ade622](003-phase-2.md) | Section 4: 39, then 40, as a proposal the plan gate rules with the plan |
| OC.2 — A pre-0.1.4 note with a newline in a path can read as ready (`component-index` close, residual) | [7ade622](003-phase-2.md) | 2: P2.4, through D11 |
| OC.3 — No test names an uncommitted file with a line break (`component-index` close, Q11) | [7ade622](003-phase-2.md) | 2: P2.6 |
| OC.4 — `handoff.notes` is older than its code (`issue-sweep` close, J7, in part) | [7ade622](003-phase-2.md) | 2: the entry is reread |

## Question sweep and residuals

- Q1 and Q9. The shipped integration uses Git hooks, committed evidence and GND for the newly specified judgments. A Claude-specific hook and conversion of pre-existing checks remain future proposals.
- Q2 and Q7. Receipts record a search observation and its Git ancestry. The checker does not rerun the search to establish authorship. Prose extraction fidelity remains unmeasured. Structured inventory and verified provenance govern takeover readiness.
- Q3. The targeted component entry rereads shipped. A separate review of the entire component index remains available.
- Q4, Q5 and Q10. The owner authorized a third plan review, approved the partition and used per-phase gates. The review ledgers retain the findings and subsequent repairs. There was no fourth plan review.
- Q6. The upstream experiment metadata request, [gnd-public #357](https://github.com/vasiloglou/gnd-public/issues/357), closed. Phase 4 adopted the native metadata and gates native experiment closure.
- Q8. Composition of multi-source GND facts remains unevaluated.
- Phase 1. The owner kept the shelf capture and caption. The release must tell upgraders to move hand-authored runs/run_by values before regenerating the index. Precise static inference for comprehension scopes and default arguments, the extra graph read in show, and the flow report’s imports wording remain follow-ups.
- Phases 2–4. The reviewer launcher’s variadic argument delimiter remains a maintenance follow-up. The independent phase and close verdicts are distinguished from driver verification. Actual paid providers were outside these fixtures. Adopters control whether their launcher propagates refusal and whether their replay represents production inputs.
- Phases 5–6. Local branches are observed only in the clone that contains them. PR replay checks committed history. Phase 5 CI and integration records 007–008 preserve the intermediate failures and repairs. The phase 6 review and record 009 document installation, incremental checks and the limits of passive inspection.

## Completion criteria

| Criterion | Result and evidence |
|---|---|
| C1 | Record 002 verifies literal sibling loads in the catalog, graph, show, facts and review. Dynamic paths remain leads. |
| C2 | The phase 2 corpus exited 0 on writer/receiver agreement. Record 003 covers legacy notes, digest mismatch and advisory GND judgments. |
| C3 and C3b | The phase 3 corpus exited 0 for recording a search and refusing an unbound brief. The four rule-pack commands exited 0. Records 003–006 give the negative controls, including an unavailable judge. |
| C4 and C4b | Record 005 verifies request, code, rehearsal, stage and override judgments. The trial corpus exited 0 and preserved the checkout and branch list. Providers and paid calls were outside the corpus. |
| C5 | Record 006 covers reachability in the local clone and the disabled setting. The branch corpus exited 0 for idempotent registration. |
| C6 | Both phase 6 adoption fixtures refused the unassigned module, preserved HEAD and accepted the assignment. Record 009 verifies replay across intermediate commits and the installation boundaries. |
| C7 | Generated plugins and the strict component index exited 0. The full suite runs in the close-triggered GitHub matrix on merged main. Its three successful jobs are a prerequisite to publishing 0.1.21. |
| C8 | Phase records identify the amended pages and their fixtures. The owner retained the shelf capture and its caption under I13. |
| C9 | The obligation sweep contains the forty plan rows. The independent review and findings ledger are linked below. |

## Independent review and owner ruling

The [close evidence](notes/close-evidence.md) documents CI history, repair coverage and the operator upgrade note. The [close review](notes/reviews/close-r1/review.md) examined the six phases at `8d5cad5`. The driver matched all thirteen input digests against that commit. The [ledger](notes/reviews/close-r1/FINDINGS.md) gives each disposition. Earlier review rounds are evidence for their bound inputs. Phase 6 round 1 failed to launch successfully and round 2 supplied the independent review.

The owner requested closure and release with `auto=true`. The delegated close ruling accepts the delivery with the documented residuals and makes publication conditional on the merged close commit's full matrix. Issues 54 and 55 are due for closure after integration. Issues 39 and 40 already closed.

## Refuted premises

Git reachability, a search receipt and a recorded coder verdict each establish a narrower fact than inspecting a person's actions. Records 004–006 specify the enforceable conditions.

## Refactoring review

The close changes planning records and release evidence. It introduces no product modules.

## Boundary

The corpora exercise local fixtures. Neither the close review nor the fixtures measure prose extraction quality or establish the behavior of an adopter’s external paid provider. The GitHub run on the merge commit supplies the full platform evidence.

## Gate output

`python3 devtools/build_plugins.py --check` exited 0.

`python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict` exited 0.

`python3 .planning/milestones/held-by-checks/notes/phase-2-corpus/check.py` exited 0.

```text
writer and receiver match the corpus
```

`python3 .planning/milestones/held-by-checks/notes/phase-3-corpus/check.py` exited 0.

```text
search recorded once; ordinary search remained read-only; unbound brief refused
```

`python3 .planning/milestones/held-by-checks/notes/phase-4-corpus/check.py` exited 0.

```text
registered one local trial under its declared home; branch list and checkout preserved
```

`python3 .planning/milestones/held-by-checks/notes/phase-5-corpus/check.py` exited 0.

```text
registered an existing phase branch twice; registration was idempotent and the checkout stayed on main
```

`python3 .planning/milestones/held-by-checks/notes/phase-6-corpus/check.py` exited 0.

```text
phase-project.devtools.toml: hook reported no component for src/myapp/unassigned.py, preserved HEAD, then accepted the assignment
milestone-project.devtools.toml: hook reported no component for src/myapp/unassigned.py, preserved HEAD, then accepted the assignment
```

`python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --handoff --require` exited 0.

```text
listed_present_or_waived: fails example judged
listed_present_or_waived: passes example judged
folder_count_matches: fails example judged
folder_count_matches: passes example judged
waiver_names_listed: fails example judged
waiver_names_listed: passes example judged
```

`python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --search --require` exited 0.

```text
module_search: fails example judged
module_search: passes example judged
growth_search: fails example judged
growth_search: passes example judged
prior_search_for_addition: fails example judged
prior_search_for_addition: passes example judged
added_assignment: fails example judged
added_assignment: passes example judged
grown_assignment: fails example judged
grown_assignment: passes example judged
brief_names_decision: fails example judged
brief_names_decision: passes example judged
brief_search: fails example judged
brief_search: passes example judged
brief_files: fails example judged
brief_files: passes example judged
cited_receipt_exists: fails example judged
cited_receipt_exists: passes example judged
```

`python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --trials --require` exited 0.

```text
prove_trial_home: fails example judged
prove_trial_home: passes example judged
prove_trial_log: fails example judged
prove_trial_log: passes example judged
trial_rerunnable: fails example judged
trial_rerunnable: passes example judged
trial_folder_in_home: fails example judged
trial_folder_in_home: passes example judged
experiment_registered: fails example judged
experiment_registered: passes example judged
paid_trial_authorized: fails example judged
paid_trial_authorized: passes example judged
trial_branch_registered: fails example judged
trial_branch_registered: passes example judged
open_trial_branch: fails example judged
open_trial_branch: passes example judged
closed_trial_closable: fails example judged
closed_trial_closable: passes example judged
closed_trial_digest: fails example judged
closed_trial_digest: passes example judged
kept_trial_answered: fails example judged
kept_trial_answered: passes example judged
method_trial_registered: fails example judged
method_trial_registered: passes example judged
method_held_trial: fails example judged
method_held_trial: passes example judged
method_evidence_in_home: fails example judged
method_evidence_in_home: passes example judged
rehearsal_receipt: fails example judged
rehearsal_receipt: passes example judged
launch_step_authorized: fails example judged
launch_step_authorized: passes example judged
rehearsal_request: fails example judged
rehearsal_request: passes example judged
rehearsal_digest: fails example judged
rehearsal_digest: passes example judged
rehearsal_mode: fails example judged
rehearsal_mode: passes example judged
rehearsal_assets: fails example judged
rehearsal_assets: passes example judged
rehearsal_matching_receipt: fails example judged
rehearsal_matching_receipt: passes example judged
```

`python3 plugins/dvt-phase/skills/components/scripts/rules_check.py test --branches --require` exited 0.

```text
phase_work_branch_registered: fails example judged
phase_work_branch_registered: passes example judged
```
