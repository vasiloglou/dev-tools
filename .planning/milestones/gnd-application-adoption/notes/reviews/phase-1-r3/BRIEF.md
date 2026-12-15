# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently recheck the three Gemini findings F1-F3 and phase 1 T1-T6 in the approved adoption plan. The previous delivery was truncated and is replaced here. The automatically attached diff records the packet fix. The complete product repair diff from the previously reviewed head e53e4e9f is phase-1/repair.patch. All current code and fixtures are included. Review those current files, not historical observations. Read-only, no commands or edits. Return only concrete remaining material counterexamples with F1. etc, otherwise No findings. End VERDICT: APPROVE or VERDICT: CHANGES_REQUESTED.

## The change under review

The work from `9c0e1d973e9367502ee36050f6fb6b6f687cb582` to the working tree at `ccb27679fef6`. Its diff is `.planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r3/diff.patch` | `0e5afd45ec5d6b6185b5a1cdf0a8210800decc3aa7c12ba252c81bb0d5211a19` |
| `.planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r2/FINDINGS.md` | `75db986798daa15918cf805dbefbb8b04567427bb29057b2d995ea6a69733a6b` |
| `.planning/milestones/gnd-application-adoption/notes/gnd-application-adoption-plan.md` | `e1c9253947aabd1cd0a7a2fbc74cb701cedb7d6c037580876d36594e0fa85cc7` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1-spec.md` | `1d8e84b14deae11193a5bfe9a9164a265d0725ec5f93add0b286ac81b4acdef5` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/README.md` | `622faef4d0a6b32024e2ef56d166f3de8bd2befec60e04558a25e2c87ccbc8fa` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/admission.json` | `a4573ecdb95e8fc7d09c84e0effcb1eb2e1cdad2ab5b9add881dff3537590258` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/baseline.json` | `8f5ef88b34c2eddeac80125b60669591ed082d759b62a45e1083bf571eab942a` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/case-results.json` | `363181c2fa470369b2950472c4d4bd209c7209681d0a68bd797a2bef82d424ba` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/executed.txt` | `5dadf87f66b5a950c9d966109bea74d24a984c2dba4679ff279cba64dd433dc2` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/hook.json` | `0f93c58f7997347aa38b3e5cc782127edbd3a5ae31bbd7fd156c349fc6fd4b0f` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/pytest.txt` | `8be9d9916931a2fc17eb6725f244e819887759f2d0fe2787d7ba9e07c55ef8c9` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/reach-result.json` | `fd75ceae2acff5d95faa2625cfc2f703495ed7125201de00e1ca4cc0c3239537` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/reach-start.json` | `ad148dfc64b5c7822e30ea9cf4ca548cca6bec2bf8cb388bb5c5a0b874c98a36` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/recovery/model.orm.yaml` | `f46d26121e04fa3429bfdd2ea22bacf79074fe0c4b197c643e297012f27d0c9b` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/recovery/model.recovery.json` | `3e01d268ae0ee38ddcdc0b879de0133f76bff8eefb5e3667af0d29539093a920` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/recovery/model.verbalization.txt` | `4ecb0f89830ca96aa1f99bae9b9a982c4f15c799beac94cd3e6b3810ecb2d6f1` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/repair.patch` | `6474bc8d3cf4a9e0504d5bad5c6a9487d0be5642b6ce8b9200fe2eef9c141254` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/review-controls.md` | `4d6b5597f3d7aa909240c55780b71618a53f3905d74e829d975c4dd92a9ffda9` |
| `.planning/milestones/gnd-application-adoption/notes/phase-1/verification.md` | `192fabaf53e671bc53440e020dea1ee57fa79ab812232971e870e9316d9b406a` |
| `.planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1/FINDINGS.md` | `e215adc453ab8d63b0338a071fb3d07a282e37954876a95e38cb41be6852fb25` |
| `.planning/milestones/gnd-application-adoption/notes/reviews/phase-1-r1/review.md` | `1cb34d6fdd40ae223aef3ef0b42fea5073bb73cd0b92e8d4755748f0eb6f74a3` |
| `tests/fixtures/gnd-existing-applications/library/adoption/renewal_gnd/model.orm.yaml` | `f46d26121e04fa3429bfdd2ea22bacf79074fe0c4b197c643e297012f27d0c9b` |
| `tests/fixtures/gnd-existing-applications/library/adoption/src/renewal.py` | `492662fa6d9f56a2de2747204f6e39ae2a0d5326aea650758e14555bdac85816` |
| `tests/fixtures/gnd-existing-applications/library/original/docs/behavior.md` | `6facc349d3b54b94c9295e2a57c973b933a32d3c9263596081dcd26c51b1b299` |
| `tests/fixtures/gnd-existing-applications/library/original/src/library.py` | `81d0c4c6a9e4b030b34d226466cc5dbed20f8d7ede8386416adb8d3d92da4cea` |
| `tests/fixtures/gnd-existing-applications/library/original/src/renewal.py` | `14df20bb542480ce1e8fa392a962b878029aeac844941a4745726befd673261d` |
| `tests/fixtures/gnd-existing-applications/library/original/src/summary.py` | `441d532f714a544ff573c7095ff7ccdd67c2f638ecf347266d3d87ce87b13bad` |
| `tests/fixtures/gnd-existing-applications/library/original/tests/test_library.py` | `7c0e4b8e5aaaa6971e44bc1dbc11f057b3f3dfac4247ef9c57d9086487327333` |
| `tests/test_gnd_application_adoption.py` | `534a33d33f91788ead2dc5a369562aff8c509dadc6b66a137405e1c1bb47d308` |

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
