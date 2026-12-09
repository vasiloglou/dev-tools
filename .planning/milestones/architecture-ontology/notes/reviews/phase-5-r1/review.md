# Phase 5 review: CHANGES_REQUESTED

This is a static review of the packet only. I had no tool access in this session, so I did not run the tests or the reproductions, and I did not verify any sha256 pin. The new files came unnumbered, so their anchors are function-level; `phase_tool.py` lines are derived from the hunk headers.

## Implementation defects

**F1 (high): existing phase state bypasses admission.**
- **Anchors:** `skills/phase/process-phase/scripts/phase_tool.py:757` skips when the phase directory exists, `:730` when `STATE.md` exists, and `:3898` when `current_phase` already matches. The SKILL.md text "can retain its recorded state and report the pending ontology" permits the same thing.
- **Spec:** "Existing state is evidence of an earlier start, not proof of a current ontology."
- **Repro:** take an upgraded adopter with `.planning/STATE.md`, no valid policy and the dvtp plugin tool. Run `mkdir -p .planning/phases/01-x`, then `phase_tool.py init --phase 1`. It exits 0, writes the `01-*` templates and records no request.
- **Fix:** in a governed repo, call admission at the first governed transition whether or not artifacts exist; duplicates already return `reuse`.

**F2 (high): the policy certifies itself, and the zero-source path needs no review.**
- **Anchors:** `ontology_admission.py` `verify()` (policy read from HEAD, `if not included:` branch), `selected_scope()` and `verify_review()`.
- **Spec:** review authority "independent of the mapping author"; refuse "an empty accepted model over populated source".
- **Repro:** in a populated repo, commit a policy with `"sources": []` and `"exclusions": {".": "n/a"}`. `start` should exit 0 with `source_count: 0` and no signature checked.
- **Also:** the author can add a reviewer entry with their own key and a different harness label. Nothing anchors the policy to an owner.
- **Fix:** require a signed scope statement in the zero-source path too, and pin the accepted policy digest in local state so a change needs an explicit owner action. If commit access is the intended owner control, the owner should record that as a residual; the zero-source bypass still needs closing.

**F3 (medium): the start is not atomic with admission.**
- **Anchors:** `operate()` releases the lock on return; `phase_tool.py:698-703` then writes outside it and discards stdout, so it cannot tell `reuse` from a first admit.
- **Spec:** "Make publication and the requested transition atomic under a per-repository start lock"; "Check for the persisted end state before resuming."
- **Repro:** kill `phase_tool.py init` after the subprocess returns. `status` then reports `admitted` for a start that never happened. Two concurrent `init` calls both exit 0 and both write.
- **Fix:** record `admitted` then `started` with the artifact path, with the caller holding the lock or confirming through a commit action.

**F4 (medium): the exporter reads the live working tree, but the receipt binds only `revision`.**
- **Anchors:** `verify()` runs the exporter with `--root root`; the untracked check covers governed prefixes only; `selected_checkout` is unused.
- **Spec:** "immutable Git source inputs"; "Use the existing … Git selected-view infrastructure."
- **Repro:** keep `docs/components/COMPONENTS.md` untracked or ignored and admit. Edit it to drop the component and run `start` again the same day. The cached receipt should be reused. I could not see the exporter, so confirm this one by running it.
- **Fix:** run the exporter in a selected-view checkout of HEAD.

**F5 (medium): the operation ID differs between entry points.**
- **Anchors:** `phase_tool.py:731` uses `phase-roadmap`, `:758`, `:3899` and `:4033` use bare `NN`. The dvtm skills say `MILESTONE/phase-NN`; the dvtp skill says "a stable target".
- **Repro:** run `start --kind phase --target M1/phase-01`, then `phase_tool.py init --phase 1`. Two `request-*.json` files end up admitted for one start, against E1 and E2.
- **Fix:** derive the target in one place and have the skills use it.

**F6 (medium): `resume` does not need a recorded request, and the action is never stored.**
- **Anchor:** `operate()` builds the request from id, kind and target only.
- **Spec:** "Continue a recorded pending request only when its original action and target match."
- **Repro:** with a valid policy, `resume --kind phase --target never-requested` exits 0 as admitted. `test_empty_admission_and_forged_marker` relies on this.
- **Fix:** publish a pending intent with its action before verifying, and let `resume` continue only that.

**F7 (low): malformed artifacts crash or wedge instead of going pending.**
- **Anchors:** the except tuples in `operate()` and `main()` omit `AttributeError`; `previous = object_json(...)` sits outside the try.
- **Repro:** a policy with `"exclusions": []` gives a traceback, exit 1 and no request. Garbage in a `request-*.json` makes every action, including `cancel`, exit 2 for good.

**F8 (low): `status` and `cancel` create state that turns a legacy repo governed.**
- **Anchors:** `state_dir()` creates `dvt-ontology/` for every action; `phase_tool.py:679-681` treats that directory as the governed marker.
- **Repro:** in an unconfigured repo, run `ontology_admission.py status --kind phase --target 01`. The bare phase tool then returns exit 3 on setup.

