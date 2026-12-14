# Phase 1 verification

P denotes the released dvtm 0.2.14 root. Private identifiers, the home directory and ephemeral staging prefixes are redacted. Driver lines show the supervisor summaries. All selected gates retain the command, recorded exit and output below. The red replay used git archive f23a5151 with the original product and the committed harness. Its final pytest line is copied verbatim. The full red log stays outside Git under SHA-256 131bfb5015a78b49f9cfa5b9c11d05ad2fdb9b79311e299586b140356db66f7c and is only verifiable by its holder. V1 through V9 used staged tree bf4c5a9925b4abd4e6887dbe066d1a007b04ce2d. Only the reach evidence row changed before the second staged check and reviewed reach replay. The ten repair tests ran against 89d30387 before the final V1 to V9 on 62194233aaf4fd8fdc8f7cd7ff71dd6876a25f02. The complete negative log stays private under SHA-256 cc6f11c7012f121faa41a866950f7af615d316842ed07acf13bf03caab3ef023.

```text
$P/bin/dvt-python $P/skills/components/scripts/ontology_admission.py --root . start --kind phase --target unattended-phase-progress/phase-01
{"action": "start", "grace": {"owner": "vasiloglou", "reason": "Owner disabled component ownership approvals for dev-tools. See issue #126.", "valid_until": "9999-12-31"}, "id": "e9fa4c750b0d2698a6c745b7b699d53ae3642671217a1764ce0501f6374037b9", "kind": "phase", "policy_sha256": "5b69cd882a75a86f606107052b3d7d3f14d4230d45e31fcf73cc0f796c12383e", "receipt_sha256": "caf172b5e835e99e20e0b298559ad672f5224e635b0515f2f116c8dd22affc24", "status": "admitted", "target": "unattended-phase-progress/phase-01"}
exit 0
```

```text
$P/bin/dvt-python $P/skills/workflow-routing/scripts/setup.py resolve --project . --harness codex --requested milestone
milestone
exit 0
```

```text
$P/bin/dvt-python $P/skills/components/scripts/ontology_admission.py --root . start --kind phase --target unattended-phase-progress/phase-01
{"action": "start", "current_grace": {"owner": "vasiloglou", "reason": "Owner disabled component ownership approvals for dev-tools. See issue #126.", "valid_until": "9999-12-31"}, "current_receipt_sha256": "caf172b5e835e99e20e0b298559ad672f5224e635b0515f2f116c8dd22affc24", "grace": {"owner": "vasiloglou", "reason": "Owner disabled component ownership approvals for dev-tools. See issue #126.", "valid_until": "9999-12-31"}, "id": "e9fa4c750b0d2698a6c745b7b699d53ae3642671217a1764ce0501f6374037b9", "kind": "phase", "policy_sha256": "5b69cd882a75a86f606107052b3d7d3f14d4230d45e31fcf73cc0f796c12383e", "receipt_sha256": "caf172b5e835e99e20e0b298559ad672f5224e635b0515f2f116c8dd22affc24", "reuse": true, "status": "admitted", "target": "unattended-phase-progress/phase-01"}
exit 0
```

```text
$P/bin/dvt-python $P/skills/commit-checks/scripts/install.py --phase-readiness --root . --target origin/main
{"hook": {"state": "managed", "detail": "active", "fix": ""}, "checks": {"index": {"configured": true, "installed": true}, "project_rules": {"configured": false, "installed": true}}, "reachability": {"state": "enabled", "source": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "detail": "reachability: enabled in f1b498de7c8d80d83f45ecbb13eaf9a70c10c516"}}
exit 0
```

```text
$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py begin --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-1-REACH-START.json
{"base": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "start": "4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33", "target": "origin/main", "target_sha": "f1b498de7c8d80d83f45ecbb13eaf9a70c10c516", "version": 1}
exit 0
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py tests/test_plugin_parity.py -k 'entry_ or non_object_foreign_row or foreign_run_stays_private or completion_stays_local or additional_lookup_unavailable or capture_checkout or offline_parity' -q --tb=line
105 failed, 39 passed, 99 deselected in 348.62s (0:05:48)
exit 1
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py -q
WARN `--no-project` was provided, but no project was found
........................................................................ [ 53%]
...............................................................          [100%]
135 passed in 286.92s (0:04:46)
exit 0
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k verified_native -q
WARN `--no-project` was provided, but no project was found
..........................                                               [100%]
26 passed, 599 deselected in 939.50s (0:15:39)
exit 0
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q
WARN `--no-project` was provided, but no project was found
........................................................................ [ 66%]
....................................                                     [100%]
108 passed in 1199.49s (0:19:59)
exit 0
```

