# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Do these repairs fix the three findings in the ledger, and what do they break? Look for removed code that never ran but could still count as exercised, code that did run but is now refused, and any case where the model and the Python verifier disagree.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A line that a compound statement's header shares with its body no longer counts as proof that the body ran.
- C2. The model certifies an unproved or unanalyzable removal only when no scenario was supplied or the supplied scenario succeeded.
- C3. A missing disposition is reported as such.
- C4. Growth and root replacement or retirement rules are unchanged.

## The change under review

The work from `60a969599ff599bba11968c5e6b39189bd2632d3` to the working tree at `89cbd53b3980`. Its diff is `.planning/reviews/pr-338-r3/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/reviews/pr-338-r3/diff.patch` | `a869a95acfa79164c9163b0cf2922b14a8fdf889b4fbaa946098225f0ebba6ee` |
| `.devtools/components/COMPONENTS.md` | `da08bb52e5f4744355feaad7f060d69177d34aaa4ae1170c5e55af6b95f83b70` |
| `.devtools/components/modules/skills.md` | `ee9ef15c86afdb77dbebccb29ca83edeacf764e9537751dec25d08eaa9ec5537` |
| `.devtools/components/verification.json` | `90e2d981ad54c76d77e844cfb5c43fdb79b330c993926166ca4f62946c09a8c5` |
| `.devtools/reach-evidence.json` | `32a3562b12fd0eb1c34d94bb1ba0ba6c9e172239efb859aecdae0ce2f06ef174` |
| `.planning/milestones/reach-gate-reduction/notes/phase-1-spec.md` | `e16da54fa6602b61d6823b7f3f6d72b6040861457f6d9409bb405a95a575bff7` |
| `.planning/reviews/pr-338-r2-target.json` | `77b666e769bd3cf80bee77d99b1fb20e196cab684f75d3549224d5d1e7e05649` |
| `.planning/reviews/pr-338-r2/BRIEF.md` | `8514d7c51940664024c522a0985ef7bd621a5861704a47923fcb7886707acd18` |
| `.planning/reviews/pr-338-r2/FINDINGS.md` | `ec1748cbf28466208c93f7be4b61c4f5b11c6d397c1b7e2fb40c26cb0787a4d2` |
| `.planning/reviews/pr-338-r2/brief.json` | `87fda4e86961674980b46d68ff167b499b3c3d62571a8d787ba11d39a6316bac` |
| `.planning/reviews/pr-338-r2/diff.patch` | `f3796b5181f38283857e59860dbed650314d3572fd7a6114cda7dfd7ed93ec8e` |
| `.planning/reviews/pr-338-r2/review.md` | `89e0a87da0937954d84befadbefa9f046e3e24b5e7bf4a38c539cba64f832dc7` |
| `.planning/reviews/pr-338-r2/run.json` | `101e587c94ec1e8381bd923edd84149812d0c358a8ed1fcc0363e3122a8fcc1d` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_evidence.orm.json` | `c08270f10a76903689b575f6912c23c28e13ec9ba8f66b549484e19f1077e5d4` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_evidence.py` | `807c8230543de2da98072b93568123b1c0e5e74976a424d0d0ec4c11d82ba83f` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_evidence.orm.json` | `c08270f10a76903689b575f6912c23c28e13ec9ba8f66b549484e19f1077e5d4` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_evidence.py` | `807c8230543de2da98072b93568123b1c0e5e74976a424d0d0ec4c11d82ba83f` |
| `skills/commit-checks/scripts/reach_evidence.orm.json` | `c08270f10a76903689b575f6912c23c28e13ec9ba8f66b549484e19f1077e5d4` |
| `skills/commit-checks/scripts/reach_evidence.py` | `807c8230543de2da98072b93568123b1c0e5e74976a424d0d0ec4c11d82ba83f` |
| `tests/fixtures/plugin-parity/documents.json` | `434913062f3f04d906d990a576bab20296d52ef14ca968862a2ebdce74a67b22` |
| `tests/test_reach_evidence.py` | `405846bd7ce24ee679b96b5053b1f06e61e3fac2342038800491816a4c41da67` |

Earlier patches are listed by hash only. Read the current diff and prior findings.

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

Form your initial opinion independently. Compare the diff with its approved baseline.
For each material new or changed decision, check the following evidence.

- GND-first. Name the decision owner and guarded rule for each changed public outcome.
  Trace facts to sources. Unless Legacy applies, compare the diff with the declarations
  even when checks are clean. Challenge a procedural claim. Flag an undeclared policy or
  ignored verdict with an input and consumer. For an external predicate, inspect the unsupported
  capability, input and result contracts, unavailable case, scoped ruling and regression.
- MVP-first. Identify the first real input, public action, expected output and checkpoint.
  Challenge each prerequisite with an omission result or a scoped constraint.
- Structured inputs. Follow the existing reader from source bytes to typed values
  and check each consumer for a second parse of rendered output.
- General repairs. State the failed invariant. Reproduce the original case, then vary
  a legal input with the model fixed. For a modeled decision, try a changed model
  with the original input fixed. Show which public result changes in each challenge.
- Reuse first. Name the existing component, the search or implementation evidence,
  and what the change reuses, adapts or adds.
- Executable evidence. Record independent expected and observed public outcomes for
  the allowed case, refusal and bypass control. Report missing proof, a second decision
  owner or a reproduced failure against the affected change in the existing ledger.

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
