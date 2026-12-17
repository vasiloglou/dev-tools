# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the actual phase 3 diff for issue #172, starting with diff.patch. Review only the new guidance, tests and packaging since the approved runtime diff. Check that one selected private journal replays with the intended privacy and evidence boundaries in both plugins and that documented commands match. Check empty input, authorization and launch limitations. No response needed on unchanged runtime internals. Ignore generated repetition. Judge the installed probes, tests and the actual instructions. State observable defects only, with line and realistic case. Each finding MUST start a new line with F1: then F2: etc exactly once per ID. No numbered list. Keep it under 420 words and finish with exactly one VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## The change under review

The work from `4b0130bf` to the working tree at `1f39ec8c676d` with uncommitted changes. Its diff is `.planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r2/diff.patch`.
- new: .planning/milestones/desktop-usage-capture/notes/phase-3-resume.md (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/desktop-usage-capture/notes/reviews/phase-3-r2/diff.patch` | `368133d74447ff3e33c55944340ad28a4ca8a3a0e133580e8f6e38677c5f0d11` |
| `.devtools/components/COMPONENTS.md` | `40be02e3c4dd363773e36089c22afce9161ff5cb6223c57b973e86e794b1ab33` |
| `.planning/milestones/desktop-usage-capture/evidence/phase-3/capture.json` | `0434fff484f6229f10edce7566b6b6c64f10c463bdeaa6f7cfff6619070a2898` |
| `devtools/ci_local.sh` | `f99f8c964d3be9a4a5723340e0ede682478428f776a297a1b241c480fa6d528b` |
| `devtools/plugin_parity.py` | `eaa3476cc5f8fd54bd2a5e856788efeb2ec65ca980b0450589c8a19ec7310c0c` |
| `devtools/release_plugins.py` | `af57e473dbca788ba1860e1772a6e3de348afce240860bc3940885a999132e55` |
| `docs/coders.html` | `9e39ed064c154880047c74e87741a627735ae895d3ae9032228a9ee21a778582` |
| `docs/token-accounting.html` | `11d93b2dec6a09da80f65acf70629912879633533beae688e49911f68a943d30` |
| `plugins/dvtm/skills/coders/SKILL.md` | `2616f93fcefa3b52e443ba530aa254a696bf698109a7ac2b9d6734a1b9e09755` |
| `plugins/dvtp/skills/coders/SKILL.md` | `d54c5c603a9aa176d4235e12bb8031fe198344f47f3d7730b3365063728c15bb` |
| `skills/coders/SKILL.md` | `9518ecbb060234441a86a7c324afd937c5a326843d551228e260d5e80925221b` |
| `tests/fixtures/plugin-parity/cells.json` | `ebbf592cd9a4a7c386817ae30d3b949db20abab18702285559864d88f07d775b` |
| `tests/test_usage_capture.py` | `c56c660fbc262885a994e8c1a0f33ab1dc7418805260cbc13f94200ccfb15777` |
| `.planning/milestones/desktop-usage-capture/notes/phase-3-resume.md` | `0e43b04f2c4354c613675049dd1e7df97e97053b95abeb911e583adc896e88e1` |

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
