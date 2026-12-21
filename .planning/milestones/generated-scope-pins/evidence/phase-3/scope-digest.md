# Phase 3 criterion C1: scope.json digest at three points

- **Date:** 2026-12-21.
- **Run in:** a disposable worktree of ba167d51 (removed afterwards).
- **Reader:** the installed dvtm 0.2.104 (`components_index.py workflow-check --workflow milestone --target generated-scope-pins/phase-03`).
- **Approval:** the clone approval, unchanged throughout: 19 digests including 773ab97e.

## First run, exactly as the plan states the criterion

```
## 1. head ba167d51
scope.json sha256 773ab97eb2ee483dd695ecd947ac03fdfaa716d3754a1132c62c490afe578b7e
{"action":"Ready","catalog":".devtools/components/COMPONENTS.md","cause":"verified","recovery":"","target":"generated-scope-pins/phase-03","version":1,"workflow":"milestone"}
workflow-check exit 0
changed: .devtools/components/modules/skills.md plugins/dvtm/skills/components/scripts/components_index.py plugins/dvtp/skills/components/scripts/components_index.py skills/components/scripts/components_index.py 
## 2. after a skill-script edit, build_plugins.py and write (staged)
scope.json sha256 773ab97eb2ee483dd695ecd947ac03fdfaa716d3754a1132c62c490afe578b7e
{"action":"Update","catalog":".devtools/components/COMPONENTS.md","cause":"stale_proof","recovery":"Run components Update and verify, then retry generated-scope-pins/phase-03","target":"generated-scope-pins/phase-03","version":1,"workflow":"milestone"}
workflow-check exit 3
bump exit 0 -> 0.2.105
changed: 7 files
## 3. after release_plugins.py bump (staged)
scope.json sha256 773ab97eb2ee483dd695ecd947ac03fdfaa716d3754a1132c62c490afe578b7e
{"action":"Update","catalog":".devtools/components/COMPONENTS.md","cause":"stale_proof","recovery":"Run components Update and verify, then retry generated-scope-pins/phase-03","target":"generated-scope-pins/phase-03","version":1,"workflow":"milestone"}
workflow-check exit 3
```

## Second run: the proof regenerated at point 2, and the bump on its own at point 3

```
## 2'. skill edit + build + write, then the proof regenerated with the unchanged approval
verify-stdin exit 0
scope.json sha256 773ab97eb2ee483dd695ecd947ac03fdfaa716d3754a1132c62c490afe578b7e
{"action":"Ready","catalog":".devtools/components/COMPONENTS.md","cause":"verified","recovery":"","target":"generated-scope-pins/phase-03","version":1,"workflow":"milestone"}
workflow-check exit 0
## 3'. release_plugins.py bump alone, on top
bump exit 0; changed: devtools/PLUGIN_VERSION plugins/dvtm/.claude-plugin/plugin.json plugins/dvtp/.claude-plugin/plugin.json 
scope.json sha256 773ab97eb2ee483dd695ecd947ac03fdfaa716d3754a1132c62c490afe578b7e
{"action":"Ready","catalog":".devtools/components/COMPONENTS.md","cause":"verified","recovery":"","target":"generated-scope-pins/phase-03","version":1,"workflow":"milestone"}
workflow-check exit 0
```

## Reading

- The `scope.json` SHA-256 is 773ab97e…2142 at all five observations, so no new owner approval was needed at any point.
- A version bump alone: `workflow-check` exited 0, with no other step.
- A skill-script edit changes an indexed source, so the committed index proof is stale (exit 3, `stale_proof`) until it is regenerated. Regenerating it with `workflow-check --verify-stdin --scope-from-index` under the unchanged approval exited 0, and `workflow-check` then exited 0. This step is the routine proof update for any indexed-source edit. It is independent of the scope pins and was needed before this milestone too.
- The plan's criterion said "every exit is 0" at point 2 without the proof step. That is a refuted premise. Its intent, "no new approval", holds.
