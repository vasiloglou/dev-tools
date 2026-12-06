# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Assess selection, preservation, repeatability, portable delivery and index preparation. Phase 3 supplies the shadow checkout and immutable trial. Prioritize concrete project data loss, wrong wiring and inability to adopt.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Preparation uses an isolated checkout and checks existing files before publishing selected changes.

## The change under review

The work from `a1db894` to the working tree at `a1db894ee752` with uncommitted changes. Its diff is `.planning/milestones/reachability-upgrade/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reachability-upgrade/notes/reviews/phase-2-r1/diff.patch` | `b32036159f19df0a2bc8850d01b85118aa86ad03e7421cae270a1fe3e1cc8986` |
| `.devtools/components/COMPONENTS.md` | `4d734bf5ab2f659b4388b6db1f019d0821f3cea43d4c681f76c4ec9815a4f021` |
| `.devtools/components/decisions/9f8aa421b5dd4da5af089c83a7711cec.json` | `5e0406b729607fcf50e9f77450519a2f3336cc528babe15422d174e6755300cb` |
| `.devtools/components/modules/skills.md` | `d980c46064063dbdca6daa6cf4c724b763f7af7655ac15d5ead0032e3dc74691` |
| `devtools/PLUGIN_VERSION` | `1679cbd52219b78a560c17522b2ac9c6e20e42d6559032a297c41abc5342e450` |
| `docs/adopt.html` | `fd7f08c9ff6d86452ca8711d369faf6ba760f8b624e8909e83e3e0f607e719e2` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `f38c4dc04a6e61f4292c8c8173cd1fa9513148148cd412cad5b2edd43870685f` |
| `plugins/dvt-milestone/skills/commit-checks/references/upgrade-prior.json` | `79c5659a4f77cab3ae515d980726e53314033bcd77f5b5850e920fd27be03e8a` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/install.py` | `d4550a62295b2d4ac1fba859ea269fdcbcf86add496aefbb92080061715f26b1` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/reach_adopt.py` | `05a79b4a9332d6bf1f36e85117a38ecf53b45a28f3cb13da74251a97a83e1cf7` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/reach_upgrade.py` | `66ab1060751aebf33179d85750b365eaa6c71101a03cf6c6ffd4c2f6851dc871` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `33728ef2c8a0e4dab72a6409cc726e4c8f95595b54c9a46eeb3e2d34ee84b764` |
| `plugins/dvt-phase/skills/commit-checks/references/upgrade-prior.json` | `79c5659a4f77cab3ae515d980726e53314033bcd77f5b5850e920fd27be03e8a` |
| `plugins/dvt-phase/skills/commit-checks/scripts/install.py` | `d4550a62295b2d4ac1fba859ea269fdcbcf86add496aefbb92080061715f26b1` |
| `plugins/dvt-phase/skills/commit-checks/scripts/reach_adopt.py` | `05a79b4a9332d6bf1f36e85117a38ecf53b45a28f3cb13da74251a97a83e1cf7` |
| `plugins/dvt-phase/skills/commit-checks/scripts/reach_upgrade.py` | `66ab1060751aebf33179d85750b365eaa6c71101a03cf6c6ffd4c2f6851dc871` |
| `skills/commit-checks/references/upgrade-prior.json` | `79c5659a4f77cab3ae515d980726e53314033bcd77f5b5850e920fd27be03e8a` |
| `skills/commit-checks/scripts/install.py` | `d4550a62295b2d4ac1fba859ea269fdcbcf86add496aefbb92080061715f26b1` |
| `skills/commit-checks/scripts/reach_adopt.py` | `05a79b4a9332d6bf1f36e85117a38ecf53b45a28f3cb13da74251a97a83e1cf7` |
| `skills/commit-checks/scripts/reach_upgrade.py` | `66ab1060751aebf33179d85750b365eaa6c71101a03cf6c6ffd4c2f6851dc871` |
| `tests/test_reach_upgrade.py` | `c3bbb0a587ad42d4f8a331db530ecec15ee19f2cb7523aa825c4eff01930df64` |
| `.planning/milestones/reachability-upgrade/notes/phase-2-spec.md` | `5f52cdf7f39229c36bc1a01fd21881f18423fb5675254775fb046d65037fe868` |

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
