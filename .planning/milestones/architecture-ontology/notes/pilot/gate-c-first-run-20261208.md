# Gate C first-run custody receipt

2026-12-08. Custodian Codex gpt-6.2-astra verified and evaluated the frozen reserve once. Gate C missed mandatory retrieval thresholds. The external blinded decision comparison was not run under the owner’s stop condition. No paired decision accuracy or decision-reader effort was measured. Phase 4 requires the plan’s miss disposition.

| Metric | Frozen baseline | Candidate first run | Gate C |
|---|---:|---:|---|
| Ownership top one | 6/12 | 8/12 | Report |
| Ownership top three | 9/12 | 8/12 | At least two additional correct, zero lost |
| Paired ownership gains / losses in top three | — | 1 gained / 2 lost | Miss |
| Both related endpoints in first three | 0/4 | 0/4 | All four |
| Expected typed relation with source evidence | unavailable | 0/4 | All four |
| Related cases assigned equivalence | — | 0/4 | Zero |
| Unsupported queries with empty projected hits | 0/4 | 2/4 | All four |

Both related endpoints were absent as a pair even across the full emitted component-hit lists for all four related cases. Candidate top-three scoring used first occurrence of each distinct emitted component, preserving rank. Unsupported credit required a successful run, an empty list and the candidate’s explicit abstention. No case was dropped, repeated or replaced.

The clean pinned reference commit was `314499028d906e3ef41633959ef3b7af95fc7f5d`. A new private detached clone was verified clean at that commit, then received only the frozen untracked snapshot. The pinned catalogue matched the candidate catalogue byte-for-byte. Bundle manifest SHA-256 `b16c77d5d406348234de2971735cd72d8aabc4c4a328935d8511df15ca247072`; all four entries verified. Separate script and snapshot SHA-256 digests were `250334c47faaa77ce73b647216631980caf54ac6edb1fb0ab8f67c99a245d671` and `cee3f1958443ffb8850f48c5c104e3cf226776c3821b438a31482eb7dee63acb`. The pinned reference baseline was reused by its frozen digests.

The first-run custodian invoked the following command from the disposable clone once per reserve query. All 20 search invocations exited 0 and 20 stdout/stderr/status triplets were retained. First-run wall time was 4.924 seconds. Source and candidate identities were verified before the first query.

```sh
/opt/homebrew/bin/python3.12 -B /private/tmp/ontology-phase3-candidate.pY9AOs/plugins/dvtm/skills/components/scripts/components_index.py search --ontology architecture-pilot-snapshot.json --limit 20 "$question"
```

First-run manifest SHA-256 `1eb70da251e52d6adf039334d3ec638a0a48aa991c14c92996570620ee1b031e`. Durable encrypted first-run archive SHA-256 `c74d8c1eb7f6c3cb425deebe86753c12d386b30b2a4d1ab0d0fe14f36b17df18`. Local Keychain decryption reproduced the packed input and verified all first-run manifest entries. The reserve has now been evaluated; repeats can serve as development evidence only.

- Reserve freeze.sha256: `8a80cf93fe0da3a79b6983cf14258a720831bbfd09c429030200108162b173e0`
- Reserve baseline.sha256: `f7b71b8c53d356365f3c77ec1f8ebc08467e5ca4d6394c993be0357e445ef1cf`
- Reserve replay.sha256: `75d8ac61a9ac43c2d3f3cbec975f02c06f37551da1d3ca600d8f157239b5b4c5`
