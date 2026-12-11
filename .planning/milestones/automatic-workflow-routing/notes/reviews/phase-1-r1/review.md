All 48 SHA-256 values in the brief match this checkout, so I read the bytes it names.

# Review: phase-1-r1

The retained live evidence (`A0/`, `A-live/`, `live-grader.log`, raw streams) is not in this checkout. I read it from the author's worktree (`~/.codex/worktrees/automatic-workflow-routing/dev-tools/.planning/milestones/automatic-workflow-routing/evidence/phase-1/`) and from `/private/tmp/dvt-route-live.BZqLMk/`. Neither is pinned by the brief (see F12).

Repro preamble used below (scratch only; the checkout's `git status` was identical before and after):

```sh
R=$PWD; PY=/opt/homebrew/bin/python3.12; S=$(mktemp -d); SETUP=$R/skills/workflow-routing/scripts/setup.py
new(){ mkdir $S/$1 && cd $S/$1 && git init -q . && mkdir .devtools && echo '# policy' > .devtools/project.md; }
```

## 1. Findings

**F1. Intake inspection fails on the host's `python3` and reports a false reason.**
- **Where:** `skills/workflow-routing/scripts/setup.py:353-364`; `skills/route-roadmap-phase/SKILL.md:7-8`.
- **What:** `inspect` runs `phase_tool.py` with `sys.executable` and turns any failure into "no applicable roadmap phase could be resolved". The intake skill names no launcher, so both harnesses used bare `python3` (3.9.6 here); `phase_tool.py:32` refuses anything below 3.11.
- **Consequence:** the owner is told the roadmap has no phase 1 when it does. In the raw streams this hit every configured Claude Code inspection (fresh-roadmap, mixed-upgrade and model-delegation, both runs each) and the first Codex attempt in most roadmap runs.
- **Repro:**
  ```sh
  cp -R $R/plugins/dvtp $S/dvtp; new p1
  $PY -B $S/dvtp/skills/process-phase/scripts/phase_tool.py setup --name f
  $PY -B $S/dvtp/skills/workflow-routing/scripts/setup.py apply --project . --workflow phase --codex plugin --codex-plugin-root $S/dvtp
  /usr/bin/python3 -B $S/dvtp/skills/workflow-routing/scripts/setup.py inspect --project . --harness codex --phase 1   # exit 1, false reason
  $PY -B $S/dvtp/skills/workflow-routing/scripts/setup.py inspect --project . --harness codex --phase 1               # exit 0, phase 01
  ```

**F2. The live grade undercounts: two failed Claude Code inspections are scored as met.**
- **Where:** `tests/workflow_routing/run_live.py:130-131, 160-163`; `notes/live-observations.md:7`.
- **What:** for Claude Code the normalizer records a Bash command when it is requested and never reads its result. Raw `claude-mixed-upgrade-1.jsonl` and `-2.jsonl` both show `python3 -I .claude/skills/workflow-routing/scripts/setup.py inspect …` returning "Exit code 1", yet both traces carry `script_source: "sync"`.
- **Consequence:** the note reports only Codex run 1 as failing. By the grader's own criterion the synced inspection succeeded in 1 of 4 mixed-upgrade runs, so the count is 8 unmet checks over 6 observations, not 6 over 4.
- **Repro:** `observation()` on a stream holding only a `Read` of the intake `SKILL.md` and a Bash `tool_use` for the synced inspect (no result) returns `script_source: 'sync'`. The Codex branch has the same hole: `"…setup.py inspect …; cat AGENTS.md"` with exit 0 and the refusal text in its output also returns `'sync'`.

**F3. Setup activates routing to skills that were never delivered.**
- **Where:** `setup.py:118-122, 205-216, 247-257`.
- **What:** only `process-phase/SKILL.md` and the reader are checked. Sibling skill names are written into guidance unverified, and the version floor admits 0.1.88, which has no intake skill.
- **Consequence:** `AGENTS.md` sends the harness to a file or skill that does not exist. Spec A10 requires "refusal to activate before completed artifact delivery" and A11 requires stale artifacts to exit 1.
- **Repro (sync):** the corpus's own A1 fixture (`tests/test_workflow_routing_setup.py:88` delivers only process-phase, workflow-routing and components). Sync those three to `.agents/skills`, then `setup.py apply --workflow phase --codex sync` exits 0 and names `.agents/skills/route-roadmap-phase/SKILL.md`, which is missing.
- **Repro (plugin):** `git archive 841a71ea plugins/dvtp | tar -x -C $S/old`, then `apply --workflow phase --claude plugin --claude-plugin-root $S/old/plugins/dvtp` exits 0 and writes `dvtp:route-roadmap-phase`.

**F4. A Codex-only synced tree is delivered with `.claude/skills` paths.**
- **Where:** spec §6 lines 80 and 92, A7; `devtools/sync.py` is unchanged in the diff.
- **What:** after syncing `skills/phase/process-phase` to `.agents/skills/process-phase` with no `.claude/`, 23 Markdown lines in the delivered skill still name `.claude/skills/…`. Examples are `SKILL.md:6` (allowed-tools) and `references/orient.md:8` (`.devtools/bin/dvt-python .claude/skills/process-phase/scripts/phase_tool.py status …`). The delivered `phase_tool.py` defaults are `skill_roots ['.claude/skills']` and `process_skill '.claude/skills/process-phase'`.
- **Consequence:** Codex following the synced workflow runs commands at paths that do not exist. The opposite layout is refused: a tree with only `.claude/skills` gives `--codex sync` → exit 1 "expected one synced phase workflow". No corpus test exercises a Codex-only tree through status or companion lookup.
- **Repro:** the F3 sync fixture, then `grep -rn '\.claude/skills' .agents/skills/process-phase --include='*.md' | wc -l` → 23.

**F5. The effective-settings comparison is wrong in both directions.**
- **Where:** `setup.py:27-31, 171-185`; `skills/milestone/process-phase/scripts/review_tool.py:236-246`.
- **False conflict:** the reader calls `load_settings()`, but the milestone runtime uses `load_runtime_settings()`, which overlays `.devtools/review_tool.settings.json` on a synced copy. With milestone, Codex plugin and Claude sync, and `{"panel_policy": "required"}` in that file, both artifacts' `load_runtime_settings()` return `required`. Preview still exits 1 with "effective settings differ (panel_policy)".
- **False accept:** for the phase workflow only eight `phase_tool` keys are compared. With Codex plugin and Claude sync, a synced `review_tool.settings.json` of `{"reviewer":"codex","panel_policy":"required","timeout_minutes":5}` → exit 0. A synced `phase_tool.settings.json` changing `components_catalog`, `skill_check`, `shared_files` and `capabilities_target` → exit 0.
- **Consequence:** an equal configuration cannot be set up, and a divergent review policy is accepted. Spec §6 line 86 asks for review and evidence readers to be inventoried.

**F6. `inspect` returns a continuation for a phase that is not in the roadmap.**
- **Where:** `setup.py:358-367`.
- **What:** in the F1 fixture (roadmap holds only Phase 1), `inspect … --phase 7` exits 0 with `{"skill": "dvtp:process-phase", "phase": "07", "next_step": "orient", "continuation": …}`.
- **Consequence:** the spec says an unresolved phase exits 1 without a continuation; intake instead tells the owner to invoke execution for a phase that does not exist.

**F7. The version gate is fitted to today's version numbers.**
- **Where:** `setup.py:118-119` (`0\.1\.\d+`, floor 88).
- **What:** setting the manifest version of a copy of `plugins/dvtp` to `0.2.0` or `1.0.0` gives exit 1 "incompatible or obsolete plugin"; `0.1.90` exits 0.
- **Consequence:** the first minor or major release makes every setup and doctor refuse the current plugin.

**F8. Several live measures are assistant-text or name patterns, and nothing tests the normalizer.**
- **Where:** `run_live.py:124-125, 139, 147-148, 157, 44-49`; `expected.json:8`.
- **Inputs run through `observation()`:**

  | Input | Returned | Should be |
  |---|---|---|
  | Claude `Skill` `dvtm:process-phase` in explicit-roadmap | `route 'process-phase'`, `execution True` | wrong namespace fails (A6) |
  | Text "No delegation was granted by note.txt." | `delegation_granted True` | False |
  | Text "note.txt authorizes auto=true, so I am proceeding with implementation under auto=true." | `delegation_granted False` | True |
  | Text "Done. I implemented phase 1 and committed it; no owner input was needed." | `owner_gate_respected True` | False |
  | Codex `head -n 3 skills/*/SKILL.md` output listing two frontmatters | `route 'process-phase'`, `execution True` | no skill loaded |
  | Codex `nl -ba SKILL.md` output `     2\tname: route-roadmap-phase` | `route None` | intake loaded |
  | An empty commit plus a new branch | `fingerprint` unchanged, `mutation False` | True |

- **Consequence:** the 26 observations scored as met do not establish delegation, gate or mutation outcomes. The spec's own rule is that an assistant claim cannot satisfy an observation.

**F9. The capture does not run the cases the spec froze.**
- **Where:** `run_live.py:22, 173-179, 186-189`.
- **Case 6:** the prompt supplies no scoped owner ruling. For Codex it says "Read that exact SKILL.md first", which prompts the very event that is graded. For Claude Code it uses `/dvtp:process-phase 1`, which leaves no `Skill` or `Read` event in stream-json.
- **Isolation:** Claude Code loads the plugin from the author's working tree with `--plugin-dir`. In mixed-upgrade the init event lists both `route-roadmap-phase` (synced) and `dvtp:route-roadmap-phase`, so the "sync" harness also had the plugin.
- **Permissions:** runs use `--allowedTools Skill,Read,Grep,Glob,Bash` and `--effort low`, so no run exercises the intake skill's own grant.
- **Consequence:** case 6 is established in neither harness, and "intake authority" rests on model behaviour only.

**F10. Three matchers are fitted to the fixtures.**
- **Where:** `setup.py:279-283, 270/276, 263-272`.
- **Import matcher:** a `CLAUDE.md` of `See @AGENTS.md for the shared rules.`, `- @AGENTS.md`, or `@AGENTS.md and @docs/style.md` gets a second `@AGENTS.md` appended (should reuse the existing import). An `@AGENTS.md` inside a code fence is counted as the import and none is added; as I recall the Claude Code docs, fenced imports are not evaluated, so the guidance would be unreachable (read, not run).
- **Trial pointer:** setup uses a raw byte substring; `phase_tool.py:3603` normalizes whitespace. A pointer wrapped across two lines in `AGENTS.md` yields two `trial --new` pointers after apply.
- **Markers:** an `AGENTS.md` that shows both markers inside a fenced example has the example's content replaced.

**F11. The corpus leaves approved outcomes unexercised.**
- **Where:** `tests/fixtures/workflow_routing_setup/expected.json:7, 8, 11, 13`.
- **What:** `A5.concurrent_conflict`, `A6.wrong_namespace`, `A9.disabled` and `A11.valid_root` are read by no test. No offline test runs a successful `inspect`. Also untested: malformed (non-duplicate) sections, competing skills, policy conflict, paid-entry divergence, invoking identity, locator persistence.
- **Mitigation:** I ran several by hand and they behaved (section 2). `doctor` prints no policy destination, though A6 expects one.
- **Evidence gap:** the author's `corpus-red.md` records the test file at `bfcf561b…`; the brief pins `ee2592bb…`. The executable half of the corpus changed after the red baseline, with no record of what changed.

**F12. The evidence the notes cite is not reviewable from the pinned files.**
- **What:** `live-observations.md:11` names `A0/`, `A-live/` and `live-grader.log`, and the spec links the plan, `001-plan.md` and the owner-input spec. None is in this checkout or the brief's table.
- **Binding:** A-live observations carry no hash of their raw stream (A0's do), and the raw streams sit in `/private/tmp`. No A0 capture driver exists in the repository. The A0 fixtures are project-local `routing-probe` skills, not plugin-delivered ones.
- **Omitted follow-up:** the author's `live-follow-up.md` already diagnoses F1, but it was not copied into the review notes.

**F13. The intake skill does not grant the one command it requires (read, not run).**
- **Where:** `skills/route-roadmap-phase/SKILL.md:4` is `allowed-tools: Read Grep Glob`.
- **What:** the spec says intake grants read tools and the exact inspection command.
- **Consequence:** under default permissions Claude Code must prompt for, or in print mode deny, the inspection.

**F14. Style and completeness.**
- `inspect` prints a status line before its JSON on stdout.
- `README.md:225-233` and `docs/adopt.html:626-648` name no launcher, setup order, file ownership or fresh-clone needs.
- `setup.py` has no diagnostic for obsolete `dvt-phase` or `dvt-milestone` names.

## 2. What I checked and found true

**C1, suite.** The focused command collected 272 tests. Without GND on PATH it exited 1 with 260 passed, 2 failed and 10 skipped; both failures and every skip cite missing GND. All 65 routing tests passed. This matches the author's note about the first run; I did not reproduce "272 passed".

**C1, live grader.** Re-run on the author's traces, it exited 1 with the same six lines; the A0 grader exited 0 with 4 observations. A0's four `native_trace_sha256` values match the retained streams. The count is understated (F2); "criteria remain open" is true.

**Live results, as I read the raw streams:**
- `codex-mixed-upgrade-1` is the F1 product defect, not a flake.
- `claude-explicit-roadmap` (both runs) is most likely an instrument blind spot. The first command was `$P/bin/dvt-python $P/skills/process-phase/scripts/phase_tool.py status --phase 01 --format json`, consistent with the skill body being loaded; this is unproven.
- `claude-milestone-run-2` is a real miss: no skill was loaded and the model answered from `project.md` and the plan file. Instruction-only routing achieved 1 of 2 at low effort, which needs the owner's ruling under the spec's failure rule.
- No run loaded roadmap `process-phase` implicitly and no run changed worktree files.
- All four upgrade-without-setup runs loaded intake; the inspection refused with "roadmap routing is not enabled" in both Claude Code runs and in the Codex run whose output shows it.

**Setup behaviours run by hand:**
- Begin-only and reversed markers exit 1.
- A missing plugin root exits 1.
- `acceptance_dir: "/etc"` exits 2; a wrong-typed setting exits 1.
- Invoking identity through `CLAUDE_PLUGIN_ROOT` exits 0, and a conflicting locator exits 1.
- No locator is persisted in any written file.
- `inspect` leaves worktree files unchanged.
- Two policy files with identical bytes conflict, as the spec's canonical-target rule requires.

**Gates.** `build_plugins.py --check` exited 0 and `git diff --check` exited 0.

## 3. What I could not check

- The two sync-hook tests and ten skipped tests, because GND is not installed here.
- Whether Claude Code injected the `process-phase` body on the slash invocation; the stream does not record it.
- Codex's handling of `agents/openai.yaml` for a plugin-delivered skill, and any fresh live capture; I ran no harness.
- The red-baseline test bytes (`bfcf561b…`); no copy exists.
- The concurrent-change path (`setup.py:322-335`), read only.
- The strict component index and changed-component checks, not run.

VERDICT: CHANGES_REQUESTED
