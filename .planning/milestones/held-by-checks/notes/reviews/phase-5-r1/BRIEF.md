# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the phase 5 diff against P5.1 through P5.8 and the approved spec. Inspect branch ownership, reachability and merge semantics, per-phase state and activation, trial metadata, GND rules, normal and nested layouts, round log integrity, opt-out compatibility, performance evidence and adopter guidance. Use read-only source inspection and benign cases. Cite file/line and observable consequences for each finding. No launches, external actions or credentials.

## The change under review

The work from `4ccb224` to the working tree at `a4152862db88`. Its diff is `.planning/milestones/held-by-checks/notes/reviews/phase-5-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/held-by-checks/notes/reviews/phase-5-r1/diff.patch` | `240ec1289e862f5ff0dfe270722aad60b10eac8a17331b2a34b4d739ffc833a9` |
| `.devtools/components/COMPONENTS.md` | `c7033c70d329cc84638fb7960e93a18d301d9b5ac6881c04ebae46cb0372fe3e` |
| `.devtools/components/graph.md` | `0de8ddbdc263a68a4dbaac9a75613aa268f4f7bd86d14a22ba32c7b1da5e5abe` |
| `.devtools/components/modules/skills.md` | `eace1fdec1a3a2774ade62763e29745ecfd5bde695c744915ed28a5f1d78ac3f` |
| `.devtools/project.md` | `09e8d27fc644ba3de9ccee2d8b8ba77ebef15b18872a51f453bd72be3ccc0d95` |
| `.github/workflows/gates.yml` | `f814f53a750e7e1fcbe6444a2ef323e9c23d649b516e654fd2782760281b3230` |
| `.planning/milestones/held-by-checks/README.md` | `8912124c724232b66610bc0d6164336a27e58b0107313a2f06c4815e922860aa` |
| `.planning/milestones/held-by-checks/notes/phase-5-corpus/check.py` | `ee98848b1fb611776e4ffd1157bf7dffd0fedc4b8d033d0cabeeafba1c80b4f5` |
| `.planning/milestones/held-by-checks/notes/phase-5-spec-gate.md` | `56fa989bf3e965b9fafcbc88f689209820185fde341195386b964c69e84b1c66` |
| `.planning/milestones/held-by-checks/notes/phase-5-spec.md` | `9175fb3ae860dbad4df3a28698dc6fe5cf37aec5be14f4d7326273a9d21be5fa` |
| `devtools/PLUGIN_VERSION` | `9940d4b5219de8404015bc18af844c88d7e9e9105682a5d47b1d369d027dbd25` |
| `devtools/ci_local.sh` | `d25d5ea745aca16ca8f7b8408f1ca84d3f3e1ea0d6edc503e7addafd1822a8c6` |
| `docs/phase.html` | `78876f88d6fe9fbf6755c35aaa9e415bdb8f22807b615bb4068e5377456024ea` |
| `examples/phase-project.devtools.toml` | `78a7bcca2c2c06a8e8ff1d176b7ebe01e3e90127ac08262c347a3b03f5e97545` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `c3fad0f5b75a0311632721764c76a100918492bf9eca073422cefaf99933e075` |
| `plugins/dvt-milestone/skills/components/references/phase-branch-rules.json` | `865f3fcc94c6dc29457c0d40e8d37550eb302bc695bcc15fe758e6d49274c6f9` |
| `plugins/dvt-milestone/skills/components/scripts/rules_check.py` | `816c7a2401765a847e7958de548d5f576c10dd9fce027681f565137fd187b2b6` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `2a3be9b32078c65a29106691256fa6f3ea634c4271a7a49ba6d6ee64410f0433` |
| `plugins/dvt-phase/skills/components/references/phase-branch-rules.json` | `865f3fcc94c6dc29457c0d40e8d37550eb302bc695bcc15fe758e6d49274c6f9` |
| `plugins/dvt-phase/skills/components/scripts/rules_check.py` | `816c7a2401765a847e7958de548d5f576c10dd9fce027681f565137fd187b2b6` |
| `plugins/dvt-phase/skills/process-phase/references/implement.md` | `97004daf3547f2ca3c2aeda5937506c4c31318cfdc65cf615e34b5a1100bdfcf` |
| `plugins/dvt-phase/skills/process-phase/references/orient.md` | `cd3717d63e97c5fa2f2417f96c57e9ede8a95e779dfb88cbfb698989d2a8ce9d` |
| `plugins/dvt-phase/skills/process-phase/scripts/codex_gate.py` | `8605f3f3b2e9de0831128cba656d2c4088a1170662926d8e8e40b70d6d4b91ec` |
| `plugins/dvt-phase/skills/process-phase/scripts/phase_tool.py` | `deda0b596703fff8d8b4274298440b3711b0275cfb6df55cd2e8d1c5ab198643` |
| `plugins/dvt-phase/skills/process-phase/templates/SUMMARY.md` | `b4b3b0c63b1014d0a1b4787cb9120277a5bb71abe3c785d3f5be2dc18badb6d3` |
| `plugins/dvt-phase/skills/process-phase/templates/planning/STATE.md` | `f9b3b2220f1de1e4c650f518e8ae6908e149e5891e12838503a6a62038bb6f18` |
| `skills/components/references/phase-branch-rules.json` | `865f3fcc94c6dc29457c0d40e8d37550eb302bc695bcc15fe758e6d49274c6f9` |
| `skills/components/scripts/rules_check.py` | `816c7a2401765a847e7958de548d5f576c10dd9fce027681f565137fd187b2b6` |
| `skills/phase/process-phase/references/implement.md` | `b8f94ee8c02c23875c850018d63bdf138d8175d9e04b0ff10d8d988915272ed3` |
| `skills/phase/process-phase/references/orient.md` | `0ae5a614072b69218cfd3c365da7bc05b07349e0e6f70db98ebb479e02695ce5` |
| `skills/phase/process-phase/scripts/codex_gate.py` | `8605f3f3b2e9de0831128cba656d2c4088a1170662926d8e8e40b70d6d4b91ec` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `deda0b596703fff8d8b4274298440b3711b0275cfb6df55cd2e8d1c5ab198643` |
| `skills/phase/process-phase/templates/SUMMARY.md` | `b4b3b0c63b1014d0a1b4787cb9120277a5bb71abe3c785d3f5be2dc18badb6d3` |
| `skills/phase/process-phase/templates/planning/STATE.md` | `f9b3b2220f1de1e4c650f518e8ae6908e149e5891e12838503a6a62038bb6f18` |
| `tests/test_ci_local.py` | `ad07dc8630712940619305cf8954de69e86e780e911ded897a4d9f2db5ffc580` |
| `tests/test_own_index.py` | `b997eed1ae4d0ed612666d63f0cac1f9a0f53dd6dae9daa11c074501de7737ad` |
| `tests/test_phase_branch_rules.py` | `866bd79cf50b0adf41c04f37feb4684752e34cc46f0227e854bcdc6d8e693092` |
| `tests/test_phase_branches.py` | `a7e314c4a3c85fd6902423c8f807c98e6338de5b00f0367eeba8a360bf01af8e` |
| `tests/test_phase_round_checks.py` | `b27dcc828541a6d138b93b538fd12badf9d9a4d8237e6d9c5892facea257726a` |
| `tests/test_tools.py` | `9755e0fad0196487657288b44586a77bd60ef2fc7ca43e28660c1b56a459e0d7` |
| `.planning/milestones/held-by-checks/notes/held-by-checks-plan.md` | `7e1a2de5d1af2487d3e133b5904e09718c62c0eda0f7159064a18ce594c97723` |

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
