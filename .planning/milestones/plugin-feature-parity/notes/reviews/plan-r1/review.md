Both files match the SHA-256 values in the brief, and HEAD is `34a215028cf9`. The plan's measurements hold up, but three of its requirements cannot be met as written, so the verdict is changes requested.

## 1. Findings

**F1. The legacy `process-phase` name cannot keep both invocation contracts in one package (blocking; C1, C3).**
- **Where:** plan lines 51, 66 (2C) and 86 (R2); `skills/phase/process-phase/SKILL.md` frontmatter; `skills/phase/process-phase/agents/openai.yaml`; `skills/workflow-routing/scripts/setup.py:506-508`.
- **What is wrong:** the roadmap skill is explicit-invocation only (`disable-model-invocation: true`, `allow_implicit_invocation: false`) and pre-approves `git commit`, `git merge`, `codex exec` and `claude -p`. The milestone skill has none of these and is opened by the model, from routing guidance and from `process-milestone`. Frontmatter is fixed per package at build time, while the plan binds the workflow per project at run time.
- **Consequence:** no single frontmatter satisfies both contracts across the four plugin × workflow cells. Either a milestone project loses model-opened `process-phase`, or a roadmap project loses the explicit-only restriction and a milestone user gains pre-approved paid launches and merges. The second case contradicts §0 "Preserve authority".
- **Reproduce:** read the two frontmatters and the `openai.yaml`. This session, with both plugins loaded, was offered `dvtm:process-phase` but not `dvtp:process-phase`.
- **Missing from the plan:** an owner decision in §10 on what the legacy name carries in each cell. 2C and R2 cannot both be exercised until that is ruled.

**F2. Phase 2 flips behaviour in existing projects several phases before the plan adapts the consumers (blocking; sequencing, C3).**
- **Where:** plan line 57 and line 66 (2B); `skills/components/scripts/rules_check.py:252-254` and `:900-905`; `skills/commit-checks/scripts/check.py:104-113`, `:396` and `:315-318`; `skills/coders/scripts/coders_tool.py:606` and `:1086`.
- **What is wrong:** these shared scripts use the presence of `phase_tool.py` or `coder_pool.py` in the installation as the workflow switch. Phase 2 ships those files in dvtm; the plan assigns the consumers to phases 4 to 8.
- **Consequence:** from phase 2 on, a milestone project on dvtm has plan rules judged instead of skipped. Its commit-check command overrides start demanding a `DEC-NNN` id from a roadmap `DECISIONS.md` it does not have. `stamp --from-pool` changes outcome.
- **Gate conflict:** the phase 2 gate file asserts the old behaviour at `tests/test_plugins.py:233` and `:275-282`. It cannot exit 0 on a union payload unless phase 2 rewrites those assertions, which is the work the plan sequences later.
- **Reproduce:** read only. `ls plugins/dvtm/skills/process-phase/scripts/` shows `review_tool.py` alone, and the cited lines branch on `is_file()`.
- **Missing from the plan:** line 57's "behind the existing stable path" names no mechanism; phase 2 needs explicit mode detection as a deliverable, or the union must wait.

**F3. Predicate 4 and 9C have no path into the PR or release checks (blocking; C2).**
- **Where:** plan lines 12, 73 and 117; `.github/workflows/gates.yml:67-83`; `devtools/release_plugins.py:162-180`.
- **What is wrong:** the PR job runs one pytest selection (`test_toolchain.py -k shipped_entry_inventory`), `build_plugins.py --check`, the index check, admission and the commit range. `release_plugins.py tag` runs only the stale check. Neither runs `test_plugins.py` or any routing test. The full suite runs only when a close record or `gates.yml` reaches main.
- **Consequence:** after close, a fast-lane PR that keeps the file inventory equal but makes a feature unreachable in one installation passes every check that runs. The phase 9 gate is a local pytest run and cannot show the PR job fails.
- **Missing from the plan:** §5 gives no phase ownership of `gates.yml`, `devtools/ci_local.sh` or `cmd_tag` for the behavioural checks.

