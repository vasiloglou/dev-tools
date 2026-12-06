# Phase 1 — assess an existing installation

Awaiting owner review.

## Provenance

Round-one draft against ad0331a and plugins-v0.1.46. The milestone plan §§0–4 and 9 assign read-only discovery here. The project requirement that Python entry points match the released verifier comes from reachability-evidence/005-close.md. Review digests and dispositions belong to reviews/plan-r1.

## Obligations

| Requirement | Discharge |
|---|---|
| No-change upgrade still detects missing checks | Independent inspector with no sync receipt or write prerequisite; tests A and B |
| Distinguish policy, code and actual gate wiring | Per-check evidence, applicability and conservative recognition; tests B–D |
| Offer project-specific roots and preserve existing choices | Literal Python/TOML discovery, stable candidates, read-only handling of policy; tests E–G |
| Plugin and sync adopters, including custom destinations | Shared delivered CLI; tests A, C and H |
| Existing contracts, no process execution while discovering roots | Read configuration/source only; fixture with import-time side effects and unsafe paths |

## Standing rules

A script change comes with a test: subprocess tests target the installed inspection script. The plugins are rebuilt, and released under a new version: rebuild via release_plugins.py bump and check both copies. A wording change says what prompted it: describe why a no-op sync can still need adoption. Shared skills stay general: all roots and destinations are resolved from project inputs. Both agents read the same file: use the shared commit-checks skill and verify paths from both plugin builds. Captures on the site are real output: capture only after running the fixture CLI. The page that describes it is updated too: docs/adopt.html identifies the report and its limits. Preserve §0’s policy, threshold and advisory boundaries by calling existing readers where available and leaving enforcement untouched.

## Goal

A maintainer can run the delivered inspector on a checkout and see which prerequisites are present, absent or require inspection and which supported Python roots merit consideration. Successful assessment exits 0, including a negative finding. Unreadable inputs, malformed configuration or escaping paths exit 2 and identify the offending input.

## Design

| Capability and searches | Reuse decision |
|---|---|
| Sync destinations and receipt, “sync copies” / “upgrade” | Adapt sync.copies conventions in devtools/sync.py. The standalone inspector must also work in a plugin-only project. Receipt e293780488434130a2ed449248524870. |
| Root resolution, “reachability entry” / “roots” | Reuse commits.check policy and scope conventions and components.reach console mapping. Inspect existing code before extracting a small shared reader. Receipt f3702fff3b9e4769bee9d7017c7f049c. |
| Hook/CI and phase evidence, “phase completion” / “check” | Adapt commits.install, commits.check and phase.state discovery. Hook readiness is separate from PR wiring. Receipt 683805e5b74347c489fa89d72026814e. |
| Index location, “component index” / “index” | Reuse components.index and sync mappings. Receipt c1ffcbf98fab4fbfa5d5b1f41b35ab20. |

Proposed interface: python3 <commit-checks>/scripts/reach_upgrade.py inspect --project PATH --json. Python surface: inspect_project(project: Path) -> dict. One shared inspector, estimated 140–220 lines plus 90–150 test lines. Update the installer runtime list and builder inputs as required for copy/install modes. The released sync module lives outside plugin bundles; a hard import from an adopter into the dev-tools source tree is disallowed. Use only the standard library and existing delivered helpers. devtools/sync.py will consume this same surface in phase 3.

Report schema v1, illustrated by one check and candidate:

    {"version":1,"state":"partial","checks":[{"name":"pr","state":"manual","path":".github/workflows/custom.yml","reason":"custom range job"}],"candidates":[{"path":"src/shop/cli.py","name":"main","command":"shop","origin":"pyproject.toml [project.scripts] shop"}]}

Checks use names policy, verifier, worker, index, phase and pr. Check states are present, missing, manual and inapplicable. Include each exactly once. Overall states are missing, partial, ready and inapplicable. When no Python project evidence exists, report inapplicable. Otherwise if all applicable checks are present, report ready (recognized configuration only). If no reachability-specific capability is configured or delivered, report missing even when an older component index exists. Remaining combinations are partial. Static readiness is subject to phase 3's live trial. A bad policy exits 2 even if all other files exist.

Order of inspection: resolve the Git project and its tracked Python inputs; read the prospective policy, sync mappings and project-local plugin setup without loading project code; locate the actual mapped scripts, required companion models and configured index; validate known workflow and phase integration; then discover candidates. Reject unsafe mappings and ambiguous module resolutions. Distinguish the global plugin cache from code available in a fresh clone. A known delivered PR workflow must be reachable on pull requests and call the range checker with both endpoints; path remapping must match the effective installation. Restrict positive recognition to matching known templates and documented substitutions. An unknown equivalent gets manual. The phase workflow must have its start and completion wiring for the selected workflow; the milestone skill and phase state driver have distinct entry paths. A project explicitly taking only standalone checks can mark phase inapplicable.

Candidate precedence for display is configured roots, declared [project.scripts] entries, tracked package __main__.py files, then directly visible literal Python script invocations in tracked CI. Record path, function (empty for a script), command and origin. Deduplicate by supported path/name, retain provenance, order ties by path and name. Resolve src and flat modules using project source roots. Recognize simple top-level functions; ambiguous, dynamic or unsupported targets get a diagnostic. A package launched with python -m may require package import semantics; only offer a selectable candidate when the current runner can reproduce the invocation, otherwise show a manual suggestion. No import, shell evaluation, GND inference, policy creation, stage or worktree writes in inspect.

## Decisions

| Ruling | Proposed behavior and cost |
|---|---|
| D1 | Assessment exits 0 on partial readiness so unattended discovery remains usable; automation inspects state. Refusing malformed inputs at 2 keeps errors distinguishable. |
| D2 | Positive wiring recognition is bounded to shipped forms. Custom workflows need manual verification, avoiding false claims at the cost of extra work for adopters. |
| D3 | Show unsupported entry points separately; only offer supported roots for selection. Coverage can be incomplete in dynamic projects. |

## Tests

Add tests/test_reach_upgrade.py with real Git fixtures and both released plugin layouts. A: legacy synced project at identical managed bytes reports missing on inspection, exit 0. B: only policy present gives partial, while a complete known installation gives ready, both exit 0. C: custom destinations resolve correctly; a renamed workflow still classified by its effective content; a disabled/comment-only/custom job yields manual or missing, exit 0. D: corrupt policy, invalid TOML, symlink escape and ambiguous mapping refuse with the path, exit 2. E: flat and src console targets resolve to exact path/name, duplicate sources preserve provenance, sort order stable across runs. F: package scripts with unsupported execution semantics and dynamic shell expressions stay diagnostic; inert fixture marker proves no project import. G: configured nondefault roots and threshold remain byte-identical, a non-Python repo gets inapplicable, missing source candidates are explicit. H: run the public CLI from both installed forms with the dev-tools source absent; compare report, checkout bytes, Git index and refs before/after. E–H exit 0 on successful inspection. Run the focused test file and the project build, strict index and staged gates. Estimate one implementation and one repair round before reevaluating scope.

## Boundaries

Selection, writes, runtime replay and PR enforcement controls belong to phases 2 and 3. This draft authorizes no implementation until its gate. No phase experiments have run.
