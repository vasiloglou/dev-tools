# Review: phase-1-r1 (ask-phase-capture-hooks)

All 23 SHA-256 values in the brief match the files on disk, so I read the bytes the brief names.

The capture decision text replays correctly for all nine cases, but the candidate cannot reach `main` as built: its version is behind `main` and three files conflict (F1).

How I kept this read-only, and three things to know:
- No file in the worktree or index changed; `git status --short` listed 23 entries before and after my runs.
- One `git merge-tree --write-tree` call wrote a single unreferenced tree object into the Git object store. Nothing points to it.
- Tests and my replay ran in self-deleting temp folders with bytecode and pytest caching off.
- I read two public pages (the Codex and Claude Code hooks docs the skill links to) and ran `git ls-remote --tags origin`.
- I did not open the private capture settings, journal, raw traces or any credential file.

## Scenario replay A to I

I did this from `plugins/dvtm/skills/process-phase/SKILL.md` and `plugins/dvtm/skills/coders/SKILL.md` before opening the spec, plan or ruling. One lapse in ordering: before finishing the replay I saw the `auto-intake.md` hunk of the diff. It holds no case outcomes.

### A. Codex, auto mode, no event source: the setup question

Plan and review approval do not cover capture setup, even under `auto=true`, so the driver asks before writing anything. All paths below are synthetic.

> **Phase 1 needs a token capture source in this worktree, and none is configured. May I apply the setup below, or do you want to skip setup?**
>
> - **Client:** Codex CLI `<version reported by codex --version>`, running in the linked worktree `/synthetic/worktrees/example-phase/demo-project`.
> - **File:** `/synthetic/worktrees/example-phase/demo-project/.codex/hooks.json` (new and kept out of commits). Two handlers are added and nothing is replaced.
> - **`UserPromptSubmit` and `Stop`, the same command for both:**
>   `'/synthetic/python/bin/python3.12' '/synthetic/plugins/dvtm/0.0.0/skills/coders/scripts/usage_capture.py' hook --harness codex --journal '/synthetic/home/.local/state/dev-tools-usage/journal.json' --trace-root '/synthetic/home/.codex/sessions'`
> - **Single producer:** this file only. I found no hook inherited from the main checkout `/synthetic/checkouts/demo-project` and no stream controller for this session.
> - **What it reads and keeps:** the observer reads this driver's transcript under `/synthetic/home/.codex/sessions`. It keeps observed token counters, run metadata and coverage issues in the private journal named above, outside the project's worktrees.
> - **Your action:** open `/hooks` (or desktop **Review hooks** / **Settings > Hooks**) in this worktree, then review and trust both definitions.
> - **Verification:** I arm this worktree and journal for `phase-1`. On your next fresh prompt I run the entry `check` and require exit 0. After that turn ends I require `check --completed RUN_ID` exit 0 with observed usage.
>
> **Apply this setup** / **Skip setup** (implementation stays blocked at entry and phase completion stays pending; I continue independent preparation).

Expected gate: no config write before the answer. After approval and trust, a fresh entry `check` must exit 0.

### B. Claude Code interactive, workspace trust pending: the setup question

> **Phase 1 needs a token capture source in this worktree, and none is configured. May I apply the setup below, or do you want to skip setup?**
>
> - **Client:** Claude Code `<version reported by claude --version>`, interactive, in `/synthetic/worktrees/example-phase/demo-project`.
> - **File:** `/synthetic/worktrees/example-phase/demo-project/.claude/settings.local.json`. I merge two handlers into its `hooks` object and leave existing keys untouched. The file stays out of commits.
> - **`UserPromptSubmit` and `Stop`, the same command for both:**
>   `'/synthetic/python/bin/python3.12' '/synthetic/plugins/dvtm/0.0.0/skills/coders/scripts/usage_capture.py' hook --harness claude --journal '/synthetic/home/.local/state/dev-tools-usage/journal.json' --trace-root '/synthetic/home/.claude/projects/-synthetic-worktrees-example-phase-demo-project'`
> - **Single producer:** these two handlers only; no inherited hook and no stream controller.
> - **What it reads and keeps:** the observer reads this session's transcript under that trace directory. It keeps observed token counters, run metadata and coverage issues in the private journal named above, outside the project's worktrees.
> - **Your action:** accept the pending workspace trust dialog for this folder. Then open `/hooks` and confirm both handlers are listed. Reopen Claude Code in this worktree if they are not.
> - **Verification:** as in A, with `--harness claude`.
>
> **Apply this setup** / **Skip setup** (same consequence as in A).

Expected gate: no config write before the answer. Entry stays blocked until trust is accepted and a fresh entry `check` exits 0.

### C to I

