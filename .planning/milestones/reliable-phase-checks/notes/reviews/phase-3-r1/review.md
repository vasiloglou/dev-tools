I found no break in the safety mechanics. Refs, audits, evidence, protected paths and replay all hold. The owner decision itself is not scoped, though: any recorded decision can waive any finding in any wave. I'm requesting changes for that.

All 18 SHA-256 values match the brief, so I read the bytes it names. Everything below comes from reading the code. The only thing I ran was a copy of one matcher's logic in plain Python; I did not build a fixture repository, because I was limited to read-only actions.

## 1. Findings

**F1 — blocking. The owner decision is not tied to any finding or wave** (`skills/phase/process-phase/scripts/phase_tool.py:2751-2766`, `3122-3129`)
- **What's wrong:** `wave_decision` only checks two things: the `DEC-NNN` row appears exactly once at the candidate, and the decisions file is either unchanged or gains just that one row. It never looks at what the decision says. `wave-accept` takes no finding IDs at all. With `--override`, `wave_audits` waives every unresolved finding it collects, provided there is at least one (`2837`). This contradicts the spec's "explicit authority for the reproducible finding only" and its "explicit unresolved duplicate/parallel-path IDs". It also undercuts C1's "scoped decision".
- **What someone would see:** wave 1 is accepted with `--override --dec DEC-002`, which approves one planning rename. That candidate commits the DEC-002 row, so it is already in wave 2's base. Wave 2's own complete audit then reports an unresolved `parallel path` X that the owner never ruled on. `wave-accept NN 2 --candidate S --override --dec DEC-002` passes every check: the row is in the base, the file is unchanged, and the findings list `[X]` is not empty. The phase branch moves to S.
- **Same gap, other forms:** any unrelated older decision works too. The committed test `test_parallel_wave_needs_individual_and_combined_evidence` (`tests/test_tools.py:4412`) waives a wave finding with DEC-001, a pre-existing "Fixture waiver" row. And if the same candidate is re-audited and gains a new finding Y, rerunning with the same decision waives Y as well.
- **To reproduce:** take `test_recorded_owner_override_replays_cross_phase_rename` with `decision_in_candidate=True`. Write the wave-2 review with one `parallel path` row, as the parallel test's `audit(..., conflict=True)` does. Then run the successor accept with `--override --dec DEC-002`. From the code, I expect exit 0.
- **Possible fix:** require the decision row to name the finding IDs or rename paths (or take `--finding` arguments that must equal the derived set). Also refuse a decision that an earlier accepted wave already used.

**F2 — completeness. Some older ordinary receipts that "remain readable" can stop replaying** (`phase_tool.py:2786-2799`, replayed through `wave_previous` at `2974`)
- **What's wrong:** the old check ran `git diff --name-only` with Git's default rename detection, which lists only the new path of a rename. The new check uses `--name-status --find-renames=100%` and checks both ends of a rename (or a delete plus an add).
- **What someone would see:** suppose an earlier wave's candidate renamed a protected planning file into an allowed place, for example a phase-root note moved under `NN-EVIDENCE/`. The old code saw only the allowed new path and accepted it. On replay the old path now refuses with "candidate modifies supervisor-owned planning input". Every later `wave-start`/`wave-accept` in that phase is then blocked, and there is no recovery route, since accepted records cannot be restarted.
- **Note:** this closes an earlier gap that let a protected file be deleted unnoticed, so the stricter check is right. But the spec's claim that earlier ordinary receipts remain readable fails for this history. It should be recorded, or given a recovery path.
- **Reproduction:** not run; this is from reading the code.

