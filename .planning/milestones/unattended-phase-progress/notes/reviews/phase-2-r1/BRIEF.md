# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does phase 2 meet its approved criteria, including wrong inputs, both installed copies and all selected controls? Review the diff against its base and the spec, including changes to the observations and their callers. Stay read-only, no live launches. Report findings as F1. etc. on separate lines and give a final verdict.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The current owner grant, checkout, scope, CLI identification and capacity are enforced before any authorized effect. No unsupported spend or overlap authorizes an attempt.
- C2. Fresh, exact entry precedes any write in the measured Codex controller. It checks a matching observed terminal and disallows stale or unmeasured continuation.
- C3. Both installers, probes, consumers and documentation preserve scope and privacy. The trusted external coordinator owns actual consent, cross-unit arithmetic and time bounds.

## The change under review

The work from `fd8a6fca2d442a065f90543ef384337f6e5dad07` to the working tree at `d3aa93262701`. Its diff is `.planning/milestones/unattended-phase-progress/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/unattended-phase-progress/notes/reviews/phase-2-r1/diff.patch` | `3e8a1740be6a757f53939b5090215837ed00286143179d2d389d2be7892fdf5a` |
| `.devtools/components/COMPONENTS.md` | `d8adeead757a8d56849253b4f55a54f9a294d9f5bfce16af654127b18a7e3e00` |
| `.devtools/components/decisions/6f23ee24377a4ac888fde8211d143e37.json` | `efaf0ea57051e559072545108b6d53cb51aae17319b73fae691a3f9989f8a11c` |
| `.devtools/components/decisions/ad88d2ad45b748969a64331fab9bc386.json` | `fe90eca955d30becff7e3054768e0f0c8931e91cd1cdaf8a5cdd7372eab51003` |
| `.devtools/components/decisions/bae140ca40184bfaa2b77b9069710d46.json` | `1baf790ed06252841963fea393d8f8c4abeddd9f052bd08c85828af98ab3a26a` |
| `.devtools/components/decisions/cd2ef8e1e2d4427b857b596f6f378365.json` | `05a7e6610c95142b9931244f669c0fb2dee10da058b17f03f696ce2940e8e385` |
| `.devtools/components/graph.md` | `f4e92643c2a8a04aabbe4692cfaae6fc761facb10a2611f8a0a1af3e122d2876` |
| `.devtools/components/modules/_root.md` | `a622295eb87fdff36e1247cdbeeee9b1efa3b91d3d81db50bcb435a753929b21` |
| `.devtools/components/modules/skills.md` | `677dedc28759a678f5441ec5a7a335157ae370b250a8278ad95b83780de51993` |
| `.devtools/components/receipts/477295cf2f5a48beb3429d95de7524b3.json` | `0a7dc5f9efda08ced5feb6477cbb24464b1d22807da1fa37aee24d250078c069` |
| `.devtools/components/receipts/4b93fa50664b4959a002896b31e85c1e.json` | `68d62c6c54cf56418a33c1e7974ac9c7b95cb0a0b0910b089337e190eacc2f6d` |
| `.devtools/components/receipts/6269c03cb4104229b0c07fa7a9f352dc.json` | `7ac125a2f64e70bba4c4138bf4969365b0d6875b42002b7f78fda25db8221cd3` |
| `.devtools/components/receipts/80adaa24553f449086e3657d730bd386.json` | `66454824f81b78883e46f0cd32fffbde1992508a32926ed097ffd5d8c3630500` |
| `.devtools/components/receipts/b3420c56c784465492c1cd279d273f99.json` | `49d233805e5cbc3c792ad1cc80b231b806ef33e4890e7f909d327feaa19d98b1` |
| `.devtools/components/receipts/d5060a67fa4b46298cf94f03a2391a54.json` | `ec2a1e91c4238afde123aff8b73605870640f20e0f5d14c5c51fc1449cf38a73` |
| `.devtools/components/receipts/ea2b0576feef43c094651ff460c8bd0a.json` | `3a0d005ae8f7d42bb6cf92f6f00610ba8b94b44074af3829638d43a1bec5eb2d` |
| `.devtools/components/receipts/f2057af75e0044f2b9b044535abe6201.json` | `1a4e646c9604adfd4527445e2b0f96276e48181a65a52c58249dd8187e2749ef` |
| `.devtools/reach-evidence.json` | `2373ff63c4f5435e8ca2cbe095db768a1a3460b264ba8c046626d39aee682eee` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-2/admission.json` | `dedb31b8ee85c87ee064c42ab5df172b88342e4fde03889b11db2bddfccf5b26` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-2/pilot.md` | `052f7e1bc4edbf11a7f1ffe43b66c015be713adce5039c25a9cb7f5c30e2d861` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-2/readiness.json` | `e01f66d1b0f66dca7ffc4a23ac7e65d9c80b3fb040d5b9cf282ecefc3af68b37` |
| `.planning/milestones/unattended-phase-progress/evidence/phase-2/reuse.json` | `7f1049d8c4fcc40950594bb29a4a2f3ac02fc3dcc2ac9cdce68efdcdc2cfdb57` |
| `.planning/milestones/unattended-phase-progress/notes/auto-intake.md` | `01d77bb1dd14b3fd98266bb928a3b208655fbf9cb75dfa661e8440161b523a39` |
| `.planning/milestones/unattended-phase-progress/notes/phase-2-REACH-START.json` | `135bcc6436cb2596bc592d51d2125260e90746accede071d768aa84fd0a46510` |
| `.planning/milestones/unattended-phase-progress/notes/phase-2-corpus/README.md` | `ac0f476da27bfacdca17850e7089db38b45f69956a2a59c16b9a561811e485f2` |
| `.planning/milestones/unattended-phase-progress/notes/phase-2-ruling.md` | `7a318807f3a9d7af453be9d99b236ddaa79e98201f0ef1ebee46565fb114e53b` |
| `.planning/milestones/unattended-phase-progress/notes/phase-2-spec.md` | `8b3b9695f972bed193dc6f5ee9050ba23a479221996fc36f287b76546918a9ca` |
| `devtools/PLUGIN_VERSION` | `bb3db68c7005dee2ba048079b9eb034320aaeef59a16196d7b5b3b22f559d2c6` |
| `devtools/ci_local.sh` | `eb565f80d405aafc325ce13b92f08b66dabbfdf56df0479f02cbe43078cf9042` |
| `devtools/plugin_inventory.json` | `2ea18861bd11623639bc8eb1b49770af421b5c4f4407b4733760b82e00227d6c` |
| `devtools/plugin_parity.py` | `fa80b9e0293b5825caafb1c5fca1ee7e36e45c15044c151934afede85be45858` |
| `devtools/release_plugins.py` | `6cc4411ff901ab124bf3a30bb52fe95e81052c22e988353d6ae8627ed5cc0c53` |
| `docs/coders.html` | `3fa292fb170fa87c6a1a719521ec47c6018f93d792eb97200e09284731ff520a` |
| `docs/token-accounting.html` | `979b19421529dafe405d6369ec6a3d15e14ac9c0ce0fbac271921a8f161095e7` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `78a5d78529940e4f71e8cd1276bc81c1ac89c9fc227ee8ebf22eff21a1aaeb5b` |
| `plugins/dvtm/skills/coders/SKILL.md` | `cde72da8e8180d2dc9458c17ce48266049d0f9bf8d7b1505bba6286fc2c60283` |
| `plugins/dvtm/skills/coders/scripts/usage_controller.py` | `b215f1cb8d8d3ade3770079139dba97fe400f0e03c00ffc6f1148e01b7c2c3c0` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `0438d53e2bccad6bc28e90120f18d33b99a8bca5d08197060a75cfcaa67a16b7` |
| `plugins/dvtp/skills/coders/SKILL.md` | `5cf4402aaa861fe8090b6a40486763bdc8b29eb881ded5dfcccfea40fc5fa820` |
| `plugins/dvtp/skills/coders/scripts/usage_controller.py` | `b215f1cb8d8d3ade3770079139dba97fe400f0e03c00ffc6f1148e01b7c2c3c0` |
| `skills/coders/SKILL.md` | `4d326ab02557f123d81677d9db9bfbe429b85b6b4908ecdc1d36764e1b5e0c72` |
| `skills/coders/scripts/usage_controller.py` | `b215f1cb8d8d3ade3770079139dba97fe400f0e03c00ffc6f1148e01b7c2c3c0` |
| `tests/fixtures/plugin-parity/cells.json` | `416925c7668c1a3877f857524141e4b9c22040910d3dac76e6ca97d263cd3583` |
| `tests/test_plugin_parity.py` | `fce00b20198b5f4979e30a8e2a437ab3db20be595423b9c53e63e44b83e40e72` |
| `tests/test_plugins.py` | `23f6d06cd68e9ca6cc62d9b073951bbed01329e594ab79f37e9925be795012ad` |
| `tests/test_release_plugins.py` | `9a16f6d3bf2add40b5bb67ecbfdb3954ec9edce40a8fa2af37a121d40658bd90` |
| `tests/test_usage_controller.py` | `ff3e4fc6f6e1be8d34a44b7718c219576f85c9b6af3b1c39e448c33f5a57e379` |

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