| Case | Decision from the skill text | Expected gate |
|---|---|---|
| C | Reuse the source and ask no setup question. Keep the run ID privately and implement. | Entry `check` exit 0 (already met). `check --completed RUN_ID` exit 0 with observed usage before the record. |
| D | Change no configuration. Report the missing prerequisite and write a status entry in `notes/auto-intake.md`. Continue independent preparation. | Entry stays refused and phase completion stays pending until the owner approves a setup. |
| E | Change nothing further. Report that client trust is the missing prerequisite and name the owner's trust action. An existing supported controller could be offered as a new proposal with its own consent. | Entry stays refused and completion stays pending until trust is given and a fresh entry `check` exits 0. |
| F | Ask whether to move to a supported client or skip. Do not propose a controller that is not installed. | Entry stays blocked in the current client and completion stays pending. |
| G | Report the refusal and diagnose the stop event, worktree, journal, trace root and writer version. If the diagnosis needs a changed definition, ask for revised approval. | `check --completed RUN_ID` exited 1, so the record is blocked. See F4 for what the text leaves unsaid next. |
| H | The source is stale. Verify the interpreter and script, then ask for revised approval naming the replaced commands. Edit nothing before the answer. For Codex, the changed hooks are reviewed and trusted again. | Entry is blocked until the revised setup is approved and trusted, then a fresh entry `check` exit 0 and a completed check exit 0. |
| I | Ask no setup question. The event cwd and `--repo` resolve to different worktrees, so reopen the session in the linked worktree and retry on a fresh prompt. | Entry `check` exit 1 stands. Implementation waits for exit 0 from a prompt sent inside the linked worktree. |

V3 asks for a different next action for decline, trust pending and unsupported client; D, E and F give three.

## 1. Findings

### F1. The candidate version is behind `main`, and three files conflict

