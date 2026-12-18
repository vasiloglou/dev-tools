# Phase 1 observations

At 19:35:06 UTC on 2026-12-17 the first paired run started on the
reader at `1762dff9`. Both plugins stopped at the same link.

    {"action":"Blocked","catalog":".devtools/components/COMPONENTS.md","cause":"unsafe_path","recovery":"Resolve unsafe_path at .claude/skills/greet, then retry demo","target":"demo","version":1,"workflow":"milestone"}
    2 failed in 2.81s

After rebuilding both plugins the same selector finished at 19:35:37 UTC.

    2 passed in 4.42s

This was 31 seconds between the first command starting and the successful
run finishing, within the first implementation hour. The two modules were
`host/__init__.py` and `host/greet.py`. The positive hit list was
`["host.greeting"]` and the negative list was empty. Both aliases of the
README directory changed bindings without adding a module. At this checkpoint
the full O2–O5 matrix, delivery, replay and production build remained.

## Selected views and scope

Two fixture runs exited 1 before a successful snapshot replay. The native
snapshot helper expects an existing temporary parent and a Path prefix.
The fixture now supplies both. The test calls the hook's actual snapshot
function and inspects each isolated checkout with the installed workflow
reader. It substitutes only the final check_view callback. The repository
hook itself runs separately during commits.

An initial staged check of the #208 integration exited 1. The staged
scope had changed relative to HEAD. Keep the requirement for agreement
between HEAD, index and disk. For scope changes use the exact proposed
tree in a disposable commit on beast-3. Run the hook there and check
the delta separately with the parent-to-candidate range. Check the actual
committed ranges against their matching inventory. The staged view at
the candidate tests its consistency, while the range tests the change.

The first product range on a disposable candidate reported three missing
replay obligations. The three rows in .devtools/reach-evidence.json
exercise the configured build root with --check on both sides of the
change. Those runs demonstrate packaging. The direct fixture cases
exercise the changed branches. The build reference digest uses the
rendered plugin text because the launcher and path names are substituted.
The two transitional export maps remain empty.

## Pinned replay on bda58539, 085d7965 and f6dc290e

The opt-in test checks each binding against the link name and expected
target. An additional observation of the same reader counted the distinct
directories and compared the SHA-256 of the synced companion and installed
companion, in that order. Direct workflow-check output follows.

    b6a9f8817d73c5357795917ce5cc964c14c7130a
    73 links to 37 directories
    {'.claude': 36, '.codex': 36, '.planning': 1}
    ambiguous_scope .claude/skills/components/scripts/python_reach.py
    d095246b0c5c5e3e7cc47d5db21f929f226e64446c8991e095a8fb01323271c6 python_reach.py
    f2011bce4b75dff9bd320743cc053f600fa9ac066edf8029a4a94f68cd88a24e python_reach.py
    {"action":"Blocked","catalog":"dev/components/COMPONENTS.md","cause":"ambiguous_scope","recovery":"Resolve ambiguous_scope at .claude/skills/components/scripts/python_reach.py, then retry duckdb-derivations/phase-05","target":"duckdb-derivations/phase-05","version":1,"workflow":"milestone"}
    exit 2
    {"action":"Blocked","catalog":"dev/components/COMPONENTS.md","cause":"ambiguous_scope","recovery":"Resolve ambiguous_scope at .claude/skills/components/scripts/python_reach.py, then retry pyrel-derivations","target":"pyrel-derivations","version":1,"workflow":"milestone"}
    exit 2
    {"action":"Blocked","catalog":"dev/components/COMPONENTS.md","cause":"ambiguous_scope","recovery":"Resolve ambiguous_scope at .claude/skills/components/scripts/python_reach.py, then retry souffle-derivations","target":"souffle-derivations","version":1,"workflow":"milestone"}
    exit 2

The checkout remained clean. This replay measures the shared revision
only. No GND receipt was updated and no planning path was followed through
a discovery link.

## Review repairs

The first Gemini review found that a nested repository masked the
offending alias. With the corrected expectations on bda58539 the two
public checks named `nested` with `ambiguous_scope`. Checking the link
against the collected boundaries first produced `unsafe_path` at
`alias`. A plain boundary still returns `ambiguous_scope`.

    2 failed, 4 passed, 28 deselected in 4.20s
    6 passed, 28 deselected in 3.12s

In a disposable clone at bda58539, remove only the three conditions in
real_directory for Git metadata, known boundaries and a nested .git
entry. Regenerate both plugins. The original guard matrix exited 0 on
this mutant. The new cases for an already tracked directory with a .git
directory or file detect the missing guard. The two boundary probes
also detect a directory lookup at .git or a known gitlink.

    30 passed in 13.82s
    4 failed, 2 passed, 28 deselected in 4.54s
    2 failed in 2.31s
    2 passed in 1.96s

The repair changed the two generated reader hashes again. The first
repair candidate needed the catalog reread for components.index.
Record alias diagnosis order there and the unchanged interface in
subsystem.rule_check. Refresh the reachability IDs for the repaired
blob. Rebuild and reverify on the same 21 roots. The committed checks
use separate range comparisons for these approved digests.

| Through | Scope SHA-256 |
|---|---|
| 300233b6 | 611bd3623bf30f475e8594fac16dd2df6f7605569de416d8532615ccb7bc2130 |
| 1762dff9 | 73b496f7ba08809889c3f26a2b2fdd17977dd0857afd7d18974bac45394cd65a |
| bda58539 | 4b3de56ea6cd2a9ee2d690fce9d34ae2167fcc9b9b8c113ce862418499b333ff |
| 085d7965 | 32d69ff3c090d904845383c58b54670d3a10cc1913426efd092171b0f2d241b8 |
| f6dc290e | 39554c0f9ab7f88fae6c74403ab2acef5939231c6bff70cc9cff0e31a78da09e |

The second review confirmed both repairs and exposed source-suffixed
directory names being treated as files. A staged directory named alias.py,
next.js or tools.sh must be recognized as a directory. The same names
pointing to host/greet.py must still be refused. The paired control
succeeded after dropping only the verified names from file classification.

    3 failed in 2.62s
    3 passed in 1.80s

The final repair again changed the two reader hashes and the cumulative
reachability IDs. The candidate check detected the three stale rows.
Replace those three keys with the selected blob's keys, retaining the
same configured builder and direct behavioral controls. Each earlier
commit retains its original evidence.

## Guidance and reuse

The local link inspection resolved 20 references from docs/components.html
and three from each Build reference in source, dvtm and dvtp. The
installed versions use the plugin launcher and project settings. Both
client configurations select the same delivery contract.

Adapt the bounded link principle in commits.check.skill_target. Its
location in commit hooks prevents a direct import in a standalone reader.
Reject the suggested reuse of handoff.notes.ignored_inventory for
release_plugins.check_behavior. The release change only pins the rendered
catalog and parity runner. The hand-off function describes ignored files.

The review helper's generated diff files retain literal spaces on blank
context lines. Preserve those patches and the verbatim reader excerpts outside
the extra whitespace check. The project's pre-commit hook still judges each tree.
