# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Adversarial phase 4 diff review C6, plus C3 gap regression. Prioritize demonstrated premise matching and stale evidence failures under supported inputs. Test against the spec and corpus. Separate optional extensions. Mention coverage limits. Focus on shared sources. Keep under 400 words. Read only. Do not invoke external tools or other reviewers. Report each finding with a distinct F-number and concrete counterexample. Do not access .codex, credentials or personal files.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A dependent assumption or missing measurement is refused before spec approval or roadmap test lock. An independent decision and a matching observation proceed. Reader launches no command from a declaration.
- C2. Approval replay and roadmap relock bind exact observations. A changed first prototype remains refused at gap entry when acceptance or integration survives.

## The change under review

The work from `837d813b9c088775538c9718e2c13ab1098380fb` to the working tree at `3562dab7daae`. Its diff is `.planning/milestones/mvp-first-planning/notes/reviews/phase-4-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/mvp-first-planning/notes/reviews/phase-4-r1/diff.patch` | `9549d2efcc02a4bae3f59ac992416a2db0e2d206d526d014144eeb9a2e418309` |
| `.planning/milestones/mvp-first-planning/notes/phase-4-spec.md` | `1c1b270f502e5d4ee9b38359813ae16062f7650d7f92bc52624c352da9cbbfc2` |
| `skills/milestone/process-phase/SKILL.md` | `51a6688765c06fd1923f259f42f6fdc895f5a7d524cab6a4e06f2819f4f64230` |
| `skills/milestone/process-phase/references/spec-note-contract.md` | `880d1ad30a635d01f80de0e317e1a305c7356032714f0e7334f77da6fb99bba5` |
| `skills/milestone/process-phase/references/verification-selection.md` | `ae9be1e50073d1eee5c04df84b3afda8063866adca02bfb6539d12adb04160c5` |
| `skills/phase/phase-tests/SKILL.md` | `e96707ccbcc24c6a805a6bf8e1a5584dd52995e4984ff97f3c533192de400c80` |
| `skills/phase/phase-tests/references/checklist.md` | `9ac1e1bc8960bca8a30a875b5a3cccd29966cd04d03380c254cad77bf1f84a7e` |
| `skills/phase/process-phase/SKILL.md` | `de079bad0c161a54dccb201c64aae134364ab210ed9092000d27375e5aa298dc` |
| `skills/phase/process-phase/references/artifact-formats.md` | `1bff634c937a88c1b9628808884f639f90f19e3fd7824798b6dc4dadf7fd0c6e` |
| `skills/phase/process-phase/references/discuss.md` | `bd05ac84653358bd48b4baf425bfd244b221d6a01091c78929bb24c7be7425c3` |
| `skills/phase/process-phase/references/plan.md` | `3b307f6d35a0b19cfd195cea5d75846534ba74b76b20ed0e6ca88e1beadfc37b` |
| `skills/phase/process-phase/references/specify.md` | `de273176cf4b57ed0e114c94f0fafb5b16b135de054f6f46c42cbfc868c886ed` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `314f78da1bf8f3cc6b2934fb9e85aa2c752e63f672a5c3654e23049a2189a9d5` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `8cbb3bec01090caf9742b651abba8630b8e4daa87c180b3da7e58ee4903d699b` |
| `skills/phase/process-phase/templates/CONTEXT.md` | `889776620fbfa71ef672f8b3423112e595c7807f0c01544d5eed7e72f4aacb60` |
| `skills/phase/process-phase/templates/PROVE.md` | `822a00d5ca600d0556706a00d35a4d839696edbab649fcbf0e1e95eada3d8aba` |
| `skills/phase/process-phase/templates/TESTS.md` | `7109df58946759e73b4fe7ec2f8e8b1de7162217780ca33d4413ee1efa56b4d8` |
| `devtools/PLUGIN_VERSION` | `3fa69719d0146f620eac46461ac7f66c9113fcab8daf858dc7ac4a6dcc5f599d` |
| `devtools/ci_local.sh` | `3191b8bf53273e90a48d1faaefb5dce277682e1b181f576ab845d2bb8eb86c99` |
| `devtools/plugin_parity.py` | `a50d191c86bf25def092ca40d1315d74db48c543784c71a0d44ba531bf8169f8` |
| `devtools/release_plugins.py` | `46064c5b8bc06eec77242dba78df88b91c0a0282c7b6454eb60678a61b7cfd58` |
| `tests/fixtures/plugin-parity/cells.json` | `e804c0a1a0d4496a907824c723eaf8f07595113d3585972defa7cd541e97e451` |
| `tests/test_plugin_parity.py` | `77f7a23de89e36cb6aac1d7fd3d856ea197da94e28e382ec1f8ff04f81cb6890` |
| `tests/test_plugins.py` | `4715f62bd2a841e8c0376af35fab0b3f4c5031d1f39e3ab5a79ae2ad0188e12a` |
| `tests/test_tools.py` | `f77e334c716646100e9eea43ec3837f208dcc2c82a75e0e4f8eb32f5be66ee3d` |
| `docs/milestone.html` | `5ef4de72a47539cfe713ad3865e7f65eae6e4aa229c09699d5878bf34d55d491` |
| `docs/phase.html` | `7755b53769da69f527bda7e647791b7f9119c0b479115f92034829e481f3589d` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `4cf9d13308b2bb76e6c50e25d475f146275376ff01e3a250ab1638eb137594ee` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `37f4458858a969b7b66cf248e7e2118f4996948de6c98dc753bf3a2f358209e8` |
| `plugins/dvtm/skills/phase-tests/SKILL.md` | `22c15b8ac295e1da9d3d9a312e7f8ca379b303e4276d29e34b56f0ee08e6fc7a` |
| `plugins/dvtm/skills/phase-tests/references/checklist.md` | `6d1f59a7ca7d08b0f5e4f1b5efcdaf12c45565900f540dc22d4af1eb0b13c0db` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `0beb2e0fd98a9b0e109918a8e1d8bbf00de9f0737798e6459d2e47546c64f5a5` |
| `plugins/dvtm/skills/process-milestone-phase/references/spec-note-contract.md` | `50a9c11b470ed03a3dc000c923234672688498717c21ff20284b93c99b0bceb5` |
| `plugins/dvtm/skills/process-milestone-phase/references/verification-selection.md` | `4ac032dbc85759e4c2392f506bd482e476f7d74b91887664bae3e10abc37a043` |
| `plugins/dvtm/skills/process-phase/references/artifact-formats.md` | `26eb5ca658d2f2e2426907d3adfae988d2751684181c7621aabe5c7ca167357a` |
| `plugins/dvtm/skills/process-phase/references/discuss.md` | `b6ef856bff3ff0f019b149f61311d3dacab947a23424783ad88ddaacf852be33` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `9b535a00d21ec242828991fc210f3b973b5c1ab12a45afa4ef7b4fd2887183a3` |
| `plugins/dvtm/skills/process-phase/references/spec-note-contract.md` | `50a9c11b470ed03a3dc000c923234672688498717c21ff20284b93c99b0bceb5` |
| `plugins/dvtm/skills/process-phase/references/specify.md` | `24d7a9904fd4e4aca55fdca7ec7921fcfd7c1f0e69a60fd3d545bccc10f765e6` |
| `plugins/dvtm/skills/process-phase/references/verification-selection.md` | `4ac032dbc85759e4c2392f506bd482e476f7d74b91887664bae3e10abc37a043` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `314f78da1bf8f3cc6b2934fb9e85aa2c752e63f672a5c3654e23049a2189a9d5` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `8cbb3bec01090caf9742b651abba8630b8e4daa87c180b3da7e58ee4903d699b` |
| `plugins/dvtm/skills/process-phase/templates/CONTEXT.md` | `889776620fbfa71ef672f8b3423112e595c7807f0c01544d5eed7e72f4aacb60` |
| `plugins/dvtm/skills/process-phase/templates/PROVE.md` | `822a00d5ca600d0556706a00d35a4d839696edbab649fcbf0e1e95eada3d8aba` |
| `plugins/dvtm/skills/process-phase/templates/TESTS.md` | `7109df58946759e73b4fe7ec2f8e8b1de7162217780ca33d4413ee1efa56b4d8` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `b2124bd71f279265ac28123c8533e4656904dc4bde2ed64b31c03c4993d06f07` |
| `plugins/dvtm/skills/process-roadmap-phase/references/artifact-formats.md` | `26eb5ca658d2f2e2426907d3adfae988d2751684181c7621aabe5c7ca167357a` |
| `plugins/dvtm/skills/process-roadmap-phase/references/discuss.md` | `b6ef856bff3ff0f019b149f61311d3dacab947a23424783ad88ddaacf852be33` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `9b535a00d21ec242828991fc210f3b973b5c1ab12a45afa4ef7b4fd2887183a3` |
| `plugins/dvtm/skills/process-roadmap-phase/references/specify.md` | `24d7a9904fd4e4aca55fdca7ec7921fcfd7c1f0e69a60fd3d545bccc10f765e6` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `314f78da1bf8f3cc6b2934fb9e85aa2c752e63f672a5c3654e23049a2189a9d5` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `8cbb3bec01090caf9742b651abba8630b8e4daa87c180b3da7e58ee4903d699b` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/CONTEXT.md` | `889776620fbfa71ef672f8b3423112e595c7807f0c01544d5eed7e72f4aacb60` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PROVE.md` | `822a00d5ca600d0556706a00d35a4d839696edbab649fcbf0e1e95eada3d8aba` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/TESTS.md` | `7109df58946759e73b4fe7ec2f8e8b1de7162217780ca33d4413ee1efa56b4d8` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `8d0e9d218bc6b7e4ee2d07838c27e66fbdde6151fb0f6ee81963125c26f5eb64` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `37f4458858a969b7b66cf248e7e2118f4996948de6c98dc753bf3a2f358209e8` |
| `plugins/dvtp/skills/phase-tests/SKILL.md` | `e6399b8edf8904910d1400b3fce6fa4b483f419552fc8a636cee818c8770884c` |
| `plugins/dvtp/skills/phase-tests/references/checklist.md` | `ec440ae58b7fa7014f2f5d08a1ee51327676db9903ea8652cc9d79e2c04334d2` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `51589b8eed3655304c2d2c26e5a1384582382833b64e943940108841fbdab40e` |
| `plugins/dvtp/skills/process-milestone-phase/references/spec-note-contract.md` | `50a9c11b470ed03a3dc000c923234672688498717c21ff20284b93c99b0bceb5` |
| `plugins/dvtp/skills/process-milestone-phase/references/verification-selection.md` | `4ac032dbc85759e4c2392f506bd482e476f7d74b91887664bae3e10abc37a043` |
| `plugins/dvtp/skills/process-phase/references/artifact-formats.md` | `26eb5ca658d2f2e2426907d3adfae988d2751684181c7621aabe5c7ca167357a` |
| `plugins/dvtp/skills/process-phase/references/discuss.md` | `b6ef856bff3ff0f019b149f61311d3dacab947a23424783ad88ddaacf852be33` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `272aa8158abc89bf83610de8ef116499f0464e6f5b456b6b0f80ed77c77c334a` |
| `plugins/dvtp/skills/process-phase/references/spec-note-contract.md` | `50a9c11b470ed03a3dc000c923234672688498717c21ff20284b93c99b0bceb5` |
| `plugins/dvtp/skills/process-phase/references/specify.md` | `ec41fa46f93fbb61ed3ba03826e015979ec398aedc3d56566bb5cbb0ecfd90fb` |
| `plugins/dvtp/skills/process-phase/references/verification-selection.md` | `4ac032dbc85759e4c2392f506bd482e476f7d74b91887664bae3e10abc37a043` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `314f78da1bf8f3cc6b2934fb9e85aa2c752e63f672a5c3654e23049a2189a9d5` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `8cbb3bec01090caf9742b651abba8630b8e4daa87c180b3da7e58ee4903d699b` |
| `plugins/dvtp/skills/process-phase/templates/CONTEXT.md` | `889776620fbfa71ef672f8b3423112e595c7807f0c01544d5eed7e72f4aacb60` |
| `plugins/dvtp/skills/process-phase/templates/PROVE.md` | `822a00d5ca600d0556706a00d35a4d839696edbab649fcbf0e1e95eada3d8aba` |
| `plugins/dvtp/skills/process-phase/templates/TESTS.md` | `7109df58946759e73b4fe7ec2f8e8b1de7162217780ca33d4413ee1efa56b4d8` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `b939d6a6f428131df6b9bdfef0a4b6f8a65ec839007275c697330f25dd284fef` |
| `plugins/dvtp/skills/process-roadmap-phase/references/artifact-formats.md` | `26eb5ca658d2f2e2426907d3adfae988d2751684181c7621aabe5c7ca167357a` |
| `plugins/dvtp/skills/process-roadmap-phase/references/discuss.md` | `b6ef856bff3ff0f019b149f61311d3dacab947a23424783ad88ddaacf852be33` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `272aa8158abc89bf83610de8ef116499f0464e6f5b456b6b0f80ed77c77c334a` |
| `plugins/dvtp/skills/process-roadmap-phase/references/specify.md` | `ec41fa46f93fbb61ed3ba03826e015979ec398aedc3d56566bb5cbb0ecfd90fb` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `314f78da1bf8f3cc6b2934fb9e85aa2c752e63f672a5c3654e23049a2189a9d5` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `8cbb3bec01090caf9742b651abba8630b8e4daa87c180b3da7e58ee4903d699b` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/CONTEXT.md` | `889776620fbfa71ef672f8b3423112e595c7807f0c01544d5eed7e72f4aacb60` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PROVE.md` | `822a00d5ca600d0556706a00d35a4d839696edbab649fcbf0e1e95eada3d8aba` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/TESTS.md` | `7109df58946759e73b4fe7ec2f8e8b1de7162217780ca33d4413ee1efa56b4d8` |
| `.devtools/components/COMPONENTS.md` | `b6b6c3fcdc21b75f86cf833e28dcb874c06ac78ddea827cc6333b733e9cb5dbf` |
| `.devtools/components/decisions/2315503638c345ebbe1feff21a89ba54.json` | `e2f4b6b37396a41d664b5ae323e4ed031cce4c1b73a6a11e4505b27522d3e9ff` |
| `.devtools/components/decisions/510b281169d6487ea78c56ed3685eaca.json` | `a01c78376a0d3db950dc330da17207d68671ed6c3c8394f5de6289f3ec5dd221` |
| `.devtools/components/decisions/e273547e36a440fcb67def2c0f71ed0e.json` | `d9000bcb2e13829cc9953858579b9e64a7b8be02b2e8bc85d80b8742f2a6a90d` |
| `.devtools/components/modules/_root.md` | `c5463f31d34317dd53f981b179077d3e06bfb1b820fcde0b7ad2ab2105da5f99` |
| `.devtools/components/modules/skills.md` | `05389eec1b9899472335034aa33acb1a2b6e9c6134f63df6be33fe03ebebb34b` |
| `.devtools/components/receipts/1554002d173540f3a761bee89435e1db.json` | `7e0b7b675ee31f922c76f853105c3ea5e8e04c604ec885c645e670714d2f6089` |
| `.devtools/components/receipts/34e7663ae06a44c5ae72d0757a04ba11.json` | `57a39369210fc7ac49ccf9d87c7ac73336acff11aab110db1fc1fe1a14170bd3` |
| `.devtools/components/receipts/7c8a9ba671a6425ea31814368d9a4a03.json` | `5f6359e95b2cc626067cfd30e740335d67c11befec74061173032c70a4b7f583` |
| `.devtools/components/receipts/81a709508074405b9f5b577bdfd1c8ba.json` | `7f3cc9b248af10f04003373444893b598aeac2c3dd16c230e85d529b441c9217` |
| `.devtools/components/receipts/aa9fd7e1f7aa402a83923fe6c9aeb081.json` | `6877cf9f4ba1033dde13f9147c7d5206a4f4f305317377481c2a07ddc6831419` |
| `.devtools/components/receipts/ebe0c8e407d74d9ba8b203d3a5d577ff.json` | `13c0b2051365ccf1415202241c9626b4c1a599008faa36510f200af6cd1ec13c` |
| `.planning/milestones/mvp-first-planning/notes/phase-4-answers.json` | `827b416212cca9e8e42b56f71de310bd9c1d88847012438db1e0353f92175599` |
| `.planning/milestones/mvp-first-planning/notes/phase-4-corpus/README.md` | `d48ca1567bdf78b439d89f1f7c62117d980f188a3a6e50fe865bfa5e78a559a1` |
| `.planning/milestones/mvp-first-planning/notes/phase-4-gate.md` | `4b55ed40d46752583ca67efc1ac2f049abab8aaddbf239a4e4d74d5bffa3b59d` |
| `.planning/milestones/mvp-first-planning/notes/phase-4/findings.md` | `c743c4b1591dce7f23bcaac0b3b67faaf714339923aa150e04ae7792009a0ca4` |
| `.planning/milestones/mvp-first-planning/notes/phase-4/reach-start.json` | `280b7c5ba2d702d68b98759e68c6b3571944f88e0d7500c3be3ba58dbf2582dc` |
| `.planning/milestones/mvp-first-planning/notes/phase-4/readiness-initial.json` | `e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37` |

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
