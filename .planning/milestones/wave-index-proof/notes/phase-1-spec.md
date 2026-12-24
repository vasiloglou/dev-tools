# Phase 1: Admit the refreshed index proof in a wave

## 1. Status

owner-decided (2026-12-23): approved, with D1 to D3 as recommended. Text marked (a1) was amended during implementation.
D3 was ruled again after review round phase-1-r1 found its premise wrong: the owner chose to admit the pages. Text marked
(o2) follows from that ruling. Review round phase-1-r2 read it. Text marked (r2) was changed for that round's findings,
and no review has read those changes.

## 2. Provenance

[Plan](wave-index-proof-plan.md) §4, phase 1. Baseline 7c57c0cd. No review has run on this spec.

Reproduced on beast-3 with unmodified product code and the uncommitted test repairs from `claude/lucid-bartik-1ef04b`:

| Case | Result today |
|---|---|
| Roadmap: legacy wave commits its source and a valid proof | exit 1, `phase branch moved after reviewed integration` |
| Milestone: two tracks land, then `wave-resume` or `wave-accept` | exit 3, `INDEX_REQUIRED`, `stale_proof` |
| Both tracks declare the proof | `protected or overlapping write` |
| The combined candidate carries a valid proof that no track declared | `SCOPE`, `outside allowlist` |
| One track declares the proof and the combined candidate regenerates it | `BAD_CANDIDATE`, `integration must contain exactly the chosen reviewed changes` |
| The proof is refreshed after landing but left uncommitted, then `wave-accept` | exit 0 |
| That proof is then committed | `BAD_EXECUTION`, `unadmitted changes between reviewed waves` |

The milestone cases ran with the catalogue in `docs/components` and in `.devtools/components`. The results match with
one exception: under `.devtools/components` even one track cannot declare the proof (`protected or overlapping write`).

In a scratch copy with the proof's name added to `INDEX_FILES`, the roadmap case exits 0. In that copy, unindexed source
and a forged proof are refused with `INDEX_REQUIRED`, and an extra `README.md` is refused with `GATE_BLOCKED`.

`workflow-check` on a combined candidate tree exits 0 with the regenerated proof, and 3 (`stale_proof`) with the old
proof or a forged one.

## 3. Obligations

| Source | Requirement | Discharged in |
|---|---|---|
| Task, defect 1 | A legacy roadmap wave can refresh the proof | §6.1, T1 |
| Task, defect 2 | A parallel milestone wave can land and be accepted | §6.2, T3 |
| Task | Only a valid regenerated proof is admitted | §6.2, T2, T4 |
| Task | Other product changes are still refused | §6.2, T2, T5 |
| Task | A catalogue under `.devtools/components` works too | T3, T4, T5 |
| 00c48fd6 | The index stays mandatory | No change to `require_current_index` |

## 4. Standing rules

- **A script change comes with a test.** `INDEX_FILES`: T1, T2. `Execution.packet` and `inspect`: T3 to T7.
- **The plugins are rebuilt, and released under a new version.** A skill changes: `release_plugins.py bump`, then
  `build_plugins.py --check`.
- **A wording change says what prompted it.** The new guidance sentence answers the `SCOPE` refusal in §2.
- **Shared skills stay general.** The path comes from each project's `docs_dir` setting.
- **Both agents read the same file.** One script and one skill source serve both. T3 runs both installed plugins.
- **Captures on the site are real output.** No capture changes.
- **The page that describes it is updated too.** `docs/milestone.html`, the wave section.
- **Every feature ships in both plugins.** `phase_tool.py` and `milestone_execution.py` ship in both.
- **GND-first.** No new rule. The existing `workflow-check` stays the only judge of whether a proof is valid.

## 5. Goal

A two-track milestone wave that edits indexed source goes from `wave-start` to a committed acceptance with every command
exiting 0, and the next `status` exits 0. The gap-then-legacy roadmap case exits 0. Every refusal in T2, T4 and T5 still
exits nonzero.

## 6. Design

| Capability | Search receipts | Decision |
|---|---|---|
| Compare a wave's changes with its scope | `531a05b4c54949a79ac82ffb547c3085` | adapt `Execution.packet`, `Execution.inspect` and `INDEX_FILES` |
| Judge a proof | `82a0a48ca4a74b77947637c5f9b5c8d7` | reuse `components_index.py workflow-check` |
| Read a candidate without its checkout | `c9d496036fb04bd4acccb52dfeaecaa4` | reuse the disposable tree in `Execution.project_checks` |

### 6.1 Roadmap: `phase_tool.py`, 1 line

Add `"verification.json"` to `INDEX_FILES`. Three things follow:

- A recorded legacy wave may change the file. This is the repair.
- `check --plans` lets two plans of one wave both name it, as it does for `graph.md`.
- `check --scope` stops warning about it.

The name alone does not judge the content. `advance` already does: it calls `require_current_index` first, which refuses
a proof that does not match the current sources. Between waves with no legacy record, a changed proof stays refused.

### 6.2 Native milestone: `milestone_execution.py`, about 25 lines

The proof travels in the **combined candidate**, which the supervisor builds and the independent reviewer reads. The
proof path is `docs_dir` from the settings at the wave's base, plus `/verification.json`.

(o2) The rules below for the proof also hold for the pages the index generates: `graph.md`, `external/*.md` and
every page under `modules/`, nested ones included (r2), below `docs_dir`. They record line numbers, so most edits change one. `workflow-check` compares each page
byte for byte with what the sources generate. `COMPONENTS.md` is partly written by hand and stays out unless a track
declares it, so an edit that changes its generated `uses` lines still needs that.

