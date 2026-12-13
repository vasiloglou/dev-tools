# Review: phase 2 diff (`bdece9da` → `f546b6b4`), round phase-2-r1

All 229 SHA-256 values in the brief match the files on disk. I worked read-only: no file was written, and where a case needed project files I used in-process overlays instead of a test repository. I did not read the `review.md`, `FINDINGS.md` or `review.log` already in the round folder.

## 1. Findings

**F1. A project with roadmap files and a `milestones/` folder is refused by every shared consumer (blocking, C2/C3).**
- **Where:** `skills/workflow-routing/scripts/setup.py:207-215`, reached from `skills/commit-checks/scripts/check.py:111`, `skills/coders/scripts/coders_tool.py:66` and `skills/components/scripts/rules_check.py:260`.
- **What is wrong:** an unbound plugin project with `STATE.md` (or `phases/`, or a `## Phase N` roadmap) and a `milestones/` directory raises `Conflict: ambiguous phase and milestone histories`. `skills/move-from-gsd/SKILL.md:24` leaves exactly that layout: it rewrites `STATE.md` and `ROADMAP.md` and keeps GSD's `milestones/` "in place as history".
- **Consequence:** after the upgrade, such a `dvtp` roadmap project has commit checks failing with "commit checks could not run" (exit 2), the coders tool failing in `load_settings`, and `/dvtp:process-phase` stopping. The old tooling never read this layout as ambiguous.
- **Reproduction:** overlaying `.planning/STATE.md` as present on this repository, `check.locations(root)` and `coders.load_settings(root)` raised that `Conflict` from both `plugins/dvtp` and `plugins/dvtm`. Without the overlay `project_route` returns `('milestone', {'dvtm'})`.
- **Note:** `test_paired_mode` asserts the resolver refusal, so the refusal is intended. The finding is that commit-time consumers inherit it for a layout the project's own migration guide produces.

**F2. A leftover legacy plugin key makes the resolver refuse (blocking, C3 legacy setup).**
- **Where:** `skills/workflow-routing/scripts/setup.py:125-129`.
- **What is wrong:** `dvt-phase@dvt` and `dvtp@dvt` map to the same provider, and a second key for one provider raises even when the old key is `false`.
- **Consequence:** a project that renamed its plugin and kept the old entry gets `InvalidInput` from every consumer in F1, including commit checks. The base code tolerated both keys (`enabled.get("dvtm@dvt") or enabled.get("dvt-milestone@dvt")` in `reach_upgrade.py`).
- **Reproduction:** `provider_settings` on the in-memory document `{"enabledPlugins": {"dvt-phase@dvt": false, "dvtp@dvt": true}}` returned `InvalidInput: claude: invalid or duplicate provider setting for dvtp@dvt`. The same happens with both `true`.
- **Also:** the message named the valid key, not the stale one, because the loop iterates a set. No test covers this input.

**F3. Milestone execution is model-discoverable in a `dvtp` roadmap project with no mode check (hardening; read only).**
- **Where:** `plugins/dvtp/skills/process-milestone-phase/SKILL.md:1-4`, and likewise `start-milestone` and `process-milestone` in `dvtp`.
- **What is wrong:** these entries carry no `disable-model-invocation` and no Codex policy file, and their byte-preserved bodies contain no workflow check. The description of `process-milestone-phase` triggers on "run, process, execute… a numbered… phase".
- **Consequence:** at `bdece9da` a `dvtp` installation offered the model no executing phase skill. Now a plain request such as "run phase 3" in a roadmap project can open the milestone protocol. A `start-milestone` run that writes `.planning/milestones/` then puts the project into the F1 state.
- **Against the plan:** plan §2 says "A project with a different saved mode cannot run either entry against the wrong history." Only the alias validates the mode.
- **Scope:** this may belong to phases 3–4, and D7 does allow discovery of the milestone entry. If so, record it as a residual, because nothing in the phase 2 spec or pages names it.

**F4. Commit checks ignore a custom `planning_dir` in milestone mode (hardening; read only).**
- **Where:** `skills/commit-checks/scripts/check.py:163-164` and `:364`.
- **What is wrong:** in milestone mode all phase settings become `{}`, so `planning_dir` falls back to `.planning`. At the base, a `dvtm` project's `.devtools/phase_tool.settings.json` was still read.
- **Consequence:** `command_overrides` looks for `DECISIONS.md` and `STATE.md` under `.planning`, so an override in a project with a custom planning folder no longer needs a decision id. The resolver itself honours `planning_dir`, so the two readers disagree.

