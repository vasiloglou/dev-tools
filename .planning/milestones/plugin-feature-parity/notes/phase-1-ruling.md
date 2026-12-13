# Phase 1 · Delegated approval (auto=true)

On December 12, 2026 the owner invoked `/dvt:process-milestone auto=true` for plugin-feature-parity. The coordinator exercised delegated approval over phase 1 only in this ruling. The earlier owner plan ruling remains in effect.

| Approved input or supporting evidence | SHA-256 |
|---|---|
| [phase-1-spec.md](phase-1-spec.md) | `88e801d269c3d6863a1892edcce7e56872a3ac3f2bfd221954f64a8feac61287` |
| [README.md](phase-1-corpus/README.md) | `944a48ba5c8c28573198b1a84ac66355da5175f348255ac46b2d6376b28f1079` |
| [phase-1-answers.json](phase-1-answers.json) | `58f286dcfce20bdaba5ffc047fab051ba778fa7eac6d90f0e22cc22ede80eb76` |
| [readiness-initial.json](phase-1/readiness-initial.json) | `5e64b0f8eaf60583cadea0770bae43baaab264d0263a3cc1724405ee4d2c5b05` |
| [reach-start.json](phase-1/reach-start.json) | `69a1f69a0624287d83b3a4159a8c7a481e22264539cbeeefc40d874411b66d4c` |
| [observations.json](phase-1/observations.json) | `73f4e48ef23d5a548e80eaee2a61a6adb1156cc818449af72cb5c604a00a541b` |
| [001-plan.md](../001-plan.md) | `235a2ff380b5b4bfdce002a8a8c05b1305dd8c2b91f0fe6958f7e897a96f8d66` |

## Scope and limits

- D2 retains both workflow identities and the existing approved one-sided paths through phase 1. No new one-sided exports. The complete migration requires explicit compatibility checks.
- D4 selects the independent fixture corpus and expected answers, covering all 20 stories. D6 retains builder exit 1 and release refusal exit 2.
- Verification is limited to the named focused gates, affected consumers, temporary release repositories and the required project checks. Record direct red observations before the production change. No optional spec review, extra gates or paid operations are authorized by this ruling.
- The phase spec can be implemented against the measured trees. Both use the same 117 paths. The first release comparator must bootstrap from trusted Git bytes because the current merge base lacks the proposed inventory. Later comparators must run from the trusted base. Check the two caller exit contracts independently.
- The phase remains incomplete until verified implementation turns, required review, refactoring review, gates and the phase record are available. Follow the [intake](auto-intake.md) for independent authorization limits.

### Amendment on December 12, 2026

Delegated approval (auto=true) under the same milestone instruction for the [spec with the runtime input amendment](phase-1-spec.md) at SHA-256 `8969269774da4f1473529badbd6a07e0caa33ca6a335c952fcf41d2f101c8df0`. Preserve the original trusted snapshot and test its missing-inventory refusal. Include the inventory in subsequent policy snapshots. The corpus, answers, independent review selection, cost and publication limits remain unchanged. The original spec and ruling remain available in 10decd40.
