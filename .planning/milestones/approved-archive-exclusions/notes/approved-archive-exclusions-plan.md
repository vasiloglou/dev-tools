# Keep approved archives under a tracked planning alias

Draft for [#238](https://github.com/vasiloglou/dev-tools/issues/238), 2026-12-21.
Claude Code requested changes on f90ccd105000289262cd1fab826755418a1c394d360f391bed8aaa427e380a3c.
This amendment addresses F1–F5 and has no independent verdict of its own.
See the [classification](reviews/plan-r1/FINDINGS.md) and numbered ruling.
The goal is to verify the same application modules with or without a tracked
`.planning` link. Completion requires O1 through O4, independent review of
the change and close evidence, a question sweep and a separate close ruling.

dvt-mvp {"version":1,"outcome":"Verify the same greeting catalog with and without a tracked planning alias and a reviewed evidence archive","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k approved_planning_archive","expected":"Both plugin readers return Ready with the same two greeting modules and the approved archive. Changing the alias invalidates verification. Missing approval and stale inventory still block entry.","checkpoint":"First focused comparison within 60 minutes of implementation"}
dvt-plan-review {"driver":"codex"}
dvt-prerequisites {"version":1,"outcome":"O1","input":{"revision":"34e4d29ae1ee08f69c7cc473b0a11c486c1be51a","path":".planning/milestones/required-component-index/notes/phase-1-corpus/inputs/host","sha256":"4b155701363ae101297e387760bb5d943af9dd07d8f3e1fd4518c13ab1b05f33"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k approved_planning_archive","edges":[],"adoption":{"mode":"incremental","decisions":["planning-archive-overlap"],"consumer":"components_index.authorized_exclusions","application":"first"}}
dvt-close {"phases":["phase-1"],"questions":["Which paths became eligible and what still blocks a source exclusion?","What invalidated the proof after retargeting?"],"requirements":{"O1":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k approved_planning_archive","guards":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'workflow_directory_alias or workflow_index_verification'","pins":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k 'scope_pin or scope_refresh or scope_approval'","build":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base $(git merge-base origin/main HEAD)","staged":"uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged","range":"uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD","index":"uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"},"slow":{"command":"bash devtools/ci_local.sh parity","trigger":"Focused installed plugin check at phase verification and close on beast-3","reason":"Both plugins ship the reader and its build guidance"}}

## 0. Binding design rules

Use the seven rules in CONTRIBUTING.md and paired plugin evidence in
.devtools/project.md. Read each source once at its canonical path. Bind
verified link bytes and all existing exclusion evidence to the proof.
The owner alone authorizes an inventory. Keep the wire format unchanged.

## 1. Scope, sources and authority

[Owner delegation and limits](auto-intake.md) cover one phase. The issue's
two-repository example ran on beast-3 with Python 3.11.18 at 34e4d29a.
`python3 ../repro.py skills/components/scripts/components_index.py` exited 0.
The fixture catches the refusal and prints these two lines.

```text
False ['src/demo/__init__.py']
True unsafe_path .planning
```

The [prior alias contract](../../verified-directory-aliases/notes/verified-directory-aliases-plan.md)
section 2 forbids all overlaps. Its close left no open questions. Amend only
the target-ancestor case described below. The blocker belongs to the shared
reader. No downstream repository is required.

## 2. Contract proposal and product behavior

Keep checking every link independently. A verified, tracked, one-hop
`.planning` link at the repository root may point at a real tree containing
a content-pinned excluded directory beneath `milestones/<name>/`. Require
a strict descendant of that milestone, disjoint in both directions from every
configured source root and the catalog. The ruling must name the real directory.
Use no literal target name, milestone name, reason text or archive contents
to infer approval. Require the same external approval, committed scope,
matching ruling and inventory as without the alias.

Keep rejecting overlap with the link itself, its target or an ancestor,
other alias overlaps, paths-only pins in this exception, links inside
exclusions and attempts to hide indexed code. Preserve the ordinary checks
on siblings. Keep the existing proof binding to the raw target even when
two destinations contain identical files. Do not follow links for writes.

## 3. Dependencies and artifact homes

The verified component search found `components.index`. Reuse
`directory_aliases`, `authorized_exclusions` and `workflow_scope` in
`skills/components/scripts/components_index.py`. The catalog covers 55/55
modules. Only the unrelated cleanup.scan description was older than its code.
Create all new scope rows, approval, rulings and archive files in pytest
tmp_path. Preserve the existing greeting input. The reproduction is the Python
block from #238 saved outside the checkout on beast-3 as repro.py with SHA-256
`103ea91d18b98785fe37a5cc38de637b4ba1affc9e51d877d58020e698d25fbb`. No prerequisite phase or new command.
Keep the spec in notes/phase-1-spec.md, observations in evidence/phase-1/,
reviews in notes/reviews/ and numbered records in this milestone.

## 4. Phases, deliverables and inherited residuals

### Phase 1

| ID | Source and requirement | First proof |
|---|---|---|
| O1 | #238 reproduction and expected result. Compare verified scope and search with and without the link using Python, shell and Java archive members. | Both installed readers list only host/__init__.py and host/greet.py, rank host.greeting for welcome visitor and return no rotate bitmap hit. Replay the original fixture separately. |
| O2 | #238 protections and verified-directory-aliases O2. Preserve unrelated and unsafe refusals, stale and absent approvals, altered rulings, stale bytes, unrelated source and source roots above, equal to or below the archive. | Negative cases in tests/test_tools.py including the existing above-exclusion vendor case, plus scope tests in tests/test_commit_checks.py. No refused verification replaces proof. |
| O3 | #238 invalidation and prior alias proof contract. | An unstaged retarget is unsafe. Stage a valid retarget to a second tracked directory, leave the original archive in place, require stale_proof and reverify before lookup. |
| O4 | CONTRIBUTING.md and .devtools/project.md. Deliver and document the shared change. | Regenerate the index and both plugin copies, verify exports, parity, search proof and staged gates with approved scope. |

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}

## 5. Documentation, skill and compatibility surfaces

Correct the blanket overlap guidance in skills/components/references/build.md
and docs/components.html. Show the real path to approve and when to reverify.
Keep Codex and Claude Code instructions shared. Compare plugin_inventory.json,
the parity cases and callers. Bump with devtools/release_plugins.py and
rebuild both plugins. Old readers retain the refusal. No automatic migration.

## 6. Risks and controls

A general containment change would admit the vendor fixture. A special case
based only on the alias spelling could hide a source tree. Require all path,
inventory and source checks in section 2. Apply the same checks during
scope-refresh. Keep its existing explicit stale-inventory repair mode.
The new generated bytes may need a separate scope ruling before verification.
Hold that gate until the owner approves the exact digest.

## 7. Out of scope

Both plugins can serve a milestone project. Neither gains an exception for
a renamed link or a phases/ tree. Those layouts lack the requested milestone
boundary and keep the prior refusal. A components-only sync with no workflow
resolver retains its separate planning probe. No alias chains, new grant format, path-only archive approval, alternate
planning traversal, changes to GND projects or resolution of #247. No full
suite, posting, release publication or merge.

## 8. Execution, approval and review protocol

Codex drives under dvtm 0.2.104. Use Incremental from .devtools/gnd-adoption.json.
The affected decision is the structural relationship between canonical paths,
roots, alias metadata and the pin format in authorized_exclusions. As in the
prior directory alias milestone, assess it through the real reader with the
greeting input. A single Boolean rule in a consumer checkout cannot decide
these relationships. Select first for this application of the path check. Keep the structural test in the reader and reassess the actual diff.

Commit the draft, obtain Claude Code plan review, classify findings, repair
and rule before the spec. Use delegated rulings for plan, spec and close.
Require phase admission, the owner-approved procedural capture exception, the project sampling decision,
test-first evidence, an independent diff review and a refactoring review.
Reserve one call each for plan, diff and close, with one spare within the
four-call ceiling. No extra spending. Hold the affected gate on missing proof.

## 9. Verification and completion

Use the declarations above on beast-3 only. First observe the issue failure
in a focused test, then require successful paired output and each specific
refusal. Check the same guards in the shipped reader and run focused scope
checks. Verify the build against origin/main, strict component index, changed
entries, search evidence and staged commit checks. Record exact commands,
exit codes, reviewed revisions and limitations. Sweep the two close questions
and findings against evidence before ruling. Do not infer release or adoption.

## 10. Owner decisions and open questions

The owner selected the evidence lane and auto=true. The plan gate will decide
the strict descendant boundary in section 2. Record evidence for both
questions in dvt-close. The owner retains scope approvals and publishing.
