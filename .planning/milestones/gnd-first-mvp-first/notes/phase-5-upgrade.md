# Phase 5 amendment · restore O6 upgrade compatibility

On 2026-12-15 the full close run at cbe059ed25b3d7b60c649b018a97e640dcaa899c exposed 17 upgrade failures. The following command on beast-3 exited 1, reproducing both earlier providers' workflow issue. The upgrade refused unchanged standing-rules.md before reaching the intended decision.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short 'tests/test_reach_upgrade.py::test_upgrade_from_supported_releases[plugins-v0.1.53-dvt-phase-dvtp]' 'tests/test_reach_upgrade.py::test_parity_upgrade_reach[plugins-v0.2.0-False-phase]'
```

The [phase 5 spec](phase-5-spec.md) remains at SHA-256 51ad2855a3953a793d6176aef9a80474e4d101a519c2e360696624df8b20dbae. Under [delegation](auto-intake.md), delegated (auto=true) approved this limited O6 repair before edits. The [original record](../007-phase-5.md) establishes C5 on its own bytes. Its delivery claim requires this additional check. Preserve the plan, prior records, phase start and receipt. Rechecked managed hook and admission exited 0 with reuse. Search receipts 8661595821e943e2a6f8751fed6dc72d and a1c3397e95b24e0ab2dab1f786d62f71 locate the existing checker and release machinery. No new decision or product script.

The same released bytes at skills/process-phase/references/standing-rules.md have SHA-256 83b979d30c05d2bb6eebbd790fa331fcada930bc5150ff3d62fd237eb3bb03c9 across both providers and all seven supported release revisions. Add that digest only for this path in the existing prior catalog. Verify provenance against the historical blobs independently. Reject an edited copy in each provider with zero writes. No relaxation of match, mode or ownership checks. Keep other historical paths unchanged. Rebuild both deliveries and update the pins. Retain the original estimates with the repair measured cumulatively. No new workflow, guidance, review round or publication.

Run the complete reach upgrade file, release and CI callers, parity, project and branch gates and replay the three focused close commands after repair. Keep the full-suite observation on its exact revision and use focused recovery for its affected cases. Cover this diff in the authorized close review. The first independent review covered the earlier candidate. Hold close on any unresolved regression.
