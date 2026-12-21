# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Against the plan's completion predicates, obligations O1 to O10 and C1, as narrowed by the owner's rulings in auto-intake.md, does the code at this revision and the evidence in the four records establish that issue 233 is met: every prompt gets a turn token and route directive, the journal judges whether the declared route matched the observed skill use in Claude Code and Codex without keeping prompt text, and the live rehearsal shows follow-ups and read-only questions routed? Name any record claim the code or evidence does not support, and any obligation left without a check.

## The change under review

The files below, as they stand at `8da45d418993`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prompt-skill-routing/notes/prompt-skill-routing-plan.md` | `8287e4e3487e7a25cdd7861eca188441b30e377cda5ebda3e5741dcfc5d8aa6e` |
| `.planning/milestones/prompt-skill-routing/001-plan.md` | `c80080f1181b6edab49e65b3ee87419d4dd2c67f13c931be192d1d3aab6614c8` |
| `.planning/milestones/prompt-skill-routing/002-phase-1.md` | `7f7264e472e480702b45141bcd154ace9de3087c2ac21cfa08dfcc42a4fe5a3c` |
| `.planning/milestones/prompt-skill-routing/003-phase-2.md` | `96d7a829f96da3111039cfd60ec4b3a5dd08cb74552688b5f4ce1000e4347d0c` |
| `.planning/milestones/prompt-skill-routing/004-phase-3.md` | `5064fe0fce8d047e1e75ba5e75215be4020ed1f5453df29dcc856d136eed8883` |
| `.planning/milestones/prompt-skill-routing/notes/auto-intake.md` | `3cd231259d1d8649ebe9dff0af6d07f2b70102e33f6ca179186d554fe54b1133` |
| `skills/workflow-routing/scripts/prompt.py` | `eb5c07c34c11a4fc6cc21cc15b464cf28760d39a52af86c3b4d9f8a5363546ac` |
| `skills/workflow-routing/SKILL.md` | `c4f7308a77c91e18318207a5f79ddfdd5cd166f4a299daae821763788d38f712` |
| `docs/adopt.html` | `5f31cb524cc9dbefaa1221f08dee8b018ef302f3a3726ffb4085d32be0e6b162` |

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
