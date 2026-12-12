# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently assess the frozen one-turn comparison, all 12 redacted observations, hand-off recovery checks, arithmetic and the threshold decision against the owner-amended plan. Look for a supported counterexample which could change the decision. Distinguish observed issues from speculation or optional improvements. Include refactoring and inspection limits. Do not assume the pilot is already retired. A later diff covers retirement. APPROVE if no material issue. Keep concise.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. All 12 recovery submissions met the frozen checks. Median savings 1.34% miss the 15% bar. No claim of general savings.

## The change under review

The work from `bbf6f43a9a87eb276e14041c41d9bc595b44e915` to the working tree at `740fdde5d709`. Its diff is `.planning/milestones/agent-context-selection/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agent-context-selection/notes/reviews/phase-3-r1/diff.patch` | `4c2fe4f60798827f04a42e223661989cb906f64f5d3dc72a7cf8dcbb66d856ea` |
| `.devtools/components/decisions/826d2e74d73e47e2b5a9684530764b8e.json` | `fed2e624d9e9e4c3cc53c957a1d5b98c651001b2629120eab56cc8bfbeaf3a87` |
| `.devtools/components/receipts/0d5454bfcea1483b96f21c7d74c8a6ba.json` | `4dfcc0813139eabea67671a46f3d6c90d8a954cf5091ecdcf46b26fc809c35e0` |
| `.devtools/components/receipts/2580c0386b03445299cf734ab4f320cb.json` | `120649c2b718e87e81410e3b512ac4683fa24cd33875476578fe3d177784db0a` |
| `.devtools/components/receipts/44be065fb9b44def9798d03accc64f88.json` | `7168190d6ebd342b552f0a9fb1da3ec6c162c692db277f3287a292b386b83620` |
| `.devtools/components/receipts/e019144f49de4f05a937473dd740a5f5.json` | `732b8a099142d029d30668451fe0b1bb9f7a5eb0b0bec2589d46bb3f695c23ee` |
| `.devtools/components/receipts/f898707e3fb6490bafc4ea179e4ac9a6.json` | `33c88340252e790b211b07540aadec8f73e1c28b4f3f218f04e3d936546526eb` |
| `.planning/milestones/agent-context-selection/004-plan.md` | `280893388a2603157a23c67a2e2f20a8c2291983cd60fb6919417024b0a00c15` |
| `.planning/milestones/agent-context-selection/notes/agent-context-selection-plan.md` | `7377e1ab3a6ee347915c73d85979549f1b378edc5914571532226e40acb8ce4b` |
| `.planning/milestones/agent-context-selection/notes/auto-intake.md` | `c1cd03db161d8e80b24c50fe2f9fd33e4e87e006b11da3106d13f98e9975210e` |
| `.planning/milestones/agent-context-selection/notes/history/plan-before-neon.md` | `89ca6f03bda9be0832c5ddc3970eb8441ed53292c702794e45dd34a6c1839e3d` |
| `.planning/milestones/agent-context-selection/notes/phase-3-gate.md` | `3522e386c3a9386ef82d69f7f0716c0c5dcfa25155716ec84caf0edf8c72b9b8` |
| `.planning/milestones/agent-context-selection/notes/phase-3-spec.md` | `37a92e606d5cf8ba953d2aba8000f94fee4046ab27995022fe014f1156b74d0a` |
| `.planning/milestones/agent-context-selection/notes/phase-3/admission.json` | `bd8b973673d07f74df08c6e12a6ae2d4f2f03366a814852bf7858043176b37ee` |
| `.planning/milestones/agent-context-selection/notes/phase-3/amendment.md` | `304fecda63febbc3018d067c900818e04215a10d80f9f23e5dfbb94935bb52c5` |
| `.planning/milestones/agent-context-selection/notes/phase-3/capture.md` | `c95b3037357f1302ded8b4ca4aa2354a721142126828e8b9322c48cdd92b533d` |
| `.planning/milestones/agent-context-selection/notes/phase-3/pending.json` | `f3a89f08bf5568dedddc0c2cee0df7f5aaa79e91dfb646d164776dfa3147d6f0` |
| `.planning/milestones/agent-context-selection/notes/phase-3/preflight.md` | `64246201447341f650da51052b6dad341dc77b039c4f1087794bc6ab9b8f6cc1` |
| `.planning/milestones/agent-context-selection/notes/phase-3/reach-start.json` | `5fc1f26a8869e544035321cb34e9d314a11d705344d284c2a6e0d64432c5417a` |
| `.planning/milestones/agent-context-selection/notes/phase-3/readiness.json` | `69b2bbcb1a14c62d629a96fff4120c839d9a434d56f784bedfd47a9f3eecc7e2` |
| `.planning/milestones/agent-context-selection/notes/trial/bindings.json` | `fe6119c2e4e21b47c76c28ebc2ac966061e6ed3a4fdc050fec66abd67da2d710` |
| `.planning/milestones/agent-context-selection/notes/trial/decision.md` | `d365b060eb75c8b93df735bb220c4ea414f77eac5d42fb118a5bdc470177bb6e` |
| `.planning/milestones/agent-context-selection/notes/trial/freeze.md` | `d125a6b8afb7e485cc49c27a0e82921f24023b4d012497e3fb63d5ede06a819c` |
| `.planning/milestones/agent-context-selection/notes/trial/results.json` | `4bbf9bb44d0624b8b990a785f75b6643dc092f4bbbc70ad9bbaf02e92a6769ba` |
| `tests/agent_context_trial.py` | `45bea019abc5aeaaaead5c1741b2bbbd5162c25815cbb404251ed96ef5f8f82d` |
| `tests/test_agent_context_trial.py` | `4275eb6fe9c44ebcfeae423f9d32f48c7cca96100bf2804fbf989f06680cce82` |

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
