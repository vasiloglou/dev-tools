# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Final focused repair review for phase-5-r1 F3, F4 and F5 only. Check whether repairs resolve the concrete failures and preserve approved measurements. Give priority to the shared planning reader. Distinguish extensions from regressions. Limit 300 words. Read only. Do not invoke external tools or other reviewers. Report each finding with a distinct F-number and concrete counterexample. Do not access .codex, credentials or personal files.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Reactivated IDs count as transfers, with the three-ID warning against the initial and previous versions independently.
- C2. Dated rulings reject arbitrary suffixes. Fences, verification tables in different files and subsection headings no longer distort the tested inputs.

## The change under review

The work from `302c100a` to the working tree at `414cc110b6ed`. Its diff is `.planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/mvp-first-planning/notes/reviews/phase-5-r2/diff.patch` | `208a5acb95654644df85679ad0adfadfc8d31084fe2fb8af1973d6be02637cc6` |
| `skills/milestone/process-phase/references/review-convergence.md` | `5c02043a89a9ec0d7ff476454d03efa3ee6b3bf8a764b00c390460618df3d7cc` |
| `skills/milestone/process-phase/references/spec-note-contract.md` | `4d6f36695a95d26be4d310c6f7aeed84140fc727723f0241e1f0827211862036` |
| `skills/phase/process-phase/references/plan.md` | `0c1272ae7f0e78fb15adc9cb4445f7c28dd4200836339cb3037baf61835a7e36` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `9bd79e92465b599bf692edeb723058e9a6a4f68cb63f7d7c6d86d82984980bb7` |
| `devtools/ci_local.sh` | `9d7d47b303f565e8aae38d6e0983c24e3581c9953973a4f316d1aef3b568fd91` |
| `devtools/plugin_parity.py` | `f55d2b8bdcdb5848348817979fe788b4ece838173e3e037cc6a11249b982976e` |
| `devtools/release_plugins.py` | `ae57a5b96d749091eee3611f3db80d432659064f77c72423a28d5c1a5d12d793` |
| `tests/fixtures/plugin-parity/cells.json` | `b7e17ccb22bcd4feda462d890330cb68571037640b4d52191b533570255bb3fe` |
| `tests/test_tools.py` | `14cbf475ab7c019329635377932e445c5c29ee70dc852e1805f36b3ee9f16474` |
| `docs/milestone.html` | `5ac3bc862e356b9b2d1daa6cc111dd3f324ed2c13a0914286255d8da562dc6e2` |
| `docs/phase.html` | `7656749a2abb46d766b8bc441cf6a41ae2c1338f3cb0a521a0aa5c139edb3164` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `a0c5fa612fb076f7c1864b0d9f8eff387565467e323611c252de236ec93d3cc2` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-convergence.md` | `5c02043a89a9ec0d7ff476454d03efa3ee6b3bf8a764b00c390460618df3d7cc` |
| `plugins/dvtm/skills/process-milestone-phase/references/spec-note-contract.md` | `f06e80ced1a09c413490afb4820b16b7b46ecc068d844ac26f651967eb666d32` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `6ba0f8abc5cfa83e1c0ab31c627d2dc9e1dbe1ba6acf1edf6e835e046d9dc687` |
| `plugins/dvtm/skills/process-phase/references/review-convergence.md` | `5c02043a89a9ec0d7ff476454d03efa3ee6b3bf8a764b00c390460618df3d7cc` |
| `plugins/dvtm/skills/process-phase/references/spec-note-contract.md` | `f06e80ced1a09c413490afb4820b16b7b46ecc068d844ac26f651967eb666d32` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `9bd79e92465b599bf692edeb723058e9a6a4f68cb63f7d7c6d86d82984980bb7` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `6ba0f8abc5cfa83e1c0ab31c627d2dc9e1dbe1ba6acf1edf6e835e046d9dc687` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `9bd79e92465b599bf692edeb723058e9a6a4f68cb63f7d7c6d86d82984980bb7` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `a0c5fa612fb076f7c1864b0d9f8eff387565467e323611c252de236ec93d3cc2` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-convergence.md` | `5c02043a89a9ec0d7ff476454d03efa3ee6b3bf8a764b00c390460618df3d7cc` |
| `plugins/dvtp/skills/process-milestone-phase/references/spec-note-contract.md` | `f06e80ced1a09c413490afb4820b16b7b46ecc068d844ac26f651967eb666d32` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `35ba47044628b3716b230913a320b4cfa800ebefcab1b05ad5df5a8b898beccd` |
| `plugins/dvtp/skills/process-phase/references/review-convergence.md` | `5c02043a89a9ec0d7ff476454d03efa3ee6b3bf8a764b00c390460618df3d7cc` |
| `plugins/dvtp/skills/process-phase/references/spec-note-contract.md` | `f06e80ced1a09c413490afb4820b16b7b46ecc068d844ac26f651967eb666d32` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `9bd79e92465b599bf692edeb723058e9a6a4f68cb63f7d7c6d86d82984980bb7` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `35ba47044628b3716b230913a320b4cfa800ebefcab1b05ad5df5a8b898beccd` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `9bd79e92465b599bf692edeb723058e9a6a4f68cb63f7d7c6d86d82984980bb7` |
| `.devtools/components/COMPONENTS.md` | `dbb988d5211faff673ed6aaef2e1dbb965cced266f8531bbf80f5d02c6f2b648` |
| `.devtools/components/modules/skills.md` | `090e56763f504ee18c2a9fc594c36fd21a80166b7a735caf1ad2c0799e745813` |
| `.planning/milestones/mvp-first-planning/notes/phase-5/repair-red.patch` | `85d8e2f75080788a1840bf377ef68f68b366981a043bf699b41e0dc5c47510d4` |
| `.planning/milestones/mvp-first-planning/notes/phase-5-spec.md` | `fabed437d3409c7893150e88a79fcbe67a91cea4953b9a849f9f2d3508021239` |
| `.planning/milestones/mvp-first-planning/notes/reviews/phase-5-r1/FINDINGS.md` | `2b902f532be72a808ab4cb957f43e4541a2618dff749459d27a9f389f5f0fb2e` |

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
