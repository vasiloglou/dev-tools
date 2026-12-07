# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the standalone Python safety contract replay against Phase 3 and the locked tests. Look for a proposed branch weakening its own expectation, stale or fake evidence treated as green, or an actual regression hidden at the public CLI. Reproduce material findings with small disposable inputs only. Focus on this phase and report separately anything that belongs to integration.

## The change under review

The work from `a8af3dc` to the working tree at `a8af3dc630bb` with uncommitted changes. Its diff is `.planning/milestones/python-safety-contracts/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-safety-contracts/notes/reviews/phase-3-r1/diff.patch` | `76166d77d83bc3a8dc186eb5faec7bb64c9f159a3ba280c9de0b1b4dd39498a3` |
| `.devtools/components/COMPONENTS.md` | `fb91cb44db7ec99cc455e14455dc36dff5d99d2406048b590b1e35bffb117d53` |
| `.devtools/components/decisions/d328ed3916104954a442d861d535b24d.json` | `047dc3624229c8065377b53cabee809e6330382bbeff1c53b75da23dd1e3b252` |
| `.devtools/components/decisions/e957a74594e346649ec4acf5ed767b2e.json` | `5d7d5cf9906a3fe6c72d385fb5e1371fbcb550b1194c2ee344c88d04a4f3c5f3` |
| `.devtools/components/modules/skills.md` | `f2bce080af0c0a97b68ab9eaf4ab38e497588f142547d5f74b81faa79f73f53a` |
| `.devtools/components/receipts/1fe53240afd3440eb378d316a43a2d99.json` | `cf0f2cc6776eb8771799841cf70faa0260cd4a44cade71fc286284efd303bff0` |
| `.devtools/components/receipts/468a57733d5e42a999f10f18ab314678.json` | `37719f8da9feefcbe299caa771374ef4856dc51ce93b2171d4520d46ad4a30b6` |
| `devtools/PLUGIN_VERSION` | `32f3a386c6a95001218decab8b003509273439f064ffffc6ddd18e78318d10a3` |
| `docs/adopt.html` | `0c354ac9a1ba2e3b1d3d290fed88973844d1247e6944c3372bc863ca572673c2` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `12c9dc46f102ee8c1da0e353c44f0f7468503e3c271f151ec9ed692add9519b0` |
| `plugins/dvtm/skills/commit-checks/SKILL.md` | `d380401220a2ab8c23446842dc090f79511686e64508a7f44228baa5d3bca5b5` |
| `plugins/dvtm/skills/commit-checks/scripts/install.py` | `0309767fbf3cabc85f764f4dfcd4bf8548f453781b43b71586afbce44a4dfc51` |
| `plugins/dvtm/skills/commit-checks/scripts/python_contracts.py` | `2772956f71a6057e08a82d906e316d0bce062807545960dd4e9121cf944e4f52` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `da9fa79f86548851b7c5d333ea07adc92579e84d67f7c6c8d59b6a5eef1a1f00` |
| `plugins/dvtp/skills/commit-checks/SKILL.md` | `a33699c3062b5e072f577879c8d91ee0506660d3b6410b0b42691eec3e0653bd` |
| `plugins/dvtp/skills/commit-checks/scripts/install.py` | `0309767fbf3cabc85f764f4dfcd4bf8548f453781b43b71586afbce44a4dfc51` |
| `plugins/dvtp/skills/commit-checks/scripts/python_contracts.py` | `2772956f71a6057e08a82d906e316d0bce062807545960dd4e9121cf944e4f52` |
| `skills/commit-checks/SKILL.md` | `515a82813e4b912cd6fbee03f0c4c8c0f52e9cde13e977f866df587d6d7be959` |
| `skills/commit-checks/scripts/install.py` | `0309767fbf3cabc85f764f4dfcd4bf8548f453781b43b71586afbce44a4dfc51` |
| `skills/commit-checks/scripts/python_contracts.py` | `2772956f71a6057e08a82d906e316d0bce062807545960dd4e9121cf944e4f52` |
| `.planning/milestones/python-safety-contracts/notes/phase-3-spec.md` | `88d045b207b1d615c76dcca911575a666d58cf9ee09fd8ff69cbd7d767ebff18` |
| `tests/test_python_contracts.py` | `b920b2107d0d3524b4b9e838358ffb22250d930a0156f7efde13bad7de8eb693` |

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
