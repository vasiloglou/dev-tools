# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute phase 1 C1-C2 and O5 from the attached spec and full product diff against e8223ecc. Check both canonical installations, both client routes, approval and resume, the pinned upgrade, command/result binding, dependency chains, negative controls, guidance, pins and alias preservation. The first check used a seeded checkpoint. The increment also starts a fresh current-format unit. Native progress is optional. Do not assume the sync-only protocol or a test command can prove the owner's judgment. Identify any legal case contradicting the contract, cite source line(s) and distinguish blocking incorrect behavior, hardening and completeness. State what holds and limits. A clear result is allowed. Scope ends at milestone admission and retention of ordinary verification. Roadmap changes, new plan review limits, premise validation and cost reporting are later phases. Read only. Do not invoke external tools or other reviewers. Report each finding with a distinct F-number and concrete counterexample. Do not access .codex, credentials or personal files.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. New native plans bind a nonempty ordered required core and exact focused command. An addition needs a replayable terminal core proof under the approved example, including on direct entry and resume.
- C2. A bad listing keeps filtering blocked. A verified listing admits it without a new planning cycle. Core success alone cannot close outstanding required work. A historical pin admits only unchanged unmarked pairs at an ancestor, retaining original checks and evidence.
- C3. Both plugins preserve their invocation permissions, aliases and current routing. Installed probes detect a one-sided failure to require proof. Instructions defer new detailed specs until the plan gate and describe recovery on a miss.

## The change under review

