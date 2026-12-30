# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Read only. Do not execute any code under review, including extracted functions. The owner ruled on F5: require independent source comparison for delegated roadmap approvals and allow explicit owner confirmation for manual approvals. Review the full current phase including repairs to the three prior rounds. Check the five r3 repairs against the spec and identify any remaining concrete blocker. They cover legacy and converted roadmap fixtures, separate gate diagnostics, manual gap confirmation bound to the plan set, correcting rejected milestone declarations, the pinned GND requirement and Verify grammar. The owner authorized one further review. Prioritize concrete remaining defects against the acceptance criteria. Do not run checks, tests or builds on this Mac. Review the phase-1 diff against the approved spec, cases and #323 plan. Can weakened or missing evidence gain approval in either workflow or either plugin? Check historical compatibility, GND consumer and parity catalog, and identify concrete refactoring needs. Scope phase 1 to intent and binding. Live evidence and scope changes belong to phases 2 and 3.

## The change under review

The work from `19e410db97ac75fe24cf676fa8a12e15c448d1ae` to the working tree at `6f377f864268`. Its diff is `.planning/milestones/objective-coverage/notes/reviews/phase-1-r4/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r4/diff.patch` | `a9efbd7347586421fd205b4aea2e74aabcde6136a8ea9f1f3277a843aeefae10` |
| `.claude/settings.json` | `c8540b1148f6dd35e18aa1720e53cf7ea434e678caaffa959d509764216a1246` |
| `.devtools/components/COMPONENTS.md` | `35f381c1e54f3507d76b4e4c722a3d19376b581ef94d70f793cb0e2d7ef854fb` |
| `.devtools/components/modules/_root.md` | `1b330b5a845e03f796d220ed5d4bb82c3ab3279f342dd0fb1e6ecdb866f2dd62` |
| `.devtools/components/modules/skills.md` | `7692465d310ba2d10621510d22f90ec0a811a2dccaec224d8befec8b59db04a3` |
| `.devtools/components/verification.json` | `d1067f741a5959ded942c507ec4b2d6c58431c1db5f4f4c8edf04b2d38f0c8ea` |
| `.devtools/reach-evidence.json` | `0aa8d42839f8eb1c4cf90adfa0d1657de91404bf012a590462db0767c41a5b37` |
| `.planning/milestones/objective-coverage/notes/phase-1-REACH-START.json` | `932c6798dc275d18adbca1b28d5608eef712024dad54675dbc9bb35d0ce01b15` |
| `.planning/milestones/objective-coverage/notes/phase-1-approval.json` | `7e5fe6fdcb0b8e6f7a52c87abe953b69a55357800aa9a1378a3d316b00da4626` |
| `.planning/milestones/objective-coverage/notes/phase-1-progress.json` | `f48c7b8dd9fdd0bd819647e52d21c86d920cc85e30b24920fd683bea4f55975b` |
| `.planning/milestones/objective-coverage/notes/phase-1-ruling.md` | `1ea5e858039067963389c21d23fb84ff8f7e60edaf3a6acfa79cbe8deb2f7d7f` |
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
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r3/BRIEF.md` | `ba5f5a11471f46378388f3fb13e1ac521b9fc255edafa06b906ec90e2d37b5c0` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r3/FINDINGS.md` | `6082f13183d74942f8089e10286a27d37ecb8fcdbfd4d877e728e590ad94a820` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r3/brief.json` | `70864df1b1092b8cfc419d05e07d445743ef68afc5068e1c98f17fd0a0afc49f` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r3/diff.patch` | `7c1b09a21a3ab09928b7c51039c2eecd91dd217e922bc5e1be2110474b5a9a88` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r3/review.md` | `a855151d0c93cd6c68c34d832486d9621a2f256a7987a6ddea815682139948e8` |
| `.planning/milestones/objective-coverage/notes/reviews/phase-1-r3/run.json` | `19c9b5045704fb9a0f303eb1978b32b651dd0d5693fc515d89fb47e201ecd3f3` |
| `devtools/PLUGIN_VERSION` | `52f0f7238f6b810629ffd4feb4abfd7c5bc147dbd1372191f8843b2016db5c39` |
| `devtools/plugin_parity.py` | `5ff324ef8fd2b789a4333a2de8ac78cea97d00d0154141c94b129805eb611f6f` |
| `docs/milestone.html` | `671dadc3c031e5cb7fe57eb3cc2c2de682eaea5d71fb383d659cf8b05cc8bee2` |
| `docs/phase.html` | `ebda8b24a18900f46289bc1f02585fc64289696f6a67078e7a0f68ec83fa2417` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `354d4422a4b7a5d8c54a0c341888d9a8a034e8c6b2389ed20b1e3f076eb56fba` |
| `plugins/dvtm/skills/coders/SKILL.md` | `0a348e63a5f9feaff019b1a6104499ab62df3eb4cc03670c464a1e75ae6c9116` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `d8586ddd7f869346798e67265a5e76dcdb209e5d0c0e63eb95e030cfe88dce47` |
| `plugins/dvtm/skills/coders/scripts/usage_capture.py` | `050fbf6a6a80b54290ce05242d72cbe884cefd46f9ac5651bc909571b58bbb38` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `f880162310791f8376937cfbfe922648a315c2bbc643808fecb7f62d1b34f752` |
| `plugins/dvtm/skills/commit-checks/scripts/governed.py` | `97a9530b0de10f02db388c9dbb8a6ff751f46916a54f4ed34b6afcbbfb81668a` |
| `plugins/dvtm/skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `plugins/dvtm/skills/components/scripts/rules_check.py` | `d9039f7bdd0500fb6316b07b397778aee567f08eec7bd61f76e33fc52313b703` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `7150758fad0b186094dd428e7f2fdc04b53d7fd4f5ef0b7685fb3e837acdf07f` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `plugins/dvtm/skills/process-phase/references/plan.md` | `c73e8502aa889f266bd2187036f407efa27f6f226412b405b17c880680cf14d1` |
| `plugins/dvtm/skills/process-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `15d36aee0df4f0fc81ae1520171d93e74dd795ffda5bd75fd7d5161be69a4edb` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `8c0cbe4d97f110fe343c5bad260cce498f1bcd704f94f2919091b32353fd8e39` |
| `plugins/dvtm/skills/process-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `plugins/dvtm/skills/process-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `plugins/dvtm/skills/process-phase/templates/DISCUSSION-LOG.md` | `dcecc467e63996f12380b4b45935c31d7a67b3890dafd1b29f04ca9b7b9cd5c2` |
| `plugins/dvtm/skills/process-phase/templates/PLAN.md` | `73cd01097c30abac3ca85af71c56389708234e1a6665d2a784bd1f17da8c97fc` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `5ab9239857ec13aa6937f8772a7ce598f7f414d4854bf11ffd8cd18d05c06477` |
| `plugins/dvtm/skills/process-roadmap-phase/references/plan.md` | `c73e8502aa889f266bd2187036f407efa27f6f226412b405b17c880680cf14d1` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `15d36aee0df4f0fc81ae1520171d93e74dd795ffda5bd75fd7d5161be69a4edb` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `8c0cbe4d97f110fe343c5bad260cce498f1bcd704f94f2919091b32353fd8e39` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/DISCUSSION-LOG.md` | `dcecc467e63996f12380b4b45935c31d7a67b3890dafd1b29f04ca9b7b9cd5c2` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PLAN.md` | `73cd01097c30abac3ca85af71c56389708234e1a6665d2a784bd1f17da8c97fc` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `82d3c8369c369dbb7c825532db441162de455ddc241b9ea01b09335eb9ab7ec3` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `80af0e0ec52782898e07533c5aaba2c8d41095d7f367ce3fb510af209583e3fa` |
| `plugins/dvtp/skills/coders/SKILL.md` | `234fa205cbcaaa6e395d1b1aaa75823ced8dc231013f7ecbcdc83eaac02bd4b2` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `d8586ddd7f869346798e67265a5e76dcdb209e5d0c0e63eb95e030cfe88dce47` |
| `plugins/dvtp/skills/coders/scripts/usage_capture.py` | `050fbf6a6a80b54290ce05242d72cbe884cefd46f9ac5651bc909571b58bbb38` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `f880162310791f8376937cfbfe922648a315c2bbc643808fecb7f62d1b34f752` |
| `plugins/dvtp/skills/commit-checks/scripts/governed.py` | `97a9530b0de10f02db388c9dbb8a6ff751f46916a54f4ed34b6afcbbfb81668a` |
| `plugins/dvtp/skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `plugins/dvtp/skills/components/scripts/rules_check.py` | `d9039f7bdd0500fb6316b07b397778aee567f08eec7bd61f76e33fc52313b703` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `69112f86b62ee7b977399aae5a83a39c1609b575e9a6f409075f472493853bae` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `plugins/dvtp/skills/process-phase/references/plan.md` | `8f1a2fc3bf1ba0a9da998256a9db93f76b1c764d1f86ae14c0cf0ba58cdbbee9` |
| `plugins/dvtp/skills/process-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `15d36aee0df4f0fc81ae1520171d93e74dd795ffda5bd75fd7d5161be69a4edb` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `8c0cbe4d97f110fe343c5bad260cce498f1bcd704f94f2919091b32353fd8e39` |
| `plugins/dvtp/skills/process-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `plugins/dvtp/skills/process-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `plugins/dvtp/skills/process-phase/templates/DISCUSSION-LOG.md` | `dcecc467e63996f12380b4b45935c31d7a67b3890dafd1b29f04ca9b7b9cd5c2` |
| `plugins/dvtp/skills/process-phase/templates/PLAN.md` | `73cd01097c30abac3ca85af71c56389708234e1a6665d2a784bd1f17da8c97fc` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `d5677b8452842959b245909c77724f93c454babdb7d37efeee199303e225e1f8` |
| `plugins/dvtp/skills/process-roadmap-phase/references/plan.md` | `8f1a2fc3bf1ba0a9da998256a9db93f76b1c764d1f86ae14c0cf0ba58cdbbee9` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `15d36aee0df4f0fc81ae1520171d93e74dd795ffda5bd75fd7d5161be69a4edb` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `8c0cbe4d97f110fe343c5bad260cce498f1bcd704f94f2919091b32353fd8e39` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/DISCUSSION-LOG.md` | `dcecc467e63996f12380b4b45935c31d7a67b3890dafd1b29f04ca9b7b9cd5c2` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PLAN.md` | `73cd01097c30abac3ca85af71c56389708234e1a6665d2a784bd1f17da8c97fc` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `cf75541be62276ed4934fc2dc3f8bcc12e918c6298f3bd7e246b4f3426525572` |
| `skills/coders/SKILL.md` | `4c314762c286e2465016d3d2d7b6aa413149aa95ba2c7065bf5abc7e65fe0119` |
| `skills/coders/references/gnd-decisions.json` | `46d10de7d3b80f49e13f38a27ae6132543df950213e5c41aca60e0095200a81f` |
| `skills/coders/scripts/usage_accounting.py` | `d8586ddd7f869346798e67265a5e76dcdb209e5d0c0e63eb95e030cfe88dce47` |
| `skills/coders/scripts/usage_capture.py` | `050fbf6a6a80b54290ce05242d72cbe884cefd46f9ac5651bc909571b58bbb38` |
| `skills/commit-checks/scripts/governed.py` | `97a9530b0de10f02db388c9dbb8a6ff751f46916a54f4ed34b6afcbbfb81668a` |
| `skills/components/references/phase-prerequisite-rules.json` | `725c7aecbdc8f3723446e1bfbc142dc4d2f8bfc9d172f88552816689bb19a120` |
| `skills/components/scripts/rules_check.py` | `d9039f7bdd0500fb6316b07b397778aee567f08eec7bd61f76e33fc52313b703` |
| `skills/milestone/process-phase/SKILL.md` | `460086d1fbad92e4109690a7399903514bb1ea36c4ea40f518d9e2eb8a876dd6` |
| `skills/milestone/process-phase/references/review-convergence.md` | `3b2714e84c4313a6226bd0015d41992ad4b79443e62cdedcd17df1c3c322e488` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `skills/milestone/start-milestone/SKILL.md` | `3f02450c4064814c8c4aa874c60f632939d23883f8c8368cb2bcc91934d1a086` |
| `skills/phase/process-phase/SKILL.md` | `02b7d6e5f6d910f880050b7cc4d8099691d4253a7bfb6c00acfc4f1e0db53046` |
| `skills/phase/process-phase/references/plan.md` | `2fc83272a7af962a645675cea870dabe5c4d759f1cd8323a34b3df34f79cd68c` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `15d36aee0df4f0fc81ae1520171d93e74dd795ffda5bd75fd7d5161be69a4edb` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `8c0cbe4d97f110fe343c5bad260cce498f1bcd704f94f2919091b32353fd8e39` |
| `skills/phase/process-phase/scripts/review_tool.py` | `ec1fe66e3d4b119554c37bbade41f38f92b3eebc934e50a903631080d31ae713` |
| `skills/phase/process-phase/templates/CONTEXT.md` | `90fc1948063c39f0f840910bf313239fd999285109ec2e71c9b245b3e659f9b7` |
| `skills/phase/process-phase/templates/DISCUSSION-LOG.md` | `dcecc467e63996f12380b4b45935c31d7a67b3890dafd1b29f04ca9b7b9cd5c2` |
| `skills/phase/process-phase/templates/PLAN.md` | `86526ed109a37062c96e06d50a5c54c2e794c494d002ce52c360a9684f75ff3e` |
| `tests/fixtures/plugin-parity/cells.json` | `a263b1f362ccc15de0b703efee44001d2fdc35f4c10d45eca698921e4b8358b5` |
| `tests/fixtures/plugin-parity/documents.json` | `4dc5992af1e8cfcef0cc522a2e9005a4eb24ee455c18283264eedec1e7afc0f8` |
| `tests/test_from_gsd.py` | `d530b48d27575ef17335051aed2c054f4e07ca640af0d177eef4c49b2a211c07` |
| `tests/test_governed_completion.py` | `6ec0f516b7c61cf18669ec2cc43bd22cac64d1dabae52fbae968e6e688dd5e33` |
| `tests/test_objective_coverage.py` | `2a6bb399b8e9bbd89b080236d2ddeb40952eadb77583bd591b03cddad8fd611f` |
| `tests/test_objective_repairs.py` | `e5f7eca9c9857a5f707ac4fb0691625d391b67e5ae32e2eb629bde7934406c36` |
| `tests/test_tools.py` | `621584d25ea4811261b010ed0725de829532c519ff300c39b967ab2a17bd9757` |
| `tests/test_usage_capture.py` | `084c05b324ee048ba0bda201575d108f4a65027548d916d72b0bd84e9429031e` |
| `tests/test_wave_index_proof.py` | `151195b865eacaf33f83aced38bc9845a16661423d120776aa1282bc86c60ac7` |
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
