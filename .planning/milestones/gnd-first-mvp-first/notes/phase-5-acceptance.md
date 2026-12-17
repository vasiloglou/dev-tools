# Phase 5 amendment · exercise the delivered acceptance reader

The owner gave this instruction on 2026-12-15 for this milestone's close failures only.

> Allow up to three more measured repair launches

The existing [controller terms](phase-1/controller.md) remain in force with a total cap of 23. Same account, 30 minutes per launch, private capture, no added spend, local commits only and no extra independent rounds.

Delegated (auto=true) approved this test-only O6 repair under the [intake](auto-intake.md) before edits. Preserve the [original spec](phase-5-spec.md) and [prior amendment](phase-5-upgrade.md). The full run showed two failures. On beast-3 the following selection exited 1 again with both providers at 3670d1e5.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q --tb=short tests/test_tools.py::test_acceptance_decision_parsed_once
```

The bare Mock supplies an unconfigured adoption_setting method. Unpacking its return value stops unit.state before counting JSON reads. Search 841b57c386c5472dabe16c25bb3f7c24 identified phase.state and milestone_tests. Exercise the copied phase tool in the existing test. Keep both deliveries, approval history, the exact ruling and one-load assertions. Leave all product bytes and review authorities intact. Recheck both cases, neighboring acceptance cases, staged and branch gates. Include the diff at close. Retain any new observation separately.