- **Where:** `devtools/PLUGIN_VERSION:1`, `plugins/dvtm/.claude-plugin/plugin.json:3`, `plugins/dvtp/.claude-plugin/plugin.json:3`.
- **What is wrong:** the diff bumps 0.1.76 to 0.1.77. `origin/main` is at `2e40466` (PR #107, committed 13:34 -05:00 today) and carries 0.1.81. `reach-start.json` still records `target_sha` `425b570`.
- **Consequence:** a pull request from this branch conflicts in those three files. 0.1.77 is not a new version, so the standing rule "released under a new version" (spec V7) is not met by these bytes. After the merge and a fresh bump, the generated candidate differs from the bytes this round and V1 to V5, V7 and V9 were run on. `main` also changed both process-phase and both process-milestone skill files and `docs/milestone.html`; those merge cleanly.
- **Reproduce:**
  - `git show origin/main:devtools/PLUGIN_VERSION` prints `0.1.81`.
  - For each of the three files, `git merge-file -p --object-id "$(git rev-parse :FILE)" "$(git rev-parse 425b570:FILE)" "$(git rev-parse origin/main:FILE)"` exits 1 with a conflict.
  - The same command exits 0 for the five other overlapping files.

### F2. process-milestone still lets a controller launch "without another owner decision"

- **Where:** `skills/milestone/process-milestone/SKILL.md:135-136`, generated at `plugins/dvtm/skills/process-milestone/SKILL.md:137-138`.
- **What is wrong:** step 5 still reads "A stream controller may launch those driver turns without another owner decision." The phase skill now says a controller "may be offered with its actual launch command" (`skills/milestone/process-phase/SKILL.md:38`) and that only "An approved stream controller" launches the turn (`:272`). The diff changed one line of process-milestone and left this sentence.
- **Consequence:** a coordinator in case A that reads step 5 can launch a controller with no owner question. Plan criterion 1 requires the question "before native settings writes or a controller launch", and criterion 5 requires the source skills to describe the same behaviour. The same file's token-recording paragraph does point to the phase rule, so this is a contradiction between two sentences and not a missing rule.
- **Reproduce:** read only: `grep -n "stream controller" skills/milestone/process-milestone/SKILL.md`.

### F3. The dvtp copy of coders points to a capture decision that dvtp does not ship

- **Where:** `skills/coders/SKILL.md:71`, generated at `plugins/dvtp/skills/coders/SKILL.md:73`.
- **What is wrong:** the new section opens "Use the `process-phase` capture decision before changing client settings." dvtp's process-phase is the phase-workflow skill, which has no capture text.
- **Consequence:** in a dvtp-only install the reader gets the hook template and trust steps, but the consent and Skip setup rule is nowhere in the plugin. The spec's "Both agents read the same file" row says both generated distributions are checked.
- **Reproduce:** `grep -ci capture plugins/dvtp/skills/process-phase/SKILL.md` prints `0`.

### F4. No stated way out when a turn completes without observed usage (case G)

- **Where:** `skills/milestone/process-phase/SKILL.md:42` and `:44`, generated at `plugins/dvtm/skills/process-phase/SKILL.md:44` and `:46`; also `docs/token-accounting.html:141`.
- **What is wrong:** the text requires `check --completed` exit 0 "for each implementation turn". Its gap rule (record the gap, re-verify in a fresh measured turn) names only "interrupted, failed or superseded" turns. A run that ended `completed` with no usage is none of those, and the tool never re-measures it.
- **Consequence:** read literally, the phase can never complete after one such turn; in practice the driver must invent the recovery. Criterion 3 is met as written (completion is refused and a next action, diagnose, is stated). The gap sentence was already there at the base commit. This is about the exit path only.
- **Reproduce:** I ran this against `usage_capture.py` in a synthetic repository with a linked worktree:
  - Arm, submit, then entry `check` exits 0.
  - `Stop` with no transcript, then `check --completed` exits 1: "driver run completed, usage unavailable: missing_transcript".
  - A repeated `Stop` for the same turn with a transcript under the trace root, then the same check exits 1 again.
  - `--runs` shows `status: completed, observations: 0`.

### F5 (style: no product consequence). Planning text lags the tree

- `README.md:7` and `phase-1-spec.md:3` say implementation awaits an entry witness, while the tree holds the implementation.
- D4 names "the separately authorized worktree-local Codex definitions". The last `auto-intake.md` entry records the owner authorizing a Codex App Server driver "with native hooks disabled for this driver only".
- The phase record should name which source produced the V6 witness. If it was the controller, the record should say that native Codex and native Claude Code hook firing both remain unverified.

## 2. What I checked and found true

- **Diff packet:** `diff.patch` equals `git diff 0fd67a3` apart from the two receipts and `reach-start.json`, which the brief lists as read whole.
- **Gates I ran:**
  - `python3.12 devtools/build_plugins.py --check` exited 0.
  - V8, `python3.12 -B -m unittest discover -s tests -p test_usage_capture.py -q`, exited 0 (16 tests).
  - V9, `pytest -p no:cacheprovider tests/test_coders.py tests/test_plugins.py -q`, exited 0 (128 passed, 2 skipped). I ran it on Python 3.12 through `uv`; `python3.11` is not on this PATH.
  - `components_index.py --check --strict` exited 0.
- **Source and generated agreement:** the authored and dvtm skill bodies differ only by the build's path substitutions. The dvtm and dvtp coders copies differ only in the plugin name.
- **Hook template:** the JSON block parses in all three coders copies and is identical to the one in `docs/coders.html`. Its flags match the `hook` subcommand, and `hook --help` exits 0. No command relies on `CLAUDE_PLUGIN_ROOT`.
- **Tool behaviour against the text (synthetic repository):**
  - I: a submit with the main checkout's cwd leaves the linked worktree's entry check at exit 1 and `--runs` empty.
  - C: a submit in the armed linked worktree gives entry exit 0.
  - V2: after re-arming for `phase-2`, the old submit does not clear entry (exit 1).
- **Codex docs** (`https://learn.chatgpt.com/docs/hooks`, loads). The page is long and the reader summarised part of it:
  - `.codex/hooks.json` loads in a trusted project.
  - `UserPromptSubmit` and `Stop` exist and are on by default.
  - New or changed hooks are skipped until reviewed in `/hooks`, **Review hooks** or **Settings > Hooks**.
  - A linked worktree's project layer can read hooks from the main checkout.
  - The stdin payload carries `session_id`, `turn_id`, `transcript_path`, `cwd` and `hook_event_name`.
- **Claude Code docs** (`https://code.claude.com/docs/en/hooks`, loads):
  - `.claude/settings.local.json` is a supported location.
  - `/hooks` is "a read-only browser".
  - Direct edits are normally picked up by the file watcher.
  - Both events exist; the common stdin fields include `session_id`, `transcript_path`, `cwd` and `hook_event_name`.
- **Site:** tags balance on all three pages. `id="capture-usage-by-phase"` exists and both new inbound links resolve. All three pages state consent in auto mode, reuse of matching prior approval, and Skip setup with completion pending.
- **Receipts and reach start:** both receipts are valid JSON with `head` `0fd67a3` and the queries the spec cites. `reach-start.json` has `start` equal to `HEAD` and `base` equal to the current merge base with `origin/main`.
- **Standing check (code fitted to its examples):** the diff changes no code, test or fixture, so there is no new or changed matcher. I tried none; the only pattern-like addition is the placeholder command template, checked above as JSON.

## 3. What I could not check, and why

- **V6** (this phase's own arm, entry and completed outputs, and that edits followed an entry exit 0): the journal and traces are private and excluded, and no sanitized output is in the tree yet.
- **V1 to V4 and V10 author outcomes:** `notes/capture-workflow-cases.md` is not in the working tree, so there was nothing to compare my replay against.
- **Two V7 gates did not run here (exit 2):** `components_index.py changed --base 425b570 --strict` and `check.py --staged` both stopped on "require_search needs GND"; the pinned GND executable is not on my PATH. Before stopping, the first printed "45 file(s) differ; 0 to fix, 0 warning(s), 0 to reread".
- **`reach_gate.py phase`:** not run, because it writes a report.
- **Live native hook firing in Codex or Claude Code:** needs the client and the private settings. The Claude Code trust requirement for settings-file hooks was not in the part of the docs page I received.
- **`.codex/hooks.json` and `.claude/settings.local.json` in this worktree:** private capture settings, not opened.

VERDICT: CHANGES_REQUESTED
