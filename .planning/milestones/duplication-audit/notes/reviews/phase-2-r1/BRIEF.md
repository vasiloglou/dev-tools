# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review the phase 2 diff against the approved spec. Cover inventory, tamper/stale checks, dispositions and freshness of the independent review. Include refactoring findings. Run only named new tests (test_audit_requires_rows_and_summary_for_parallel_path and test_zero_added_definitions_needs_no_model) or targeted probes. No broad suite is needed.

## The change under review

The work from `HEAD` to the working tree at `ddd211a8faf2` with uncommitted changes. Its diff is `.planning/milestones/duplication-audit/notes/reviews/phase-2-r1/diff.patch`.
- new: .planning/milestones/duplication-audit/notes/phase-2-spec.md (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/duplication-audit/notes/reviews/phase-2-r1/diff.patch` | `f085fa328babfd8f235a19ffccf1543972356b76b7ed3447fbfb61493692bc3f` |
| `.devtools/components/COMPONENTS.md` | `91cb58b24e57640e41051ba9a37671e77900efe143802b732ebe4b175a29169d` |
| `.devtools/components/modules/skills.md` | `e222788bfc090a846e67fe4df57c9ddd692d1a6520e23c57f57f86490a282f83` |
| `devtools/PLUGIN_VERSION` | `246a6387221ae9ed8e7b362df6959a816c0a2a1e8f98481beec0cecfe3976486` |
| `docs/components.html` | `71191f786605afaf204bf9ea7b536d7b991ff8bca3c950f2c1d7fd898df6102a` |
| `docs/phase.html` | `c09524694680d853e095bd8bd141ea9a3b7a959c4fce3f1f6088b8ddb1035133` |
| `examples/phase-project.devtools.toml` | `d8af63c02f8cee2fb056e32b80c45da0ec10f13ebbf6a2d83a34d9c7b216762f` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `bcaa8626bba7898922dc8529c4f5e1bc9c14f7fb04ba0ba9ab06ca69b067793a` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `28154bb0af8f420f7d3d26b50c19320a627c193036d35222ab762a7be71ac335` |
| `plugins/dvt-phase/skills/process-phase/references/implement.md` | `1dca33eb2c57ed07900e3386f80f5f3c897634997db857abdf667466ab9e5278` |
| `plugins/dvt-phase/skills/process-phase/scripts/phase_tool.py` | `ecb621133765560c44a68f8b85ac7ca5d09c16713ea44042849ee0b62998fbed` |
| `skills/phase/process-phase/references/implement.md` | `9d8f0ad54dad3ed7d11c46f55fdf13fc6cf329fb05d77285c8ca32656919e9b7` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `ecb621133765560c44a68f8b85ac7ca5d09c16713ea44042849ee0b62998fbed` |
| `tests/test_tools.py` | `78ce640a108d549ac2d827ee653a4d7fe04c39ae973bf7e300a0d512189dc739` |
| `.planning/milestones/duplication-audit/notes/phase-2-spec.md` | `06f3c11a2a8baf2f72efb96d39093a0e5ac6746fc160032322b68b4d6bbfadad` |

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