```text
bash devtools/ci_local.sh parity
plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=737a6fa092a9e7c5ff80b400ec862fd491d105b5a4a196715930a1862fbb926a
exit 0
```

```text
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
WARN `--no-project` was provided, but no project was found
exit 0
```

```text
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
WARN `--no-project` was provided, but no project was found
exit 0
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py tests/test_release_plugins.py -k parity_behavior -q
WARN `--no-project` was provided, but no project was found
........................                                                 [100%]
24 passed, 47 deselected in 515.97s (0:08:35)
exit 0
```

```text
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
WARN `--no-project` was provided, but no project was found
exit 0
```

```text
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
WARN `--no-project` was provided, but no project was found
checking staged tree
component index: <home>/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I <staged-checkout>/plugins/dvtm/skills/components/scripts/components_index.py --root <staged-checkout> changed --base f23a51513e7451f4ad8dc3bc9f73e6b2bdad02b5 --strict --index-only
capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
changed against f23a51513e7451f4ad8dc3bc9f73e6b2bdad02b5 (f23a515): 27 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
component index exited 0
component search: <home>/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I <staged-checkout>/plugins/dvtm/skills/components/scripts/components_index.py --root <staged-checkout> changed --staged
search rules: no new findings
component search exited 0
skip: project rules are not configured (project_rules is unset or false)
skip: phase branch checker not installed
exit 0
```

```text
$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-1-REACH-START.json --summary --output <private>/reach1.json
enforced cumulative: 1 obligations, 1 missing
bbd2a2db3c8fa937fc2354e6d4d9043df06c8ce01f927239563474d0a3ac2b53 skills/coders/scripts/usage_capture.py supply a disposition and replay scenario
enforced local: 1 obligations, 1 missing
bbd2a2db3c8fa937fc2354e6d4d9043df06c8ce01f927239563474d0a3ac2b53 skills/coders/scripts/usage_capture.py supply a disposition and replay scenario
exit 1
```

```text
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
WARN `--no-project` was provided, but no project was found
checking staged tree
component index: <home>/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I <staged-checkout>/plugins/dvtm/skills/components/scripts/components_index.py --root <staged-checkout> changed --base f23a51513e7451f4ad8dc3bc9f73e6b2bdad02b5 --strict --index-only
capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
changed against f23a51513e7451f4ad8dc3bc9f73e6b2bdad02b5 (f23a515): 28 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
component index exited 0
component search: <home>/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I <staged-checkout>/plugins/dvtm/skills/components/scripts/components_index.py --root <staged-checkout> changed --staged
search rules: no new findings
component search exited 0
skip: project rules are not configured (project_rules is unset or false)
skip: phase branch checker not installed
exit 0
```

```text
$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-1-REACH-START.json --summary --output <private>/reach1.json
enforced cumulative: 1 obligations, 0 missing
enforced local: 1 obligations, 0 missing
exit 0
```

```text
$P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33 --strict
search rules: no new findings
capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
changed against 4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33 (4ee8bf9): 44 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
exit 0
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py -k 'malformed_sibling or unencodable_root' -q --tb=line
10 failed, 135 deselected in 7.30s
exit 1
```

