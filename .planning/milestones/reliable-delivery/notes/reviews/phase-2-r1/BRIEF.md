# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

The diff should do five things: say how to choose between reusing an approval, asking the same reviewer again and getting a second opinion; say that the driver fills the ledger and the reviewer supplies findings; end a review for the recorded head, base, target branch and tip; name the comparison that missing evidence prevents; keep posting approval separate. Can a driver who follows the changed skill, reference and guide launch the wrong kind of round, exceed the review budget, post without approval or reuse an approval that no longer applies? Do the three texts contradict each other or the unchanged text around them? Would the new test fail if the wording or the session behavior were wrong? Report wrong behavior first, then missing coverage.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. No helper behavior changed.
- C2. Both packaged copies carry the same wording as the source.

## The change under review

The work from `3fd35ac4418e4ba21c9b198e1cd42aca75e973b0` to the working tree at `d0b0c9bf7f7b`. Its diff is `.planning/milestones/reliable-delivery/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reliable-delivery/notes/reviews/phase-2-r1/diff.patch` | `eb643e03033082abe0061d3fbf5b18eb017b6d63ff7b798bbeff46ed8f3f25bb` |
| `docs/milestone.html` | `c6ee022981b4c9a8b323721093394472f5eee8c6c6006aaa4addf85d8c706830` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-tool.md` | `f33bf5aeeb153b98fb26729285a27888e4465fbf1ff6fff05ba1ab4dd7568116` |
| `plugins/dvtm/skills/process-phase/references/review-tool.md` | `f33bf5aeeb153b98fb26729285a27888e4465fbf1ff6fff05ba1ab4dd7568116` |
| `plugins/dvtm/skills/review-pr/SKILL.md` | `1b82a995ef1ab034653d5d4555a684a7cc4b13819266d0fd7fe532afebe9e066` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-tool.md` | `f33bf5aeeb153b98fb26729285a27888e4465fbf1ff6fff05ba1ab4dd7568116` |
| `plugins/dvtp/skills/process-phase/references/review-tool.md` | `f33bf5aeeb153b98fb26729285a27888e4465fbf1ff6fff05ba1ab4dd7568116` |
| `plugins/dvtp/skills/review-pr/SKILL.md` | `da60452e05e53faf1e7a82caf9cf6713b416e7133ab9c81e3154d6f6284ade06` |
| `skills/milestone/process-phase/references/review-tool.md` | `d883a09dfffe26a7b6c4c210c8113ef883bd63a535d335e49f3b1320ca178b85` |
| `skills/milestone/review-pr/SKILL.md` | `d341f6be33e02b1f83d636de238a332b82cb4d3c9d124638190d13502ff0650a` |
| `tests/fixtures/plugin-parity/documents.json` | `33a7325e39e02d228504769f0982b0c910bf27ce7013d22cc81ea06b4b06132b` |
| `tests/test_review_tool.py` | `fa1686bc995aa90df75f1dc8c92f3a621115051ca30beac8c2a23bd3d5fa7e37` |
| `.planning/milestones/reliable-delivery/notes/phase-2-spec.md` | `71e854e461536f056280b9d3361f33e7d995df1fbf861d12ee0318a1bbf03dbc` |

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
