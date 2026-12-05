# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Do the repairs of close review round close-r1 (commit bf60fc4) fix what each finding of that round describes, on inputs the tests do not build as well as on those they do; does any repair break or weaken behaviour it touched; and do the plan's close amendments A1 to A5 say what the script now does?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. F1. remove acts on a cache row only with the tool a fresh scan gives that folder; a report naming another tool is refused.
- C2. F2. A worktree whose walk stopped at the file limit, or with an ignored folder not walked to the end, is blocked and never safe.
- C3. F3. Every path a test stub interpolates reaches the shell as one word.
- C4. F6. A repository that owns a checkout in a found repository's .claude/worktrees is scanned, with all its worktrees.
- C5. F7. T50 and T41 pass no configuration of the real home to the tools they run.
- C6. F8. A cache folder that is or holds a git repository is blocked, whatever tool names it.
- C7. A1 to A5 in the plan state what the script does, and keep the approved wording they amend.

## The change under review

The work from `57fc216` to the working tree at `bf60fc463ca1`. Its diff is `.planning/milestones/disk-cleanup/notes/reviews/close-r2/diff.patch`.
- new: .planning/milestones/disk-cleanup/notes/reviews/close-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/disk-cleanup/notes/reviews/close-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/disk-cleanup/notes/reviews/close-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/disk-cleanup/notes/reviews/close-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/disk-cleanup/notes/reviews/close-r1/run.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/disk-cleanup/notes/reviews/close-r2/diff.patch` | `1486ff1fba376da7552a0bd1cb132154cc92470a7e460b8b88c2ccc4fb1fd525` |
| `.devtools/components/COMPONENTS.md` | `c5ed01ca7ec75beb0b31982846f7c548886db74d76484a4a5ffc4d37f5d772db` |
| `.devtools/components/modules/skills.md` | `3a23957acd9ca7291a39a0c1a2e7704e4632e684439565ee6685bfb99b26ba47` |
| `.planning/milestones/disk-cleanup/notes/disk-cleanup-plan.md` | `5e05b0aa29cda3decc9a2289275018bdf4e1f543d301a39bef1ca8e752d86d50` |
| `plugins/dvt-milestone/skills/disk-cleanup/scripts/disk_cleanup.py` | `75c9de58b69c60711516465607e775e54d8ad757fb95968fc61825f8803824a4` |
| `plugins/dvt-phase/skills/disk-cleanup/scripts/disk_cleanup.py` | `75c9de58b69c60711516465607e775e54d8ad757fb95968fc61825f8803824a4` |
| `skills/disk-cleanup/scripts/disk_cleanup.py` | `75c9de58b69c60711516465607e775e54d8ad757fb95968fc61825f8803824a4` |
| `tests/test_disk_cleanup.py` | `927c073b01ecb81418b90fdb22fd6fb1db45fc95d73b8e390043aa9aa8346b14` |
| `tests/test_sync.py` | `2beb289a22785e6d00e0dcb4887bfd639763852991d334ddd5e7eef009d32b4e` |
| `.planning/milestones/disk-cleanup/notes/reviews/close-r1/BRIEF.md` | `79ce8901aedaa78c41d8eff04e1fb0baf80b1728568443c88a390bbc0f2c8b8c` |
| `.planning/milestones/disk-cleanup/notes/reviews/close-r1/FINDINGS.md` | `b1d2189c3f3f27159f398429eeb6aefe728737ff7bb98aa7bb296a97bf369c3d` |
| `.planning/milestones/disk-cleanup/notes/reviews/close-r1/brief.json` | `147f022d9edb307ef5ffa58a8cb680912dc82a2251c8097ea563f052a24771d6` |
| `.planning/milestones/disk-cleanup/notes/reviews/close-r1/review.md` | `3b3f537de011842677408e9a8c99ed87fbf1501b80b2cf5dfc9f07fdced07d0f` |
| `.planning/milestones/disk-cleanup/notes/reviews/close-r1/run.json` | `df73748e4cd7176ca7698b237d76dc790a63caaaaa8c51b0ebb1802fa49d179d` |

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