**F5. The roadmap heading matcher is looser than the phase tool's (standing check, hardening).**
- **Where:** `skills/workflow-routing/scripts/setup.py:210`, `^## +Phase +\d+`, beside `PHASE_HEADING` in `phase_tool.py:243`.
- **Input and result:** `## Phase 2 - cleanup notes` returned a match from the resolver and no match from `PHASE_HEADING`. `##  Phase 3` behaves the same.
- **Consequence:** a milestone project whose `ROADMAP.md` has such a heading is classed as roadmap history and, with its `milestones/` folder, refused as in F1. It should have been read as milestone.

**F6. Style.** `devtools/build_plugins.py:214` reads `argument-hint` with a regular expression over the whole protocol file, though `skill_parts` already parses the header. A second such line in the body fails the build loudly, so I found no silent wrong output.

**F7. Record (completeness).** The ruling's last hash, `9798db8c…`, is the spec without its "Pre-review findings" section. The spec at the reviewed tree (`d1a0e92f…`) therefore has no ruling line. The section adds findings, not scope.

## 2. Checked and found true

- **C1 catalog:**
  - Each plugin has 168 tracked paths with identical path sets and modes.
  - Each has 18 skill folders, five agents, and 23 templates under both `process-phase/` and `process-roadmap-phase/`.
  - Files differ only by plugin name, the manifest default, and the alias header and Codex policy.
  - Every legacy `skills/process-phase/` copy equals its canonical copy, apart from the `dvtm` alias policy, which is the declared difference.
- **Links:** 196 Markdown links and 662 `${CLAUDE_PLUGIN_ROOT}` paths resolve in both trees, including the alias anchors `#auto-intake` and `#required-phase-token-recording`. The three unresolved skill-relative names are examples or pre-existing (`scripts/build.py`, `scripts/replay.py`, the coders skill's `usage_capture.py`).
- **C3 bodies and headers:**
  - Both canonical `SKILL.md` files differ from their `bdece9da` originals only in the `name:` line and the plugin banner.
  - Neither alias has `allowed-tools`.
  - The `dvtp` alias keeps `disable-model-invocation: true`, the roadmap argument hint and Codex `false`; the `dvtm` alias is discoverable.
  - `process-roadmap-phase` is explicit-only in both plugins.
- **Builder:** `build_plugins.py --check` exited 0. `--check --parity-base` exited 0 against `166725738f…` and against `bdece9da`.
- **Resolver on this repository:** `resolve` printed `milestone` for `dvtm` on both harnesses and for `dvtp` on Codex. For `dvtp` on Claude it exited 1 with "wrong provider dvtp; use the selected provider dvtm". `git status` was unchanged afterwards.
- **Matchers tried:** F5 lists the heading inputs. I also tried `## Phase 1: First`, `### Phase 4: GSD`, `## Phase 10.1: x\r\n`, `## Phases 1 to 3` and `## phase 1: x`, and both matchers agreed on all five. `provider_settings` returned the expected flags for `dvtp` alone, both enabled, and `dvtm` disabled.
- **By design under D8, not findings:** two enabled providers refuse until bound, and no writer for `providers` exists before phase 3. Coordinators still route through the alias, so `/dvtp:process-milestone` stops at each phase; that is cross-mode execution owned by phase 4.

## 3. Could not check

- The pytest selection in spec §8, the component index check, the staged commit check and the reach gate: they create test repositories or caches, which the brief excludes.
- Live client behaviour: whether Claude Code or Codex actually opens `process-milestone-phase` implicitly (F3), whether `[plugins."dvtp@dvt"]` is the real Codex project format, and how `${CLAUDE_PLUGIN_ROOT}` reads when the alias has the model read a canonical skill as a file.
- F4 end to end; it is from reading only.
- Upgrade from the released 0.2.0: its bundle digests are not in `upgrade-prior.json`, so that path needs `--previous-release`. I took this as phase 8's and did not exercise it.

VERDICT: CHANGES_REQUESTED