1. `inspect`, for `combined` only: when no track declared that path (a1), leave it out of the allowlist and the
   added-line budget. At least one other file must still change. A declared proof keeps the old rules, so waves accepted
   earlier replay with the same numbers. The path stays in `files` and in the reviewer's inventory.
2. `packet`: leave the same path out of the "exactly the chosen reviewed changes" comparison. All other paths must match.
3. When checks run (`wave-audit`, `wave-review`, `wave-accept`): run the installed
   `workflow-check --workflow milestone --target NAME/PHASE` on the combined candidate's disposable tree. Any exit other
   than 0 is `PROJECT_CHECK`, and the message gives the cause. The packet's `checks` list does not name it (a1), because
   that would change the packets of waves accepted earlier.

Unchanged:

- A track's scope. An undeclared proof or page in a track is still `SCOPE`. (o2) Its project check now regenerates the
  pages in the disposable tree first. Before, any track that moved a definition was refused for a stale page it could not
  carry. Unassigned modules and other index errors are still refused, and the combined candidate is never regenerated.
  `COMPONENTS.md` keeps the track's bytes, so a stale line there is still refused (r2).
- `boundary`. Any commit between waves outside the planning folder is still refused, including one that touches only
  the proof.
- All receipt formats. Replaying an accepted wave does not run `workflow-check`, so a later index version cannot
  invalidate it.

An installation older than this change refuses a packet that uses the new allowance.

**A wave already landed without its proof.** `wave-accept` will now refuse it, even with an uncommitted refresh. The
supervisor returns the unpublished topic branch to the commit before the landing, builds a combined candidate with the
proof, and repeats the audit and the decision. The coders' commits are reused.

### 6.3 Guidance

In step 2 of "Supervise selected execution waves" in `skills/milestone/process-phase/SKILL.md`: after combining the
tracks, refresh the index proof in the combined commit when indexed source changed. No track needs to declare it. Say
the same in `docs/milestone.html`.

## 7. Decisions

| # | Question | Recommended | Alternative and its cost |
|---|---|---|---|
| D1 | Where does a milestone wave's proof enter? | In the reviewed combined candidate. The rule between waves does not change. | Admit a proof-only commit after landing. `wave-accept` requires the landing commit itself, so this also changes landing and replay rules, and the proof skips review. |
| D2 | Must every combined candidate have a current index, or only one that changes the proof? | Every one. A missing refresh is refused at `wave-audit`, before review and landing. | Only one that changes the proof. A forgotten refresh is found after landing, when the branch must be rewound. |
| D3 (first ruling: No; replaced by (o2): Yes) | May the combined candidate also regenerate shared index pages such as `graph.md`? | No, as the task says. Two tracks that both change `graph.md` go in separate waves. | Yes. `workflow-check` compares those pages too, but it widens this change beyond the proof. |

A limit to accept: `workflow-check` proves that a proof matches its sources and that its own search examples work. It
does not stop someone choosing easier examples. The reviewer sees the file in a milestone wave. That limit exists today.

## 8. Tests

All in the new `tests/test_wave_index_proof.py` (a1), which avoids conflicts with two open repairs of `tests/test_tools.py`.
T3, T4 and T5 run with the catalogue in `docs/components` and `.devtools/components`.

| # | Case | Expected |
|---|---|---|
| T1 | A gap wave, then a legacy wave that commits its source and refreshed proof | `advance` exits 0 |
| T2 | The same wave with a forged proof, with stale source, and with an extra product file | exit 3, 3 and 1 |
| T3 | Two tracks each move a definition on one shared page (o2) and the combined candidate carries the refreshed proof, in both plugins | Every wave command and the next `status` exit 0 |
| T4 | Combined candidate with the old proof, a forged proof, the proof deleted, and a hand-edited page (o2) | `wave-audit` exits 1, `PROJECT_CHECK` |
| T5 | Valid proof plus an undeclared file, or plus an undeclared `COMPONENTS.md` edit (o2); a track carrying an undeclared proof; a proof-only commit between waves | `SCOPE`, `SCOPE`, `BAD_EXECUTION` |
| T6 | Replay an accepted wave with `workflow-check` disabled. Once, by hand: accept a wave with the old script and replay it with the new one (a1) | `status` exits 0 |
| T7 | One track declares the proof and the combined candidate regenerates it (`docs/components`) | `wave-audit` exits 0 |
| T8 | (r2) A track adds an import that changes a `uses` line and does not declare `COMPONENTS.md` | `PROJECT_CHECK` on that track |
| T9 | (r2) The combined candidate refreshes the page of a nested source folder, then adds a page no source generates | exit 0, then `stale_output` |
| T10 | (r2) `workflow-check` stops before it answers | `PROJECT_CHECK` with its last error line |

T1, T3 and T7 must fail before the code changes. T4's cases must fail for the stated reason, not for `SCOPE`.

Then, on beast-3: the existing `test_execution_*` and roadmap wave cases compared with the baseline, plus
`build_plugins.py --check` and the strict index check. `test_execution_serial_parallel_recovery` already fails at the
baseline, because its fixture adds source that the index does not cover. Those fixtures belong to the session repairing
the remaining index-era failures (a1), not to this phase.

Two existing cases audited a combined change whose index was not current, which D2 now refuses:
`test_execution_real_index_and_search` and `test_execution_r1_non_python_coverage`. Their fixtures change (a1).

## 9. Out of scope

The generated lines inside `COMPONENTS.md`, and the other failing tests on `main`.

## 10. Size

About 26 lines of product code, 150 to 200 lines of tests, and short edits to one skill and one page.