The work from `e8223eccae57e1e883085b511da0bc1b7290aedc` to the working tree at `3bf218ec0688`. Its diff is `.planning/milestones/mvp-first-planning/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/mvp-first-planning/notes/reviews/phase-1-r1/diff.patch` | `782fdfe6cdf2096d09e72ad739de5d8440a601a581a4f1f578c926e5090442db` |
| `.devtools/components/COMPONENTS.md` | `bf0fda6acf23143623961e2eb6e949ab4b1bacd53500423d37df28949e5d3212` |
| `.devtools/components/modules/_root.md` | `a75ccef5a05503503bcac76734b5e0c6df7d99f36f9c9e75ab49c738a635719e` |
| `.devtools/components/modules/skills.md` | `323bfe3a3a812ef929d9fbc102dc865809c343bbf6244d60198ee0f6eb7db237` |
| `.planning/milestones/mvp-first-planning/notes/phase-1/findings.md` | `75f833015f602fca089a140079b2935514f4d665e082b21da6d3ae36b7338497` |
| `.planning/milestones/mvp-first-planning/notes/phase-1/first-result.md` | `b731fa8115f30b94f010cde922cb3e1e2ad904a57d497d8175a3833a98e6d613` |
| `.planning/milestones/mvp-first-planning/notes/phase-1/first-result.patch` | `2117484402cf23fafa3576528f23ff61b48ab6dd8cb484c5f6671a477b5cb00a` |
| `.planning/milestones/mvp-first-planning/notes/phase-1/p1-answers.diff` | `f157820d3836d33476bbb99c598fb694f9ec0afd9a72860b6e6db356ade8899f` |
| `.planning/milestones/mvp-first-planning/notes/phase-1/red.md` | `fec377e3967fdadc24991574346a9097bd503d403a8540143875bac3b1d7e17e` |
| `devtools/PLUGIN_VERSION` | `83d303e6b26d4650921ff1388729c76bb1397419877ffcf30cb403e2a5501421` |
| `devtools/ci_local.sh` | `ad3f7f2f3e115fd257f6eac69e0267fb017a54f3c2bc85e52a07efdccc40480e` |
| `devtools/plugin_parity.py` | `bc25047dda9bb72c643ea4ac385e778ae2f5cbd2a86876d15db46f4824993d48` |
| `devtools/release_plugins.py` | `2ebf2012f6c04ef83dcf63af5b5e14aca94d22e68f003330cb07ac3972215966` |
| `docs/milestone.html` | `c316f33a4e1eed537521f74fbee35abf55e7d40359d5aba33ee6ff4d77025aaf` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `4e8a37bbc2fd85777e8646e8b0ab8aa37268e5650f72f599c1d468ef9187a3d3` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `e7e448fa68ddb8d99272fa2a6c8f9baa886a4aefc2e33e61e30f9e9750c3642f` |
| `plugins/dvtm/skills/process-milestone-phase/references/milestone-record-format.md` | `ce8e9344606d79e7abd0854dd46cbda9a98b10514fc5c7d1755cd82ed3598881` |
| `plugins/dvtm/skills/process-milestone/SKILL.md` | `f3e833d625db05a3ae38e450ccfdf2f0dadb390ceb7867b20200cfb38c57f06a` |
| `plugins/dvtm/skills/process-phase/references/milestone-record-format.md` | `ce8e9344606d79e7abd0854dd46cbda9a98b10514fc5c7d1755cd82ed3598881` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `e042b12db47c15ada1dbe65181109e7093512bef6432c640734c5f27d672bf41` |
| `plugins/dvtm/skills/process-phase/scripts/phase_verification.py` | `39d87312fca34d378af33bf68f74299a9d6827b3ba7b208461a16b5ad818921d` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `e042b12db47c15ada1dbe65181109e7093512bef6432c640734c5f27d672bf41` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_verification.py` | `39d87312fca34d378af33bf68f74299a9d6827b3ba7b208461a16b5ad818921d` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `f5ffe8180bc7aef4d749e1e1084d951f8d69da351eb87fcd9d5ca8e2e0ffca8e` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `668475d9b7a14394c63b087b0095f1b432d536008f47d68e6933704455549c14` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `0ea4b35a41cd6f774eebde18c7dcb7486efec67f606ac343c391638d19c248f1` |
| `plugins/dvtp/skills/process-milestone-phase/references/milestone-record-format.md` | `ce8e9344606d79e7abd0854dd46cbda9a98b10514fc5c7d1755cd82ed3598881` |
| `plugins/dvtp/skills/process-milestone/SKILL.md` | `8a9e4477c7d60bb4016e0af5f410641a65774fcc94692688f14efd7344c42b1a` |
| `plugins/dvtp/skills/process-phase/references/milestone-record-format.md` | `ce8e9344606d79e7abd0854dd46cbda9a98b10514fc5c7d1755cd82ed3598881` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `e042b12db47c15ada1dbe65181109e7093512bef6432c640734c5f27d672bf41` |
| `plugins/dvtp/skills/process-phase/scripts/phase_verification.py` | `39d87312fca34d378af33bf68f74299a9d6827b3ba7b208461a16b5ad818921d` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `e042b12db47c15ada1dbe65181109e7093512bef6432c640734c5f27d672bf41` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_verification.py` | `39d87312fca34d378af33bf68f74299a9d6827b3ba7b208461a16b5ad818921d` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `093bfaf48b2e4c2308a1e99820de8d2817dccb1b6885c4340e390becd94206ac` |
| `skills/milestone/process-milestone/SKILL.md` | `4dd7072bb28d6a1da8099cbaa493e57738f551d276df2a09824f4be1dca38194` |
| `skills/milestone/process-phase/SKILL.md` | `ccb0effec17e9030b15c16f12f60fe0cb496b33a964fbb7521eb688135f52386` |
| `skills/milestone/process-phase/references/milestone-record-format.md` | `1beb24f6b2b8b8a5cbb342b53ad263566f2c1ea27784a897acbd15bbeebbe93f` |
| `skills/milestone/start-milestone/SKILL.md` | `b6dd108668ce51ea879a9601c4f1743c58fe2de7f1209179b8694b71330c4afd` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `e042b12db47c15ada1dbe65181109e7093512bef6432c640734c5f27d672bf41` |
| `skills/phase/process-phase/scripts/phase_verification.py` | `39d87312fca34d378af33bf68f74299a9d6827b3ba7b208461a16b5ad818921d` |
| `tests/fixtures/plugin-parity/cells.json` | `0829046c2ac825a644ff9d7e7c062523ca407ea64506d6d4d28ca6a8a566ba76` |
| `tests/test_plugin_parity.py` | `e977b1a4ad4788b50c0506f3ef109f7f2fd13549780a1457a7eae73b752171d9` |
| `tests/test_plugins.py` | `d9068f8090566c9132a873492844b64f95c9397c24b6193058175b166bb8126a` |
| `tests/test_tools.py` | `8df92c9a99b6a2e42bf3aec0e3c85ab733c8a2d263db913910c74954dbfea6e6` |
| `.planning/milestones/mvp-first-planning/notes/phase-1-spec.md` | `5a3d927be35cd661fb888c22f7d73d5c2d5d9d7540998e505d495b7663c36725` |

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
