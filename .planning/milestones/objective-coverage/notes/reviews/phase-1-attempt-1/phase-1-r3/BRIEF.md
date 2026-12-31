# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Read only. Do not execute any code under review, including extracted functions. The owner ruled on F5: require independent source comparison for delegated roadmap approvals and allow explicit owner confirmation for manual approvals. Review the full current phase including repairs to the twelve r1 findings and seven r2 findings. Confirm r2 repairs including historical authority checks, distinguishing setup refusal from actual proof failure, structured delegation, reviewer outcomes, template grammar, superseding owner confirmation and variance recorded in the ruling. The owner authorized this one further review. No code execution. Prioritize concrete remaining defects against the acceptance criteria. Do not run checks, tests or builds on this Mac. Review the phase-1 diff against the approved spec, cases and #323 plan. Can weakened or missing evidence gain approval in either workflow or either plugin? Check historical compatibility, GND consumer and parity catalog, and identify concrete refactoring needs. Scope phase 1 to intent and binding. Live evidence and scope changes belong to phases 2 and 3.

## The change under review

The work from `19e410db97ac75fe24cf676fa8a12e15c448d1ae` to the working tree at `a86951ac0359`. Its diff is `.planning/milestones/objective-coverage/notes/reviews/phase-1-r3/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r3/diff.patch` | `7c1b09a21a3ab09928b7c51039c2eecd91dd217e922bc5e1be2110474b5a9a88` |
| `.claude/settings.json` | `c8540b1148f6dd35e18aa1720e53cf7ea434e678caaffa959d509764216a1246` |
| `.devtools/components/COMPONENTS.md` | `803bb54999cf7769f7b5699f97187454fb725eebe143676d4e556adda22cd7b9` |
| `.devtools/components/modules/_root.md` | `1b330b5a845e03f796d220ed5d4bb82c3ab3279f342dd0fb1e6ecdb866f2dd62` |
| `.devtools/components/modules/skills.md` | `215f4800240601b94d4077343edb819a88e164579ae1fbf4c72fc959ac4415ea` |
| `.devtools/components/verification.json` | `0b4da93bf37fcc72916fdc9605b07b7b12074365e6027e63e0a98a23379d994a` |
| `.devtools/reach-evidence.json` | `2131ddf62f032602a04546dabe791cea0120b0f042151a32a2f2f9ce0035e1ea` |
| `.planning/milestones/objective-coverage/notes/phase-1-REACH-START.json` | `932c6798dc275d18adbca1b28d5608eef712024dad54675dbc9bb35d0ce01b15` |
| `.planning/milestones/objective-coverage/notes/phase-1-approval.json` | `a1e5a41e90a752d12e19240b3383bf27cd0bc7506efc370422ae0689dd019137` |
| `.planning/milestones/objective-coverage/notes/phase-1-progress.json` | `62869835958febf9dae13cd27f3ce1d88557a1c6f1f013980cf485315558eecb` |
| `.planning/milestones/objective-coverage/notes/phase-1-ruling.md` | `40c0da0b00bf69c75a1d44b5656e55249c7ea21329bed4fd8af5e80764e031d9` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/BRIEF.md` | `c78bed3548d69f217f849232e6ca5b2761c8476b7e6046634f2e13e243a398d8` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/FINDINGS.md` | `98921afa2fb87128acc49c74a1665605a93c1d41e05871ea25bc0a9e3c88b9a6` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/brief.json` | `adcfe47fb844536c4520bb12696f40fa75572fc0e98055fed182d969690d807a` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/diff.patch` | `371815e75264d47917e2143e93076649d2350f84fa57e916238e2e835aa5ac86` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/review.md` | `bd96e1be9ad7216b0bee5bdcf9def94246fcc67125595f69cef2d2e8290524dd` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r1/run.json` | `d1b0e28838eda520756bcf94679a440390cd0ccfad51be9cdb1eac6790c90060` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r2/BRIEF.md` | `274b768bcefdf509c6ba6e28b0bfd1de37134c0930bd627c55cf94c000c077e8` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r2/FINDINGS.md` | `a0e10a9060c99d487302da556bf5dc06e931a9c75a97a77fa45bec31702521d5` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r2/brief.json` | `2586cfb9d0595c3078f3579057fb986ad7336c3bc509179ce4b9782ef06a008d` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r2/diff.patch` | `e6a832526e43e0a9119b5ff53fe01c62528da8b1dbec057270965dad45bfa9ef` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r2/review.md` | `a15a71c2024078b2b40b953b1b3aa46f59b79abde0fd351a778962b0ccdce02d` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r2/run.json` | `ba56af7d2c31f7a82ba36192136e83d2ef1d3e3a9d10d3def14a6282d4499302` |
| `devtools/PLUGIN_VERSION` | `52f0f7238f6b810629ffd4feb4abfd7c5bc147dbd1372191f8843b2016db5c39` |
| `devtools/plugin_parity.py` | `5ff324ef8fd2b789a4333a2de8ac78cea97d00d0154141c94b129805eb611f6f` |
| `docs/milestone.html` | `57fc54d10372b894ecc537e1d6917e53a440e8e1d3e27ac08779b627f53b63e5` |
| `docs/phase.html` | `ce8da2b0470a7bc76aae73fb3ea344684968c260c0e435030e512bc60eef7eff` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `354d4422a4b7a5d8c54a0c341888d9a8a034e8c6b2389ed20b1e3f076eb56fba` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `a2735f28d4f38a91a7aa15270de999b67e1d79f14ca857babf48a38f11739fb2` |
| `plugins/dvtm/skills/coders/scripts/usage_capture.py` | `050fbf6a6a80b54290ce05242d72cbe884cefd46f9ac5651bc909571b58bbb38` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `520c13136729f1dde5dcd6dd77d602db3a05b962f1d98224a1b9723987d29e4c` |
| `plugins/dvtm/skills/commit-checks/scripts/governed.py` | `97a9530b0de10f02db388c9dbb8a6ff751f46916a54f4ed34b6afcbbfb81668a` |
| `plugins/dvtm/skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `plugins/dvtm/skills/components/scripts/rules_check.py` | `0d8affa00a20db7ddea943593f1dc62ced4bbd8c330c1f8f36fd8403bee37794` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `76d101a19b978c066b2a542ddafa0bf0564f367165314315d7e39b7b23aacc4d` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `c0e7e1efd47bc3faf27fa0c963b954b41cec13822a2ec7e7c05e3e3664e40b76` |
| `plugins/dvtm/skills/process-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `90ecb882f4135caa229789b016a65ad1dbf7f5664882ed2f4d1e38cc685b5c4b` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `c0a4bbee211567cb455fa56b058059d6fe8e8624ae882b883970a060cef1cdff` |
| `plugins/dvtm/skills/process-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `plugins/dvtm/skills/process-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `plugins/dvtm/skills/process-phase/templates/DISCUSSION-LOG.md` | `0d60aef8fa8135ebe4bbf7361640c0ae7ad57ddf7b105fd3cea5dec7f4e7f591` |
| `plugins/dvtm/skills/process-phase/templates/PLAN.md` | `73cd01097c30abac3ca85af71c56389708234e1a6665d2a784bd1f17da8c97fc` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `420e45fe345ef042241a65150294a482a9733f6bd5ae9343a97ad4701ea32ea8` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `c0e7e1efd47bc3faf27fa0c963b954b41cec13822a2ec7e7c05e3e3664e40b76` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `90ecb882f4135caa229789b016a65ad1dbf7f5664882ed2f4d1e38cc685b5c4b` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `c0a4bbee211567cb455fa56b058059d6fe8e8624ae882b883970a060cef1cdff` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/DISCUSSION-LOG.md` | `0d60aef8fa8135ebe4bbf7361640c0ae7ad57ddf7b105fd3cea5dec7f4e7f591` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PLAN.md` | `73cd01097c30abac3ca85af71c56389708234e1a6665d2a784bd1f17da8c97fc` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `9aba79fc5eb1a5fca74d079994cbbc3b92f3062eae4204b3ccbca857522deab0` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `80af0e0ec52782898e07533c5aaba2c8d41095d7f367ce3fb510af209583e3fa` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `a2735f28d4f38a91a7aa15270de999b67e1d79f14ca857babf48a38f11739fb2` |
| `plugins/dvtp/skills/coders/scripts/usage_capture.py` | `050fbf6a6a80b54290ce05242d72cbe884cefd46f9ac5651bc909571b58bbb38` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `520c13136729f1dde5dcd6dd77d602db3a05b962f1d98224a1b9723987d29e4c` |
| `plugins/dvtp/skills/commit-checks/scripts/governed.py` | `97a9530b0de10f02db388c9dbb8a6ff751f46916a54f4ed34b6afcbbfb81668a` |
| `plugins/dvtp/skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `plugins/dvtp/skills/components/scripts/rules_check.py` | `0d8affa00a20db7ddea943593f1dc62ced4bbd8c330c1f8f36fd8403bee37794` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `152fb3fab33baa51a8d1c7d82989bf7a300005ad68ff9223c2aae48ba4031509` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `f6242130613b7cc6973096afce25d7303e03ac3470926910a980847c46741eed` |
| `plugins/dvtp/skills/process-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `90ecb882f4135caa229789b016a65ad1dbf7f5664882ed2f4d1e38cc685b5c4b` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `c0a4bbee211567cb455fa56b058059d6fe8e8624ae882b883970a060cef1cdff` |
| `plugins/dvtp/skills/process-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `plugins/dvtp/skills/process-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `plugins/dvtp/skills/process-phase/templates/DISCUSSION-LOG.md` | `0d60aef8fa8135ebe4bbf7361640c0ae7ad57ddf7b105fd3cea5dec7f4e7f591` |
| `plugins/dvtp/skills/process-phase/templates/PLAN.md` | `73cd01097c30abac3ca85af71c56389708234e1a6665d2a784bd1f17da8c97fc` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `285a64d10c0640499fc8e876c6514f670bb900adcddb5183d7cbfc6369389e4b` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `f6242130613b7cc6973096afce25d7303e03ac3470926910a980847c46741eed` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `90ecb882f4135caa229789b016a65ad1dbf7f5664882ed2f4d1e38cc685b5c4b` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `c0a4bbee211567cb455fa56b058059d6fe8e8624ae882b883970a060cef1cdff` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/DISCUSSION-LOG.md` | `0d60aef8fa8135ebe4bbf7361640c0ae7ad57ddf7b105fd3cea5dec7f4e7f591` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PLAN.md` | `73cd01097c30abac3ca85af71c56389708234e1a6665d2a784bd1f17da8c97fc` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `d0f7f9f934c42e2298780b5534f73d7046e002609b4bfb4384a0d78835397a42` |
| `skills/coders/references/gnd-decisions.json` | `a793472e1f85b3e48c7f827f8f935f946b2ec72c166e0bfb19647aea7e4dd0fc` |
| `skills/coders/scripts/usage_accounting.py` | `a2735f28d4f38a91a7aa15270de999b67e1d79f14ca857babf48a38f11739fb2` |
| `skills/coders/scripts/usage_capture.py` | `050fbf6a6a80b54290ce05242d72cbe884cefd46f9ac5651bc909571b58bbb38` |
| `skills/commit-checks/scripts/governed.py` | `97a9530b0de10f02db388c9dbb8a6ff751f46916a54f4ed34b6afcbbfb81668a` |
| `skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `skills/components/scripts/rules_check.py` | `0d8affa00a20db7ddea943593f1dc62ced4bbd8c330c1f8f36fd8403bee37794` |
| `skills/milestone/process-phase/SKILL.md` | `15c6b88e5c04ef6de5257b9a81051affd40ba78df2ca84f910b80e0601496262` |
| `skills/milestone/process-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `skills/milestone/start-milestone/SKILL.md` | `1f33a72ba07dea98b7d23a4d59d25d528f3c29185ca59521d41e4b7aff3d79bf` |
| `skills/phase/process-phase/SKILL.md` | `192f164ffa4457151489aa63a39b747cddd3bbe49743f7b8679c23b35d9086dc` |
| `skills/phase/process-phase/references/plan.md` | `a64390fa969bb876be271a7c6c3f6f18e8e1c3185581ac3dcba077ef68aec4ac` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `90ecb882f4135caa229789b016a65ad1dbf7f5664882ed2f4d1e38cc685b5c4b` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `c0a4bbee211567cb455fa56b058059d6fe8e8624ae882b883970a060cef1cdff` |
| `skills/phase/process-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `skills/phase/process-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `skills/phase/process-phase/templates/DISCUSSION-LOG.md` | `0d60aef8fa8135ebe4bbf7361640c0ae7ad57ddf7b105fd3cea5dec7f4e7f591` |
| `skills/phase/process-phase/templates/PLAN.md` | `86526ed109a37062c96e06d50a5c54c2e794c494d002ce52c360a9684f75ff3e` |
| `tests/fixtures/plugin-parity/cells.json` | `a263b1f362ccc15de0b703efee44001d2fdc35f4c10d45eca698921e4b8358b5` |
| `tests/fixtures/plugin-parity/documents.json` | `3c6cfce953a00b21e3d55bb18965d659cd89b95e8d1694751580480a798aceca` |
| `tests/test_governed_completion.py` | `691a935e45d432bce2fdaa7674e0b6447889a984e8722cea163a90daa120979c` |
| `tests/test_objective_coverage.py` | `2a6bb399b8e9bbd89b080236d2ddeb40952eadb77583bd591b03cddad8fd611f` |
| `tests/test_objective_repairs.py` | `0000649cd84db4cf67f3f64f5e4565abfc64d670029f0eb2aa542dbdb365f5b5` |
| `tests/test_tools.py` | `9a7bf7ab5b7ea31309ec251652c664430c4cfaa1c1c7d40d64632218d886b411` |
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
