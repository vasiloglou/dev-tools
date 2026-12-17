# Phase 2 · Show what Git checks

## Gate and harvest

Delegated approval under auto=true, 2026-12-16. Phase 1 completed at 67b2cc00. Its 210 focused tests and 109-fixture comparison establish the working reader. Seven rounds exposed the cost of pursuing unusual execution paths. The owner accepts best-effort detection. No further expansion of Python binding analysis. The question here is whether a clone actually runs that reader.

[Plan](python-regex-review-plan.md) §§2, 4 and 9 govern C2. Reuse commits.install from the component index, readiness_target, readiness_report, report_hook and manual_lines in install.py, trusted resolve_target and read_policy in regex_review.py, and the existing project rule configuration in check.py. Keep diagnostics in the installer. Inspect actual Git paths and bytes without running candidate code. Keep command execution separate from inspection.

## Acceptance and delegated decisions

O3 · HOOK. Apply the complete phase 2 matrix in plan §9 in disposable real Git repositories. Compare supplied target selection with enrollment and binding in the common Git directory, including each field, exact ref and resolved commit. A branch at the same commit cannot substitute. Include missing enrollment on a protected target, local pending activation, and unrelated unselected checkouts. Preserve the existing staged results. Exercise the external trusted inspector on a linked checkout. Name inspector identity (source or delivered release), hook path and dispatch, effective checker path and identity, regex selection, project rules and unknowns independently. Never infer a historical execution result from file presence. Preserve existing doctor and readiness consumers and unselected compatibility.

Trust only the reviewed managed launcher or an exact unconditional manual launcher propagating the command status under protection. Validate required bundled bytes against the inspecting unit. Include missing, stale and misleading launchers and an older checker observed separately exiting 0. Readable unusable setups exit 1 with a concrete repair. Invalid policy, unreadable inputs or unresolved target exit 2. Correct managed and verified manual dispatch exit 0. Neither inspection nor test setup may change a live hook.

O4 · GUIDE. A focused linked-worktree test named test_regex_review_guide in tests/test_commit_install.py exercises the documented negative control and recovery. Show a successful old hook and an inspector refusal, refresh in the fixture, demonstrate the new refusal and a clean correction. Explain why project_rules alone does not review patterns. Mention possible misses when a helper changes globals or a later loop iteration updates a closure cell. Prefer a direct unambiguous import.

O6 · SHIP. Exercise installed success and refusal for both providers, mutations, prior catalog, upgrade, sync and release pins. Select affected callers only. Retain the independent delivery checks below. Keep the unreleased paired bump from phase 1 and regenerate both exports with the release tooling. No tag or global changes.

## Standing design rules

- A script change comes with a test. HOOK covers the installer helpers, GUIDE the example, SHIP both delivered copies.
- The plugins are rebuilt, and released under a new version. Build from shared sources and preserve merge-base exports. Publication remains with the owner.
- A wording change says what prompted it. The stale hook in #173 gave a misleading clean result.
- Shared skills stay general. Describe any Python consumer with an opt-in policy.
- Both agents read the same file. Verify provider-relative launch paths, manual commands and paired behaviors.
- Captures on the site are real output. Use fixture assertions for examples and avoid invented terminal output.
- The page that describes it is updated too. Keep docs/adopt.html and docs/rules.html consistent with commit-checks guidance.

Protect trusted decisions from candidates. Keep structural comparison unchanged. Name the running checker and preserve opt-in. Never silently infer activation. No live migration, consumer edits, blanket regex prohibition or detection guarantee.

## Verification

Start with a failing stale-launcher control. Expect one installer change plus tests, generated pins, component references and guidance. Budget roughly 200–350 production lines. Run on beast-3. Repeat affected gates after changes. HOOK and GUIDE cover semantics, SHIP exercises delivery. BUILD and EXPORT check render and merge base. PARITY checks live installed behavior. INDEX and CHANGED check ownership, STAGED and RANGE check Git inputs and REACH binds evidence. All commands require exit 0. Use one independent read-only Gemini review via agy after tests and one recheck only if required. Reserve the full suite for close.

```bash
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_install.py tests/test_commit_checks.py -k 'regex_review or phase_readiness or manual_hook' -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_install.py -k regex_review_guide -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_sync.py tests/test_reach_upgrade.py tests/test_release_plugins.py -k 'regex_review or parity_upgrade or upgrade_prior_catalog or toolchain_pin_regenerates' -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
uv run --no-project --python 3.11 python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/python-regex-review/notes/phase-2-REACH-START.json
```

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"milestone close on beast-3","reason":"Run the full local suite once at close with pinned GND"}}
