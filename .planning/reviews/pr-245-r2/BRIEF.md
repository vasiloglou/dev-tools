# Review brief: a pull request

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Recheck PR #245 findings F1 through F5 at the repaired head after integrating main. Do the scope approvals, regression fixture, documentation and merged inventory resolve the prior findings? Report any new regression in the changed bytes. Read only. No tests or project code on this Mac. Give concrete inputs for the driver to run on beast-3. Limit this follow-up to the repairs and integration.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The guard now validates the committed manifest and recomputes the identity using the optional prerequisite digest.
- C2. It retains branch and committed-file checks and requires integer version 1.
- C3. Both formats now allow the write.
- C4. Updated the adoption guide and rebuilt both plugins at 0.2.100.
- C5. Both installed plugins rejected valid prerequisite-bound approvals.

## The change under review

Pull request #245, https://github.com/vasiloglou/dev-tools/pull/245, at head `fc28c82847f0fe66a5f9c10b9d2fae27cfb78c75` (base `9a98cf004941ef5f0c5e416603a7b09dfe0dbacb`). Its diff is `.planning/reviews/pr-245-r2/diff.patch`.
Your checkout is at that head, so the files in it are the PR's.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/reviews/pr-245-r2/diff.patch` | `683fbefee416621d8d9fdd5cfdc3c46f234d019f1a10e4d9d5e5d77e83145966` |
| `.planning/reviews/pr-245-r1/FINDINGS.md` | `8b6161779d4e740a4128ae3d4b9cfabd07f831f9cb231b297c54c25cb86f32b8` |
| `tests/test_workflow_routing_guard.py` | `8dfebac9a372c12dff834acb2d55552cbdb2dcdabad030cbd420a96c937890c7` |
| `docs/adopt.html` | `6d2944b6ff174ace1b0fe7daa2bf9915c9ec403b2a1982d8e31a78893dd35f01` |
| `.devtools/components/scope.json` | `4fba8fae821d2f4697b6b47bcc05e7da521c8299f2282d1554ac57d7a61ecee0` |
| `skills/workflow-routing/scripts/prompt.py` | `40ffeb02bc956fd9ed0b9a5242144347ddca97186020db04d33d13d2786e7235` |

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
