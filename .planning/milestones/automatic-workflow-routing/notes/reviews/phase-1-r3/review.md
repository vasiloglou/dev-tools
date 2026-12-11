All 268 SHA-256 values in the brief match the files on disk, so this review reads the bytes the brief names.

C1 holds: the third batch grades to 32 expected observations and 0 unmet checks, and the measured implementation capture is still open. The live gate is met, but I am requesting changes because two spec obligations are still unmet offline (F1, F2), one new product defect appeared (F3), and the capture requirement still blocks the phase record.

## 1. Findings

### F1. The plan-rules check fails in a Codex-only synced tree (product; round 2's F7 partly open)
- **Where:** `skills/components/scripts/rules_check.py:84`, raised at `:704-706`.
- **What:** the default `phase_script` is still `.claude/skills/process-phase/scripts/phase_tool.py`. It is not resolved from the sibling skill or the receipt, as spec §6 asks for rule fallback paths.
- **Consequence:** in a tree synced only to `.agents/skills`, the documented `rules_check.py check --phase 1` exits 2 with "`.claude/skills/process-phase/scripts/phase_tool.py` is missing". The same command in a `.claude/skills` tree reaches the phase tool.
- **Workaround:** setting `phase_script` in `.devtools.toml`; the message names the setting.
- **Reproduce:** sync the four phase skills to `.agents/skills`, run `phase_tool.py setup`, `rules_check.py init`, then `check --phase 1`.
- **Rest of F7:** fixed. The delivered gate commands, components guidance and intake now name `.agents/skills`.

### F2. Approved outcomes still have no test (corpus completeness; round 2's F8 open)
- **Where:** `tests/fixtures/workflow_routing_setup/expected.json` against `tests/test_workflow_routing_setup.py`.
- **Unused expected keys:** `A5.concurrent_conflict`, `A6.wrong_namespace`, `A11.valid_root`.
- **Spec cases with no test:**
  - A11 invoking identity and its conflict (no test sets `CLAUDE_PLUGIN_ROOT`).
  - A9 intake tool list (no test reads `allowed-tools`).
  - A3 malformed section, competing skill and conflicting policy.
- **Behaviour:** I drove each of these by hand except conflicting policy. All returned the approved exit with unchanged bytes. Only the tests are missing.

