# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Read only. Do not run checks, tests or builds on this Mac. Review the phase-1 diff against the approved spec, cases and #323 plan. Can weakened or missing evidence gain approval in either workflow or either plugin? Check historical compatibility, GND consumer and parity catalog, and identify concrete refactoring needs. Scope phase 1 to intent and binding. Live evidence and scope changes belong to phases 2 and 3.

## The change under review

The work from `19e410db97ac75fe24cf676fa8a12e15c448d1ae` to the working tree at `c88ed1fdfd37`. Its diff is `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/diff.patch` | `371815e75264d47917e2143e93076649d2350f84fa57e916238e2e835aa5ac86` |
| `.devtools/components/COMPONENTS.md` | `69a2cb0215509572547db3ffdc6910174751315165340052fec7342e9b909237` |
| `.devtools/components/modules/_root.md` | `6b1c392dcd8a072ea5213e8161f118197dc022910a9837f93ac050624c95b08c` |
| `.devtools/components/modules/skills.md` | `23810deabdbe3d3d03fc6fa0673968a8ce79c06666662e3d53fa2db66b166562` |
| `.devtools/components/verification.json` | `caa254628d7e29df050f394142aae1f13bd3095012c889de204cf53ece111588` |
| `.devtools/reach-evidence.json` | `376af1221e5e495a6ad3b6006034d1fb36afb016a77591a4496791da6ebc35ee` |
| `.planning/milestones/objective-coverage/notes/phase-1-REACH-START.json` | `932c6798dc275d18adbca1b28d5608eef712024dad54675dbc9bb35d0ce01b15` |
| `.planning/milestones/objective-coverage/notes/phase-1-progress.json` | `d6bf6444ff2fc9fa52ccdc02372534dd4d1734da5b5f5a1004121478d8353e17` |
| `devtools/PLUGIN_VERSION` | `52f0f7238f6b810629ffd4feb4abfd7c5bc147dbd1372191f8843b2016db5c39` |
| `devtools/plugin_parity.py` | `094bf09fad35d785af1f40b0a719304e4e31a21f2f5d30622e42cf9002935878` |
| `docs/milestone.html` | `57fc54d10372b894ecc537e1d6917e53a440e8e1d3e27ac08779b627f53b63e5` |
| `docs/phase.html` | `05d1f5b7b97208c5dd2e6be4ea4aaa0dfe7286400f63d6e3382bd5f2443e55cf` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `354d4422a4b7a5d8c54a0c341888d9a8a034e8c6b2389ed20b1e3f076eb56fba` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `a2735f28d4f38a91a7aa15270de999b67e1d79f14ca857babf48a38f11739fb2` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `ab6ecba24d883dd2a3420fc801d8a6d7c53c393058334da2572fb39c764343fd` |
| `plugins/dvtm/skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `plugins/dvtm/skills/components/scripts/rules_check.py` | `0d8affa00a20db7ddea943593f1dc62ced4bbd8c330c1f8f36fd8403bee37794` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `76d101a19b978c066b2a542ddafa0bf0564f367165314315d7e39b7b23aacc4d` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py` | `a94d59ee5047e0ffea13ea36de0d3d2d666878df0fcbbdb8e364f48b659f0e72` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `0748b1248b2020973baec042f4b88f8fb00c287f847fcbf0d05e2114b4009b2d` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `ecc5bc5ba75692f9110ef2f472c715d4ad43e5fd9c053745ed53fa101979bc6e` |
| `plugins/dvtm/skills/process-phase/scripts/review_tool.py` | `a94d59ee5047e0ffea13ea36de0d3d2d666878df0fcbbdb8e364f48b659f0e72` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `da7c6178ce82152bb14c6cb60400933ff83a1a127c206f00f5aec444dcb09ca2` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `0748b1248b2020973baec042f4b88f8fb00c287f847fcbf0d05e2114b4009b2d` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `ecc5bc5ba75692f9110ef2f472c715d4ad43e5fd9c053745ed53fa101979bc6e` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `9aba79fc5eb1a5fca74d079994cbbc3b92f3062eae4204b3ccbca857522deab0` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `80af0e0ec52782898e07533c5aaba2c8d41095d7f367ce3fb510af209583e3fa` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `a2735f28d4f38a91a7aa15270de999b67e1d79f14ca857babf48a38f11739fb2` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `ab6ecba24d883dd2a3420fc801d8a6d7c53c393058334da2572fb39c764343fd` |
| `plugins/dvtp/skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `plugins/dvtp/skills/components/scripts/rules_check.py` | `0d8affa00a20db7ddea943593f1dc62ced4bbd8c330c1f8f36fd8403bee37794` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `152fb3fab33baa51a8d1c7d82989bf7a300005ad68ff9223c2aae48ba4031509` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py` | `a94d59ee5047e0ffea13ea36de0d3d2d666878df0fcbbdb8e364f48b659f0e72` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `0748b1248b2020973baec042f4b88f8fb00c287f847fcbf0d05e2114b4009b2d` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `ecc5bc5ba75692f9110ef2f472c715d4ad43e5fd9c053745ed53fa101979bc6e` |
| `plugins/dvtp/skills/process-phase/scripts/review_tool.py` | `a94d59ee5047e0ffea13ea36de0d3d2d666878df0fcbbdb8e364f48b659f0e72` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `b061316822d8419e493aa787f7e48d955b65cb5adbb4ae091345977a8ce00462` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `0748b1248b2020973baec042f4b88f8fb00c287f847fcbf0d05e2114b4009b2d` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `ecc5bc5ba75692f9110ef2f472c715d4ad43e5fd9c053745ed53fa101979bc6e` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `d0f7f9f934c42e2298780b5534f73d7046e002609b4bfb4384a0d78835397a42` |
| `skills/coders/references/gnd-decisions.json` | `a793472e1f85b3e48c7f827f8f935f946b2ec72c166e0bfb19647aea7e4dd0fc` |
| `skills/coders/scripts/usage_accounting.py` | `a2735f28d4f38a91a7aa15270de999b67e1d79f14ca857babf48a38f11739fb2` |
| `skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `skills/components/scripts/rules_check.py` | `0d8affa00a20db7ddea943593f1dc62ced4bbd8c330c1f8f36fd8403bee37794` |
| `skills/milestone/process-phase/SKILL.md` | `15c6b88e5c04ef6de5257b9a81051affd40ba78df2ca84f910b80e0601496262` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `a94d59ee5047e0ffea13ea36de0d3d2d666878df0fcbbdb8e364f48b659f0e72` |
| `skills/milestone/start-milestone/SKILL.md` | `1f33a72ba07dea98b7d23a4d59d25d528f3c29185ca59521d41e4b7aff3d79bf` |
| `skills/phase/process-phase/SKILL.md` | `fdfcceb55b9d89f0c3bc7d8dafd9240267d8006690fcb80a5494ab982660b62e` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `0748b1248b2020973baec042f4b88f8fb00c287f847fcbf0d05e2114b4009b2d` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `ecc5bc5ba75692f9110ef2f472c715d4ad43e5fd9c053745ed53fa101979bc6e` |
| `skills/phase/process-phase/scripts/review_tool.py` | `a94d59ee5047e0ffea13ea36de0d3d2d666878df0fcbbdb8e364f48b659f0e72` |
| `tests/fixtures/plugin-parity/cells.json` | `a263b1f362ccc15de0b703efee44001d2fdc35f4c10d45eca698921e4b8358b5` |
| `tests/fixtures/plugin-parity/documents.json` | `81183690134f4a0b1aac67eaee01da2567585d28034e4bdb781a30b3f8322634` |
| `tests/test_objective_coverage.py` | `2eb84eed48607609e6e5930858d7c0cc5188386bb967231df9cd6a73a4bc0c1c` |
| `tests/test_tools.py` | `00e2c58d6f2a84074aafebc7a36ad2dbd2aa726198ecc74bd82c8ed0c8c9391b` |
| `.planning/milestones/objective-coverage/notes/phase-1-spec.md` | `c75279560fb808364713e997e4fc5ff35347600bbe7b66bd7e1b4963877d2bb2` |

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