Minor:
- The zero-source snapshot claims `devtools-ontology/1` but lacks `history` and `tree`, so it fails as `--previous`.
- `--absolute-git-dir` gives each worktree its own lock.
- The `ONTOLOGY_PENDING` hint says "retry" for a cancelled request, but only `resume` can clear it.
- `phase_tool.py:686` can resolve outside the repo if the synced tool lives at `scripts/`.

## Gaps in fixture evidence (not defects)

- **Confounded E3 assertion:** `commit()` runs `git add -A` after setup and init, so `.planning/…` is tracked, has no disposition and sorts before `0-omitted.py`. The final "exactly one scope disposition" check passes without showing the omitted source was refused.
- **Delivery and source type are tied:** dvtm always gets `.py`, synced always gets `.rs`. The phase tool is always the dvtp plugin copy, so the synced tool and the legacy unconfigured path are never run.
- **E3 cases not exercised:** missing signature, wrong or same-harness reviewer, expired authorization, stale source, unowned in-scope file.
- **Other rows not exercised:** E5 mixed source and repair, E6 interruption after publication, E7 tool-identity change and foreign receipt, E8 upgraded adopter, timing, incremental repair and owner budget. The five warm calls measure nothing.
- **Forged marker:** only a malformed receipt is tested. A well-formed one with matching inputs would be accepted.
- **Skill entry points:** planner, direct, coordinator, auto and manual are prose only, with no test of the delivered copies.
- **Not in the packet:** generated `plugins/` trees (the tests depend on them), build and sync manifest changes, strict index output, the doc site, and any importers of `devtools/ontology_snapshot.py` (now a shim; `build_inventory` gained a required argument).
- **Coverage:** no proposal covers the new `ontology_admission.py` or `ontology_snapshot.py`, so the 17 rulings alone do not show complete populated coverage.

## Fixture rulings

These are separate from the disposition above and are not admission evidence. I ruled on the supplied excerpts only. The catalogue is not in the packet, so I judged component-to-file correspondence from the path and excerpt content.

- **`cleanup.scan`:** the component label says "scan" while the function removes rows; I accepted it on the assumption that it is the catalogue's component for `disk_cleanup.py`.
- **`phase.state`:** the excerpt puts `cmd_init` at line 658 without the admission guard. The tracked diff puts it at 720 before and 753 after, so the pin matches neither side. The ruling holds for the pinned bytes only, and the operator should confirm which tree the rehearsal uses.

```json
{
  "fixture_rulings": {
    "cleanup.scan": {"disposition": "ACCEPT", "line": 1590, "reason": "remove_rows yields one result per named row id (would remove, removed, refused), which is executing the selected rows of the disk-cleanup script."},
    "coders.attribution": {"disposition": "ACCEPT", "line": 92, "reason": "parse_trailer parses a Coded-By value into tool and model and refuses malformed values, in the coders tool."},
    "commits.check": {"disposition": "ACCEPT", "line": 201, "reason": "check_view loads the configured requirements and judges the selected tree, in the commit-checks check script."},
    "commits.install": {"disposition": "ACCEPT", "line": 81, "reason": "deliver compares or stages the delivered files and renames them into the unit (lines 94-97), in the commit-checks installer."},
    "components.index": {"disposition": "ACCEPT", "line": 2714, "reason": "main is the CLI entry of components_index.py and registers its subcommands; the dispatch body lies past the interval."},
    "components.reach": {"disposition": "ACCEPT", "line": 40, "reason": "sources collects every *.py under the given source directories, in python_reach.py."},
    "components.rules": {"disposition": "ACCEPT", "line": 1168, "reason": "area_pair extracts the (source area, target area) pair from a constraint, in rules_check.py."},
    "handoff.notes": {"disposition": "ACCEPT", "line": 1140, "reason": "read_inventory returns the validated inventory recorded in the hand-off note, in handoff.py."},
    "migrate.from_gsd": {"disposition": "ACCEPT", "line": 1164, "reason": "convert is the GSD conversion entry with its preconditions, in from_gsd.py."},
    "phase.coder_pool": {"disposition": "ACCEPT", "line": 431, "reason": "resolve returns the coder pool and limits from configuration and installed tools, dropping ineligible candidates, in coder_pool.py."},
    "phase.codex_gate": {"disposition": "ACCEPT", "line": 123, "reason": "run_project_checks runs each project check command and summarises the round, in codex_gate.py."},
    "phase.state": {"disposition": "ACCEPT", "line": 658, "reason": "cmd_init creates the phase directory and template artifacts; valid for the pinned bytes only, which do not match either side of the tracked diff."},
    "phase.test_selection": {"disposition": "ACCEPT", "line": 43, "reason": "pytest_collection_modifyitems selects collected items by phase, in phase_selection.py."},
    "plugins.build": {"disposition": "ACCEPT", "line": 213, "reason": "build assembles every plugin's output files and the marketplace manifest, in build_plugins.py."},
    "plugins.release": {"disposition": "ACCEPT", "line": 140, "reason": "cmd_bump computes the next version, writes the version file and rebuilds, in release_plugins.py."},
    "review.rounds": {"disposition": "ACCEPT", "line": 876, "reason": "cmd_sanitize replaces absolute paths in review.md and review.log, in review_tool.py."},
    "sync.copies": {"disposition": "ACCEPT", "line": 119, "reason": "read_config loads and validates the project's sync configuration, in sync.py."}
  }
}
```
