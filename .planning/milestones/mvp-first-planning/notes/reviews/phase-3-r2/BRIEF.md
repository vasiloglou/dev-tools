# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Final focused repair review of phase-3-r1 F1-F5 only. Check changes and adjacent behavior for concrete regressions. Roadmap IDs remain REQ-[A-Z]+-digits with inline or one-dash-per-line lists. One finding per actual defect. Keep under 350 words. Read only. Do not invoke external tools or other reviewers. Report each finding with a distinct F-number and concrete counterexample. Do not access .codex, credentials or personal files.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Spaced dashes, repeated references and requirement blank lines work while duplicates and unsupported IDs are rejected.
- C2. Roadmap rulings and synced project settings are bound to Git. Informal Full plan reviews retain the live check.

## The change under review

The work from `f2a50811` to the working tree at `64d0334d4d28`. Its diff is `.planning/milestones/mvp-first-planning/notes/reviews/phase-3-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/mvp-first-planning/notes/reviews/phase-3-r2/diff.patch` | `608657b1c0491776ec45f77e24f7a1d2e24bb00a67cf95369b6756fc950bd5af` |
| `skills/milestone/process-phase/references/review-convergence.md` | `685823feb0efec76fcb7ff432ceb0e861f5c4a320dae6049c1a764b4d58d9840` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `88196d92e5a5be62c71cea2e0725cf5904907d8f4edf4a2a61e11a338d5a4972` |
| `skills/phase/process-phase/references/plan.md` | `7e2ea52a5ccd3664f10fdb89b9215dbc19539c9777a8004c4fc19fc2d6f2388e` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `29876915ef4de17440e1d0bf230788a69f258cd8f32d1218fa8dec97b8f015ac` |
| `devtools/ci_local.sh` | `bd4c37bb7943910c40af0364deb260e313a6d8312d233234e51d4571c376bb69` |
| `devtools/plugin_parity.py` | `f7ecb3735292e2e8c903097240a592f61d03d46c3331e6802edda407e24d11b6` |
| `devtools/release_plugins.py` | `a5ffc217151778b6a1b88f12080e310ed54021d86286e3bf1b2ad93c025886f8` |
| `tests/fixtures/plugin-parity/cells.json` | `e1e3679e3afc9a4a4312423b537a7c5809367e9642dee69da2adfa0f3b7388e4` |
| `tests/test_review_tool.py` | `51ccb6f30a8d7fb504306c2be4ee7521a9baef3a492e4e6b291458b8d876c7f4` |
| `tests/test_tools.py` | `79b7472232a6439449e461f04e86148ae7a66def23b53d585c72a2ecec233740` |
| `docs/milestone.html` | `4e758c18a30145c217c889e9dec266e02c967b44b1153132f0ca9a065811dc3c` |
| `docs/phase.html` | `2493008378a2bfe5e22f85b350781b57e0d78b68913389ed8c71c9d1071c5ad5` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `ac6f151c88e7ccbd4873d506bc14e3374e26b932c4ab9936820c298e5ce39168` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-convergence.md` | `685823feb0efec76fcb7ff432ceb0e861f5c4a320dae6049c1a764b4d58d9840` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py` | `88196d92e5a5be62c71cea2e0725cf5904907d8f4edf4a2a61e11a338d5a4972` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `2616a9f2fa62b72a60038fc46fd7b96d9c02ff916fb09a41ef1764dcbb7b0c10` |
| `plugins/dvtm/skills/process-phase/references/review-convergence.md` | `685823feb0efec76fcb7ff432ceb0e861f5c4a320dae6049c1a764b4d58d9840` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `29876915ef4de17440e1d0bf230788a69f258cd8f32d1218fa8dec97b8f015ac` |
| `plugins/dvtm/skills/process-phase/scripts/review_tool.py` | `88196d92e5a5be62c71cea2e0725cf5904907d8f4edf4a2a61e11a338d5a4972` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `2616a9f2fa62b72a60038fc46fd7b96d9c02ff916fb09a41ef1764dcbb7b0c10` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `29876915ef4de17440e1d0bf230788a69f258cd8f32d1218fa8dec97b8f015ac` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `ac6f151c88e7ccbd4873d506bc14e3374e26b932c4ab9936820c298e5ce39168` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-convergence.md` | `685823feb0efec76fcb7ff432ceb0e861f5c4a320dae6049c1a764b4d58d9840` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py` | `88196d92e5a5be62c71cea2e0725cf5904907d8f4edf4a2a61e11a338d5a4972` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `3b1a049e5647ff00cd03eb2e7e1e85ec9704c97f6a01ae0695b4b7a9c7925d16` |
| `plugins/dvtp/skills/process-phase/references/review-convergence.md` | `685823feb0efec76fcb7ff432ceb0e861f5c4a320dae6049c1a764b4d58d9840` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `29876915ef4de17440e1d0bf230788a69f258cd8f32d1218fa8dec97b8f015ac` |
| `plugins/dvtp/skills/process-phase/scripts/review_tool.py` | `88196d92e5a5be62c71cea2e0725cf5904907d8f4edf4a2a61e11a338d5a4972` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `3b1a049e5647ff00cd03eb2e7e1e85ec9704c97f6a01ae0695b4b7a9c7925d16` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `29876915ef4de17440e1d0bf230788a69f258cd8f32d1218fa8dec97b8f015ac` |
| `.devtools/components/COMPONENTS.md` | `2a37823457c2e2a1510d38a55277dee039155c73f453ef5ebbf270fb7292b76f` |
| `.devtools/components/modules/skills.md` | `a9843cd9ff466bac84e31dab3997c8006a1dfd5b71cc01d65a9954c9f5660571` |
| `.planning/milestones/mvp-first-planning/notes/phase-3/repair-red.patch` | `13761ca46f57bd28627592a0dd1690d141bcccebd9260982f4fe212f65042b4f` |
| `.planning/milestones/mvp-first-planning/notes/phase-3-spec.md` | `25ab4f69a9cf321b60eb4fe694b2315073cfe800c9209807fbd70653da2abdff` |
| `.planning/milestones/mvp-first-planning/notes/reviews/phase-3-r1/FINDINGS.md` | `e1acc8341458c1d620739ed19ef65a1ac8438d8336ab3c7c908987f1f07cd757` |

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
