# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Verify the phase 3 repairs F1–F8, especially the parallel branch ownership rule and an adopted gap followed by legacy work. The owner explicitly supplies the historical approval revision. Focus on actionable regressions. Use foreground targeted checks only (parallel_wave_needs and gap_wave_then_legacy), no background jobs. Return a concise verdict and refactoring assessment.

## The change under review

The work from `HEAD` to the working tree at `0fa598c4a070` with uncommitted changes. Its diff is `.planning/milestones/duplication-audit/notes/reviews/phase-3-r2/diff.patch`.
- new: .planning/milestones/duplication-audit/notes/phase-3-spec.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/duplication-audit/notes/rehearsal/01-01-SUMMARY.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/duplication-audit/notes/rehearsal/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/duplication-audit/notes/rehearsal/README.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/duplication-audit/notes/rehearsal/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/duplication-audit/notes/rehearsal/gates.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/duplication-audit/notes/rehearsal/packet.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/duplication-audit/notes/rehearsal/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/duplication-audit/notes/rehearsal/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/duplication-audit/notes/reviews/phase-3-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/duplication-audit/notes/reviews/phase-3-r1/review.md (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/duplication-audit/notes/reviews/phase-3-r2/diff.patch` | `0f98d5bfb5ec14b59e63b5273bedab905e587d30ca72f666e300522f6bbe37cb` |
| `.devtools/components/COMPONENTS.md` | `7887ef33cad9e632b9d722613103348ef9c1c5810d6bcfc0520d9f06ddd19d5d` |
| `.devtools/components/modules/skills.md` | `596fb5e52fddaa421eaad7d6fa0a83595f17d240c8e77ef2bfbd3154c68648f4` |
| `agents/phase-implementer.md` | `94bb7d9c4bfd102acf229306333424697e5271a06f5bff72e6e10f705c6c71dd` |
| `devtools/PLUGIN_VERSION` | `5f30f682ec06500cbc89e949d22b27383646e8e7004b8714841c793a41ce8aec` |
| `docs/phase.html` | `5fb00b4dcecdc64ae62e67216b8db940a5c96edb32c05ded6e1581ffde2d0ad9` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `e9f5beb35d63a24599859160adf7aab17d3dc6f4a5fd06a50444faeaf7a67659` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `5ff4d17e5ca1258d44ebe75c61eed59fd907ad86549e99d629d2311883d1368c` |
| `plugins/dvt-phase/agents/phase-implementer.md` | `f5844f5ae74b6c14927635054cdd7fb4a0da8688b83f97ce6a819fe1fe492156` |
| `plugins/dvt-phase/skills/process-phase/SKILL.md` | `7c6a529395891d54e95686200e0a31e96516e5d43060ec22553966fceb0e1481` |
| `plugins/dvt-phase/skills/process-phase/references/implement.md` | `9e97be8fc2a565018b20d7169255d670fbec01da1077d9c7be8ab68461179fc0` |
| `plugins/dvt-phase/skills/process-phase/scripts/phase_tool.py` | `10cc840c4a5df37b4986077c06db2de81ede05aa54fcdcf976a3dafdb36c519d` |
| `skills/phase/process-phase/SKILL.md` | `8ff808ee988418118577b8cdaa3cd524eb21b6ae4c473da396afb8648b6adc56` |
| `skills/phase/process-phase/references/implement.md` | `ebf0b5f3ab43f8b66866f36fbdb5dbaba32c309da9d9653c71f479da5fdb9cfd` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `10cc840c4a5df37b4986077c06db2de81ede05aa54fcdcf976a3dafdb36c519d` |
| `tests/test_tools.py` | `3b77cc39f6a1ec3f5ed518fe92ce00edf03ea2615b47f458b024ce137ff58d0a` |
| `.planning/milestones/duplication-audit/notes/phase-3-spec.md` | `56eeb5c23c7528935854b395a00454f4e085f82be6558f8569eaf2142b53de9b` |
| `.planning/milestones/duplication-audit/notes/rehearsal/01-01-SUMMARY.md` | `263f0473bc0fd4aaf7a8cca505ca69e5a4bdaff902cec0da2980f2d86600884c` |
| `.planning/milestones/duplication-audit/notes/rehearsal/BRIEF.md` | `3520bd16a1a165434df28bbb3d2ce0937eee6835857c2e082d6470ec5b76cb43` |
| `.planning/milestones/duplication-audit/notes/rehearsal/README.md` | `16b4ba9917fd468b0d5431578a33a2f472eaa759624e6abf1d9b86f031891ea8` |
| `.planning/milestones/duplication-audit/notes/rehearsal/brief.json` | `0f9e1f59e441189dcc426414018a2d7d164deb09042c926736b211828e58afef` |
| `.planning/milestones/duplication-audit/notes/rehearsal/gates.json` | `dc2c4a03d2330727ee4d03bbd64907ba9ea40657f2ce99ae2ec33752adde6b43` |
| `.planning/milestones/duplication-audit/notes/rehearsal/packet.json` | `af7b4136a86ef993164855548217c3e9684cc262c78399a60e630e058ce5fa68` |
| `.planning/milestones/duplication-audit/notes/rehearsal/review.md` | `981f4231cfee666a17b37ee3acef2cd27799f92e6deaa4ef3c2d12de91605956` |
| `.planning/milestones/duplication-audit/notes/rehearsal/run.json` | `c55ab981be4ae58c3097eeddf0dd7714641b352a99afd5146efdaa638f50a166` |
| `.planning/milestones/duplication-audit/notes/reviews/phase-3-r1/FINDINGS.md` | `60c0287112ec30669658c610faa2ff176bdf6a0142cffd6940e6746f78f5c3af` |
| `.planning/milestones/duplication-audit/notes/reviews/phase-3-r1/review.md` | `f7d1c5bd5221c0f13f008c9a6effd92b35d9a8b97c360f72efebcaec29225b7e` |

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
