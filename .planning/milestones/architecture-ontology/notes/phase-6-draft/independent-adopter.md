# Phase 6 independent local adopter rehearsal

Codex gpt-6.2-astra, 2026-12-09 UTC. Rehearsed guide SHA-256 `d3048e8cdd214a9b4697cc4b46ac53cc8ba6790c6fac4ee62b1e42a393946477` in newly created Git repositories with public synthetic source. The fresh repository used a separate local installation of the generated dvtm 0.1.79 candidate plugin. The available user-level dvtm 0.1.67 cache did not contain the ontology scripts. The upgraded repository already had source, a component catalogue and a committed project revision, with no verified admission receipt before upgrade. It used actual `devtools/sync.py apply --project ROOT --source CANDIDATE --as-is` (exit 0) to place the three documented scripts in `scripts/`. No network calls or publication occurred.

Each fixture generated its own Ed25519 key. The OpenSSH signatures were real and verified locally against the policy's authorized key. The fixture author and reviewer harness fields are synthetic; this rehearsal does not demonstrate production reviewer independence, real-world key ownership or a signed owner-policy file. The guide's policy is tracked under owner review; the signed bytes are the review envelope binding the committed policy digest and ruling digest.

## Observed local commands

Commands below use `PY=/opt/homebrew/bin/python3.12`, script paths under the installed plugin or synced scripts directory, and repository root as cwd. Timings cover the two repeated, clarified runs, including fixture initialization, key generation, signing, and Git operations. Fresh: 2.444s. Upgraded: 2.663s. These are machine wall-clock timings, not human adoption effort.

| Action | Exit, fresh / upgraded | Verified outcome |
|---|---|---|
| `ssh-keygen -t ed25519`; `ssh-keygen -Y sign -f KEY -n devtools-ontology-review MESSAGE` | 0 / 0 | Signed canonical envelope using a dedicated disposable key |
| `ontology_admission.py --root . start --kind phase --target 01` | 3 / 3 | Invalid signature produced pending, zero verified receipts |
| Same CLI `status --kind phase --target 01` | 0 / 0 | Same pending ID |
| Commit repaired signature and `resume --kind phase --target 01` | 0 / 0 | Exact original request admitted with verified receipt |
| Repeat identical `resume` | 0 / 0 | Same request ID, reuse=true, one request file |
| `components_index.py search "profile label handling"` | 0 / 0 | Original free-text entry point worked |
| `components_index.py search --ontology snapshot.json --record profile.label` | 0 / 0 | Exact reviewed owner, ruling, source span and recorded snapshot digest verified |
| Commit snapshot and receipt; stage source-only change; `ontology_snapshot.py ... --staged --check-only` | 2 / 2 | Refusal specifically cited stale reviewed mappings |
| Stage corrected source, mapping, signed review and signature; repeat staged verification | 0 / 0 | Corrected selected index accepted |
| Commit corrected change; `ontology_snapshot.py ... --range-base BASE --check-only` | 0 / 0 | Cumulative view accepted using prior verified snapshot revision |

Exact common arguments for the maintenance checks:

```sh
"$PY" "$TOOLS/ontology_snapshot.py" --root . --exporter "$TOOLS/components_index.py" \
  --source src --mappings review/mappings.json --review review/ruling.json \
  --previous snapshot.json --consultation "$CONSULTATION" --check-only --staged
```

For cumulative verification replace `--staged` with `--range-base "$BASE"`. The upgraded repository's pre-bootstrap commit was `90eef9048801ff7f5f84a4096f84c8ecb12d4039`. The two admission receipts matched their respective content-addressed snapshot bytes. Neither the ordinary lookup nor the admitted-operation CLI alone establishes actual delegated phase execution or publication; those were outside this guide rehearsal.

## Guide gap reproduced

The guide says to copy the snapshot to a project-relative path for lookup and keep the snapshot and receipt. It omits the requirement to commit an in-repository prior snapshot at HEAD before using it for selected-view verification. The first fresh run pointed PREVIOUS at the content-addressed file inside the Git administration directory. Both the stale and corrected staged checks exited 2 with `an in-repository preceding snapshot must be tracked at HEAD`. The first exit was a setup refusal, not the expected stale-mapping refusal. The implementation reads an in-repository prior snapshot from HEAD, so merely staging the copied file is insufficient. Clarified runs committed the snapshot and consultation receipt before the code edit, set PREVIOUS to the committed project-relative file, and set BASE to its recorded revision. Both delivered modes then produced the outcomes listed above.

The example project configuration matters: the phase sample sync configuration explicitly places both ontology scripts under `scripts/`; the milestone sample at this checkout places the component index there but does not declare that same top-level destination for the ontology pair. The rehearsal used explicit sync destinations. No production configuration was changed.
