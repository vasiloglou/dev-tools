# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review this integration change for correctness against O7. The 198 exported paths include 140 documents, 57 executable pairs and one special static hash. The synthetic pool injects 196 paths. Use F1, F2 etc only for actionable findings. No detector expansion.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The merged catalog and both release and CI require 198 paths and 57 executable pairs with zero skipped. The phase baseline includes the targeted feature mutation and the upstream batched runner.

## The change under review

The work from `63ffcc192662cb6dc29f3c4c658524d4cc4f7e90` to the working tree at `b846f33cd42d`. Its diff is `.planning/milestones/python-regex-review/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-regex-review/notes/reviews/phase-3-r1/diff.patch` | `bcb256aa4bdf62c65191df21caac6c868c714ab27f1bbdef6ba72aaef941cc68` |
| `.devtools/components/COMPONENTS.md` | `99b3f852ca1b9979763ee7f035e3dbee25246cd65990ba8b400f18d7aad277f5` |
| `.devtools/reach-evidence.json` | `68c0deba2e1981f24ecd4eae67dbd99c6d225917745140901b61fbf298a59a3b` |
| `.planning/milestones/python-regex-review/notes/phase-3-REACH-START.json` | `bbe8b6f168d1cc8eedf554e70adc92760f86b0516b1758d47cd18be4e5070859` |
| `.planning/milestones/python-regex-review/notes/phase-3-progress.json` | `7c0ca505a97f7117a8a2a07501717db531f21c46067411731a46dbd4eb35f9de` |
| `devtools/ci_local.sh` | `89945ec51cf379830e9a3f6dfafacfb8b2ac8679e1c0ba90c3a183df39c8844a` |
| `devtools/release_plugins.py` | `47bf6fb4ca6ee33faf093a73362a18f67fb4cd50791d40e0099366b263595e76` |
| `tests/test_plugin_parity.py` | `1c28e406fce4e6625dbf4f8411187a5d063581b72e721ed84262f015a007e586` |
| `tests/test_release_plugins.py` | `4226e4f00c4b8c6b5d9024b7f9e3a5906f2b1bbd2743291b1c18ade129641a13` |
| `.planning/milestones/python-regex-review/notes/phase-3-spec.md` | `2ebbefcbce78a98407f8745c3d8dfc5d93f959c5130392a68ef295ba219cc6c2` |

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