**F4. The phase 1 gate states an exit code the tag path does not produce (hardening; C3).**
- **Where:** plan line 109; `devtools/release_plugins.py:22` and `:217-224`.
- **What is wrong:** the gate says mutated builds "exit 1 before writing or tagging". The tool's contract is that a step that cannot run exits 2, and `tests/test_release_plugins.py:87` and `:111` assert 2.
- **Consequence:** a phase 1 record cannot truthfully say "exited 1" for the pre-tag refusal without changing an existing exit contract, which 2C forbids.

**F5. The inventory guard is judged by the copy the change itself supplies (hardening; C2).**
- **Where:** plan lines 65 (1B) and 90 (R6); `gates.yml:70`.
- **What is wrong:** `build_plugins.py --check` runs from the PR head. A PR that removes a feature from both plugins and edits the frozen inventory in the same commit passes.
- **Consequence:** bilateral loss with a matching inventory edit is not detected by the gate, only by review.
- **Missing from the plan:** `gates.yml:77-83` already runs the commit-check runner from the merge base; the plan does not say the parity judge does the same.

**F6. The phase 9 gate file grades against a closed milestone's matrix with no plugin axis (hardening).**
- **Where:** plan line 117; `tests/test_workflow_routing_rehearsal.py:8-10`.
- **What is wrong:** the test reads `.planning/milestones/automatic-workflow-routing/notes/phase-4-cells.json`. Its 80 cells are keyed by workflow and harness only, and the workflow implies the namespace (`dvtm:start-milestone` in the test's control).
- **Consequence:** eight journeys need either an edit to a closed milestone's file or a new matrix, and the plan names neither.

**F7. The matrix omits both plugins enabled together (hardening; C1).**
- **Where:** plan line 10; `skills/commit-checks/scripts/reach_upgrade.py:262-270`.
- **What is wrong:** this session has both plugins loaded, so the configuration exists. After parity every skill and agent is offered twice, and `reach_upgrade.py` reports "milestone" whenever dvtm is enabled, whatever the project's saved choice.
- **Consequence:** the plan has neither a cell nor a refusal for this configuration.

**F8. Missing planning artifacts (completeness).**
- **Where:** plan line 3; `skills/milestone/start-milestone/SKILL.md:149-157`.
- **What is wrong:** the plan links `../README.md` for the reviewed digest, and that file does not exist. The skill asks for a first draft spec at `notes/phase-1-spec.md`, blocked if decisions are open; there is none.
- **Consequence:** a reader at the plan gate has no status page, and phase 1 has no draft to rule on.
- **Reproduce:** `ls .planning/milestones/plugin-feature-parity/` shows only `notes/`.

## 2. Checked and found true

- **Inventory:** every count in the comparison reproduces with `git ls-tree`. That covers 104/63 and 111/68 files, 46/5 and 49/6 one-sided paths, 46 and 49 identical, 62 commits between snapshots, 16 skill names in the union, 23 templates and five agents.
- **Collision:** the only common paths that differ beyond the banner are the manifest and `skills/process-phase/SKILL.md`, so merging the two folders collides on that one file.
- **Routing table:** I ran the eight preview commands with Python 3.13. The four cross cells exit 1 with "incompatible or obsolete plugin" and the four native cells exit 0. `inspect_route` prints a fixed `dvtp:process-phase` (`setup.py:635`).
- **Cited records:** all ten prior records exist. O55.1, O55.3 and O55.4, C6 and C7, and the 40 deferred Claude slots read as the plan says.
- **Gate inputs:** all 21 test files named in §9 exist, and all 18 component IDs appear in the index.
- **Protocol:** the seven standing rules, the plan-review bar, the instrument and the model and effort in §8 match `.devtools/project.md` and `run.json`.

## 3. Could not check

- **Admission ID `c2a66f0b…`:** it appears nowhere but the plan, and the admission command writes state, so I did not run it.
- **Pytest gates:** not run; `uv run --with pytest` may write a cache, and none of the new tests exist yet.
- **Live clients:** whether either client honours the frontmatter and `openai.yaml` at run time is not measurable offline. The plan defers it under D5, so predicate 2 is offline-only.
- **0.1.96 upgrade fixture:** none exists in `tests/`; it would have to be built from the tag in phase 8.
- **One departure from read-only:** the routing loop wrote one stderr scratch file in `/tmp` and removed it. Nothing in the repository changed.

VERDICT: CHANGES_REQUESTED
