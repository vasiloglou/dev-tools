# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent phase 4 diff review round 3 for #323. The owner approved this one extra round on 2026-12-30 after the two-round budget was used. Rounds 1 and 2 and their ledgers are in notes/reviews/phase-4-r1 and phase-4-r2. Two confirmed round 1 findings had been marked rejected and are now deferred. Since round 2 the roadmap evidence check names unjudged_outcomes, and the replay test closes a milestone that holds a version 1 phase and checks both close outputs. Without the roadmap change its case failed with a missing key. With the line that passes the list to close removed, the close case failed. Check that change, its callers and the corrected ledgers, and any remaining way that an unjudged outcome goes unnamed. The accepted limit from round 1 F1 stays. Classify what blocks. The three long close tests run once at close. Logs are in /tmp/obj323-*.log on beast-3. Start each finding with a unique label in the form F1: description. If there are none say No findings.

## The change under review

The work from `3590931ca3c534c45adfb356db23f62a51572b83` to the working tree at `5ed49decea80`. Its diff is `.planning/milestones/objective-coverage/notes/reviews/phase-4-r3/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r3/diff.patch` | `b83b9bd0e787fdeeced73585a523376f0b499089bfc4cc6cb75b81dbb87aa617` |
| `.devtools/components/COMPONENTS.md` | `7cb04e57404bbca2e49a2f11d6fb90fd94082904325217a3a536a6e7c1c87516` |
| `.devtools/components/modules/skills.md` | `03dff6f6bb0eefbb885712a240fd60c00d9b07cc2a37d16a5b0b91b56be0a1b9` |
| `.devtools/components/verification.json` | `264ec83c1561bc9645be33d7d2f30ea8e6a5474a83732ef340e1c54718788f13` |
| `.devtools/reach-evidence.json` | `ce98de13fec768f51ae464206263e691d9044106fc6652192e84fe2061e6aaba` |
| `.planning/milestones/objective-coverage/evidence/phase-4/verification.json` | `0158e8932e8dec32da8902b431f0cc18caa988d1fef4a9f8c5d074aa3f85106a` |
| `.planning/milestones/objective-coverage/notes/phase-4-REACH-START.json` | `d155adf4f086f75c493be781d1be5ae1f4d7535f72ea6d9fc3ec8d4b1d831325` |
| `.planning/milestones/objective-coverage/notes/phase-4-progress.json` | `867bec5a3304d832f061d77a85ca58b85d413453a84c980fddc6b0ad020e748c` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r1/BRIEF.md` | `02ab848573f16c3a32a2340a7f24b54b6b692da1ce3f491eadeba2d4a4e47282` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r1/FINDINGS.md` | `62e2809562478fcce3d5bbe0d64684fd132e055454fe050f7909bcd70483cd4f` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r1/brief.json` | `800d9ee648fb6d08d5259a735280ec58451bc878e539707c7045580120fcbb72` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r1/diff.patch` | `6cfdd9a9b5296adf4a5bcdd66013d159f285be02089b1baa34eca484cb559aa4` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r1/review.md` | `9987473b5c3994299e28a936d365fd5c4a67354d9acb8c5daba4bf14b404595f` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r1/run.json` | `b966a2b5e050c4335ffd26505b964e4304295bdae6c93e39240f0ae8ab4518c5` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r2/BRIEF.md` | `ce2e2f7d58e55c7d96eaf7fd2946b1f9491261e7fc0350e58f9126ce00703839` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r2/FINDINGS.md` | `541525136d0addc5bc49417c72aab83104ede71776d83251a39c66359e560061` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r2/brief.json` | `a46f084f8554d4c739e49e5a3afd740b746956312bef9a6c4e7941a4dd29ce6d` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r2/diff.patch` | `d1be5b83da4dd969430ed9629c153d61324e0bb54b6770aabf66c5211824ea70` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r2/review.md` | `6090af146525ae122e4fc20dc8a7b8140c5ae5ca3b6572074dcc05d42b8b5b39` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r2/run.json` | `cf928597f486aff7b8a6a5c34d092cece135776d9aaa8e6217ba054af8a3a820` |
| `devtools/release_plugins.py` | `ead666b00d2f2def562ef949b67857a9a2741f755e119e2ce5779f03a1988a41` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `ac1f0e3506380b254a987aadc4410c7a001b36ba5e9bf27c7370061b029ebdac` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `ceeab4b152596538423749d6ade40c50228414609728ed289ba49c33e7e835d9` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `2ab656623f1abc569b64a777046e1ececb6b0b7de372d284b9a06f2f2e930b66` |
| `plugins/dvtm/skills/process-phase/scripts/phase_verification.py` | `a0006f9129a0911c1c28b1569cfc71af98fa3494f0a15664aa2eb5395b051d28` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `ceeab4b152596538423749d6ade40c50228414609728ed289ba49c33e7e835d9` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `2ab656623f1abc569b64a777046e1ececb6b0b7de372d284b9a06f2f2e930b66` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_verification.py` | `a0006f9129a0911c1c28b1569cfc71af98fa3494f0a15664aa2eb5395b051d28` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `ac1f0e3506380b254a987aadc4410c7a001b36ba5e9bf27c7370061b029ebdac` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `ceeab4b152596538423749d6ade40c50228414609728ed289ba49c33e7e835d9` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `2ab656623f1abc569b64a777046e1ececb6b0b7de372d284b9a06f2f2e930b66` |
| `plugins/dvtp/skills/process-phase/scripts/phase_verification.py` | `a0006f9129a0911c1c28b1569cfc71af98fa3494f0a15664aa2eb5395b051d28` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `ceeab4b152596538423749d6ade40c50228414609728ed289ba49c33e7e835d9` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `2ab656623f1abc569b64a777046e1ececb6b0b7de372d284b9a06f2f2e930b66` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_verification.py` | `a0006f9129a0911c1c28b1569cfc71af98fa3494f0a15664aa2eb5395b051d28` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `ceeab4b152596538423749d6ade40c50228414609728ed289ba49c33e7e835d9` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `2ab656623f1abc569b64a777046e1ececb6b0b7de372d284b9a06f2f2e930b66` |
| `skills/phase/process-phase/scripts/phase_verification.py` | `a0006f9129a0911c1c28b1569cfc71af98fa3494f0a15664aa2eb5395b051d28` |
| `tests/test_objective_coverage.py` | `6bf82b66fbda548c30c67f5f0d3fb053cda82013b006710826de0b543ce89d06` |
| `tests/test_objective_repairs.py` | `09bed9721d01a315c4ee0d9bf05946c0b1465c179b20d265ef75274ac78795ff` |
| `.planning/milestones/objective-coverage/notes/phase-4-spec.md` | `b116c10205420a655665b9f72fc4effc297de3ecd664ec9db7f18608ff2d7b47` |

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
