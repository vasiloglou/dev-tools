# Phase 1 delegated spec and corpus ruling

**2026-12-06 — Delegated approval (auto=true).** The owner's [milestone intake](auto-intake.md) and the [plan gate](../001-plan.md) authorize this ruling. Approve Phase 1 only, with spec decisions D1–D3 and the corpus-first instrument. Exact source semantics remain subject to the fixture and retained-source gates. The independent Claude Code diff review uses the selected scope and a budget of one initial round and at most one follow-up. The optional pre-implementation spec review is omitted.

The implementability sweep checked that independent positive results and each deliberate mismatch can be computed from event-local input fields, and that the pilot can report missing evidence directly. The fixed observation window excludes the earlier sample. The answer key was assembled before the evidence runner. The first control execution exited 2 because the runner did not exist.

| Artifact | SHA-256 |
|---|---|
| [phase-1-spec.md](phase-1-spec.md) | `672d180c4f56b77917b9cda2a509a5a2c63c932caa19b1d1be7ef7c2b2408a4d` |
| [README.md](phase-1-corpus/README.md) | `f53b82acade5141155f066e2737d1dcac114505ebf2a8fa4a6fb41d70dc90a15` |
| [expected.json](phase-1-corpus/expected.json) | `8df107b2c33ad255fb967cac0ddb092c0490310aefc5a82bdda274bd4b81464b` |
| [claude-buckets.json](phase-1-corpus/inputs/claude-buckets.json) | `b3e4d33826bce0bbe78bf9c0b94c3175fac9e88f59e5be00096b276467ccf726` |
| [claude-interrupted.json](phase-1-corpus/inputs/claude-interrupted.json) | `40d9cc23d57ec086a18e0fa6d0ff52c2c9175065589d6df383beea0a8cb53b5a` |
| [claude-priced.json](phase-1-corpus/inputs/claude-priced.json) | `80349baca33e3d030a98a6a4d7ddbd9d48f3daf330d750eee0e06df830d5272d` |
| [claude-repeated.json](phase-1-corpus/inputs/claude-repeated.json) | `5d25bf2b2b063a237fb33a3858eec8257bc1a6f8e5e4d14e55fd5394a2124f8b` |
| [codex-attribution.json](phase-1-corpus/inputs/codex-attribution.json) | `8ed5d785cfa3c44f5e142063d8a933cb7cfcddb9175af57a8fca1fe11527aa38` |
| [codex-buckets.json](phase-1-corpus/inputs/codex-buckets.json) | `448febb4331826cf2e6db77b4d93ae9282b777ef70e3e6d1d24cca4ddbd9f5c2` |
| [codex-cache-write.json](phase-1-corpus/inputs/codex-cache-write.json) | `ff7190b85508a89c72c9e743b6be55dc24fd8fdecada776f67661b58bfcb1140` |
| [codex-repeated.json](phase-1-corpus/inputs/codex-repeated.json) | `c33c2c1a7057e1cb271d48493f6fbb76ea06cadb97a0d431311bcacf8153e570` |

## 2026-12-06 delegated review amendment

Delegated approval (auto=true). Retain the original ruling for the original bytes in 10b5c75. The remaining authorized review round covers the revised scope.

| Artifact | SHA-256 |
|---|---|
| [phase-1-spec.md](phase-1-spec.md) | 5f083aea231da1d4474667982dc26a029cecc93bad82fe5b420f30d35de1f11c |
| [README.md](phase-1-corpus/README.md) | 4eabfbdb47c415eaf31867c47812a61c98f2efdd84aab2af4e7616407478cb7a |
| [expected.json](phase-1-corpus/expected.json) | 1386e633d560ad242241a8ea5ff51fd58aa2dab34027524e1b1c145ce259f4ee |
| [claude-buckets.json](phase-1-corpus/inputs/claude-buckets.json) | d79b8b9bc5e4caa33eef80ffa482c99358043661b807a6c8ad7d56f6fcbc66fa |
| [claude-interrupted.json](phase-1-corpus/inputs/claude-interrupted.json) | c020458d3384255a5650f5764ef682fc614e847f0139dcc2f850c5e7bfca6308 |
| [claude-priced.json](phase-1-corpus/inputs/claude-priced.json) | 2bba3076281fbe005446371156d5dfe4cd2ec738568208ccacb9862ba2a4ec57 |
| [claude-repeated.json](phase-1-corpus/inputs/claude-repeated.json) | 475ac3018f54978e5fa23c9e8c278075f8e4f043f45c55a0349d21de74c88dae |
| [codex-attribution.json](phase-1-corpus/inputs/codex-attribution.json) | 6cce54e1996ca9c8fa1c7a3438222bc83f65468e159cb27bc83a3c4678e08a5b |
| [codex-buckets.json](phase-1-corpus/inputs/codex-buckets.json) | 02e308cf9b898661935fe7a969a1c091cab310ab855b859805f0fa218c8c2736 |
| [codex-cache-write.json](phase-1-corpus/inputs/codex-cache-write.json) | 2582b09a6d7fedee446d455934264a77f18252cb47af8b235a5a0fbf8b7bd479 |
| [codex-repeated.json](phase-1-corpus/inputs/codex-repeated.json) | 7182af45c5cd5a5871c0b795a342527d113a1bd4aad8c8b191b31c09e82ad05d |
