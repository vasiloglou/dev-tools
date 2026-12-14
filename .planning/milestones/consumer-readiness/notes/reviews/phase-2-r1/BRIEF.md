# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute G2 and independently review the sanitized issue attachment against the public evidence for overstatement and disclosure. Check roster coverage, linked checkouts, bounded manifest replay, isolation, false positives and parity. Supply minimal reproducible cases per finding. Use only worktree sources and disposable offline synthetic fixtures. No real consumer data or private settings, journals or transcripts. No network, paid tools, client changes or posting. Give verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The explicit roster reconciles, public output uses finite choices, supplemental observations stay scoped even if the pinned doctor refuses, recovery never claims full history, and no consumer scripts or private client state are used.

## The change under review

The work from `49d7b0c83acd7823e8b00eb91fbbe8a586968ba6` to the working tree at `e4bb9dd012bf`. Its diff is `.planning/milestones/consumer-readiness/notes/reviews/phase-2-r1/diff.patch`.
- new: .planning/milestones/consumer-readiness/evidence/phase-2/issue-attachment.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/consumer-readiness/evidence/phase-2/public.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/consumer-readiness/notes/reviews/phase-2-r1/diff.patch` | `0db1d14f49b5ab3fa07d9eab91a45f4ea0ddad652ae341ae726e1b90055955f9` |
| `.devtools/components/COMPONENTS.md` | `ffa8121a0d992b01812d46845670a6ecc9ab503bde73f239a84d6fe5db8e5887` |
| `.devtools/components/decisions/7c8076c0904c47aaaaa743d14cd3e49a.json` | `21d7d3912747a1034d866e12f0e906926c8fe7bdb99cec7f22d161f7a7bf276e` |
| `.devtools/components/decisions/edba1cc7357949bf95153340b9f8deed.json` | `fd8805e6985fda3018a4c3e314cf050e87c6f241a394ac3dae5abe7ac35e7ea2` |
| `.devtools/components/graph.md` | `d88f158c04dbd828305ad52f59f6ee6d2fe889757048f2265db58be2d4009b66` |
| `.devtools/components/modules/_root.md` | `cdb6af379eb0f8ff30020f43512d78fab5fdfe52724ab066eb0ac95b3793ae59` |
| `.devtools/components/modules/skills.md` | `df51ffd6f2c0a3a98c3418acbaa43dc58ce8cc77ebfc99727c97fbfa36b7067f` |
| `.devtools/components/receipts/15666e2e85cf4f5b9e52c63ccc969286.json` | `300ac3de94829852093e76ba9acbb42228a6c29d93c536836ffe5534a394f713` |
| `.devtools/components/receipts/2704a54252dc45c0bd33253fef378b7c.json` | `ecad6e5afe4c951de6566afb59330c886e87404f8ed733ad66c6953952549ad8` |
| `.devtools/components/receipts/2984779f176d4b4fbf2b1b536fa8d6f2.json` | `f5de1d25e1139fcfae1f10e75ea9679c072a183d01f68425ae9ec642e78663e3` |
| `.devtools/components/receipts/43ed253da78c42259793ef6d635f8a4b.json` | `3496f7d1fbeaf4931330f710711e41156d4027751bd2b23dc2d1004eb93aa4ea` |
| `.devtools/components/receipts/4993a32f9bf040e49e13f9f9c84de0c1.json` | `afcb8895b689f3b68dfe4fdd8beb89de08b0f00bbe8eac0c33bb4bf42a88ae96` |
| `.devtools/components/receipts/5926a747dd2e4676980f04c6094cad99.json` | `2393eda4ee3a1b66bfe60f71ee4f4566dbc9c44988485f9e5b51a9a815f6333b` |
| `.devtools/components/receipts/9d905426276748afa9190bc655b8deae.json` | `55f5b8ec4af25cd09564c31eb8aa9029b9dbedea88a02be88c2213901ddd1f86` |
| `.devtools/components/receipts/af1496852ef6470da6650a51a36d51c5.json` | `651b58da2f1eb143edd79801a4bc4e63bfab49d4ac7d480e3d325c075909c708` |
| `.devtools/components/receipts/beaac487189542c49dcc7c2584fc47d5.json` | `b5ed213ecbf78302df77edf3fb7dbef9861237cfd4563e24f8603fd12ab12251` |
| `.devtools/components/receipts/cc6fa25587594febbf3a7ac9f4020ffa.json` | `9e80648329012807973f7ce617292dd4889f56d885854808113f25c92bee8fd6` |
| `.devtools/components/receipts/d9850b78e4f5496a94b2f180cc48af3d.json` | `035177420388d74a8f3bb1e76137c35195dfdc351ad1821116c6e19d6963e1ad` |
| `.devtools/components/receipts/eea63e0465e34a6fba86560f44f28be9.json` | `023ad2fd9422f9761de7c85af4eb13c5eb9726706a6dd809e3f45a2f7009f7d1` |
| `.devtools/reach-evidence.json` | `1a3f0a7a38c503c041ee18665f47fe9b5f845e7900499da31f884928f3700392` |
| `.planning/milestones/consumer-readiness/evidence/phase-2/admission.json` | `f870262206a0ba5ee67830fc44c87b7c417dc7588f18fa98472d1450c0fb2956` |
| `.planning/milestones/consumer-readiness/evidence/phase-2/readiness.json` | `e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37` |
| `.planning/milestones/consumer-readiness/notes/phase-2-ruling.md` | `91d1f228a294ab68b91308bbdfc59117bf440419483e2addd70fe78a40d04628` |
| `.planning/milestones/consumer-readiness/notes/phase-2-spec.md` | `dd10d6963ac604a84861e57b5a914aaa5489b2fc13ddecc40277640deae34759` |
| `.planning/milestones/consumer-readiness/notes/phase-2/reach-start.json` | `9971cf488b2d5962ac47b1939f8a445e5c696fd12240d062ff5205bc5d33d8a3` |
| `devtools/PLUGIN_VERSION` | `3fa69719d0146f620eac46461ac7f66c9113fcab8daf858dc7ac4a6dcc5f599d` |
| `devtools/ci_local.sh` | `685b87796cbc7c5c6383089bdce9ed01c67006f4a68b4f191374322eaafbbbe6` |
| `devtools/plugin_inventory.json` | `06035dce3fbd5e1bd87a80cb2086602b7844cbc84eda35fab8a841c7691d20cc` |
| `devtools/plugin_parity.py` | `c6082414d9c177b3fbee2eb98335b810f14d2fe63db22003643757a108ee8003` |
| `devtools/release_plugins.py` | `109302e7be2526f8c3e937255b4ffddbc642502ad21ef927744d9a4123ba35fb` |
| `docs/adopt.html` | `bcf620c10fb30f63e45dc1c2fabbbe1ac70ca2c271e5c4b8eb7268a22e94886c` |
| `docs/token-accounting.html` | `152696a32ade441cd428900e8f500be054eafaa3b25924eab8385697cfee1be4` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `4cf9d13308b2bb76e6c50e25d475f146275376ff01e3a250ab1638eb137594ee` |
| `plugins/dvtm/skills/commit-checks/SKILL.md` | `d2f0f1c6d70c5ebe499a6678821d269b8bae4875346e955e26ca79609dfded1d` |
| `plugins/dvtm/skills/commit-checks/scripts/audit.py` | `30856895f70d5fd2722b362c8443229c85e440a96b8df383d46e93ea7bb247a5` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `8d0e9d218bc6b7e4ee2d07838c27e66fbdde6151fb0f6ee81963125c26f5eb64` |
| `plugins/dvtp/skills/commit-checks/SKILL.md` | `9588fbb1c8fef848f70683716ecc370bf1e8b263a58ac26ff2b3376c85025843` |
| `plugins/dvtp/skills/commit-checks/scripts/audit.py` | `30856895f70d5fd2722b362c8443229c85e440a96b8df383d46e93ea7bb247a5` |
| `skills/commit-checks/SKILL.md` | `49bb7bd6caf0ed39c72a464a2387ad03ddb0e03070200907fd1842dabb726152` |
| `skills/commit-checks/scripts/audit.py` | `30856895f70d5fd2722b362c8443229c85e440a96b8df383d46e93ea7bb247a5` |
| `tests/fixtures/plugin-parity/cells.json` | `1147949e8e31807d68fd1df042a62bdd891069ed4e485e76d5e3289a736b7a75` |
| `tests/test_consumer_audit.py` | `38cec8525c56b2eb94f454ba90adc64cc4f600f1bbbe570bdacf4ff314f00174` |
| `tests/test_consumer_audit_bounds.py` | `f3bfb04c690b7b7c463697dd7df0348071eb26cf6093596a8f5a5c0f18bd283a` |
| `tests/test_plugin_parity.py` | `bc6614f47b390c0109d7176a02c37c7fc2842178e5af30951667bd3f34a61f32` |
| `tests/test_plugins.py` | `743b57f89787c901eb5551a23a29fee51b2bea874aebd1c5b34c79f9af2230f0` |
| `tests/test_release_plugins.py` | `9a16f6d3bf2add40b5bb67ecbfdb3954ec9edce40a8fa2af37a121d40658bd90` |
| `.planning/milestones/consumer-readiness/evidence/phase-2/issue-attachment.md` | `deff535d2887bac74a52a3f15f2fcc15850fe9abed212a2cb4fdfa06092b1214` |
| `.planning/milestones/consumer-readiness/evidence/phase-2/public.json` | `dd275d35870a6ab5314a02249ee01291bc6985914a53133f936be8f3ad989984` |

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
