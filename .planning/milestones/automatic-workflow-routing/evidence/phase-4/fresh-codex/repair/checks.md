# Phase-04 verification commands

Run from the repository root. The environment retained for the earlier repair supplied Python 3.12.13, GND 0.7.1 at revision `391db8dea8f0fd488d1e07fce7fae34d3579bb52` and the delivered Python launcher override. `READER` is the private copy of the original reader and its inputs. `EARLIER_BATCH` and `FRESH_BATCH` are the retained native batches. `OFFLINE_FIXTURES` is a separate, unstarted fixture directory. `RESULT` is a new diagnostic output path.

## Test-first and installed delivery

The first run exited 1 with 17 failures and 17 passing controls. After adding the failed-search observer case, its targeted probe exited 1. These results precede the respective fixes. [Red test summary](regression-red.log)

```sh
export PATH="$(dirname "${PINNED_PYTHON:?}"):${PINNED_GND_BIN:?}:$PATH"
export DVT_PYTHON="$PINNED_PYTHON"
test -f /private/tmp/dvt-gated-fix.IcJLsB/active

python -m pytest -q tests/test_workflow_routing_rehearsal.py tests/test_workflow_routing_setup.py \
  tests/test_plugins.py -k 'fresh_native_file_provenance or native_compound_reads or installed_resume_contract or installed_issue_and_review or plugin_inspector_accepts or native_tape_requires or installed_helper_requires'
python -m pytest -q tests/test_workflow_routing_rehearsal.py -k 'fresh_native_file_provenance and forged'

python -m pytest -q tests/test_workflow_routing_rehearsal.py tests/test_workflow_routing_setup.py \
  tests/test_workflow_routing_hooks.py tests/test_workflow_routing_guard.py tests/test_sync.py \
  tests/test_plugins.py tests/test_commit_checks.py tests/test_own_index.py
```

The final focused suite exited 0 with 498 passing tests. The installed tests invoke public routing setup and doctor from both generated plugin bundles and actual synced milestone copies. They exercise both harness routes, check existing artifact bytes, and verify the delivered gate-first workflow contract. Native provisioning applied the same commands to all 80 fixture identities. Its Codex host calls listed installed skills and hooks, and the Claude CLI validated 32 copied plugin manifests. The pinned native versions were Codex CLI 0.174.0 and Claude Code 2.1.337.

```sh
EVIDENCE=.planning/milestones/automatic-workflow-routing/evidence/phase-4
python -B "$EVIDENCE/fresh-codex/repair/replay.py" --batch "$FRESH_BATCH" \
  --earlier-batch "$EARLIER_BATCH" --original-reader "$READER" --output "$RESULT"
python -B "$EVIDENCE/recovery/replay_diagnostics.py" --batch "$EARLIER_BATCH" \
  --original-collector "$EARLIER_COLLECTOR" --output "$EARLIER_DIAGNOSTIC"

python -B tests/workflow_routing/run_rehearsal.py --prepare --batch "$OFFLINE_FIXTURES" --jobs 8
FROZEN_SHA256=$(shasum -a 256 "$OFFLINE_FIXTURES/frozen.json" | cut -d ' ' -f1)
python -B tests/workflow_routing/run_rehearsal.py --preflight \
  --batch "$OFFLINE_FIXTURES" --frozen-sha256 "$FROZEN_SHA256"
export CLAUDE_CONFIG_DIR="${CLAUDE_VALIDATION_HOME:?}"
find "$OFFLINE_FIXTURES/slots" -path '*/claude-plugin/*/.claude-plugin/plugin.json' \
  | sort | while IFS= read -r manifest; do
    claude plugin validate "${manifest%/.claude-plugin/plugin.json}" || exit
  done
```

The frozen fresh score reproduced at 26/40. The fresh diagnostic exited 1 with 33 verified and seven unverified. The earlier replay also exited 1. Its original reader reproduced 15/80 exactly. Its latest diagnostic verifies 36/80 with four unverified Codex slots and 40 pending Claude slots. The earlier published 37/80 diagnostic credited the first mixed-roadmap PR review by completion order. Its diff read started at 47, before the owning skill completed at 49. The new causal check refuses that overlapping read. [Earlier recovery](../../recovery/README.md)

Fixture preparation and preflight exited 0 on manifest `152d194263768a653b0e8b2ec7a8dc631b6aa01a0714f6c1cf141b78f2c94840`. All 32 Claude validations exited 0. The offline proposal binds disposable workspace-write fixtures and has no start marker or model streams.

## Build, index and staged evidence

The component searches for `milestone gate spec approval`, `workflow routing instruction entry` and `native trace byte provenance` led to the existing routing setup, milestone skills and rehearsal observer. The change reuses those entry points and adds no product module. The release bump rebuilt the bundles from 0.1.92 to 0.1.93.

```sh
python devtools/release_plugins.py bump
python devtools/build_plugins.py
python devtools/build_plugins.py --check
python devtools/release_plugins.py status
python plugins/dvtm/skills/components/scripts/components_index.py write
python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
python plugins/dvtm/skills/components/scripts/components_index.py changed --base HEAD --strict
```

Generated parity and both strict index commands exited 0. Release status exited 1 with 0.1.93 ready for release after merge. The configured builder runtime inputs changed the ID of the same cumulative obligation for the previously removed `shipped` arm. The initial reachability check exited 1 on the replacement ID. The retained replay of `build_plugins.py --check` was rebound after matching the base, subject, relationship and span. The verifier observed the base span and both commands exited 0. The existing reach receipt was preserved. [Rebinding](reach-rebinding.json)

The staged checks ran against a separate index and object directory with the existing Git objects as an on-disk alternate. That candidate includes source, generated bundles, affected tests and documentation, the reachability evidence, and the scoped Gate D files. The historical verbatim review patch stayed outside the candidate. The real index's digest was unchanged.

```sh
STAGE=$(mktemp -d /private/tmp/dvt-fresh-gate-staged.XXXXXX)
OBJECTS=$(git rev-parse --path-format=absolute --git-path objects)
mkdir -p "$STAGE/objects/info"
printf '%s\n' "$OBJECTS" > "$STAGE/objects/info/alternates"
export GIT_INDEX_FILE="$STAGE/index"
export GIT_OBJECT_DIRECTORY="$STAGE/objects"
git read-tree HEAD
MILESTONE=.planning/milestones/automatic-workflow-routing
git add -- .devtools/components .devtools/reach-evidence.json devtools/PLUGIN_VERSION \
  plugins/dvtm plugins/dvtp skills README.md docs/adopt.html docs/milestone.html \
  tests/test_plugins.py tests/test_workflow_routing_setup.py tests/test_workflow_routing_rehearsal.py \
  tests/workflow_routing "$MILESTONE/notes/auto-intake.md" \
  "$MILESTONE/notes/automatic-workflow-routing-plan.md" \
  "$MILESTONE/notes/reviews/phase-4-r1/FINDINGS.md" \
  "$EVIDENCE/recovery" "$EVIDENCE/fresh-codex" "$EVIDENCE/reach-start.json"
git diff --cached --check
python skills/commit-checks/scripts/check.py --staged
python skills/commit-checks/scripts/reach_gate.py phase --target origin/main \
  --state "$EVIDENCE/reach-start.json" --summary
```

All three staged checks exited 0. Reachability reported one cumulative obligation and zero missing, with zero phase-local obligations.
