# Project exclusions and D6

The owner approved the recommended exclusions and local configuration for this repository and its beast-3 verification copy. Commit `baf21b87` contains the [scope and ruling digests](../../../../../.devtools/components/scope.json). The 21 roots cover exactly 197 eligible files at this revision.

| Group | Roots | Files |
|---|---:|---:|
| Milestone history and fixtures | 13 | 65 |
| Examples | 5 | 25 |
| Generated plugin trees | 2 | 106 |
| devtools/ci_local.sh | 1 | 1 |

The original local approval at `baf21b87` pinned SHA-256 `38e1abe083eb032f3903c3e447295e021bb02b02449dded56482bd739b24ee51` of the raw scope file. A fresh clone needs independent approval. A changed inventory requires renewed rulings. The shared reader has no project-specific exemption.

The first verification with draft queries exited 2. Seven positives missed first place and 14 negative controls shared words with actual capabilities. The amended catalog retains all 31 positive inputs, including the nine existing cases. Only the ambiguous negatives were replaced in [the query set](project-queries.json). For example, “calculate mortgage” matched “calculate”. “mortgage amortization” removed that overlap. The search algorithm stayed unchanged.

At `43fa3c03` the [proof](../../../../../.devtools/components/verification.json) covers 49/49 modules and 31 components. Each positive ranked its component first and every negative returned zero components. The [recorded search](../../../../../.devtools/components/receipts/66ce979c04764801929b823667b94e59.json) returned `components.index` first among component hits. The follow-up check exited 0. These observations establish D6 for this inventory.

At `fc564042` the owner-authorized refresh changed only the two generated inventories and the CI digest pins. The same 197 files remain excluded. Local Git approval then pinned `57f32502eabfe5aff9fcc08a24ac8cf5d7e03e324ef56c9e6c85b2b15f5b6831`. Verification at `7404bc85` retained all 31 cases. The [fresh search](../../../../../.devtools/components/receipts/c3434075ef664b3593b7535ad1c03827.json) again ranked components.index first among components. Replay exited 0.

The final rebuild refreshed just the two generated plugin inventories at `9fc4d51a` and `95515c62`. Local Git approval in the working repository and the final beast-3 copy pins `e166db6101217f165ccfe77600d8391545285684e1e8d6f50332319779d237b0`. The 21 roots and 197 files are unchanged. At `495de0b0` all 49 modules were covered and all 31 search pairs matched their expected results. The [recorded search](../../../../../.devtools/components/receipts/861e4b0f05824196b24b5daa34f5c831.json) ranked components.index first among components. Replay exited 0.
