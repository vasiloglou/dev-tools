# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent phase 4 diff review round 2 for #323. This is the last round in the budget. Round 1 and its ledger are in notes/reviews/phase-4-r1. Since then completion and close output name unjudged_outcomes for a version 1 phase replayed without a report, attestation bytes stay the same, and the replay test uses the real 0.3.26 writer in the milestone and roadmap workflows. Round 1 F1 is an accepted limit under the delegated ruling. The candidate refuses to start or attest a version 1 phase, so only a phase that an earlier release started and attested, or a receipt written by hand, reaches the branch. Check that this statement is true in the code, that the output cannot omit an unjudged outcome, and that judged and legacy completions keep their result. Classify what blocks. The three long close tests run once at close. Four larger cases passed by hand on this product tree in 72s. Logs are in /tmp/obj323-green*.log and /tmp/obj323-smoke2.log on beast-3. Start each finding with a unique label in the form F1: description. If there are none say No findings.

## The change under review

The work from `3590931ca3c534c45adfb356db23f62a51572b83` to the working tree at `79cfe8b64766`. Its diff is `.planning/milestones/objective-coverage/notes/reviews/phase-4-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r2/diff.patch` | `d1be5b83da4dd969430ed9629c153d61324e0bb54b6770aabf66c5211824ea70` |
| `.devtools/components/COMPONENTS.md` | `f678df4b38fd8f3520100146e4249bb6c4133bd41a93d0f0d5db2b847c6b2228` |
| `.devtools/components/modules/skills.md` | `03dff6f6bb0eefbb885712a240fd60c00d9b07cc2a37d16a5b0b91b56be0a1b9` |
| `.devtools/components/verification.json` | `8cef1bfe50749fc879d56a39acce6b70d38f4b0a51050c93bbfcb5bc95b2e710` |
| `.devtools/reach-evidence.json` | `ce98de13fec768f51ae464206263e691d9044106fc6652192e84fe2061e6aaba` |
| `.planning/milestones/objective-coverage/notes/phase-4-REACH-START.json` | `d155adf4f086f75c493be781d1be5ae1f4d7535f72ea6d9fc3ec8d4b1d831325` |
| `.planning/milestones/objective-coverage/notes/phase-4-progress.json` | `867bec5a3304d832f061d77a85ca58b85d413453a84c980fddc6b0ad020e748c` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r1/BRIEF.md` | `02ab848573f16c3a32a2340a7f24b54b6b692da1ce3f491eadeba2d4a4e47282` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r1/FINDINGS.md` | `d53a985e9e3366a18a458891af8a7efe4bca0125f36bfd5a1098ba68102176c4` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r1/brief.json` | `800d9ee648fb6d08d5259a735280ec58451bc878e539707c7045580120fcbb72` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r1/diff.patch` | `6cfdd9a9b5296adf4a5bcdd66013d159f285be02089b1baa34eca484cb559aa4` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r1/review.md` | `9987473b5c3994299e28a936d365fd5c4a67354d9acb8c5daba4bf14b404595f` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-4-r1/run.json` | `b966a2b5e050c4335ffd26505b964e4304295bdae6c93e39240f0ae8ab4518c5` |
| `devtools/release_plugins.py` | `6677ca7170728b6d57801fcfe8164249df9d41210988e188bbe9dacbc440f685` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `5e983cdf320e34657c72c99dbeef3bfbd9253d2737c85decc0316431196089c2` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `ceeab4b152596538423749d6ade40c50228414609728ed289ba49c33e7e835d9` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `83ab433fbaed834cf3585459d018834eda89db89f49a5a49e2497e2043c49cfc` |
| `plugins/dvtm/skills/process-phase/scripts/phase_verification.py` | `0ab90280732ccbe0a06f3cef6e4827f2daa9530ff40e30c2b401af9194d670b4` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `ceeab4b152596538423749d6ade40c50228414609728ed289ba49c33e7e835d9` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `83ab433fbaed834cf3585459d018834eda89db89f49a5a49e2497e2043c49cfc` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_verification.py` | `0ab90280732ccbe0a06f3cef6e4827f2daa9530ff40e30c2b401af9194d670b4` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `5e983cdf320e34657c72c99dbeef3bfbd9253d2737c85decc0316431196089c2` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `ceeab4b152596538423749d6ade40c50228414609728ed289ba49c33e7e835d9` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `83ab433fbaed834cf3585459d018834eda89db89f49a5a49e2497e2043c49cfc` |
| `plugins/dvtp/skills/process-phase/scripts/phase_verification.py` | `0ab90280732ccbe0a06f3cef6e4827f2daa9530ff40e30c2b401af9194d670b4` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `ceeab4b152596538423749d6ade40c50228414609728ed289ba49c33e7e835d9` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `83ab433fbaed834cf3585459d018834eda89db89f49a5a49e2497e2043c49cfc` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_verification.py` | `0ab90280732ccbe0a06f3cef6e4827f2daa9530ff40e30c2b401af9194d670b4` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `ceeab4b152596538423749d6ade40c50228414609728ed289ba49c33e7e835d9` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `83ab433fbaed834cf3585459d018834eda89db89f49a5a49e2497e2043c49cfc` |
| `skills/phase/process-phase/scripts/phase_verification.py` | `0ab90280732ccbe0a06f3cef6e4827f2daa9530ff40e30c2b401af9194d670b4` |
| `tests/test_objective_coverage.py` | `6486f1ab2bc475101000132106dd96db3c64a321b1f764fdc7c838153d77d5bf` |
| `tests/test_objective_repairs.py` | `4ecd61ac00fe252ef995f6b8a0b15bf7795c6fc71220774808741de41492ffe4` |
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
