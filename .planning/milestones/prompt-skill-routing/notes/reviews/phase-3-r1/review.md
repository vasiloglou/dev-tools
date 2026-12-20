# Review: phase-3-r1

All 14 SHA-256 values in the brief match the files I read. This session was read-only, so I ran in-memory probes of `prompt.py` on beast-3 (no files written) and did not run the pytest file.

The rehearsal's own configuration holds up: sync delivery, one `/components` at the start of the prompt, slash commands on. The general claim, "counted as use only when Claude Code really loaded that skill", does not hold.

## 1. Findings

**F1. The use credit is inferred from the prompt's first word, not from a load.**
`skills/workflow-routing/scripts/prompt.py:1096`, with `_explicit_skill` at `:810-816` and `_match_skill` at `:793`. The receipt writes `invoked` whenever a Claude prompt's first word is `/<name>` and the name is in `skills.json`. Nothing checks that Claude Code expanded it. Consequence: `report` prints `routed` for a turn in which no skill was loaded. Each case below was run through `_record_receipt` with the skill list and journal patched in memory.

- **Plugin delivery, bare name.** With Claude on plugin delivery, `/components q` records `explicit=components invoked=components`, and declare plus stop gives `routed`. Claude Code's skills documentation lists plugin skills only as `/plugin-name:skill-name`. The new test asserts this very case: `opted_in` (`tests/test_workflow_routing_turns.py:88`) installs Claude as `plugin`, and the test at `:1124` submits `/handle-issue …` and expects `routed`. The rehearsal used sync delivery, so it never exercised this. I did not run Claude Code to see whether a bare name resolves.
- **Stacked skills.** `/components /review-pr compare these` records `invoked=components` only, so the turn is `routed`. Claude Code documents that the terminal prompt loads both skills. The same two skills through the Skill tool give `mismatch` (probe: `used=['components','review-pr']`).
- **Slash commands disabled.** `claude --disable-slash-commands` is documented as disabling all skills and commands, yet the same prompt is still credited. This repository's own reviewer launch uses that flag (`run.json`). Read only; I assumed the prompt hook still fires.
- **Mixed delivery.** `skills.json` is the union of both harnesses' deliveries (`hook_setup.py:93-131`, read only), and a bare name is matched without regard to harness. A skill delivered only to Codex is credited on a Claude `/name` prompt. The test fixture's sync delivery is already a two-skill subset.

Claude Code's hooks documentation describes a `UserPromptExpansion` event that fires when a typed command expands, with `command_name`, `command_source` and `expansion_type`. That is the typed fact this change re-derives with `split` and `startswith`. I did not check which Claude Code versions have it.

To reproduce: with Claude on plugin delivery, submit `/handle-issue x`, declare `handle-issue`, stop, and run `report`.

**F2. The directive names the interpreter unquoted.**
`prompt.py:737`; the text is pinned by the test at `tests/test_workflow_routing_turns.py:1200`. The hook command quotes it (`hook_setup.py:75`). Run on beast-3 with `DVT_PYTHON="/opt/no such dir/python3"`:

| Shell | Unquoted `${DVT_PYTHON:-python3} -V` | Quoted |
|---|---|---|
| bash, sh | `/opt/no: No such file or directory` (path split) | whole path kept |
| zsh | whole path kept | whole path kept |

Consequence: with a space in the path and a bash or sh tool shell, the hook delivers the directive but the command fails as written. The turn reports `unrouted` unless the model requotes it.

**F3. The delivered skill does not describe the new behaviour.**
`skills/workflow-routing/SKILL.md:46-55`. It still says `/<skill>` or `$<skill>` "binds the turn". It omits three things `docs/adopt.html:888-896` now states: a Claude `/skill` prompt counts as use, every turn declares, and Codex needs approval for `declare`. O10 in the spec names the skill. Consequence: an adopter reading the skill cannot tell why Claude `$skill` gives `mismatch` and `/skill` gives `routed`. Read only.

**Style, no breaking input confirmed.**
- Leading whitespace and odd separators are credited: `' /components q'`, `'\n/components q'`, `'/components\xa0q'`, `'/components\x1fq'`. I could not establish whether Claude Code expands these.
- `invoked != "other"` at `prompt.py:1043` cannot be reached from the writer, because `_match_skill` never returns `"other"`.

## 2. Checked and found true

- **Rehearsal verdicts (run).** A synthetic four-turn Claude journal gives `routed`, `routed`, `lane` or `routed`, `read-only`. Turn 2 is `routed` because `previous` comes from turn 1's invoked skill.
- **Never Codex, never `$skill` (run).** Codex `/components`, Codex `$components` and Claude `$components` write no `invoked`. A Codex receipt carrying a forged `invoked` field is ignored at read time and gives `mismatch`. Non-string and `"other"` values are ignored.
- **Other verdict arms still apply (run).** An invoked turn with no declaration is `unrouted`; with an Edit before the declaration it is `late-route`.
- **Matchers that correctly refuse (run).** `/Components q`, `/components/x.py broken`, `//components q`, `/ components q`, `/dvtp:components q`, and `/dvtm:components q` under sync all record nothing.
- **Privacy (run).** The receipt adds one key, `invoked`, holding an installed skill name. No row contained the marker `zq7mk3` or any argument text.
- **Directive (run).** The three route forms are byte-identical to the baseline after `--route`. The worst-case envelope is 850 bytes against the 2048 limit, with 64-character skill and milestone names.
- **Single verdict owner (read).** `verdict` is unchanged and remains the only verdict function, as the `turn-route-verdict` decision requires. The new use evidence has a second owner, the receipt, beside the observer.
- **Generated files (read).** Both plugin copies of `prompt.py` are identical to the source. The function line numbers in `modules/skills.md` match the file. Both `ruling_sha256` values in `scope.json` match the ruling files.

## 3. Could not check

- **The live rerun.** No reviewed file holds the rerun's `report` output, the marker grep or the transcripts. The Codex half has no evidence either. I judged the rehearsal turns from the code, not from a journal.
- **The three new tests.** I did not run them or confirm they fail on `f2d05174`.
- **Claude Code permissions.** I could not establish whether an allow rule can match a command that starts with `${DVT_PYTHON:-python3}`. If not, every turn now prompts for Bash approval; `adopt.html` mentions approval only for Codex.
- **`inventory_sha256`.** I did not recompute the two values in the scope rulings.
- **Plugin version.** `origin/main` is now at 0.2.99, the same as this branch, which changes a skill script. I did not check whether the release check will refuse that at the next merge.

VERDICT: CHANGES_REQUESTED
