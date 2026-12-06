# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Check the round-one repairs for observable gate errors, with attention to growth counts, stale anchors and actual installation. Report blockers separately from future hardening.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Git color, f-string contents, generated directory exclusions and comment-only declarations have regression controls.

## The change under review

The work from `936f859` to the working tree at `936f859fe56d` with uncommitted changes. Its diff is `.planning/milestones/reachability-evidence/notes/reviews/phase-1-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reachability-evidence/notes/reviews/phase-1-r2/diff.patch` | `2ab92cb83818741819a16385cec1b907f60ea954333e69cfdaaa736a07538c17` |
| `.devtools/components/COMPONENTS.md` | `a5254572a2a2d95ab8d23caa894bd9cde7c6015eef6a7a525c2cd0df97ca1b67` |
| `.devtools/components/decisions/f8666f9c17784ed59c2dc63f01df30b2.json` | `4ea2049e556a7798489116350870808af73f8b27ed219595237f4aec59980eec` |
| `.devtools/components/modules/skills.md` | `79a4e19d7159277774a57eee8f7403445592a7b06219535fc542d24c9195d622` |
| `.devtools/components/receipts/f1818a72016f4ddd97b29448149fd298.json` | `49cd7dcfbf3b4f943459fc394d73ef21bccbb0099c02ce242e44b2cfdf544c2b` |
| `.planning/milestones/reachability-evidence/notes/phase-1-approval.sha256` | `7fff47d2a06368e18b533bded11a7576f5a8c7a55130b34fcf32b6f9775fb104` |
| `.planning/milestones/reachability-evidence/notes/phase-1-spec.md` | `31d1e0288b8e4293aba8c333937979777ab03aebce21bd39cb2b389890335af6` |
| `.planning/milestones/reachability-evidence/notes/reviews/phase-1-r1/BRIEF.md` | `8914b066c8953c313dc682c657554bcd165bba580ebc796a95b7b3468906579d` |
| `.planning/milestones/reachability-evidence/notes/reviews/phase-1-r1/FINDINGS.md` | `2f192bac4a914bb60ac9564c175be1253f2b2fb388ba11185e220f9f36d24d6a` |
| `.planning/milestones/reachability-evidence/notes/reviews/phase-1-r1/brief.json` | `1c97b8d33dc04bd23d1b568d257e429541fdc660d3620a7057573e68d0326387` |
| `.planning/milestones/reachability-evidence/notes/reviews/phase-1-r1/diff.patch` | `6adce0a7dc3a439cef2b92e2c2b828bd507876e5cc062a9d737a6578279bf04a` |
| `.planning/milestones/reachability-evidence/notes/reviews/phase-1-r1/review.md` | `a984988285a6550b562b0ae47f837cdcfc207e78f6d48c1b025aaf0bfb46800c` |
| `.planning/milestones/reachability-evidence/notes/reviews/phase-1-r1/run.json` | `b9657c4e611015b3a60b8dc7a258687adaad4ba97b6647dbdbec18aea7dbd89e` |
| `devtools/PLUGIN_VERSION` | `a7f94bf3ea19f1e365fe391914734285127f1cd84e2bdfc74c244d81774910b6` |
| `docs/adopt.html` | `cc8277cd6c8092973679132e472bc208f7c2fda124ee27ec3a69bad4919a991f` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `7ebe48fa28e673fe0b15f1b3924a7aaeb4d2818ec549de4590a4433534e1c624` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/check.py` | `7f7d2ad40f308b78658245be0a93381b72f1e609dbe4f7fc6e914db3961021cf` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/install.py` | `e1472bf7a60fa0cc454d7bd93edcd735c6a113728ed19cd88fe87b3c3c1956b2` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/reach_changes.py` | `842301a8d1588338c5ff2ea8a9959e7627cb0bd0bba0427e4057a147cbb2448b` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `0b2999e065d989f9aeaf31d14bb8d7ae19dabf38353cb6111e53ec7befb92352` |
| `plugins/dvt-phase/skills/commit-checks/scripts/check.py` | `7f7d2ad40f308b78658245be0a93381b72f1e609dbe4f7fc6e914db3961021cf` |
| `plugins/dvt-phase/skills/commit-checks/scripts/install.py` | `e1472bf7a60fa0cc454d7bd93edcd735c6a113728ed19cd88fe87b3c3c1956b2` |
| `plugins/dvt-phase/skills/commit-checks/scripts/reach_changes.py` | `842301a8d1588338c5ff2ea8a9959e7627cb0bd0bba0427e4057a147cbb2448b` |
| `skills/commit-checks/scripts/check.py` | `7f7d2ad40f308b78658245be0a93381b72f1e609dbe4f7fc6e914db3961021cf` |
| `skills/commit-checks/scripts/install.py` | `e1472bf7a60fa0cc454d7bd93edcd735c6a113728ed19cd88fe87b3c3c1956b2` |
| `skills/commit-checks/scripts/reach_changes.py` | `842301a8d1588338c5ff2ea8a9959e7627cb0bd0bba0427e4057a147cbb2448b` |
| `tests/test_commit_checks.py` | `481bc9e170c0034c3ae4aa17af861fa131cbee2f59c9983e55f2f86ef84c4988` |
| `tests/test_reach_changes.py` | `a7efcd9a0c8be17e7c968e127a5f053409747e222b13a2c739750e0677445968` |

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
