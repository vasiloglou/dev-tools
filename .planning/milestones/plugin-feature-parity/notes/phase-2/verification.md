# Verification sequence

The two test groups first ran while the generated packages were changing. The snapshot for those runs was invalidated. The first group exited 0 with 195 tests. The second exited 1 with two failures. Rerunning the two upgrade cases independently left the prior manifest fixture as the single failure. Its original synthesis changed the version and name on the current manifest, picking up unrelated text changes. The historical fixture now reads the Git object, exercises a one-byte local edit and requires the refusal. No trust list was extended. The own-index selection failed independently because its exact dependency assertions predated the new resolver edges. The updated selection checks the forward and reverse graph and keeps the unknown-load check.

The original diagnostics include private local paths and are outside history. Only a holder of the logs can verify their hashes.

| Run | SHA-256 |
|---|---|
| Original consumer group | 12410039440ae017153667c4359b4e33ad045869ebdae8cb41094b5fb09ca50e |
| Two isolated cases | 70f106b5957513951097160612e2d3d7606ebc285b101c60ff316958f81f5b8a |
| Own index | c306aca90646f59b730f543de9d270cbb4f4e01b13c8a7a52aee787105b5e768 |

All nine affected modules were selected again after repairs. The 26 review cases are a subset of that selection. Keep the pre-review and repaired counts separate. The first staged comparison used a separate Git index. Its write-tree and the deployed local migration commit tree were identical, 442a0c1a3c04d30f7bc093bbaaeae0219784a075. The original approved constraints are preserved in the phase ruling. The first migration receives a local version of 0.2.1 and the paired repair receives 0.2.2. Neither build is a release.
