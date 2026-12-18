# Verify tracked directory aliases during component discovery

Amended draft for [#193](https://github.com/vasiloglou/dev-tools/issues/193) · 2026-12-17.
Gemini 4 Neon High requested changes on SHA-256
`5b4557e8f6315c665a3cefcf23472d7bf86a5899d18c1caf1c5927e6084da7ca`.
The [findings ledger](reviews/plan-r1/FINDINGS.md) tracks F1–F4. The amendment
has no second review. The numbered plan record governs approval.

A project can expose a skill through a tracked directory link and still find
the code at its real path. In the existing greeting fixture, commit
`.claude/skills/greet -> ../../host`. Ask the installed reader to verify the
catalog and search for `welcome visitor`. Expect `Ready`, two assigned modules,
one `host.greeting` result and no hit for `rotate bitmap`. Keeping the link
must cost no extra copy of the code.

dvt-mvp {"version":1,"outcome":"Find the greeting through a checkout with a tracked directory alias","core":["phase-1"],"requirement":"O1","command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias","expected":"Both installed readers verify exactly two canonical modules, rank host.greeting first and return no negative hit","checkpoint":"First focused run, within 60 implementation minutes"}

dvt-plan-review {"driver":"codex"}

## 0. Binding design rules

Preserve the source census and the authority of each existing exclusion.
Inspect a link as metadata. Read source only through its canonical project
path. A valid link cannot excuse a missing component or a stale delivery.
Apply the seven [standing rules](../../../../CONTRIBUTING.md#what-makes-a-change-easy-to-accept)
by name in the spec and exercise both plugins independently.

## 1. Scope, sources and authority

The owner selected the evidence lane with `auto=true` for #193. See
[intake](auto-intake.md). Use dev-tools `079922cf9090f9f61e1e38110b448bfaac8fba20`
and released dvtm 0.2.81. [The issue](https://github.com/vasiloglou/dev-tools/issues/193)
reports 0.2.70. On the [shared GND base](https://github.com/vasiloglou/gnd-public/tree/b6a9f8817d73c5357795917ce5cc964c14c7130a)
the newer reader also exited 2 at `.claude/skills/gnd` for all three tested
targets. Removing just the 72 discovery links in a disposable copy exposed
`.planning -> .gnd-planning`. Removing that link exposed a different refusal
at `.claude/skills/components/scripts/python_reach.py`. Its bytes match the
receipt and differ from the installed reader's companion. These observations
come from the common base. No individual topic branch was modified or qualified.

## 2. Contract proposal and product behavior

Replace the blanket hypothetical `source.py` test in
[`workflow_scope`](../../../../skills/components/scripts/components_index.py#L3426)
with a narrow decision for directory aliases outside source roots.

**Eligibility.** Require a tracked Git link (mode 120000, stage zero in an index)
outside every
configured source root, its ancestors and the catalog. Permit one relative
hop to a distinct directory in the same checkout. Resolve only leading
parents, bounded by the checkout. Validate each real directory component
from the root before inspecting children. Reject absolute, escaping,
redirected, broken, cyclic, self-containing and nested-repository paths,
including gitlinks (160000). Preserve existing file-link handling.
Reject links inside source roots even when the link name lacks a suffix.

The target needs a regular tracked descendant at its canonical path in
the selected view. Markdown counts as presence. Empty, ignored-only and
untracked-only targets fail. An ignored but tracked file remains visible.
Reject overlap with an explicit component exclusion, catalog or component
verification output at either end, including ancestors. Never use an alias to resolve settings,
rulings, evidence or writes. In particular, `.planning` can be classified
as a directory entry by this census. That grants no permission to read
or write a plan through it. Planning path checks remain independent.

**Coverage.** Never traverse the alias. Multiple links may name one tree.
Run the ordinary census on canonical paths including tracked and nonignored
untracked sources, existing delivery checks and approved exclusions.
Neither a link nor a Markdown file excuses source. Preserve link-free proof
bytes and wire format. Bind each admitted alias path and raw target bytes
into the inventory. Recheck scope and bindings before releasing results or
publishing proof. Preserve the last good proof on refusal.

**Git views.** For live discovery require link bytes and type to agree with
the index. Block an untracked, conflicted, unstaged changed or missing link.
Stage additions, retargets or removals first, including on an unborn branch.
Verify the matching live view, stage its proof, then run staged checks.
No prior commit is necessary. Removal from both index and disk removes the
binding. A valid changed inventory needs fresh proof. Unsafe paths block first.

For staged checks use only the staged tree, and for history only the selected
commit tree. Validate modes, link blobs, tree components and target membership
there or in an isolated faithful checkout of that tree. Never borrow a path,
target, index or HEAD entry from the original worktree.

## 3. Dependencies and artifact homes

Use the unchanged [host input](../../required-component-index/notes/phase-1-corpus/inputs/host/)
and its sibling entry, settings and queries. Create links only in disposable
fixtures. The input, Git reader, search probes and delivery harness already
exist. The scan found no new prerequisite to build ahead of the example.
Incremental adoption comes from `.devtools/gnd-adoption.json`. The changed
decision is `directory-alias-admission`, first consumed by
`components_index.workflow_scope`. No application adoption is requested.

dvt-prerequisites {"version":1,"outcome":"O1","input":{"revision":"079922cf9090f9f61e1e38110b448bfaac8fba20","path":".planning/milestones/required-component-index/notes/phase-1-corpus/inputs/host","sha256":"4b155701363ae101297e387760bb5d943af9dd07d8f3e1fd4518c13ab1b05f33"},"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias","edges":[],"adoption":{"mode":"incremental","decisions":["directory-alias-admission"],"consumer":"components_index.workflow_scope","application":"none"}}

## 4. Phases, deliverables and inherited obligations

### Phase 1

One phase owns the alias decision and all its callers. Separating safe cases
from refusal tests would leave the first useful result unprotected.

| ID | Source and existing capability | Required result and first consumer |
| --- | --- | --- |
| O1 | #193 reproduction, `components.index` and `tests/test_tools.py` | Both installed readers verify the greeting, find it once and leave repeated searches read-only. |
| O2 | #193 safety cases, [prior census](../../required-component-index/notes/phase-1-spec.md#source-scope-and-evidence-plan-r1-f4-f6-and-spec-r1-f6), `commits.check` | Reuse the path validation principles of `skill_target` and `feature_path` without adding a runtime dependency on commit checks. The census rejects unsafe links and still detects uncounted source. |
| O3 | [#177 scope and freshness](../../required-component-index/notes/required-component-index-plan.md#scope-and-freshness), `components.index` | Verification, direct lookup and commit comparisons consume the selected view. Show stale proof, retarget, deletion and recovery behavior. |
| O4 | #193 integration, `routing.setup` and `plugins.parity` | Exercise first entry and resume across both workflows. Replay the pinned GND example and identify the next independent hold. |
| O5 | [Plugin contribution rule](../../../../CONTRIBUTING.md#every-feature-ships-in-both-plugins) | Deliver paired cases, updated user guidance, component evidence, regenerated packages and compatibility checks. |

dvt-obligation {"id":"O1","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O2","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O3","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O4","producer":"phase-1","consumer":"phase-1"}
dvt-obligation {"id":"O5","producer":"phase-1","consumer":"phase-1"}

## 5. Documentation, skills and compatibility

Phase 1 owns the shared components reader, [Build guidance](../../../../skills/components/references/build.md),
[site](../../../../docs/components.html#workflow-verification) and affected
workflow references. Explain supported relative links with a real example,
how to diagnose each refusal and when a synced companion needs attention.
Check Codex, Claude Code and synced project paths. Keep settings, query
documents and public command exits compatible. Review the export inventory,
paired expectations and empty transitional maps. Bump and rebuild both
plugins from source. Refresh the index and proof under authorized scope.

## 6. Risks and controls

The pinned GND tree has 73 mode-120000 entries, 36 per client plus
`.planning`. Inspection with `git ls-tree -rtz` and `git cat-file blob`
found 37 real tracked target trees, 27 containing only Markdown. Each
relative target stays in the tree with no further link or gitlink along
its path. The catalog is `dev/components`. These Git facts do not prove
live eligibility. Exercise every link before the final source verdict
so a different hold cannot mask a missed alias.

## 7. Out of scope

No changes to GND, its receipt, installer, planning layout or project policy.
No blanket ignore for hidden folders, no new exclusion grant and no weakening
of the exact delivery comparison. Leave #158 and the prior milestone's other
questions with their owners. No claim that a successful alias decision by
itself resumes the three branches.

## 8. Execution, approval and review protocol

Use one independent plan review and record the delegated ruling against exact
bytes. Execution requires a subsequent request. Before the spec gate recheck
the integration base, including the parity changes in PR #208, and the
[project sampling rule](../../../../.devtools/project.md#sample-coding-jobs-for-comparison).
Select the driver, focused gates and cadence in the native phase receipt.
Require the spec ruling before edits, then private capture with live entry
and matching completed usage, test-first implementation, independent diff
review, refactoring review and a phase record. Keep client setup, review
capacity and implementation authority separate. Record any gap.

Budget the first implementation hour for O1. Show the original refusal first.
At the checkpoint report elapsed time, the first result or exact blocker,
and the remaining obligations before expanding coverage. Plan for a further
three implementation hours for O2–O5, then reassess any unfinished work.
These estimates grant no spend or launches.

## 9. Verification and close

Run focused checks via SSH on beast-3. The new selectors below are phase
deliverables. They have no planning-time result.

| Criterion | Verification |
| --- | --- |
| O1 | Use the exact MVP command. For each plugin demonstrate the link-free control, the tracked link, successful probe publication and repeat lookup. Assert both canonical module names, positive rank and uniqueness, zero negative hits and unchanged bytes on repeat. Add two links to the same Markdown-only directory and verify both bindings with unchanged module counts. |
| O2 | Require exit 2 and the named path for source-root and ancestor links, inside-root redirects, absolute, escaping, chained, dangling and cyclic links, links back to an ancestor, nested repositories, protected paths and excluded, empty, ignored-only or untracked-only targets. Include catalog, evidence and generated output redirects and unchanged file-link controls. Separately require `ambiguous_scope` for uncounted Python under a real target and beside a good alias. No refused case writes proof. |
| O3 | Exercise unborn and existing repositories. Block untracked, conflicted, unstaged retarget and unstaged deletion cases. Stage add, retarget and delete, refresh proof and verify each commit. Change only live paths during staged and historical replay and require identical results. Require fresh verification after a canonical edit. Swap the link or redirect a parent between inspection and use and require refusal without publication. Retain scope, boundaries and delivery in `test_workflow_index_verification`. |
| O4 | Use the existing delivery harness in `tests/test_workflow_routing_setup.py` for both plugins and sync, both workflows and both client configurations. Check success and refusal, including resume. Run the pinned replay below. |
| O5 | Run the generated build check against the merge base, strict index, staged and range checks and offline parity. Verify local documentation links. Record commands, exits, cases and any missing evidence. Monitor required macOS checks if a PR is opened. |

For O4, provision a clean disposable GND checkout at `../gnd-193` on
beast-3. The explicit replay command below must fail for a missing or wrong
revision. No network or external fixture is required in ordinary test runs.
Assert all 73 alias decisions from the candidate reader separately. Then
run its public `workflow-check --workflow milestone --target duckdb-derivations/phase-05`,
also targeting `pyrel-derivations` and `souffle-derivations`. Expect exit 2
with `ambiguous_scope` at the mismatched companion in §1, with unchanged
checkout bytes. The replay test exits 0 only on all expected observations.

At close require every obligation, a question sweep including phase questions,
independent close review and a separate close ruling. Keep all checks focused.

dvt-close {"phases":["phase-1"],"questions":["Which aliases were admitted and which paths still blocked GND?","Did all delivery and Git views preserve source coverage and proof freshness?"],"requirements":{"gnd":"env DVT_GND_ALIAS_TREE=../gnd-193 uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_pinned_gnd_alias_replay","aliases":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py::test_workflow_directory_alias","guards":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'workflow_directory_alias or workflow_index_verification'","delivery":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_workflow_routing_setup.py -k 'required_index_delivery or directory_alias'"},"slow":{"command":"bash devtools/ci_local.sh parity","trigger":"After the paired plugin rebuild and before close on beast-3","reason":"Check installed behavior across deliveries outside the first fixture"}}

## 10. Owner decisions and open questions

The proposed rule admits tracked aliases by evidence from the checkout.
An explicit per-project list would require a new setting and duplicate the
Git binding while needing the same validation. Use the smaller rule if the
refusal matrix holds. Keep normal scope review for every real source.

Which aliases were admitted and which paths still blocked GND?

Did all delivery and Git views preserve source coverage and proof freshness?
