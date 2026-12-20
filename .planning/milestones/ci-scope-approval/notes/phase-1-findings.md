# Phase 1 implementation findings

Recorded as found, 2026-12-19, during implementation under the delegated ruling
(auto=true). The spec's bytes stay as ruled; these findings sit beside it and
the phase record cites them.

## IF-1: the reader's workflow scope applies only to a routed, plugin-delivered index

The first fixture (a synced index with no workflow binding) never reached the
scope check, so its tests passed on the base tree. The real failure needs a
plugin copy of the index (`script_path` naming a copy with
`.claude-plugin/plugin.json`) and a bound workflow (a tracked
`.planning/milestones` folder). The `scoped` fixture copies `plugins/dvtm`,
excludes the copy, the installed hook folder and a generated folder through
`scope.json`, and verifies a corpus component so that only the approval decides
the outcome. Red at base: all 18 cases error or fail; green at the branch.

## IF-2: refreshing the proof needs the index view too

`workflow-check --verify-stdin` compared the scope with HEAD, so a staged scope
change could never be proved before its commit: the hook then refuses the stale
proof. The spec's D-B named `changed` and `facts`; the same flag,
`--scope-from-index`, now also applies to `workflow-check`. It is opt-in and
does not change any existing call.

## IF-3: a release changes dev-tools' own scope twice over

Every version bump rewrites `plugins/dvtm` and `plugins/dvtp`, which
`scope.json` excludes by inventory. Refreshing the parity runner pin also edits
`devtools/ci_local.sh`, which has an exclusion of its own. So this phase's
commit changes `scope.json` (from `529b3574…` on main to `a5c168aa…`), and the
owner must approve the new digest before any check can pass, as the
CONTRIBUTING release section now says.

## IF-4: the parity catalog pins the edited documents and the workflow

The edits to both skills' SKILL.md, `build.md`, `components-check.yml` and
`gates.yml` change pinned bytes in `tests/fixtures/plugin-parity/cells.json`
and `WORKFLOW_SHA256`. Following CONTRIBUTING's "Reviewing new expectations",
the reviewed document digests, `CASE_SHA256`, `WORKFLOW_SHA256` and the runner
and catalog pins in `ci_local.sh` and `release_plugins.py` are refreshed.

## IF-5: the delivered examples template carries a stale checker pin

`examples/components-check.yml` pins `check.py` at `636aca5e…`, which matches
no current copy; the reference template pinned `e1bf35e5…` before this phase.
This drift predates the phase. The phase adds the approval variable to the
examples copy but leaves its pin alone; repairing it is a carryover.

## IF-6: the installed commit hook is the released reader

`core.hooksPath` runs a released `check.py`, which judges the scope against
HEAD. It refuses this phase's own commit whatever the approval says; that is
the defect this phase repairs. The owner's readiness exception covers phase 1.
