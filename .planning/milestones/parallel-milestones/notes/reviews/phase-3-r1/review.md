Receipt: "installations must enforce identical evidence requirements."

### Findings

1. **Post-close `followup` authority bypassed via pre-close branch merge** — `skills/milestone/process-roadmap/scripts/roadmap.py:558-563`
   `Evidence.successor` computes `closed = unit == "close" or self.numbered(slug, "close", rev)`, checking only `rev`'s history.
   - **Repro**: Milestone `M` completes `001-phase-1.md` (`c1`), `002-phase-2.md` (`c2`), and `003-close.md` (`c3`). Branch from `c1`, commit `004-phase-1.md` (`c4`) superseding `001-phase-1.md` with valid check/ruling and `supersedes` but `followup=False`, then merge `c4` into `c3` as `tip=c5`.
   - **Result**: `self.numbered(M, "close", c4)` is `[]`, so `closed` is falsy and `fact.get("followup") is True` is skipped at both `c4` and `c5`; `Evidence.accept` accepts `004-phase-1.md` and updates `ev.proofs` on a closed milestone without owner follow-up authority.
   - **Expected**: Reject unless `followup is True` whenever `tip` has a `close` record whose history does not already contain `rev`.

2. **In-place record rewrite bypasses `unique_record` when the approval commit does not modify the record file** — `skills/milestone/process-roadmap/scripts/roadmap.py:533-547`
   `Evidence.unique_record` walks only commits returned by `git log --full-history --format=%H tip -- path`, and for ancestors of `rev` relies solely on `self.fact(*key, other).get("record")`.
   - **Repro**: Commit `c1` adds `004-close.md` (bytes `A`, unapproved: `fact` has `record=None`). Commit `c2` adds review/ruling without touching `004-close.md`; verifier approves `pin_A` at `revision=c2` (accepted by `record_version`). Commit `c3` overwrites `004-close.md` in place with bytes `B` (no `supersedes`, no new numbered file) and verifier approves `pin_B` at `revision=c3`.
   - **Result**: `changes` is `[c3, c1]` (`c2` is omitted); `other=c1` is an ancestor of `c3` with `record=None`, so `unique_record` returns `True` and `accept` replaces `A` with `B` in place, destroying `A` at `tip`.
   - **Expected**: Reject any commit `other` with `self.db.bound(other, pin) is None` (or inspect intermediate revisions), preventing in-place record rewrites.

### Verified
- Traced `Evidence.accept`, `record_version`, `successor`, and `input_links` for linear successor chains, immutable record/inputs/check/ruling binding at `rev` and `tip`, equal-output descendant invalidation, and native-approval downgrade refusal.
- Traced `dispatch.py` (`relevant_refs`, `candidate`, `verified_refs`, `admit`, `settle`, `steer_changed`, `coordinate`) for lock-time ref/predecessor/input rechecks and advisory steering.
- Checked hash alignment across `devtools/ci_local.sh`, `devtools/plugin_parity.py`, and `devtools/release_plugins.py`, plus `docs/milestone.html`, `references/dispatch.md`, and `references/preview.md`.
- Standing-check matchers tested by trace:
  - `Evidence.numbered` regex `([0-9]{3,})-<unit>\.md` + `-z` NUL split: tested `004-close.md` vs `0004-close.md` (rejected), `010-close.md` superseded by `005-close.md` (rejected), spaces/Unicode in `folder`, and renames (`--no-renames --diff-filter=A`).
  - `Evidence.successor` `path_name(...).startswith(folder)`: tested sibling prefix `evidence/phase-10/` vs `evidence/phase-1/` (trailing `/` prevents false match).
  - `Evidence.record_version` `dvt-roadmap-record ` + `document`/`fields`: tested extra fields on initial vs replacement records.
  - `Evidence.fact` `git log -1 --full-history -- approval`: tested deleted `phase-1-approval.json`.

### Could Not Check
- Could not execute pytest or git commands (packet-only review without execution tools).
- Could not inspect full files outside the diff (`decode`, `installed_fact`, `path_name`, `inside`, `fresh_pins`, whether `base.output` requires a first-unit input edge) or recompute full-file SHA-256 digests and generated plugin copies.

VERDICT: CHANGES_REQUESTED
