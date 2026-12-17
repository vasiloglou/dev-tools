# Phase 3 · Integrate PR 182

## Harvest and decisions

O7 follows record 003 and ruling 004. Close round 1 identified the non-unique mutation. Revision 843f71df scoped the mutation to the feature JSON branch. Baseline synchronization 071719e7 brought in main 993c0a21 with the provider batches and upgrade catalog. Preserve that work. The combined independent catalog now has 198 paths, 140 documents and 44 observations. The inherited gates still expect 197 paths. Reproduce the inconsistent count before repairing it.

Reuse plugins.parity and the existing independent tests, including the feature mutation. Maintain one independent export inventory, two provider renderings, consistent runner pins, 57 probe pairs, zero silent skips and the same delivery failures. Preserve the target-bound behavior and all source and installed reader bytes. No new regex edge cases. Resolve integration regressions only. No release.

## Standing design rules

Keep separate workflow packets, deterministic generation and observable failures. Use the existing parity and release tests for script edits. Keep the authority boundary between trusted target and changed branch. The public behavior, owner decisions, usage boundary, evidence rules and guidance from phases 1 and 2 continue. The affected paths are enumerated in the approval. Recheck against both the merged target and staged tree on beast-3. Require exit 0 for each selection. The full suite covers remaining release and integration cases at close. Record skips individually. Review the diff via read-only Gemini and retain the result. No new credits or fallback.

### SHIP

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py -k 'independent_cases_cover_the_verified_union or (feature_mutations and rows) or regex_review_install or toolchain_pin_regenerates' -q
```

### BUILD

```sh
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
```

### EXPORT

```sh
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
```

### PARITY

```sh
bash devtools/ci_local.sh parity
```

### INDEX

```sh
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
```

### CHANGED

```sh
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main
```

### STAGED

```sh
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
```

### RANGE

```sh
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
```

### REACH

```sh
uv run --no-project --python 3.11 python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/python-regex-review/notes/phase-3-REACH-START.json
```

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"milestone close on beast-3","reason":"Run the full local suite once at close with pinned GND"}}
