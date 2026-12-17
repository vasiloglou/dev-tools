# Phase 4 · Verify upgrades after integrating PR 179

## Harvest and scope

O8 follows record 005 and ruling 006. At b846f33 the full suite on beast-3 exited 1 with 7070 passed, four skipped and twelve failures. Eight scratch checks ran under an ancestor with ambient configuration. All eight and one control exited 0 with a fresh system temporary directory. The other failures affected both providers. The installed tree had 197 shared entries plus a provider manifest. The shared count test expected 196. The released 0.2.45 governed.py no longer matched main and needed exact provenance for an unedited upgrade. Keep the earlier source inventory and both releases verifiable.

## Decisions under auto=true

Use the existing upgrade catalog and exact released Git blobs for both workflows. Accept only reviewed released bytes at their own path. Require edited companion refusals. Test the independent count against the full provider tree. Preserve the seven executable entries, role separation, existing refusal semantics and both workflow exports. Use the existing components for adoption, parity and release. Regenerate both providers and the pins. No additional regex behavior or cases.

## Standing design rules

Version both packages together. Regenerate and compare against the merge base. Exercise independent installed checks, release provenance and staged and cumulative evidence. The two previous full runs and all affected reruns form the slow evidence. Keep the original exit codes. Verify SHIP and SCRATCH in isolated temporary directories on beast-3 and require all commands below to exit 0. Retain a measured implementation, independent read-only Gemini review and separate close review. No public release or merge to main.

### SHIP

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_reach_upgrade.py tests/test_plugin_parity.py -k 'paired_catalog or parity_upgrade_reach or upgrade_prior_catalog or upgrade_refuses_edited_companion or independent_cases_cover_the_verified_union or (feature_mutations and rows)' -q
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
uv run --no-project --python 3.11 python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/python-regex-review/notes/phase-4-REACH-START.json
```

### SCRATCH

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_review_tool.py -k 'test_agy_packet or test_agy_panel or (replacement_route_reuses_native_cli_controls and agy)' -q
```

dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"milestone close on beast-3","reason":"Run the full local suite once at close with pinned GND"}}
