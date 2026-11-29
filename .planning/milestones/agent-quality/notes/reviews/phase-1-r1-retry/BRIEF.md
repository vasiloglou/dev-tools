# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Which legal Git histories, delivered layouts, or workflow commit sites contradict the phase 1 spec? Evaluate the diff, including the real CLI and its tests.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Counted roots, pending changes and authored merge resolutions receive a validated attribution.
- C2. Standing line counts agree with Git and every counted file is grouped once.
- C3. Both plugins and both synced examples can use the commands their layout supports.

## The change under review

The work from `9d8aa4d` to the working tree at `2d0c8f9412e4` with uncommitted changes. Its diff is `.planning/milestones/agent-quality/notes/reviews/phase-1-r1-retry/diff.patch`.
- new: .planning/milestones/agent-quality/notes/reviews/phase-1-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/agent-quality/notes/reviews/phase-1-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/agent-quality/notes/reviews/phase-1-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/agent-quality/notes/reviews/phase-1-r1/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/agent-quality/notes/reviews/phase-1-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/agent-quality/notes/reviews/phase-1-r1/run.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agent-quality/notes/reviews/phase-1-r1-retry/diff.patch` | `75d04b8a671b462b9d56bdfe478b6d085265948f9f7bdf7a3ccd835c7f680b7d` |
| `.devtools/coders_tool.settings.json` | `5e647ee7ce8d73292f37dc6added5af02511f209ec94af7e6530c4925cc923fa` |
| `.devtools/components/COMPONENTS.md` | `5d8e9605625bc51d754779cc02b5c682ef08929f9047d59c3966c2020bc1ef78` |
| `.devtools/components/graph.md` | `cd0a8e33e7fcb123f640be9281c962d56186edc03c9bc6cbb7a67327875684c8` |
| `.devtools/components/modules/_root.md` | `cd2a49c0d7fc50fdbb4f1d2fb67ca01bcaa5bc87ef395db8d0aead14d9b975b6` |
| `.devtools/components/modules/skills.md` | `7821e3d9405ffd92079c327e0a692d08a0037e08f27bdba7c02f1b9fe545511b` |
| `.planning/milestones/agent-quality/README.md` | `f0c65f8efc072ac07361858be7a762fe02cd99a3eebe25f272ffe6b12cfd0179` |
| `.planning/milestones/agent-quality/notes/phase-1-gate.md` | `e16183ba81846392a9c7a678d932946b937d0f41574c6ff09099d3c4227fbdf8` |
| `.planning/milestones/agent-quality/notes/phase-1-spec.md` | `36c93a9f5a31cef6c830b8d81caafc0d5caf180cddd5805cf3a4ec64b36c2eab` |
| `AGENTS.md` | `228f55050da4d6aa2825633f0130dfa59d8d7d88d48356f0b5ea029131630a6b` |
| `README.md` | `fdd42fc64152783053f723fb59e378da0ab364bd7f092898d916586929f55a8f` |
| `devtools/PLUGIN_VERSION` | `fecf23c4b3c2c29381d4c14cacb998939eb53f5791b99ab7e4e0bc7972c44524` |
| `devtools/build_plugins.py` | `cb2189e5b923f86b13c2199ab84f964145b935cc2bb8e035908082fe30273a39` |
| `docs/coders.html` | `33aa0465c4d92efc616882e4527072b5cbcf7d977925c5228add7fa9d93bef9b` |
| `docs/index.html` | `7fa394862dac84500acac3bdef17aefe80d6274d15dc2e548826cf91b84e5b9c` |
| `docs/milestone.html` | `39531f61ee22a8f12f649838ce06b50f37bfa4eb6ce7f13c47476aa6f5856886` |
| `docs/phase.html` | `d513ab4c8b4aaf51afc9782dfd3fd7ac15e2974e5620e440c3b4870c41148244` |
| `examples/milestone-project.devtools.toml` | `cb8fe6dcfc1fa6c61ac88a79b5d0cef1b7c7b9fd2984f3a7460219e7724a0dbf` |
| `examples/phase-project.devtools.toml` | `7e321fa0fa890fa862c2929809093e26b7957043267d0cbc75bf5aa0219c65e7` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `239dad9b9aa62c1d690e55227fd76d5108cd353feee7063d0ac7674be7d16d9d` |
| `plugins/dvt-milestone/skills/coders/SKILL.md` | `80aeecc60356bfb72e6668cbf5edd5bfe25f91db8cb60fa8293d71b63901620f` |
| `plugins/dvt-milestone/skills/coders/scripts/coders_tool.py` | `22d1f5b4c826e31c3335fef85700ca5ac349ff9fbb988949346775fdeb271952` |
| `plugins/dvt-milestone/skills/process-phase/SKILL.md` | `e2b1e535182cd8718620d0d9216a3d7a63e7e6c782a6850a6c82225fe844fd50` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `d644144ec869c26f063279fac62d3a04230add0f8b1c6bed5182d93d56beed4e` |
| `plugins/dvt-phase/skills/coders/SKILL.md` | `1d5fe83298e3de9850f3570dadc3b3704286ed759b8502e7f80b24f30d68683f` |
| `plugins/dvt-phase/skills/coders/scripts/coders_tool.py` | `22d1f5b4c826e31c3335fef85700ca5ac349ff9fbb988949346775fdeb271952` |
| `plugins/dvt-phase/skills/process-phase/SKILL.md` | `a48adc18b87d5ee4fbf09726e5d1ace7a8db1dc5dee26d2d80dcd104b4c75cd4` |
| `plugins/dvt-phase/skills/process-phase/references/close.md` | `070ede33449e235a9fccaef33676f953d6581034eb19e9c05f58007e6e161f18` |
| `plugins/dvt-phase/skills/process-phase/references/implement.md` | `335e3ff566638995c572c61f977fd95b5116b84cfeb96e746598dbc7ad5941f6` |
| `plugins/dvt-phase/skills/process-phase/references/specify.md` | `832d2bb12668e5c1c430d2b8683998d89906e552f521d41e7b488039ebb8cafd` |
| `skills/coders/SKILL.md` | `8334480c86ef5c5495b08a8c5be4a6217f6d39b7afec06b5be8b555a0060734c` |
| `skills/coders/scripts/coders_tool.py` | `22d1f5b4c826e31c3335fef85700ca5ac349ff9fbb988949346775fdeb271952` |
| `skills/milestone/process-phase/SKILL.md` | `345a0174708157bad866c8e58c93be316422b217e3d055150c40677f9b83fb53` |
| `skills/phase/process-phase/SKILL.md` | `4f22446998275d27ae99b3b2b0dbf5311026fe54b4f98f6d405265f20933def1` |
| `skills/phase/process-phase/references/close.md` | `6d39ab3bd411f40a6c88d5ac63530d3d3944585f15770de6c7a3484dfd1256f5` |
| `skills/phase/process-phase/references/implement.md` | `f80da59850203df7d5a2328f630ba3808d3d6d8271db908453a821f8e1a7d993` |
| `skills/phase/process-phase/references/specify.md` | `d4cc331d60c27631a42783764a77ce52ef096f56361211cae566f8d5c4485016` |
| `tests/coders_corpus/README.md` | `c16e67a7c72011fe52bd8d49f6a8578c91e9b01c1a1bce98cc34bcfd442dc3be` |
| `tests/coders_corpus/expected.json` | `cea751218653394fe43d840d22bdb75c75a48cdbdd6c7ac7d189a1e54541aeed` |
| `tests/test_coders.py` | `466ecb54c8e5e1cdc93f658f40bcb7af97e59b0af633cc33d8c77479f65e0121` |
| `tests/test_plugins.py` | `ff4f1425b3bda9e6789d2fe19e48936f7ecbf5055ecc2b65d6dbb149bdc113b8` |
| `.planning/milestones/agent-quality/notes/reviews/phase-1-r1/BRIEF.md` | `765aec12c74539b1a90d44a1d03219f73ca1826bc00580fb523ed6556df58e6d` |
| `.planning/milestones/agent-quality/notes/reviews/phase-1-r1/FINDINGS.md` | `437956488775f121871775a24faec11853c18ed44b418c1a36fc4b1e465ebd29` |
| `.planning/milestones/agent-quality/notes/reviews/phase-1-r1/brief.json` | `04f5b429851e44b209aaeaa0b16e1a20076594a7bedb7ec4dcf680a485e48ca1` |
| `.planning/milestones/agent-quality/notes/reviews/phase-1-r1/diff.patch` | `75d04b8a671b462b9d56bdfe478b6d085265948f9f7bdf7a3ccd835c7f680b7d` |
| `.planning/milestones/agent-quality/notes/reviews/phase-1-r1/review.md` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/agent-quality/notes/reviews/phase-1-r1/run.json` | `1bd39e59bc26cf9ad25d99921ee9443ac3d069e03221fc07c9e894a14fa2a5f6` |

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
