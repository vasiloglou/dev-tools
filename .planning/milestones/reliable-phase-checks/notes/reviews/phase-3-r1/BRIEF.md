# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Under what concrete audited wave histories can the stated Phase 3 behavior fail?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. An exact other-phase rename and a verified duplicate finding remain refused by default. The scoped decision preserves protection for refs, audits, evidence and protected paths.
- C2. Both the original and an interrupted acceptance bind the same candidate and decision. Frozen replay retains its refusal and the successor still requires its own audits.

## The change under review

The work from `6227ec0` to the working tree at `6227ec09687f` with uncommitted changes. Its diff is `.planning/milestones/reliable-phase-checks/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reliable-phase-checks/notes/reviews/phase-3-r1/diff.patch` | `88ea0fa4a245f75c0b01edd88b3c20278463acb255fc9c60d3c538a031a2b86d` |
| `.devtools/components/COMPONENTS.md` | `c5aad79fb16a89441af7b7fb15ec54b6ac5f3105bce4223b685322905a932265` |
| `.devtools/components/modules/skills.md` | `20bc4ca0dd04d8d54f687d85f57e03fc3888efd99b7f1bfc0cd2e79d2d8bcbb1` |
| `.devtools/reach-evidence.json` | `92addb0172cbbadaa618881ef23553ee7cac076aa5b2ba769c24bb5cf2a71223` |
| `devtools/PLUGIN_VERSION` | `ccb09fa5c8658c6e6fdfef90e7baea1ca7a38c53d0e83c1da4666c4ad51a06ea` |
| `docs/phase.html` | `f6ef4109b60555abd03e5d8255cd6f72e8e10a777bf8d7cf733061e8cb0bff0c` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `531af99937496d55d495767f80cb376b843d91c9189584abc1dc5915cbcee70d` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `d9434114a6fa030fc1b16331f176e74e3d57e296fa6fa962309aaea3e19c9bda` |
| `plugins/dvtm/skills/commit-checks/references/upgrade-prior.json` | `b856489ebef2b395391a3d10d2a12acd3989b693bd457672b28465b5fc66e01d` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `861e3caf850f1040eb2c649e787480ae663d33a118194157582ada9a9d88d4ce` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `d9434114a6fa030fc1b16331f176e74e3d57e296fa6fa962309aaea3e19c9bda` |
| `plugins/dvtp/skills/commit-checks/references/upgrade-prior.json` | `b856489ebef2b395391a3d10d2a12acd3989b693bd457672b28465b5fc66e01d` |
| `plugins/dvtp/skills/process-phase/references/implement.md` | `d90de3f7e2f7efabcaad7d96db450c4463d14d4963fa5d6d0241a513181fb389` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `99d6d79164e2c9d5f836da5f7a092f814fb2f574b2b7221283183d6c00fce258` |
| `skills/commit-checks/references/upgrade-prior.json` | `b856489ebef2b395391a3d10d2a12acd3989b693bd457672b28465b5fc66e01d` |
| `skills/phase/process-phase/references/implement.md` | `0ce0bbd3e12b2d1f6d00874a99df6598d076070386071d9eff1a19b5fb1ec32a` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `99d6d79164e2c9d5f836da5f7a092f814fb2f574b2b7221283183d6c00fce258` |
| `.planning/milestones/reliable-phase-checks/notes/phase-3-spec.md` | `e4f0312bb715dbdacd9bfb50fa31f8ca180fee322f5661b5dbf08ef41dc454fe` |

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
