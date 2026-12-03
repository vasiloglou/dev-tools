# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Verify the actual fixes for round 1 F1–F7: committed removal, preserved legacy gate, A–N coverage, physical source lines, Unicode Git paths, field diagnostics and single validation. Focus on these deltas. Read targeted tests or run individual named cases only, since the impact suite already ran. No need to run full suites. Return a concise independent verdict.

## The change under review

The work from `HEAD` to the working tree at `c2b0a86ae65f` with uncommitted changes. Its diff is `.planning/milestones/duplication-audit/notes/reviews/phase-1-r2/diff.patch`.
- new: .devtools/components/decisions/7348f7ac9bb6469c98b0ede0507c992e.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/duplication-audit/notes/reviews/phase-1-r2/diff.patch` | `1d0c395533f5b3b4abacf74a820ef65a0c0098df5fd75f16737718f4502a9008` |
| `.devtools/components/COMPONENTS.md` | `316e73215a957c39b1de8763b3dc12fc88ca2610874e3abd5fd36f0206615c9d` |
| `.devtools/components/modules/skills.md` | `c46c601ce42a59c8b4b3b7a2c667bb75fe49104b9c9d60e27fd0f371a8c5aaff` |
| `devtools/PLUGIN_VERSION` | `2f9d5846cd782c38fbe467cf86ec1401dd1b648c42ea4376b1e82c7fb62f4edf` |
| `docs/phase.html` | `51afc0ea30af5b26941b54531cefc1dae935c77c6b6014d9958a1273bb1b681c` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `123b9062c1723b1ce5fb11fe46238498b37368524251f3c64a25930f52908f32` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `4e22738487b605e423fd6d00c75461883f2ebaea748af9a23bb4e681be99dbc3` |
| `plugins/dvt-phase/skills/process-phase/SKILL.md` | `8914f14c53af59949d95a7fdc8eda7f2647523568bf6702194bc73902eda1377` |
| `plugins/dvt-phase/skills/process-phase/references/plan.md` | `9a0aeb1ddc79e0bc6fd91aadf37da350406bba7e7ab9f4e356ce614a3a984f95` |
| `plugins/dvt-phase/skills/process-phase/scripts/phase_tool.py` | `eb98a67c85f86ae7855ef7947e45078d1509e349068b09b45bdce0b85346a974` |
| `plugins/dvt-phase/skills/process-phase/templates/PLAN.md` | `dd840bb77041c55ce968db9eaa3ce49ea8538947eedc201f6d907d58ec0be6b0` |
| `skills/phase/process-phase/SKILL.md` | `68762b0d43f477316520d1f92623be2537f9d5668f8ce4e2cc2a1ce2001804da` |
| `skills/phase/process-phase/references/plan.md` | `45a0b7aee8edbbb021b9c95d348d95084424abd32f9a8412c16582560cedcd3d` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `eb98a67c85f86ae7855ef7947e45078d1509e349068b09b45bdce0b85346a974` |
| `skills/phase/process-phase/templates/PLAN.md` | `b85e0f222468f8ba6980fa8117317ec952999688da38ad0718bb91abce4b23e5` |
| `tests/test_tools.py` | `eaf04abc3e35ddf5ca57a1a235f8011bcee7475c93a2c174ab410bdbcc98aaa2` |
| `.devtools/components/decisions/7348f7ac9bb6469c98b0ede0507c992e.json` | `dab119550635f09ee18de0d5f0aad16a104bcc0a26f9b2a5430c32f106b31e28` |
| `.planning/milestones/duplication-audit/notes/phase-1-spec.md` | `043242e277c9ad44aa86f2ca63b937b860d99f6fa6bc39901482c272cf73560e` |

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
