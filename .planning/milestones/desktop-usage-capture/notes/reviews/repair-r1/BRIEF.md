# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the actual phase repair diff for issue #172, starting with diff.patch. This is a close repair across phases 1 and 2. Review the one sentence in the coders guide, pinned packaging, and the backwards compatibility assertion. The sync checker resolves backticked references relative to the current skill. The unsynced legacy test invokes an out-of-tree script, so its settings cannot be resolved under the checkout. Check that the legacy comparison is preserved and that the guide link remains correct. Both changes had red cases on the prior candidate and both were green at base. Ignore generated repetition. Judge the installed probes, tests and the actual instructions. State observable defects only, with line and realistic case. Each finding MUST start a new line with F1: then F2: etc exactly once per ID. No numbered list. Keep it under 420 words and finish with exactly one VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## The change under review

The work from `06802686` to the working tree at `0352f33081a6`. Its diff is `.planning/milestones/desktop-usage-capture/notes/reviews/repair-r1/diff.patch`.
- new: .planning/milestones/desktop-usage-capture/evidence/repair/capture.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/desktop-usage-capture/notes/reviews/repair-r1/diff.patch` | `b42546b2fe3027546f09ee3586eb8d2689708c6fc288df7bd4fa069957ac22da` |
| `.devtools/components/COMPONENTS.md` | `55903153294c5ec6855bfcf883947d5767f894754c5004228e6293c2f938e3a3` |
| `.planning/milestones/desktop-usage-capture/notes/repair-gate.md` | `ddde941a9108a8629cba27c41773ed3dfda3fe4ae06a7ddc5ca0f878bc924e9e` |
| `devtools/PLUGIN_VERSION` | `90425c7dcc6b4dbf2497828cf9990b0843428c6114a5b72c23eaabd324abfb0e` |
| `devtools/ci_local.sh` | `0a7792cccbcacde71d031b09b81700b24599ecb8894eaabfe5617920aee747cc` |
| `devtools/plugin_parity.py` | `5fe1574a64a47a589cb51422a67a9e54acb970dcf3c0ed67566a22dccb47b3fe` |
| `devtools/release_plugins.py` | `a03c3156b22827317474bbcdad8515da24c4e8e25ea274a2c088605ecfc522ba` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `76834d792f1cccbaaf06a6f04839f85f6728b6a9f41894590ac95d586afc702a` |
| `plugins/dvtm/skills/coders/SKILL.md` | `83775ba39e79ce0d9176686c7c8c38e11d6fdc22e3de48bffca511919758cbbe` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `ddfd17060c8ad18d79dd25a2ccafc2c24f23e74665428c130acdfcbbc2ec0eee` |
| `plugins/dvtp/skills/coders/SKILL.md` | `683914ea9020a17b7061f5964bcb9b2f469844b5abd105ff9f08aff792a32bff` |
| `skills/coders/SKILL.md` | `1f9e0424cbb9eee2fc5036c0ab099213a5d0ff5eaf984ee4cfd4068e1c7d516c` |
| `tests/fixtures/plugin-parity/cells.json` | `2601d6cb74d00415456b92a57013826b796f377ef7a9ad868afbf3b1c69ec306` |
| `tests/test_tools.py` | `0e93c588edf1492992738d36d8ebf2cb225dd37ebafdcce07bf9ba0413048eeb` |
| `.planning/milestones/desktop-usage-capture/evidence/repair/capture.json` | `3323112c8f9b67cc7f6f712a8b212058a1532ff28781270b0edd2c8f15a7b1f4` |

You may read anything else in the repository that helps you answer.

## A standing check: code fitted to its examples

Whatever the question above, also look in the code this change adds or changes for a
solution that handles the examples in its tests and fixtures, and not the whole class of
input it is given:

- a regular expression, string split, slice or index over structured text (JSON, YAML,
  TOML, source code, paths, command lines) that a parser or an existing reader in this
  repository already reads;
- a pattern over output this project renders itself (a report, a table, a log line), where
  the code could have been handed the data instead;
- a pattern fitted to the fixtures: it matches every committed example and fails on a
  legal input with other whitespace, quoting, casing, nesting, Unicode or a line break;
- a branch on one literal name, file or message, added to make one case pass;
- a second matcher for something an existing helper already does.

A regular expression is not a finding in itself: one that states the whole grammar of a
flat token (an identifier, a version number, a hex digest) is the right tool. For each
suspect, build a legal input that the tests and fixtures lack and run the code on it.
Report a finding only with that input: what the code returned and what it should have
returned. A suspicion with no breaking input is style: label it so. In your list of what
you checked, name each matcher you tried and the input you tried it with.

## Rules

- Read only. Do not edit, create, stage, commit, push or post anything.
- Do not open `.env` files, keys, tokens, `auth.json` or any other credential file, and do
  not print environment variables. If you need one, name it and go on without it.
- A finding names its file and line and the consequence someone would observe. Run what
  you can to show it; where you only read, say so.

## What to return

1. Findings, each with an id (F1, F2, ...), file and line, what is wrong, the observable
   consequence, and how to reproduce it. A finding with no observable consequence is
   style: label it so.
2. What you checked and found true.
3. What you could not check, and why.
4. A last line: `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.
