# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can each phase of this milestone be implemented and tested as written, and what would the scan or the removal get wrong on a real machine?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Each of the four tier tables in plan section 2 gives every worktree, scratch entry, history place and cache exactly one outcome, and no row makes a thing safe whose removal would lose work that exists nowhere else.
- C2. Every command and probe that section 6 of the phase 1 spec names (git worktree list --porcelain -z and its fields, the git rev-list and git status commands, lsof -a -d cwd -Fn, /proc/<pid>/cwd, handoff.py ignored --all --json --repo) returns what the spec says it returns on macOS and on Linux, and writes nothing.
- C3. skills/dev-handoff/scripts/handoff.py is at SCRIPT.parents[2]/dev-handoff/scripts/handoff.py in a synced project and in both built plugins, and what it prints is enough to decide rows W9 and X3.
- C4. Every branch that section 6 of the phase 1 spec declares has a test in section 8 that fails when the branch is wrong, and every criterion P1.1 to P1.9 maps to a test.
- C5. A test written as section 8 of the phase 1 spec describes cannot read or delete a file outside its own temporary folder.
- C6. Adding the skill as section 6.9 of the phase 1 spec describes leaves tests/test_plugins.py and tests/test_sync.py able to exit 0 with only the edits the spec names.
- C7. Phase 2 as outlined can judge a row again from the facts the phase 1 report records, for every fact that can change between the scan and the removal.
- C8. Every completion predicate C1 to C8 has a gate or ruling that can fail it, and every gate command in plan section 9 can run as written from the repository root.

## The change under review

The files below, as they stand at `13c91fffece4`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/disk-cleanup/notes/disk-cleanup-plan.md` | `88d62f7017665d7cb889bab299b4db5565c05970f1c2a925c48afc5391ea3fe2` |
| `.planning/milestones/disk-cleanup/notes/phase-1-spec.md` | `0d1ccb4d0a241534b511c71c9eef21ef38423099b59496d97fc88d82a9d6bd84` |
| `.devtools/project.md` | `8313b0c5c24e5546c2669a4125b1b1b1a02a347dca3e548966a04cf13ab8183a` |
| `CONTRIBUTING.md` | `18b32f61aca263af318b962f00f26ebfe34ee64d72b2ed6f9f60de9aa053a8a7` |
| `skills/dev-handoff/scripts/handoff.py` | `93d9f3b9effd6654384ebcdf0856b3c888f9b11ee806254b38e1ce4c4282e1d5` |
| `devtools/build_plugins.py` | `62c72315fe2a32bbbd30bcaca9dbe17b49821982b749c2b356f8458f49028190` |
| `examples/milestone-project.devtools.toml` | `8bae507124e6cc3670cac06bfbe72c4112f8f44d28e59de747f978c1bb867f0c` |
| `examples/phase-project.devtools.toml` | `5eb2d04625b9f0d9dc3cb5c05c5e00e4bc5f19bf239bddd486809efcc4f32737` |
| `tests/test_plugins.py` | `6f2804e5884a909f5b3ba9f74a8997f5840db440af7fd618a5fb9d1356f8b19b` |
| `tests/test_sync.py` | `3421bbc523b1cef4e6e0fbd8d70c23d8c875ea864690000995c633705c492d4f` |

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
