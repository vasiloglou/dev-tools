# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Verify phase 2 round 1 repairs against its findings ledger. The owner requires every non-Python product change to have reviewer coverage; a Python deletion is the no-model removal case. Focus on new blocking regressions. Read the named fixtures; no broad test runs. Include refactoring disposition and a concise verdict.

## The change under review

The work from `HEAD` to the working tree at `ddd211a8faf2` with uncommitted changes. Its diff is `.planning/milestones/duplication-audit/notes/reviews/phase-2-r2/diff.patch`.
- new: .planning/milestones/duplication-audit/notes/phase-2-spec.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/duplication-audit/notes/reviews/phase-2-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/duplication-audit/notes/reviews/phase-2-r1/review.md (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/duplication-audit/notes/reviews/phase-2-r2/diff.patch` | `4bcbf15915f4d4419169dc2c865f6327fcecd8fcf5808d3f5dfb77f3df8bcfaf` |
| `.devtools/components/COMPONENTS.md` | `06587965e5c4bf14ef8b0af491a074b69017f7a131abc379c648b1e887666732` |
| `.devtools/components/modules/skills.md` | `deb3d0f87b0e1963832e17e6de4f0a73570bd325bb8938b8b3a37728e1733dd2` |
| `devtools/PLUGIN_VERSION` | `246a6387221ae9ed8e7b362df6959a816c0a2a1e8f98481beec0cecfe3976486` |
| `docs/components.html` | `71191f786605afaf204bf9ea7b536d7b991ff8bca3c950f2c1d7fd898df6102a` |
| `docs/phase.html` | `c09524694680d853e095bd8bd141ea9a3b7a959c4fce3f1f6088b8ddb1035133` |
| `examples/phase-project.devtools.toml` | `d8af63c02f8cee2fb056e32b80c45da0ec10f13ebbf6a2d83a34d9c7b216762f` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `bcaa8626bba7898922dc8529c4f5e1bc9c14f7fb04ba0ba9ab06ca69b067793a` |
| `plugins/dvt-milestone/skills/process-phase/scripts/review_tool.py` | `e5a6756599f529d079ff9806c5d646c8d21d0d9ce9f8eea5224ef1967ddfbc9f` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `28154bb0af8f420f7d3d26b50c19320a627c193036d35222ab762a7be71ac335` |
| `plugins/dvt-phase/skills/process-phase/references/implement.md` | `1dca33eb2c57ed07900e3386f80f5f3c897634997db857abdf667466ab9e5278` |
| `plugins/dvt-phase/skills/process-phase/scripts/phase_tool.py` | `18880e880150acfa8a8d96728660d5a7b8d1ccb789a1994a8829ea0cd6a247e8` |
| `plugins/dvt-phase/skills/process-phase/scripts/review_tool.py` | `e5a6756599f529d079ff9806c5d646c8d21d0d9ce9f8eea5224ef1967ddfbc9f` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `e5a6756599f529d079ff9806c5d646c8d21d0d9ce9f8eea5224ef1967ddfbc9f` |
| `skills/phase/process-phase/references/implement.md` | `9d8f0ad54dad3ed7d11c46f55fdf13fc6cf329fb05d77285c8ca32656919e9b7` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `18880e880150acfa8a8d96728660d5a7b8d1ccb789a1994a8829ea0cd6a247e8` |
| `tests/test_tools.py` | `52936221aefcec2811c0370d2478d7aa44cf3bb81ed6a9b773902484d9771ac4` |
| `.planning/milestones/duplication-audit/notes/phase-2-spec.md` | `06f3c11a2a8baf2f72efb96d39093a0e5ac6746fc160032322b68b4d6bbfadad` |
| `.planning/milestones/duplication-audit/notes/reviews/phase-2-r1/FINDINGS.md` | `36312568e17ac54a5035c97c4e9d0c333bd24f3dbde123ad9257ebec2a5bd976` |
| `.planning/milestones/duplication-audit/notes/reviews/phase-2-r1/review.md` | `001996811b7f84b0ee34c763e022e12119d4890dde3c5f7f2b9b8a941164efee` |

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
