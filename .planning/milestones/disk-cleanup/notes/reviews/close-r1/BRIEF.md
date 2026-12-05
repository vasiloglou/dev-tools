# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does the disk-cleanup milestone, as its records state and as the code and texts do, meet the plan's completion predicates C1 to C7; does each record's claim hold against the files it names; do the plan's close amendments A1 to A4 state what the code does; and does any repair of rounds phase-1-r1 and phase-2-r1, which no round has read, break what it repaired or what it touched?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. C1. On a fixture machine, scan --json exits 0, reports every branch of the plan's tier tables with the tier they give (as amended by A1 and A3), and leaves the fixture's files byte for byte as they were.
- C2. C2. remove removes a row only when it is named, --yes is passed and a fresh look gives it the tier and facts the scan recorded; a changed row is refused with exit 1; a keep row and a worktree with modified or untracked files are refused whatever is passed.
- C3. C3. No test reads the real home or temp folder, and no test deletes anything outside its own temporary folder.
- C4. C5. Both plugins and both example configs deliver the skill, and the delivered copy meets the phase tool's skill rules.
- C5. C6. README.md and the site describe the skill, and every capture on docs/cleanup.html is the output of a real run against a fixture machine that a test builds and compares.
- C6. C7. The rehearsal on the owner's machine is recorded: a real scan, one approved group removed by remove, free space before and after.
- C7. A1 to A4. The plan's close amendments say what the script does, and keep the approved wording they amend.

## The change under review

The files below, as they stand at `57fc2161be3c` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/disk-cleanup/notes/disk-cleanup-plan.md` | `e765ed7b0277d87ad66b100c7a813e8761ad8084202a3a02caa62688f14addba` |
| `.planning/milestones/disk-cleanup/001-plan.md` | `9ca515a5b53aad427170c91dfd92e49f2c64e4458c836456fc4b363bb095eb3f` |
| `.planning/milestones/disk-cleanup/002-phase-1.md` | `a0aea823372d5ea1fd77690f51b319ab6f6d71fe64bdb781381acc35afa2ed06` |
| `.planning/milestones/disk-cleanup/003-phase-2.md` | `1b1a74d070c90a9fcc314e71be2ee27b38c4166a5277faa6fa27c7d98c9194c8` |
| `.planning/milestones/disk-cleanup/README.md` | `7feede56eac08536332e3cd47a58df282bb05407e1d9cf6502fa8fa29229f797` |
| `.planning/milestones/disk-cleanup/notes/phase-1-spec.md` | `d11e4b145be99e4592b14a30d5382845dba757aa7ebfb7b77d88b408cbabfe8e` |
| `.planning/milestones/disk-cleanup/notes/phase-2-spec.md` | `3143b0440686e8e0c466fb0881dd3fe4ff9ce9b5ff0d3444e5749c10cf934ee7` |
| `.planning/milestones/disk-cleanup/notes/reviews/phase-1-r1/FINDINGS.md` | `5832b9d4524bdd7c574716e709c9db0fdafd4677e2ad29623b255388fe3e0475` |
| `.planning/milestones/disk-cleanup/notes/reviews/phase-2-r1/FINDINGS.md` | `2bdbf06b048c4aa495aa3e298a299132ace92ad7809da74d860878f39bb6d6a0` |
| `skills/disk-cleanup/scripts/disk_cleanup.py` | `9b3147ab242b7ec083994ffd24bb26a184daf1347760356fab377028eb1c21d0` |
| `skills/disk-cleanup/SKILL.md` | `b7cb84e0cfc34a105f4031dfe674be8314673237282df88d2563c9e099770784` |
| `docs/cleanup.html` | `e6def85aab05d3f951cda7db7c85c54599a569fee843abaded4a226c615d1b1d` |
| `tests/test_disk_cleanup.py` | `3d357da9ef86cdfc2cea9df7ce61cd447434d14d004d4f459793dfaca106c41c` |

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