```text
$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-1-REACH-START.json --summary --output <private>/reach1.json
enforced cumulative: 1 obligations, 1 missing
e80fe3a7e69ebc972dad442501de7aa2e06c6d0a10f5985857f371c02b9fc596 skills/coders/scripts/usage_capture.py supply a disposition and replay scenario
enforced local: 1 obligations, 1 missing
e80fe3a7e69ebc972dad442501de7aa2e06c6d0a10f5985857f371c02b9fc596 skills/coders/scripts/usage_capture.py supply a disposition and replay scenario
exit 1
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_usage_capture.py -q
WARN `--no-project` was provided, but no project was found
........................................................................ [ 49%]
........................................................................ [ 99%]
.                                                                        [100%]
145 passed in 326.36s (0:05:26)
exit 0
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_tools.py -k verified_native -q
WARN `--no-project` was provided, but no project was found
..........................                                               [100%]
26 passed, 599 deselected in 1034.26s (0:17:14)
exit 0
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -q
WARN `--no-project` was provided, but no project was found
........................................................................ [ 66%]
....................................                                     [100%]
108 passed in 1100.19s (0:18:20)
exit 0
```

```text
bash devtools/ci_local.sh parity
plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=875e1c14c2a05083cfeba98c4ff853d350ff59117912164b6a568e3ee6536684
exit 0
```

```text
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
WARN `--no-project` was provided, but no project was found
exit 0
```

```text
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
WARN `--no-project` was provided, but no project was found
exit 0
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_ci_local.py tests/test_release_plugins.py -k parity_behavior -q
WARN `--no-project` was provided, but no project was found
........................                                                 [100%]
24 passed, 47 deselected in 486.60s (0:08:06)
exit 0
```

```text
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
WARN `--no-project` was provided, but no project was found
exit 0
```

```text
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
WARN `--no-project` was provided, but no project was found
checking staged tree
component index: <home>/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I <staged-checkout>/plugins/dvtm/skills/components/scripts/components_index.py --root <staged-checkout> changed --base 89d30387c35741b2ab15940aac56b68fd4b59700 --strict --index-only
changed against 89d30387c35741b2ab15940aac56b68fd4b59700 (89d3038): 10 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
component index exited 0
component search: <home>/.local/share/uv/python/cpython-3.11-macos-aarch64-none/bin/python3.11 -I <staged-checkout>/plugins/dvtm/skills/components/scripts/components_index.py --root <staged-checkout> changed --staged
search rules: no new findings
component search exited 0
skip: project rules are not configured (project_rules is unset or false)
skip: phase branch checker not installed
exit 0
```

```text
$P/bin/dvt-python $P/skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/unattended-phase-progress/notes/phase-1-REACH-START.json --summary --output <private>/reach1.json
enforced cumulative: 1 obligations, 0 missing
enforced local: 1 obligations, 0 missing
exit 0
```

```text
$P/bin/dvt-python $P/skills/components/scripts/components_index.py changed --base 4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33 --strict
search rules: no new findings
capability: devtools/release_plugins.py:check_behavior matches handoff.notes / skills/dev-handoff/scripts/handoff.py:ignored_inventory (checkout, credential, file, ignored). Record reuse/adapt/reject.
changed against 4ee8bf92d2bc9e1712d6e71b7b56d078f6966c33 (4ee8bf9): 48 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1
arm exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver>
entry exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver> --completed <entry>
completion exited 0 observations 39 tokens {'fresh_input': {'known': 56693, 'unknown_rows': 0}, 'cache_read': {'known': 2521600, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 14683, 'unknown_rows': 0}, 'reasoning_output': {'known': 4393, 'unknown_rows': 0}} issues {}
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1
arm exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver>
entry exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver> --completed <entry>
completion exited 0 observations 41 tokens {'fresh_input': {'known': 63217, 'unknown_rows': 0}, 'cache_read': {'known': 2698240, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 7348, 'unknown_rows': 0}, 'reasoning_output': {'known': 876, 'unknown_rows': 0}} issues {}
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py arm --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1
arm exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver>
entry exited 0
exit 0
```

```text
$P/bin/dvt-python $P/skills/coders/scripts/usage_capture.py check --journal <private> --repo <target> --milestone unattended-phase-progress --phase phase-1 --harness codex --session <driver> --completed <entry>
completion exited 0 observations 16 tokens {'fresh_input': {'known': 29117, 'unknown_rows': 0}, 'cache_read': {'known': 590080, 'unknown_rows': 0}, 'cache_write': {'known': 0, 'unknown_rows': 0}, 'output': {'known': 2141, 'unknown_rows': 0}, 'reasoning_output': {'known': 0, 'unknown_rows': 0}} issues {}
exit 0
```
