# Local history and integration · 2026-12-11

The range-wide attribution gate caught a missing coder trailer on the coordinator's owner-approved evidence refresh. The phase gate had started just after that commit. The corrected local branch adds the missing attribution to the message and carries the resulting parent changes forward. The six original commits remain on the local branch codex/agent-context-selection-frozen. Frozen evidence and record citations continue to name the original revisions. Every pair below has the same Git tree and git diff --exit-code exited 0 on every pair. No trial was repeated.

| Frozen commit | Equivalent on codex/agent-context-selection | Shared tree |
|---|---|---|
| bbf6f43a9a87eb276e14041c41d9bc595b44e915 | 439c8f3faa712aa4c505f873430b5553fc3bb7d1 | 795a5fc0f337244e87b2bd1930bea4c0eaffb25a |
| 8677665f3851bd13c47c3bda6402d48e5bfdb0a7 | d3c678222f0f464d744b9a5c9c322ceca0bc5d0d | de3df57d2c8c402c6578bb6aaaa85f0ad3722805 |
| f19603e1f5b6535a5267de1d95ed2c3fb677bd55 | 42b3875cd1faaa37b2ea7c70244af0304bba82c1 | 04a7c812b60ba8cf33bdf0ead10a842aa82693ff |
| 0c699968ae3a5d9bd064439c6133a183b77332b3 | 99360c58b38b30b2cf7be33e09bffdfb5dcbe22a | d0c7034171fb7dad0aef674958178410051f797d |
| 740fdde5d7099a3eded9a1654c54e26238fc717b | 15ea8986d4a9c1361689ef1d5da461c71a384321 | 4f8583b874a3b1bc72843fc110f3f9d2e3cb5520 |
| a3ec75bca8bbeae00b9a3ca001f31b0773aa4b70 | 8d4bbb2d75033e61205df9406d74cf4035cb18ec | 158257dcc30e42547744fc78ba47c78f39d06678 |

The original trial source at 0c699968 is also available as the tree at 99360c58. Its recorded identity stays frozen. The review and retirement tree at a3ec75bc is also available at 8d4bbb2d.

## Dry integration checks

Against the retirement tree, git merge-tree --write-tree --name-only reported the following results.

| Other revision | Exit | Conflicts |
|---|---:|---|
| dependency-update-routing f66fc360 | 0 | None |
| origin/main c12b11d8 | 1 | .devtools/reach-evidence.json, devtools/PLUGIN_VERSION, plugins/dvtm/.claude-plugin/plugin.json, plugins/dvtp/.claude-plugin/plugin.json |
| agy-cli f8f8e822 | 1 | Same four paths |

Retirement restored the hand-off sources and ontology together. The earlier conflicting ownership files and component index no longer conflict here. Before a future release, reconcile the evidence and version under the owner's direction, rebuild generated manifests and check the combined source digests against reviewed ownership. A clean dry merge does not establish compatibility. No branch was merged. The #112 hold remains.
