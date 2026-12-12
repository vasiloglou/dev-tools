# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the R1 contract, with a legal untested input for any fitted implementation. Identify consequential defects only, give concise concrete reproductions. Limit to 350 words.

## The change under review

The work from `ad99069d6d226e06f41f15a4bf46ddcc12d1867c` to the working tree at `ad99069d6d22` with uncommitted changes. Its diff is `.planning/milestones/dependency-update-routing/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/dependency-update-routing/notes/reviews/phase-1-r1/diff.patch` | `dacd442e7586376aed4fc369c17ba6d1b98f0100870aded3a6a1184e10101505` |
| `tests/fixtures/dependency_routing/README.md` | `55a469b0ba2b5ad0b492ae6be33c8d0279b06eb774cbeaf3ceeacad637478440` |
| `tests/fixtures/dependency_routing/dependent/events.json` | `6105d68319d7fd7bf5455cd259a08bf3efaad37b92416b3c7e37dc334c8eb077` |
| `tests/fixtures/dependency_routing/dependent/manifest.json` | `820b877c3569179cbd264ec7e3ba59cbee9cf3b853afd6e0cdfcd62f73028c29` |
| `tests/fixtures/dependency_routing/independent/events.json` | `9eba4fb6b19d883cb1229d1300c2bdbce500db3825a0349f564313e294826a3e` |
| `tests/fixtures/dependency_routing/independent/manifest.json` | `f0b69340634d33ae03092c1e522d45e69bf94b43513e59451323dccdca0b7bb2` |
| `tests/fixtures/dependency_routing/latest/events.json` | `49a5f1b57f20743fc34f521da223448b757e6dc3a707a0654344c8df65627518` |
| `tests/fixtures/dependency_routing/latest/manifest.json` | `c3fbb5362b130950bccdfb13922b353dc91e6d319c4cd7b429703407d26e1872` |
| `tests/fixtures/dependency_routing/output/v1.json` | `ae71bd6c3741eefc6dfd509541c7fb0af44be7bdd4621cbbd63016b0c1e0c49f` |
| `tests/fixtures/dependency_routing/output/v2.json` | `a1c5e150230b343ed793a951c4e0c11e2ba4872496cce306b50bde9a6c62a252` |
| `tests/test_dependency_routing.py` | `df37ff8f50be4c97ccf5660ba949804b015aa8ef551ea278dd02b161e9b1326e` |
| `.planning/milestones/dependency-update-routing/notes/phase-1-spec.md` | `4a430506acf595ce9c1463eaf10aa467b4c056052ca6fc78c914a77fcbbcd75a` |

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
