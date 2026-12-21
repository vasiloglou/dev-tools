# Phase 3 spec: move dev-tools' plugin rows to the paths pin

## 1. Status

Draft, 2026-12-21, under the owner's milestone-wide auto=true ("then use auto all the ay to the end"). Starts from `main` at 34e4d29a (PR 250). plugins-v0.2.104, which carries the paths pin, is tagged and installed for Claude Code and Codex here and on beast-3.

## 2. Provenance

- Plan: `notes/generated-scope-pins-plan.md` §4 "Phase 3: Move dev-tools' rows", §5, §6 and §9. The plan record is `001-plan.md`.
- Prior records: `002-phase-1.md` and `003-phase-2.md`.
- Owner rulings: `notes/plan-questions-ruling.md`. Q2 kept `ci_local.sh`'s content pin, so O6 stays deferred.
- Waivers: `notes/phase-3-owner-waivers.md`.

## 3. Obligations

| ID | Source | Obligation | Discharged by |
|---|---|---|---|
| O3 | plan §1, §4 phase 3 | The `plugins/dvtm` and `plugins/dvtp` rows move to paths pins. `CONTRIBUTING.md` "A release changes the component scope" and `docs/components.html#scope-approval` are rewritten to match. | D-A, D-B; criterion C1 |
| O6 | plan §4 (defer) | `ci_local.sh` keeps its content pin (Q2 ruled (a)). | Not done; stays deferred |
| R-1 | `ci-scope-approval` residual | The first hosted run of the manual checks after merge. | Inherited, not discharged here; boundary |

dvt-obligation {"id":"O3","producer":"phase-3","consumer":"phase-3"}

Requirement commands:

```sh
O3 uv run --no-project --python 3.11 python devtools/build_plugins.py --check
O3 uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k "scope_pin or scope_refresh or scope_approval"
```

## 4. Standing rules, bound to this work

- **GND-first.** The rule this phase applies is the plan's §0 rule: a paths pin only on a folder whose bytes another committed check proves. `build_plugins.py --check` proves both plugin folders against `skills/` and `agents/`, and CI runs it. The first consumer is this repository's own staged hook, and C1 is the proof.
- **Approval outside the code (D3).** The phase changes `scope.json` once, and the owner approves that digest. No approval is read from or written to the checkout.
- **Focused checks on beast-3.** The checks listed in §8 only.

## 5. Goal

After this phase, a skill or agent edit with its rebuild, and `release_plugins.py bump`, leave `.devtools/components/scope.json` byte-identical. They need no new owner approval.

## 6. Design

### Reuse

The pin, its ruling format and `exclusion_inventory` exist from phase 1 (`components.index`, 0.2.104). There is no new code. The values are computed by the reader's own `exclusion_inventory` and checked against `247-pins.py`'s independent `paths_digest`.

### D-A: the two rows and their rulings

For each `R` in `plugins/dvtm`, `plugins/dvtp`:

- In the ruling file `.devtools/components/scope-rulings/generated-<name>.json`, add `"pin": "paths"` before `inventory_sha256`. Set `inventory_sha256` to `sha256(wire(sorted member paths))`. Keep two-space JSON, insertion order and the final newline.
- In the `scope.json` row, add `"pin": "paths"` after `reason`, and set `inventory_sha256` and `ruling_sha256` to match the ruling.
- Leave `reason` as it is. It already names the builder check that proves the bytes.

### D-B: the documents

- `CONTRIBUTING.md` "A release changes the component scope": a bump or a skill edit leaves `scope.json` unchanged. Adding, removing or renaming a delivered Python file changes the plugin rows, so `scope-refresh` rewrites them and the owner approves the printed digest. `ci_local.sh` keeps its content pin, so its edits still need an approval. The paragraph on listing the old and new digests is kept.
- `docs/components.html#scope-approval`: one paragraph (today it appears twice, with the same `id`). It adds the paths pin for generated folders that another check proves, and `scope-refresh` for stale pins.

## 7. Decisions (delegated, auto=true)

| # | Decision | Ruling |
|---|---|---|
| D1 | Key position of `pin` | After `reason` in the row and before `inventory_sha256` in the ruling, matching the build.md example order (delegated, 2026-12-21) |
| D2 | The duplicated `#scope-approval` paragraph | Keep one copy. A repeated `id` is invalid HTML and the copies say the same thing (delegated, 2026-12-21) |

## 8. Tests and verification selection

**C1 (the plan's criterion).** `evidence/phase-3/scope-digest.md` is written from a disposable worktree of the phase head, using the installed 0.2.104 reader. It records the `scope.json` SHA-256 and the exit of `workflow-check --workflow milestone --target generated-scope-pins/phase-03` at three points:

1. at the head;
2. after editing a skill script's comment in `skills/components/scripts/components_index.py`, running `build_plugins.py`, then `components_index.py write`;
3. after `release_plugins.py bump`.

Expected: the three digests are equal, and every exit is 0 with the clone's approval unchanged.

Verification selection (focused, on beast-3):
- `-k "scope_pin or scope_refresh or scope_approval"`.
- `build_plugins.py --check`.
- `components_index.py --check --strict`.
- `bash devtools/ci_local.sh parity`.
- `reach_gate.py phase` against `origin/main`.

No code changes, so the index tests in `test_tools.py` are not selected.

dvt-verification {"driver":"claude","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_commit_checks.py -k fresh_clone_ci_job","trigger":"At milestone close on beast-3 with focused tests only","reason":"Runs the commits job's own shell steps from gates.yml in a fresh clone with only the environment approval"}}

P1 was observed on beast-3 on 2026-12-21. Appending a comment line to `plugins/dvtp/skills/components/scripts/components_index.py` made `build_plugins.py --check` exit 1 with "stale: plugins/dvtp/skills/components/scripts/components_index.py". It exited 0 after a rebuild.

dvt-premises {"version":1,"claims":[{"id":"P1","kind":"assumption","text":"build_plugins.py --check fails when any delivered plugin file differs from what the builder renders from skills/ and agents/, so the paths pin leaves no byte unproved in CI"}],"depends":[]}

## 9. Out of scope

- `ci_local.sh`'s row (O6; Q2 ruled (a)).
- Removing old digests from the clone approval and the repository variable. That is the owner's, after merge.
- Any reader change.

## 10. Size

dvt-estimate {"source":[0,0],"tests":[0,0],"fixtures":[0,0],"generated":[20,60]}

Documentation: about 25 lines.

## 11. Approval instrument

Spec prose. This is a data and documentation change whose criterion is a recorded run.
