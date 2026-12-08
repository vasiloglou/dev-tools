# Public fixture frozen before recovery

Git commit 314499028d906e3ef41633959ef3b7af95fc7f5d, tree c14d3dc5eb7511086921ee6b780a42d74c82a144. Public development families include sync/migration, release/build and the published queue duplicate control. The custodian excludes every component assigned to these families from the scored owners and relationship endpoints.

| Family | Proposed responsibility or relation | Source witness |
|---|---|---|
| Sync/migration | sync.copies owns detection of other planning systems. migrate.from_gsd delegates detection to sync.copies. Migration remains responsible for rendering migration-specific output. | devtools/from_gsd.py:495 invokes sync.other_plans in devtools/sync.py |
| Release/build | plugins.release owns advancing the version. plugins.build owns regenerating the distributed plugins. A release bump delegates regeneration to plugins.build. | devtools/release_plugins.py:136–141 reads and writes the version and invokes build_plugins.main |
| Unsupported | docs/assets/shots/components.png, selected as documentation, should receive a frontier disposition and contribute zero semantic mappings. | Tracked PNG |
| Invalid endpoint | pilot.absent_component is absent from the pinned catalogue. Reject a mapping to it. | Inspect the catalogue and exported facts. |

A responsibility describes the work. A component names its indexed owner. A call is an observation. A candidate is a proposed mapping awaiting adjudication. “Rebuild plugins” can be a release subtask while the build component owns regeneration. Shared wording alone leaves the components distinct.
