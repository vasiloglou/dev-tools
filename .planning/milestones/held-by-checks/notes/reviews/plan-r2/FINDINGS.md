# Findings ledger: plan-r2

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | The subprocess filter of spec 6.1 gives no row for the two wrapper calls, whose paths come from a setting, so two of the four expected unread loads vanish | yes | blocking | fixed | 771928b | Spec line read: a row needed a `.py` literal or `__file__`; `rules_check.py` 416 and 692 have neither. 6.1: where the program is Python and the script element is outside the grammar, the row is unread |
| F2 | `[sys.executable, "-c", "-1", path]` is read as running the path; `python-config` counts as Python | yes | hardening | fixed | 771928b | Spec rule read: it skipped every literal starting with `-`. Now a fixed list of options is skipped, `-c`, `-m` or any other stop the reading, and the program name is `python`, `python3` or `python3.N`; T6 has the three cases |
| F3 | No test for `location=`, `path_name=` or the bare-literal lead; a parameter that shadows a module name could fall back to the module | yes | completeness | fixed | 771928b | Spec T4, T5 and the `NAME` row read. T4 covers each way of passing the path; T5 has the bare literal; a parameter is unread with no fallback |
| F4 | `resolve_loads` returns a set of targets, so the line T7 wants in the evidence is lost | yes | blocking | fixed | 771928b | Spec 6.1 signature read. It now returns each target with the lines that reach it; evidence is the lowest line; T7 has two calls to one sibling |
| F5 | T12 adds both types to each facts document though `module_runs` belongs to `--modules`; T12 and T17 cannot be red at `d878631` | yes | completeness | fixed | 771928b | `components_index.py` 1451 to 1454 and `tests/test_tools.py` 821 read. 6.5: `module_runs` under `--modules` only, each type with its empty list. T12 split into T12a and T12b; S0.3 names the change that shows T12a and T17 red |
| F6 | Plan and spec disagree on where `also_runs` goes, on what O39.2 counts, on how many headings change, and the gate looks for the old heading | yes | blocking | fixed | 771928b | Plan 426, 738, 824 and spec 6.8 read; `components_index.py` 1707 to 1713 prints empty groups. Plan deliverables, C1, P1.8, the surfaces row, the section 9 gate and O39.2 now say what the spec says; the four headings are a named exception to S0.1 |
| F7 | A new inventory line inside the ignored-path section makes the 0.1.9 reader report a ready note as not ready; `takeover` has no override where the leaving machine is gone | yes | blocking | fixed | 771928b | `handoff.py` 1098 read: a line the old reader does not know is counted as unlisted. The reviewer's run of the tagged reader was not repeated here. Section 2 and P2.5: the line goes where the old reader does not count it and the `ignored-rest` line stays; P2.7: `takeover` reports and refuses nothing |
| F8 | D19 shows the module was absent from the searched checkout, not that the search came first | yes | hardening | fixed | 771928b | Plan C3 and D19 read. C3, P3.3 and D19 promise the observation; a staged-then-removed module and a second checkout are named as not seen |
| F9 | A commit cannot show which brief reached a coder, for a new module as well as a small edit; checking brief A and sending prompt B passes | yes | hardening | fixed | 771928b | `implement.md` 89 to 95 and 123 to 128 read: the resume command takes its own prompt. P3.5 runs each command line, first send and resume, with a stand-in coder that prints the digest it received; O54.A limits the claim |
| F10 | A launch at Verify with no receipt and a valid override is refused by C4 and excused by D20; D8 and D20 name different overrides; no launch-time test of a raised minimum | yes | blocking | fixed | 771928b | Plan C4, P4.2, D8 and D20 read. One answer: D8's record, that form only, excuses a missing receipt and is printed; a decision id before Verify is a condition; P4.2 has both cases and the raised minimum |
| F11 | A launcher that calls the check, ignores the refusal, dispatches and exits 1 passes the probe; a probe on request is no enforcement point | yes | blocking | fixed | 771928b | Plan D10 read: the two observations hold for that launcher. The probe now needs the check's own refusal code passed on; P4.3 has the launcher that ignores it; a recorded pass is asked for by the transition into Verify |
| F12 | No test that `status` names an orphan trial branch, that the pointer line reaches a new project, or that a rehearsal names a trial | yes | completeness | fixed | 771928b | Plan P4.11 and P4.12 read. P4.12 adds the orphan; P4.14 the pointer line; P4.1 refuses a rehearsal with no trial |
| F13 | A new phase can copy an old-form proof and be judged by the old rules | yes | hardening | fixed | 771928b | Plan P4.7 read. A phase whose CONTEXT names a trial home needs the new form; an old form is accepted only where CONTEXT names none, and the plan says that this is known |
| F14 | C4 and C5 each promise old behaviour for every command while the other setting changes one | yes | completeness | fixed | 771928b | Plan C4, C5 and P4.12 read. Each predicate now names what its own setting controls; the naming of trial branches does not depend on the branch setting |
| F15 | "On neither the base nor a registered branch" subtracts a registered branch from itself; with no reader of the round log, recording is not held | yes | hardening | fixed | 771928b | Plan 289 and P5.7 read. Other registered branches are subtracted, never the branch itself; P5.2 tests before and after registering; P5.7 and O55.5 call recording advice |
| F16 | P6.8 installs the hook by hand, so adoption can lack the install step or the workflow and still pass; no case for a grown, unassigned module | yes | hardening | fixed | 771928b | Plan P6.8, P3.2 read. P6.8 runs nothing by hand: the example's `after_apply` installs, and the workflow's own command is read from the delivered file; P3.2 has the grown module with no component |
| F17 | The dependency table and the phase outlines name different rulings, and phase 3 could start with phase 2 open | yes | completeness | fixed | 771928b | Plan 399 to 408 and the four outlines read. Rows and outlines now agree: phase 3 after phases 1 and 2 with D6 to D8, D13, D19; phase 4 with D20; phase 6 with D15 |

Repaired in the working tree on 2026-11-28 and committed on 2026-11-29, when the owner
asked, at `771928b`, with the later repairs. F7's reproduction rests on the source
line and on the reviewer's own run, which was not repeated. The repaired bytes are
unreviewed, and this was the second and last round of the declared budget.
