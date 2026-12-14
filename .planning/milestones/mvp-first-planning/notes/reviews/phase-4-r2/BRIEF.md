# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Final focused repair review of phase-4-r1 F1 and F2. Check partial sync, template prose, actual declaration recognition, predecessor paths, gate extraction, and fixture isolation. Only concrete regressions under supported inputs. Keep under 300 words. Read only. Do not invoke external tools or other reviewers. Report each finding with a distinct F-number and concrete counterexample. Do not access .codex, credentials or personal files.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Both supported independent and measured decisions work, including template comments, symlinked ancestor roots and retained evidence. Child redirects are refused.
- C2. Moving the plan approval checks preserves behavior. The comparison remains strict with automatic Git packing disabled only in disposable fixtures.

## The change under review

The work from `f0281e22` to the working tree at `1b4175125954`. Its diff is `.planning/milestones/mvp-first-planning/notes/reviews/phase-4-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/mvp-first-planning/notes/reviews/phase-4-r2/diff.patch` | `bae60417944bd67e2da700fac2b95bcd2d99bef9b274c48b467b6d9bf4e01ac7` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `9359f64a41e85b32fdfb0203206c26d3e88180fefd6392fc0f3777c9738a8b41` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `a072ff5abea2eab98f34303116a7f0f0d0a32528c2559f5aabed22b6c55691af` |
| `devtools/ci_local.sh` | `a29298dae596bb25732cc41293a070a06180b6cf05cfa0d9276681465c1f435e` |
| `devtools/plugin_parity.py` | `91c8543f0ef8107ef58da72b07a129b5705f95ea49809b36406f30ef852d170d` |
| `devtools/release_plugins.py` | `80f9efda3d32d6873a380aef25e0cca53b3ab8e304cd8337f7a26b42127b60ac` |
| `tests/test_tools.py` | `50d42f5b3bb832db4f8e7ef363ddcd47b73f4f5f3cdedd191c1636418fe60c97` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `4bb051f7bfe100713d8c2d66ff178b0f05e14d9cf8e7b9a945de400f1409b6fd` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `9359f64a41e85b32fdfb0203206c26d3e88180fefd6392fc0f3777c9738a8b41` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `a072ff5abea2eab98f34303116a7f0f0d0a32528c2559f5aabed22b6c55691af` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `9359f64a41e85b32fdfb0203206c26d3e88180fefd6392fc0f3777c9738a8b41` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `a072ff5abea2eab98f34303116a7f0f0d0a32528c2559f5aabed22b6c55691af` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `4bb051f7bfe100713d8c2d66ff178b0f05e14d9cf8e7b9a945de400f1409b6fd` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `9359f64a41e85b32fdfb0203206c26d3e88180fefd6392fc0f3777c9738a8b41` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `a072ff5abea2eab98f34303116a7f0f0d0a32528c2559f5aabed22b6c55691af` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `9359f64a41e85b32fdfb0203206c26d3e88180fefd6392fc0f3777c9738a8b41` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `a072ff5abea2eab98f34303116a7f0f0d0a32528c2559f5aabed22b6c55691af` |
| `.devtools/components/COMPONENTS.md` | `c1650070eeb8045af211bce79829662a90861bffe06d3bfde3685c068ae74e34` |
| `.devtools/components/modules/_root.md` | `706db330233c30b4533f49147341510422fa9ab397c5acae65043c89a2441451` |
| `.devtools/components/modules/skills.md` | `adf7dd617043eef260ae8e78a96b16ce47021b525e89a77971ca57243fb14c8a` |
| `.planning/milestones/mvp-first-planning/notes/phase-4/findings.md` | `f9fb7caebb36245ae124b63c6b2d51f98929a6bd1bd76f325bc982372aadeead` |
| `.planning/milestones/mvp-first-planning/notes/phase-4/repair-red.patch` | `cd349d12b20e2ca6ac126d48c4a56ad8496eeb1cd29536aacb78d2e10825c6aa` |
| `.planning/milestones/mvp-first-planning/notes/phase-4-spec.md` | `1c1b270f502e5d4ee9b38359813ae16062f7650d7f92bc52624c352da9cbbfc2` |
| `.planning/milestones/mvp-first-planning/notes/reviews/phase-4-r1/FINDINGS.md` | `470c360f9f2a555e413e1f6f49b89d5f7c29355ab4710ead5408b82e1eb25e00` |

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