**F3 — hardening. The rename exception covers another phase's protected Markdown files** (`phase_tool.py:2769-2783`)
- `.planning/phases/02-x/02-01-PLAN.md → 02-x/old.md` is allowed, as is `02-x/notes.md → 02-x/02-01-PLAN.md`. Both silently change phase 02's plan inventory, and phase 02 only notices later, in its own `wave_layout`.
- Two edge cases (style, given how exotic they are):
  - **Same-number folder:** `phase_dir` picks the first `01-*` folder in sorted order, so a sibling such as `01-zeta` counts as "another phase".
  - **Letter case:** the evidence check `endswith("-EVIDENCE")` is case-sensitive. `02-x/notes.md → 02-x/02-evidence/dedup/a.md` is allowed. On a case-insensitive filesystem like this Mac, that checks out into `02-EVIDENCE/dedup/`.

## 2. What I checked and found true
- **Refused by default:** with no flags, `findings` is `None`. An exact other-phase rename still fails the path check, and unresolved duplicates still raise. W1 holds.
- **Flags must come together:** `--override` without `--dec`, `--dec` without `--override`, an empty `--dec`, and a malformed or unknown decision all refuse.
- **Candidate decision row:** adding the row in the candidate is limited to exactly one new row with that ID, with existing rows kept in order. Editing the row, or adding any other decision row, refuses.
- **Audit integrity is untouched by the override:** a missing packet, stale packet, wrong brief, unfinished run, changed review or incomplete coverage all still raise inside `audit_check`. Only "unresolved" is collected instead of raised.
- **Protected paths:** the decisions file is allowed only when it is the nominated decision change. Dedup evidence, test locks, non-Markdown files, symlinks, mode changes, renames across phases or out of `.planning`, and non-exact renames (which show as a delete plus an add) all still refuse. An ambiguous rename pairing can't hide a protected path: both ends of every rename are checked.
- **Ref protection:** the compare-and-swap in `wave_apply` and its fast-forward check are unchanged.
- **Interrupted acceptance (C2):**
  - If the ref has moved, a retry needs `pending == result`, and `result` includes the decision and its findings. So a different decision, or a retry without `--override`, refuses.
  - If the ref has not moved, `dedup_publish` refuses conflicting content for the same candidate.
  - Findings waived earlier are carried forward, so a `dedup-retain` line added later does not change the receipt.
- **Frozen replay:**
  - An edited `override` in `accepted.json` refuses, because it must equal the integration record exactly and then match the re-derived result.
  - The decision row's hash is taken from the immutable candidate commit, and later edits to the row on the branch are caught by `wave_boundary`.
  - Ordinary receipts with no `override` replay as `None == None`.
- **Successor audits:** a successor wave still needs its own packet and review (W3). The F1 caveat applies to its findings.
- **Edit to accepted.json and its integration record together:** pointing both at another existing decision would replay cleanly. I don't count this as a finding: it is forging both committed records, which ordinary receipts can't detect either, and if the next wave is already admitted its prerequisites change. Noted only.

**Matchers tried** (standing check): I ran a copy of `wave_planning_rename`'s path logic with pure-path inputs:
- `02-evidence` (lower case) → allowed: should refuse (F3).
- `02-EVIDENCE` → refused.
- `b.MD` → refused.
- Plan-file rename in another phase → allowed (F3).
- `01-zeta` while the phase folder is `01-alpha` → allowed (F3).
- The folder-name regex `\d+(?:\.\d+)*-.+` covers every phase ID `norm_phase` can produce. It is a full grammar for a flat token, so it's fine.
- `diff_entries` parses Git's NUL-separated output by its fixed layout rather than by pattern, so it's fine.

## 3. What I could not check
- I did not run pytest or build reproduction repositories, because I was limited to read-only actions. F1 and F2 are from reading the code; F3's matcher results come from a copy of the logic, not the function itself.
- I did not check the regenerated plugin copies beyond confirming the `dvtp` `phase_tool.py` has the same hash as the source. The component-index and reach-evidence diffs are not reviewed.
- Whether SUMMARY files being read from the working tree during replay is safe is unchanged by this diff, and I left it out of scope.

VERDICT: CHANGES_REQUESTED
