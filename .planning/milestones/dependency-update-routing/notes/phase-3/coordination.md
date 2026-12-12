# Coordination for #112 · 2026-12-11

The owner’s release hold in .planning/milestones/agent-context-selection/notes/auto-intake.md at 36f0c841b556634e9ef8081e87b27c4b5848c607 applies here. Keep all plugin tags and publication on hold until #112 can close and the owner decides to release. The separate C3 approval at 117627ad covers its 12 slots on existing subscriptions with zero extra spend. This routing run consumes none of those slots. The routing experiment stays on the 0.1.91 tree. Its test-only work does not change the plugin version.

## Integration check

At b7f7c9f0870a4ee1a3b4dbf2be019848620a0366, git merge-tree --write-tree --name-only against context 117627ad exited 0. This checks automatic text integration only. It does not change a branch. The context branch has an unreleased 0.1.93 build from 66d5b819. Its C3 trial inputs at 7e293ced bind handoff.py and handoff.md.

The same command comparing agy f8f8e822b85e9609641ab53a020d26c2d3291f89 (local 0.1.94) with context 117627ad exited 1. Conflicts were in .devtools/components/COMPONENTS.md, .devtools/reach-evidence.json, devtools/PLUGIN_VERSION and the two generated plugin manifests. The shared hand-off sources and tests auto-merged in that calculation, but the combined bytes differ from the C2 freeze. Reconcile sources and version, regenerate the plugins and component index, recheck reach evidence and ownership, and rerun the applicable gates on the integrated tree. Rebind C3 to the actual integrated inputs before launch. Never hand-edit generated manifests.

## Remaining work outside this milestone

The context driver must bind the C3 inputs and verify remaining included capacity before launch under its own approval. Context selection needs its own outcome, integration or retirement, compatibility and close. Neither branch establishes that #112 can close by itself. No release or change of owner authority follows from these local comparisons.
