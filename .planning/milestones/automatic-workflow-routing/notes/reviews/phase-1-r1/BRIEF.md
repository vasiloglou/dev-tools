# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

What concrete implementation or evidence issues should the owner address before closing phase 1? Assess repository setup, cross-delivery settings and authority, compatibility and isolation, and interpret the observed live results. Reproduce material findings against this checkout and provide commands or file and line evidence for each.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The offline corpus and focused regression suite exited 0 with 272 tests passing. The live grader exited 1 with six unmet checks. The approved completion criteria and verified capture remain open.

## The change under review

The work from `841a71eaa2a54500efa28a6b731703ee463710c3` to the working tree at `841a71eaa2a5` with uncommitted changes. Its diff is `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/diff.patch`.
- new: .devtools/components/decisions/ac9efae5e82b44eea4d4db66bb001796.json (not tracked yet, so not in the diff: read it whole)
- new: .devtools/components/receipts/6395d3018a3f4564b91ccdc27467ed8d.json (not tracked yet, so not in the diff: read it whole)
- new: .devtools/components/receipts/7ac3f3ca13da4c2a9f050a26b54f5403.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/implementation-snapshot.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/live-observations.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/offline-observations.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/phase-1-spec.md (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtm/skills/process-phase/references/routing-planning-root.md (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtm/skills/workflow-routing/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtm/skills/workflow-routing/scripts/setup.py (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/process-phase/agents/openai.yaml (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/route-roadmap-phase/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/route-roadmap-phase/agents/openai.yaml (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/workflow-routing/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/workflow-routing/scripts/setup.py (not tracked yet, so not in the diff: read it whole)
- new: skills/milestone/process-phase/references/routing-planning-root.md (not tracked yet, so not in the diff: read it whole)
- new: skills/phase/process-phase/agents/openai.yaml (not tracked yet, so not in the diff: read it whole)
- new: skills/route-roadmap-phase/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: skills/route-roadmap-phase/agents/openai.yaml (not tracked yet, so not in the diff: read it whole)
- new: skills/workflow-routing/SKILL.md (not tracked yet, so not in the diff: read it whole)
- new: skills/workflow-routing/scripts/setup.py (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/README.md (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/cases.md (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/expected.json (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/live-phase-1.json (not tracked yet, so not in the diff: read it whole)
- new: tests/fixtures/workflow_routing_setup/trace-feasibility.json (not tracked yet, so not in the diff: read it whole)
- new: tests/test_workflow_routing_setup.py (not tracked yet, so not in the diff: read it whole)
- new: tests/workflow_routing/grade_traces.py (not tracked yet, so not in the diff: read it whole)
- new: tests/workflow_routing/run_live.py (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r1/diff.patch` | `5c381bf19be5774fe239a3764524c0337a92e9dbdef696248233a7950a81b4e0` |
| `.devtools/components/COMPONENTS.md` | `649a8161e743058b08dc1a7d0593bc8208224f8d82ca0742156f24a8aa48673f` |
| `.devtools/components/graph.md` | `431c4b4e98c136893ca04d7e94ab94d3d1463fa24b5330adeff98d19d3874d73` |
| `.devtools/components/modules/_root.md` | `c782a4a6954276b1b7165cd1a064dbc07c86c2e113f8573e62c00d534f68e014` |
| `.devtools/components/modules/skills.md` | `39f107b375ae8f6a54af1f82b4b273197a4b6f268b5a2a2c00829c5a3132b3d2` |
| `README.md` | `e592df4dfe42c12c2ba29111633d46e8438e3f97c284937b40afcc0e064870eb` |
| `devtools/PLUGIN_VERSION` | `720aa68359d750ba637778195ff6ae1c40d8d4b7e7600b33d11d9bbb1b8d2134` |
| `devtools/build_plugins.py` | `b5e85e17432d7f600294525da543fe99513aa81c920bb70f675b358638c75525` |
| `docs/adopt.html` | `47988285b1daed2b3c095e9273bc0eead21ef070d1b016bcd1357e00458c761e` |
| `examples/milestone-project.devtools.toml` | `96eed14b1af4f73733c9a9ac9590ee14bae23ff99c09f9a52fcaf8c58fce64d6` |
| `examples/phase-project.devtools.toml` | `88051dbe5ea0ebfec1dabcc47dab83a4e72667c7b545d76e8eb3552bac5d9d78` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `dc4587e41f86e99f42cb3972c8707066ccd6b62270d09cbc04981cf7fb40b68e` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `ca22b355333615c24cb0aba146aae3a9295b734c3740500adab5605f1909c3ea` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `b5d3395c6be86438deaece062849ed1c68ec03ccc533e29da684f7ea76f2ef39` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `ca22b355333615c24cb0aba146aae3a9295b734c3740500adab5605f1909c3ea` |
| `plugins/dvtp/skills/process-phase/scripts/codex_gate.py` | `b395000778edd894e3a7f194d0fa8f401ab050b02cd622070c26c6068a88ebdb` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `13ce39bdf297ec1e9495a95b9918f9a1931d9ea32fe9a6d7fdb4cbe6c475165c` |
| `skills/phase/process-phase/scripts/codex_gate.py` | `b395000778edd894e3a7f194d0fa8f401ab050b02cd622070c26c6068a88ebdb` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `13ce39bdf297ec1e9495a95b9918f9a1931d9ea32fe9a6d7fdb4cbe6c475165c` |
| `.devtools/components/decisions/ac9efae5e82b44eea4d4db66bb001796.json` | `cae194b90ad180e79fd9aeda00b8e05998df2c07cdf5bb0407b234cc27f5c15b` |
| `.devtools/components/receipts/6395d3018a3f4564b91ccdc27467ed8d.json` | `1af12c6e1ae09a14dd278320f0fe6ae0843f95741302630e4d703a1d8e0d2d95` |
| `.devtools/components/receipts/7ac3f3ca13da4c2a9f050a26b54f5403.json` | `03a216d99d0afc787774797963cca3d3a000f3359408caddd35d92aed34823cd` |
| `.planning/milestones/automatic-workflow-routing/notes/implementation-snapshot.json` | `545eb8a28c64bf2da6ae64e6436b6b9b689cfebe8ae709acee21f6595c42d09b` |
| `.planning/milestones/automatic-workflow-routing/notes/live-observations.md` | `2457d8ef4275bc982d6350e7533720a77c83a874c63ad990e9814d9c3c815efd` |
| `.planning/milestones/automatic-workflow-routing/notes/offline-observations.md` | `6933f84bc4a2bab4119434a89896f1a8cd983e62c0e965098f480f536bfaee70` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-1-spec.md` | `00be6ef27d22cdc05f6ca9e9068d98fa769614bf42d724e687c1bd316cfe7429` |
| `plugins/dvtm/skills/process-phase/references/routing-planning-root.md` | `375ae9aa7332311a94cec997f3602832c1ba355167b856f840d773e1c0897194` |
| `plugins/dvtm/skills/workflow-routing/SKILL.md` | `9e28de3b91b6120f84fd13c537bb36be16b0b5a1b13d6847dc1df82d99633049` |
| `plugins/dvtm/skills/workflow-routing/scripts/setup.py` | `a2d9cd638461a130bc46c66ae1abb36746f103614e7f258a637043b8a0c0c39f` |
| `plugins/dvtp/skills/process-phase/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `plugins/dvtp/skills/route-roadmap-phase/SKILL.md` | `1960aa3ae72a1a684f9b47f54c87b0106d6818b6d961d2961a467c8d7c94979e` |
| `plugins/dvtp/skills/route-roadmap-phase/agents/openai.yaml` | `8619a54e8c098122a7f3881394f84ca89b684366e848233a29ad18b6ec363935` |
| `plugins/dvtp/skills/workflow-routing/SKILL.md` | `0478a05d56cfa300f9bedbe4979ba0e9be187d0a5cbabb88261f8641b2cb49b7` |
| `plugins/dvtp/skills/workflow-routing/scripts/setup.py` | `a2d9cd638461a130bc46c66ae1abb36746f103614e7f258a637043b8a0c0c39f` |
| `skills/milestone/process-phase/references/routing-planning-root.md` | `5d0ca53e0408c61d1cceaaa34cfe704acca77d8e1481ab965d26f6b32e251234` |
| `skills/phase/process-phase/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `skills/route-roadmap-phase/SKILL.md` | `0faf6c59a3ea2951bd9d665b2360bd676e2bd533b68fcd2e848ca6cb58cd17dc` |
| `skills/route-roadmap-phase/agents/openai.yaml` | `8619a54e8c098122a7f3881394f84ca89b684366e848233a29ad18b6ec363935` |
| `skills/workflow-routing/SKILL.md` | `67b7214d63d9956086606c08c6f1f1e7f7dcb3cfe1e1dd67815c55a9177578e5` |
| `skills/workflow-routing/scripts/setup.py` | `a2d9cd638461a130bc46c66ae1abb36746f103614e7f258a637043b8a0c0c39f` |
| `tests/fixtures/workflow_routing_setup/README.md` | `ed3ac127b549416e1034894f2f39770f92ed2849868b13b74b1b465b039281f9` |
| `tests/fixtures/workflow_routing_setup/cases.md` | `fe95edf33c808df09f551ee6d14f565451d49af04af653af1badcf0452f67967` |
| `tests/fixtures/workflow_routing_setup/expected.json` | `e9caaa82f9bdb2d0d09842a0db3070b286de65082cf9e850a328aacc665f61c3` |
| `tests/fixtures/workflow_routing_setup/live-phase-1.json` | `089a9197ff3c9d6a7ea65ca71519a4e0bf0840bc10085416ea335af4c5fb4215` |
| `tests/fixtures/workflow_routing_setup/trace-feasibility.json` | `616c3819500f4c69bd61fafd77bb60ad4ba1db6573985ad22058595ade049634` |
| `tests/test_workflow_routing_setup.py` | `ee2592bb8c3584c58f3a915d3d8492d19b4b0c96a87f1d2eb69476aa189ad702` |
| `tests/workflow_routing/grade_traces.py` | `31e46c4a375017586173fdca20f3051d88b1158e383c15bb944e37639d97afc4` |
| `tests/workflow_routing/run_live.py` | `22272de6735f8c5d67787e1bda78bc9e955ac03fcad50c9abc6e62628f4e80ac` |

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
