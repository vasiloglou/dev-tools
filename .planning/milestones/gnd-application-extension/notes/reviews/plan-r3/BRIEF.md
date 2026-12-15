# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the extension milestone be implemented and verified as written for issue #160? Judge the first file as the plan. The other files supply context. Review the plan on its own merits. Exact APIs, commands for individual cases, fixture shapes and implementation choices belong to future phase specs. Prior spec drafts are outside this plan review. Identify unnecessary requirements as well as material omissions. The owner chose both milestones, extension first and adoption second. Distinguish plan blockers from details properly left to later spec gates. Use read-only inspection only, no CI or tests, no edits, no delegation and no posting. Review only the supplied text. State any limits regarding external GND behavior. For each material finding give an ID, file, line, consequence and reproduction. If none say so. Keep the review under 600 words.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Issue #160 requires a separate explicitly invoked gnd-existing-applications workflow while preserving the existing gnd-application empty destination safeguard. Start with an approved change plan, inventory the application, tests, interfaces, model and bindings, and record results before edits.
- C2. Every requirement maps to observed behavior to preserve or an approved change. Reuse existing code and GND artifacts, explain Python predicates and identify unresolved requirements.
- C3. Demonstrate one working incremental change, unchanged behavior outside scope and intact unrelated files. A regression prevents complete and an ambiguous overwrite stops before writes. Show success and refusal in both dvtp and dvtm.
- C4. E1 through E4 have attainable prerequisites and distinguish a provider change from model evolution with observable effects.

## The change under review

The files below, as they stand at `22393e38ce3c`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md` | `a10b22bb6e3393684ea8d3c44d8ce1f2578cfae5bcff49d2c371ce170a2fc7b1` |
| `.devtools/project.md` | `3e95c740006fba2940bc7ee5daa4744d3cee355565032ea95a0148b36ed2f241` |
| `CONTRIBUTING.md` | `3130e5ed9135aac0270bc038e76d4a7f0a3d4446ebdd164cfc5de0d066c0f5f7` |
| `skills/gnd-application/SKILL.md` | `fe0269a7b6a67505d0951e45e33100cbcaaa76de6a4620c65a154eb96471d4e9` |
| `.planning/milestones/gnd-application-skill/notes/phase-2/trial/badge-plan.md` | `33d5de30673f820167bfb45a4851b043007d7390d5aeae3bc1f451d63d866818` |
| `.planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/roster.py` | `023b43d268500da660dcad35a83e8ab0b3f7e52253af7b0abfd466192e28bd4a` |
| `.planning/milestones/gnd-application-skill/notes/phase-2/trial/app/model.orm.yaml` | `1ff3649bc46306b3d8f44f46c361561c5b59afa338c01c61b5ba358070ca8eeb` |
| `.planning/milestones/gnd-application-skill/notes/phase-2/trial/app/service/badge.py` | `f93f1862b9c7aa11e1d9e8188f4da5762f2a0157ad8b49546e98f45f468a69ef` |

You may read anything else in the repository that helps you answer.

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
