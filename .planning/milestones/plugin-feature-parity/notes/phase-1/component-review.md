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

## Metadata readers raised in F6

The GSD and phase readers discard indentation and overwrite duplicate keys. The hand-off reader treats each colon-bearing line as a scalar. The routing prompt reader rejects duplicate requested fields but selects a flat set of workflow keys with a restricted alphabet. None preserves the distinction between an invocation flag and a nested description or list. Adapt scalar trimming and duplicate refusal in plugins.build. Preserve the checker's ability to run as one isolated historical Git blob with no imports from the proposed checkout.

## New matches after review

- check_description checks plugin and marketplace fields. Reject reuse of plan_reuse_fields, which reads Markdown declarations in phase plans.
- header_scalar adapts scalar's handling of quotes and comments. The checker additionally validates the whole value and rejects malformed or nested values.
- skill_fields reads invocation metadata. Reject entry_commits, which dates component fields from Git.
- reject_tracked_caches adapts the Git listing idea from walk_project. Here the tracked cache itself is a refusal and must remain visible.
- migration_floor verifies historical Git trees. Reject run_graph, which maps runtime loads between components.
- The initial merged_union candidate is superseded by the shared migration_floor. The release helper no longer maintains a separate implementation.

The staged comparison also raised skill_fields against implicit_invocation and git_packages against check_exports. The first pair has different schemas for skill headers and Codex invocation settings. Keep the policy reader closed. The second pair serves separate roles. Git packages are data read from objects, while check_exports runs the isolated comparator on proposed package bytes. Reuse the comparator rather than the release wrapper from the builder.
