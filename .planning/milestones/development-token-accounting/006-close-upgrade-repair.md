---
milestone: development-token-accounting
station: close-repair
skill: process-milestone
scope: release-upgrade-compatibility
date: 2026-12-06
gates:
  - command: 'pytest tests/test_reach_upgrade.py -k last_release_before_rename on f125ed2'
    exit: 1
  - command: 'pytest tests/test_reach_upgrade.py -k last_release_before_rename on the origin/main baseline 7a3b194'
    exit: 0
  - command: 'uv run --offline --no-project --python 3.14 --with pytest python -m pytest tests/test_reach_upgrade.py -q -p no:cacheprovider'
    exit: 0
  - command: 'python3 devtools/build_plugins.py --check'
    exit: 0
  - command: 'python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict'
    exit: 0
  - command: 'python3.12 skills/commit-checks/scripts/check.py --staged'
    exit: 0
---

# Claim

The first close suite identified an upgrade regression that refused unchanged release copies of the review helper after Phase 3 changed it. Both parameterized upgrade cases failed on the milestone candidate and exited 0 on the pre-milestone baseline. The existing upgrader already recognizes trusted prior assets by exact digest. Both variants of plugins-v0.1.53 and plugins-v0.1.54 carry the same prior review helper at their delivered path, with SHA-256 `674070ebc9a8b5437520dfc047ebd69d61a4310a0a56a0d4dab749ba9ef299d6`.

Register that released digest in `skills/commit-checks/references/upgrade-prior.json` and regenerate both copies at the already prepared local 0.1.57 version. Runtime and reviewer-launch code are unchanged by the repair. The current protection for edited files continues to match exact asset bytes. The released-helper compatibility cases and the 27 other upgrade tests exit 0.

## Gate output (verbatim excerpts)

    2 failed, 27 deselected in 3.19s
    2 passed, 27 deselected in 5.66s
    29 passed in 37.06s

The release-fixture repair was discovered while the independent close follow-up was running. The close review packet covers the phase runtime and pre-repair distribution evidence. This exact data repair is verified by the release fixture and the regenerated build gates.
