# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Read only. Do not execute any code under review, including extracted functions. The owner ruled on F5: require independent source comparison for delegated roadmap approvals and allow explicit owner confirmation for manual approvals. Review the full current phase including repairs to the twelve prior findings. The earlier review of a superseded branch also identified pre-start legacy fixtures, free-prose delegation detection, command normalization and missing approval paths. Check these corrections. Prioritize concrete remaining defects against the acceptance criteria. Do not run checks, tests or builds on this Mac. Review the phase-1 diff against the approved spec, cases and #323 plan. Can weakened or missing evidence gain approval in either workflow or either plugin? Check historical compatibility, GND consumer and parity catalog, and identify concrete refactoring needs. Scope phase 1 to intent and binding. Live evidence and scope changes belong to phases 2 and 3.

## The change under review

The work from `19e410db97ac75fe24cf676fa8a12e15c448d1ae` to the working tree at `8493b77320bb`. Its diff is `.planning/milestones/objective-coverage/notes/reviews/phase-1-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r2/diff.patch` | `e6a832526e43e0a9119b5ff53fe01c62528da8b1dbec057270965dad45bfa9ef` |
| `.claude/settings.json` | `c8540b1148f6dd35e18aa1720e53cf7ea434e678caaffa959d509764216a1246` |
| `.devtools/components/COMPONENTS.md` | `edf13591abebf9e4bd11928e950d0495d94b137706f6a3a57222961572142c71` |
| `.devtools/components/modules/_root.md` | `1b330b5a845e03f796d220ed5d4bb82c3ab3279f342dd0fb1e6ecdb866f2dd62` |
| `.devtools/components/modules/skills.md` | `ecf8a35e26c4a838c20aaed390d18332a64ccf9b3fc042e3b6ca663f8a4ae9a7` |
| `.devtools/components/verification.json` | `cab0081e9031dc288832d7d3ea5e509801b5fce4e71826e3b09e4223345aa4f7` |
| `.devtools/reach-evidence.json` | `65b55191ec2a84e72b88daa4b42518688002930925e24a2a562cb27834396fd3` |
| `.planning/milestones/objective-coverage/notes/phase-1-REACH-START.json` | `932c6798dc275d18adbca1b28d5608eef712024dad54675dbc9bb35d0ce01b15` |
| `.planning/milestones/objective-coverage/notes/phase-1-approval.json` | `94b383827563f9476c9962474a2aaa9db9abe095ee16cc03f31fd58f7a8eb61e` |
| `.planning/milestones/objective-coverage/notes/phase-1-progress.json` | `b4029a963dffa11fc24f27eb966172f8a90ed54e5f3c274ed1098a7aff777d05` |
| `.planning/milestones/objective-coverage/notes/phase-1-ruling.md` | `55f72322974b50a406e6e2ed800299623217a254f1c45fe37ea900c4a343d758` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/BRIEF.md` | `c78bed3548d69f217f849232e6ca5b2761c8476b7e6046634f2e13e243a398d8` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/FINDINGS.md` | `98921afa2fb87128acc49c74a1665605a93c1d41e05871ea25bc0a9e3c88b9a6` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/brief.json` | `adcfe47fb844536c4520bb12696f40fa75572fc0e98055fed182d969690d807a` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/diff.patch` | `371815e75264d47917e2143e93076649d2350f84fa57e916238e2e835aa5ac86` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/review.md` | `bd96e1be9ad7216b0bee5bdcf9def94246fcc67125595f69cef2d2e8290524dd` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/run.json` | `d1b0e28838eda520756bcf94679a440390cd0ccfad51be9cdb1eac6790c90060` |
| `devtools/PLUGIN_VERSION` | `52f0f7238f6b810629ffd4feb4abfd7c5bc147dbd1372191f8843b2016db5c39` |
| `devtools/plugin_parity.py` | `5ff324ef8fd2b789a4333a2de8ac78cea97d00d0154141c94b129805eb611f6f` |
| `docs/milestone.html` | `57fc54d10372b894ecc537e1d6917e53a440e8e1d3e27ac08779b627f53b63e5` |
| `docs/phase.html` | `76ee6ef1d2f043a54c71cb26aa4de9eb3f4d235e764b95f4e5d124ee54378099` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `354d4422a4b7a5d8c54a0c341888d9a8a034e8c6b2389ed20b1e3f076eb56fba` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `a2735f28d4f38a91a7aa15270de999b67e1d79f14ca857babf48a38f11739fb2` |
| `plugins/dvtm/skills/coders/scripts/usage_capture.py` | `050fbf6a6a80b54290ce05242d72cbe884cefd46f9ac5651bc909571b58bbb38` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `8f61ce6b3064b995555e54e5c503c91f3b79abd0d9d850f0b82bd1dfd65fad27` |
| `plugins/dvtm/skills/commit-checks/scripts/governed.py` | `97a9530b0de10f02db388c9dbb8a6ff751f46916a54f4ed34b6afcbbfb81668a` |
| `plugins/dvtm/skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `plugins/dvtm/skills/components/scripts/rules_check.py` | `0d8affa00a20db7ddea943593f1dc62ced4bbd8c330c1f8f36fd8403bee37794` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `76d101a19b978c066b2a542ddafa0bf0564f367165314315d7e39b7b23aacc4d` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py` | `e6ffbedaced7258779c2f15ed394d12b30658fd4a78d933e496dd8d876aa034d` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `43e5f463aebf9e847d617ff6b7ac68688ed7a115cb9e4e806ef89448bbe268f6` |
| `plugins/dvtm/skills/process-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `90ecb882f4135caa229789b016a65ad1dbf7f5664882ed2f4d1e38cc685b5c4b` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `135b63b5fdca6d51e775671adbd55c5c777aacb463ae08756a18a2df22c4ba90` |
| `plugins/dvtm/skills/process-phase/scripts/review_tool.py` | `e6ffbedaced7258779c2f15ed394d12b30658fd4a78d933e496dd8d876aa034d` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `af07003027990f07f14af632ae15ea0ebbfebc83bb162960f1ae7b12ee470fd1` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `43e5f463aebf9e847d617ff6b7ac68688ed7a115cb9e4e806ef89448bbe268f6` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `90ecb882f4135caa229789b016a65ad1dbf7f5664882ed2f4d1e38cc685b5c4b` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `135b63b5fdca6d51e775671adbd55c5c777aacb463ae08756a18a2df22c4ba90` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `9aba79fc5eb1a5fca74d079994cbbc3b92f3062eae4204b3ccbca857522deab0` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `80af0e0ec52782898e07533c5aaba2c8d41095d7f367ce3fb510af209583e3fa` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `a2735f28d4f38a91a7aa15270de999b67e1d79f14ca857babf48a38f11739fb2` |
| `plugins/dvtp/skills/coders/scripts/usage_capture.py` | `050fbf6a6a80b54290ce05242d72cbe884cefd46f9ac5651bc909571b58bbb38` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `8f61ce6b3064b995555e54e5c503c91f3b79abd0d9d850f0b82bd1dfd65fad27` |
| `plugins/dvtp/skills/commit-checks/scripts/governed.py` | `97a9530b0de10f02db388c9dbb8a6ff751f46916a54f4ed34b6afcbbfb81668a` |
| `plugins/dvtp/skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `plugins/dvtp/skills/components/scripts/rules_check.py` | `0d8affa00a20db7ddea943593f1dc62ced4bbd8c330c1f8f36fd8403bee37794` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `152fb3fab33baa51a8d1c7d82989bf7a300005ad68ff9223c2aae48ba4031509` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py` | `e6ffbedaced7258779c2f15ed394d12b30658fd4a78d933e496dd8d876aa034d` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `4b54c386bb1e26a3f9f0db032748c099d2422f7b799df1c98b0e2601fe62f3c3` |
| `plugins/dvtp/skills/process-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `90ecb882f4135caa229789b016a65ad1dbf7f5664882ed2f4d1e38cc685b5c4b` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `135b63b5fdca6d51e775671adbd55c5c777aacb463ae08756a18a2df22c4ba90` |
| `plugins/dvtp/skills/process-phase/scripts/review_tool.py` | `e6ffbedaced7258779c2f15ed394d12b30658fd4a78d933e496dd8d876aa034d` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `78eedbc6b60360455af6220327aacf793fe86e1c60375aa13d9ee87b6cb8cf37` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `4b54c386bb1e26a3f9f0db032748c099d2422f7b799df1c98b0e2601fe62f3c3` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `90ecb882f4135caa229789b016a65ad1dbf7f5664882ed2f4d1e38cc685b5c4b` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `135b63b5fdca6d51e775671adbd55c5c777aacb463ae08756a18a2df22c4ba90` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `d0f7f9f934c42e2298780b5534f73d7046e002609b4bfb4384a0d78835397a42` |
| `skills/coders/references/gnd-decisions.json` | `a793472e1f85b3e48c7f827f8f935f946b2ec72c166e0bfb19647aea7e4dd0fc` |
| `skills/coders/scripts/usage_accounting.py` | `a2735f28d4f38a91a7aa15270de999b67e1d79f14ca857babf48a38f11739fb2` |
| `skills/coders/scripts/usage_capture.py` | `050fbf6a6a80b54290ce05242d72cbe884cefd46f9ac5651bc909571b58bbb38` |
| `skills/commit-checks/scripts/governed.py` | `97a9530b0de10f02db388c9dbb8a6ff751f46916a54f4ed34b6afcbbfb81668a` |
| `skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `skills/components/scripts/rules_check.py` | `0d8affa00a20db7ddea943593f1dc62ced4bbd8c330c1f8f36fd8403bee37794` |
| `skills/milestone/process-phase/SKILL.md` | `15c6b88e5c04ef6de5257b9a81051affd40ba78df2ca84f910b80e0601496262` |
| `skills/milestone/process-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `e6ffbedaced7258779c2f15ed394d12b30658fd4a78d933e496dd8d876aa034d` |
| `skills/milestone/start-milestone/SKILL.md` | `1f33a72ba07dea98b7d23a4d59d25d528f3c29185ca59521d41e4b7aff3d79bf` |
| `skills/phase/process-phase/SKILL.md` | `780f0586e6ca34041a47e0638d33823628eabdcea58937875acd4e5ab31851b6` |
| `skills/phase/process-phase/references/plan.md` | `337a3176abc5f2c406bcb884dc2e20c2eeb451e1e2e63c107b04e245ad61e570` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `90ecb882f4135caa229789b016a65ad1dbf7f5664882ed2f4d1e38cc685b5c4b` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `135b63b5fdca6d51e775671adbd55c5c777aacb463ae08756a18a2df22c4ba90` |
| `skills/phase/process-phase/scripts/review_tool.py` | `e6ffbedaced7258779c2f15ed394d12b30658fd4a78d933e496dd8d876aa034d` |
| `tests/fixtures/plugin-parity/cells.json` | `a263b1f362ccc15de0b703efee44001d2fdc35f4c10d45eca698921e4b8358b5` |
| `tests/fixtures/plugin-parity/documents.json` | `dfd38957c8e4da51b28f5b8a4634b61d2839ba7f082e126a8fef73f9ede62107` |
| `tests/test_governed_completion.py` | `691a935e45d432bce2fdaa7674e0b6447889a984e8722cea163a90daa120979c` |
| `tests/test_objective_coverage.py` | `1c0483aac14c50c7f378c58448cb6c480f40420584d8a733f387dc9221199214` |
| `tests/test_objective_repairs.py` | `b1b82b63eb6834793693d00098646a98dd198c62aa6b5feda77b618bc0a95f0e` |
| `tests/test_tools.py` | `26ac8dd27d0c0ef9ae0ee6bf26318f2cd395867467735b87e6d4243dda204334` |
| `tests/test_usage_capture.py` | `084c05b324ee048ba0bda201575d108f4a65027548d916d72b0bd84e9429031e` |
| `.planning/milestones/objective-coverage/notes/phase-1-spec.md` | `c75279560fb808364713e997e4fc5ff35347600bbe7b66bd7e1b4963877d2bb2` |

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
