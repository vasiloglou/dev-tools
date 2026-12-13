# Phase 1 component review

The component comparison against 10decd40 identified these candidates. The decisions below supplement the recorded searches for plugins.build and plugins.release.

| Pair | Decision |
|---|---|
| source_errors and sync.resolve_source | Reject reuse. The sync operation can fetch and pick a different checkout. The check must stay on the actual local render and compare its inputs without fetching. |
| skill_parts and build_plugins.note | Reuse note. Compare the exact per-plugin banner before removing it for the payload comparison. |
| union_controls and from_gsd.tool_folders | Reject reuse. Finding top-level client directories says nothing about the invocation permissions of an individual skill. |
| git_packages and sync.read_commit | Adapt the Git tree and mode approach. The sync primitive materializes the whole checkout, rejecting unrelated symbolic links. The comparator reads the selected Git objects without writing a checkout. |
| release_build and release_plugins.changed_since | Preserve changed_since for the existing tag decision. Its diff omits a version-only change by design and says nothing about proposed bytes before a bump. Use the renderer and prior inventory to check those. |
| release_floor and changed_since | Keep both. Selecting the previously released comparator needs the release history and committed inventory. A working-tree diff cannot supply them. |
| check_exports and components_index.git | Reject reuse. The release tool must run a fixed checker on isolated candidate files. A component index subprocess wrapper would add a dependency on a skill without isolating the comparator. |
| merged_union and released | Reuse released for selecting the tag. Determining when the migration happened additionally needs the inventory history and a validated intermediate tree. |

Other staged search suggestions involved reading an unrelated hand-off inventory, loading repository metadata and rendering cleanup and trial output. Those are separate formats and cannot substitute for strict parsing, Git object reads or plugin rendering.