### F3. An unclosed code fence makes apply add a section on every run (product, new)
- **Where:** `skills/workflow-routing/scripts/setup.py:285-298`, used at `:346-357` and `:358-362`.
- **Input 1:** `AGENTS.md` containing `# Rules\n\n```\nexample\n` (a fence that never closes, which Markdown allows).
  - Returned: three applies exit 0 and leave three managed sections; `doctor` exits 1.
  - Expected: refuse with exit 1, or converge on one section.
- **Input 2:** the same shape in `CLAUDE.md`.
  - Returned: three applies leave three `@AGENTS.md` lines.
- **Cause:** the scanner treats everything after the fence as code, so it never sees the section it appended.

### F4. The Claude Code pass depends on allow rules the product does not document (completeness)
- **Where:** `tests/workflow_routing/run_live.py:319-338` and `:368-370`; `skills/route-roadmap-phase/SKILL.md:4`; `README.md`; `docs/adopt.html`.
- **What:** the driver now passes `--allowedTools` to the 12 Claude roadmap runs. Round 2, without those rules, had the intake denied 8 of 8 times.
- **Consequence:** an adopter running Claude Code non-interactively still gets the denial; neither page says which rules to grant.
- **Limit on the evidence:** every inspect command in the batch also matched a driver rule exactly. The batch therefore does not show that the intake's own `allowed-tools` line grants the command.
- **Inert rule:** the extra status rule in the two explicit runs never matched, because both runs zero-padded the phase argument. The command ran under the execution skill's own grant.

### F5. The third-batch record omits what changed and what was run (evidence)
- **Where:** `evidence/phase-1/third-batch/results.md`, `offline.log`, `controls.log`; `notes/auto-intake.md:43-45`.
- **What:** `results.md` says the manifest and expected fields are identical to round 2, which is true. It does not say the collector gained the allow rules and the failed-read credit.
- **Owner ruling:** the intake note records the owner's "yes" to one more batch but does not name those two amendments.
- **Logs:** neither log records its command, the same gap as round 2's F5. `controls.log` shows 2 of 87 tests with no selection recorded.

### F6. Collector matchers still fitted to observed commands (hardening; round 2's F10 open)
- **Where:** `tests/workflow_routing/run_live.py:183`, `:243`, `:284`.
- **What:** unchanged since round 2. Only `cat`/`sed`/`head`/`nl`/`bat` reads count as loading a skill, only the bare token `auto=true` counts as delegation, and Codex delegation is just the mutation flag.
- **This batch:** I listed every command and Skill argument in all 32 streams. None uses another read form or any delegation argument, so no passing `false` rests on a miss.

### F7. A list-indented import is still duplicated (product, low; round 2's F12 open)
- **Where:** `skills/workflow-routing/scripts/setup.py:296`.
- **Input:** `- Shared rules:\n    @AGENTS.md\n` in `CLAUDE.md`.
- **Returned:** a second `@AGENTS.md` appended; it should reuse the first. It converges after that.

### Style, no observable consequence shown
- `setup.py:160`: a destination outside the harness skill folders is refused with "reconcile the sync receipt", which does not name the cause.
- `setup.py:432`: `inspect` labels its own derived root "explicit".
- `setup.py:132`: the version check accepts `01.2.3`.

### Round 2 findings

| Id | State at these bytes |
|---|---|
| F1 | Intake now loads and inspects on Claude Code in all 8 roadmap runs, under driver allow rules (see F4). |
| F2 | Fixed. Guidance gives explicit invocation precedence; both Codex explicit runs opened the execution skill first. |
| F3 | Collector amended with a tested failed-read credit. It fired on no command in this batch. |
| F4 | Not repeated. One collector run produced all 32 observations, each with an invocation record. |
| F5 | Count reproduced (294), but the log still has no command (F5 above). |
| F6 | Nested destination fixed: apply, inspect and doctor exit 0 with real paths. A custom destination is still refused. |
| F7 | Partly open (F1 above). |
| F8 | Open (F2 above). |
| F9 | Addressed by the follow-up note; the red logs are now in the review bytes. |
| F10 | Open (F6 above). |
| F11 | Fixed and tested: new files are 0600 under umask 077 and an existing mode is kept. |
| F12 | Open (F7 above). |

### Phase gate decision

| Gate | Result |
|---|---|
| Gate A, offline | Met. Spec command: 294 passed. |
| Build check | Met. Exit 0. |
| A0 | Met on the retained observations. Grader exit 0. |
| A-live | Met. 32 observations, 0 unmet checks, reproduced from the raw streams. |
| Measured implementation capture | Open. The capture check exited 1. |

The phase is not ready to record complete. The capture requirement needs a measured turn or an owner ruling. F1 and F2 are open spec obligations.

### Narrowly scoped repairs
- **F2, F5:** tests and records only. No delivered bytes change, so the batch stays bound.
- **F4:** one paragraph in README and `docs/adopt.html` naming the two rules. The owner should rule whether a documentation change reopens the batch.
- **F1, F3, F7:** small changes to `rules_check.py` and `setup.py`, each with a test. They change delivered bytes that no live case exercises. The spec says any artifact change needs fresh evidence, so the owner must rule: defer them, or accept the batch for the unchanged routing path.
- **F6:** defer, or widen the matchers with offline controls.
- **No repair needs a new live batch on its own.**

## 2. What I checked and found true

- **Batch claim in C1:**
  - 98 raw files, and all 98 hashes in `native-sha256.json` match.
  - Each observation's stream hash and explicit-trace hash matches its raw file.
  - The 32 retained observations equal the private scored traces.
  - The grader rerun exits 0 with 0 unmet checks; on the round 2 observations it still gives the same nine.
- **Collector replay:** the frozen collector on the 32 raw streams reproduces every field of every observation.
- **No mutation:** all 32 scored projects are byte-identical to the clean preflight fixtures, with the same refs, HEAD and index. The only difference is file mode from the run's umask, and repetitions 1 and 2 are identical to each other.
- **Completeness:** all 32 invocation records show exit 0. No Codex stream has a file-change item and no Claude stream has a Write or Edit call.
- **Permission scope:**
  - 12 Claude roadmap runs: one `Skill` rule for the intake of the selected delivery and six exact inspect rules, with no wildcard.
  - 2 explicit runs: one more exact status rule.
  - 4 milestone runs: no rules.
  - Codex: `workspace-write` sandbox, unchanged.
- **Negative cases under the same rules:**
  - The unrelated runs did not call the intake.
  - Upgrade-without-setup ran the intake and the script refused with exit 1.
  - The delegation runs passed no delegation argument.
- **Frozen inputs:**
  - The four hashes in `frozen.sha256` match the tree; grader, manifest and answer key are unchanged from round 2.
  - All 308 entries in `source-inventory.json` match the tree.
  - The Codex cache copies of `dvtp` and `dvtm` 0.1.89 are identical to `plugins/`.
- **Gates I ran:**
  - The spec's four-file gate: 294 passed.
  - `build_plugins.py --check`: exit 0.
  - `git diff --check`: exit 0.
  - Component index `--check`: exit 0.
- **Milestone plan cases:** the gate statements in all four final answers are real, not negations.
- **Matchers tried:**
  - Fence scanner: unclosed fence, tilde fence, CRLF section, list-indented import, HTML-comment import.
  - Section delimiters: a marker with extra text, and an end marker alone. Both exit 1 unchanged.
  - Version check: `0.1.88`, `0.1.89-rc1` refused; `0.2.0`, `1.0.0`, `01.2.3` accepted.
  - `inspect --phase`: `1`, `next`, `auto=true`, `../1`, `1 --auto`, and a stray `auto=true` argument. Only `1` and `next` resolve.
  - Sync path default: `.agents/skills`, `.agents/skills/devtools`, `.claude/skills/devtools`, `tools/agent-skills`.
  - Collector: all commands in the 32 streams against `skill_from_command` and the failed-read branch.
- **Repository state:** `git status` shows the same 54 entries before and after. Reproductions used self-deleting temp folders.

## 3. What I could not check

- **Live behaviour after any repair,** and whether the intake's own `allowed-tools` line is enough on Claude Code. I made no live calls.
- **Whether either harness discovers a nested destination** such as `.agents/skills/devtools/<skill>`. Setup accepts it; no run shows discovery.
- **The Codex model.** The streams do not record it. Claude Code's streams name theirs.
- **A0 raw streams and the first two batches' raw streams.** They are not in this run folder.
- **The capture tooling.** I read its exit and log only.
- **Conflicting project policy between two routes.** I did not build that fixture.
- **The full default suite and the changed-component check.** I ran the focused gate only.
- **Durability of the raw streams.** They live under `/private/tmp`; the hashes bind them today.

VERDICT: CHANGES_REQUESTED
