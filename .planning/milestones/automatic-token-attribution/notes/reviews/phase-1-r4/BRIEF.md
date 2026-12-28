# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Static review only. No executing project code, interpreter calls, tests, probes, network or writes, even if generic instructions suggest them. Use Read, Grep and Glob. Leave all reproductions to the driver on beast-3. Keep the response concise. Give each actual finding a unique F1. or F2. on its own line with impact and reproduction, and end with one explicit verdict. Recheck phase-1-r3 F1 through F4 in the repairs since 17d6d501. Is the phase 1 contract now satisfied? Use the amended spec for Claude output, and the documented conservative leading bare skill boundary. Check the actual hook and tests, both exports and GND controls. Limit findings to concrete defects, excluding later phases and live delivery. The owner allocated a fourth phase 1 review within eight on 2026-12-28. Stop after this review.

## The change under review

The work from `901b424b435684d9e2c6f0f1aa478eb061439419` to the working tree at `6bb48834f5ad`. Its diff is `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r4/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r4/diff.patch` | `94f39137ea45b19d8c49278276107e09f841c56b7e4ea998d31a91ae54cb251e` |
| `.devtools/automatic-usage/model.orm.yaml` | `537dbc17a56c744a340e1a9fb61a895ec2fdba1d1ed6ebafdf5962697e63eebe` |
| `.devtools/components/COMPONENTS.md` | `64c8981d22076ab505f10492b7be6b145e89682986f710a81877658e17c72019` |
| `.devtools/components/modules/skills.md` | `e83069c2eacc12a947eb6a6ed29ecdee5216ad620d02eb7cb4ad85445ef88c5d` |
| `.devtools/components/verification.json` | `0edd95d07c6fdcc210067751b6b29867530adea26493ada8080959a74ad2aa4b` |
| `.devtools/reach-evidence.json` | `833288d87a2c747966bc2644c48c4d03a6c6d1526be1648af47c619241ad3431` |
| `.planning/milestones/automatic-token-attribution/notes/auto-intake.md` | `9010c0bb512061a9855330d67ebdfb02bf633058902a32b326db0954edd6f8c9` |
| `.planning/milestones/automatic-token-attribution/notes/phase-1-REACH-START.json` | `0cdb3287f60c90c8cfedbc10bfdafe93b8510416a66424bcdd3dc10325d426bf` |
| `.planning/milestones/automatic-token-attribution/notes/phase-1-approval.json` | `24c7eb06ffe39af18cd91399bff027ee7524ac5810f83055fbd3529527c21b9b` |
| `.planning/milestones/automatic-token-attribution/notes/phase-1-first-replay.md` | `6fee8a3e6762710ba859a4f40583c2400da18047313f4b72be39273c0fa1e745` |
| `.planning/milestones/automatic-token-attribution/notes/phase-1-progress.json` | `3a61144f7458847264013da1c924ea8e4c2262303cd25637c6a2dc2384c04634` |
| `.planning/milestones/automatic-token-attribution/notes/phase-1-review-allocation.md` | `b36a3cefc2353ac26c56ad80ea982f6d2fe2d371b3d952a0113120e3948a65de` |
| `.planning/milestones/automatic-token-attribution/notes/phase-1-ruling.md` | `67154341c737cff00ac3840a8d12bbc98f78fc756b96f4afe4ed83cc346954f8` |
| `.planning/milestones/automatic-token-attribution/notes/phase-1-spec.md` | `fd71a5d9ebda18e13549e4341bfb06c792e43ef9358c8fd4a8effceb949e03ea` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r1/BRIEF.md` | `5b202a6dd9c32a8a05696e23b62474aca5abbfcbe212c66a5a5abc5c6811ae72` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r1/FINDINGS.md` | `4d9bc0dea997228fdc0d8ee37e3855dc5be6ed5e483ce323091a622b1d9560d6` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r1/brief.json` | `dbe145a00be6013f844ec1e83c687b0a7144c958aac02d0f20ebe7ef48162bcf` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r1/diff.patch` | `327513f204ba1f3b199b69ad20f42fdd51b29f3b9daefee4f7f4a8acfb246fd6` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r1/review.md` | `b21236c887d4cb4aaac1acdec583cbb1facb8e68189b3e40fb0c934d8d773a54` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r1/run.json` | `1cec468b51f6a5c0f0837fb7ec2c69955bef9a3be8bcd622784bfa937ec8c1b6` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r2/BRIEF.md` | `c5a833d84f7449b5b876f3e073533528a9e448f91a28075c211d642de1885a7a` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r2/FINDINGS.md` | `e2c45874453275a988201c97023ef67b55f4a0c3c49d5acc5eea1c1022f8f5da` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r2/brief.json` | `9865316e0fd5b3fe1cee0a5083c10120f923528bc24518e1ac889f19447e9da5` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r2/diff.patch` | `75f66fd163beac09e44eaa890ae4e98c2c7e45c4d90bb16b705578440d685bd6` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r2/review.md` | `0d869c9ee5d11aab7c82cdee0032fc46b47e0e2b8e9f337d257a5785fcdeb9f0` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r2/run.json` | `ce835e9a170e46a62f9eba0536b6338d7902fee7ef62c4128b526e1bea88cd24` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r3/BRIEF.md` | `f0ea3a93422d9abb52d1c4259825aa09d98b4e5d8693fa89d0e77fc27e3fbb28` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r3/FINDINGS.md` | `3a8f19ffed25f308104e6815a7ea45fa2661e70b41e08070e2572f9a80402769` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r3/brief.json` | `7687b3145cef59a43d173293079d0956af8486e22d5ca68672c4d0ba08026229` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r3/diff.patch` | `befc180e99acb4c7f5d67a2aabd37b7565518d0308c559c1cb261b851818b5d3` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r3/review.md` | `62bd08774e69ac1e0bcbb3d63e29c7f00f0d801eceb69ecf9efc01e24b3525a0` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-1-r3/run.json` | `b3739940b61fb0f412a0fb046ee7e085e347731da0c34857a40ef32aa51ec12e` |
| `devtools/PLUGIN_VERSION` | `986489ec745f6b45b3e46d0c11e947631c79c6703097e1a5d25624b11a8bec60` |
| `docs/coders.html` | `03b4bb1776b89c87af0ea4b1e7772c23b38707be8cd9ad8b95363d2ec272d19c` |
| `docs/token-accounting.html` | `09f8a2a061eb43f33654c20a99b60838e0e9610bbaae5bb24799072177356907` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `bac37bf8653718f346e12ff628649b51263bc44961571608a94ff7009c9aa83f` |
| `plugins/dvtm/skills/coders/SKILL.md` | `cb53a19610a8eb1277724b5d7ed53dd637dbcb5834c4966e34abc46408144876` |
| `plugins/dvtm/skills/coders/scripts/usage_capture.py` | `179d7cdd20f913530a4c16240a2fcf96816105013b8007287895a62780a44047` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `d5e488dd517f02c532ecd54c117a9ce3b3e48c12d3cef4a5643d69495a87fe7d` |
| `plugins/dvtp/skills/coders/SKILL.md` | `05702e3c1adf00fb3544d809708fa7dba9b78d83d37d2e5a6204ecd12a1e0591` |
| `plugins/dvtp/skills/coders/scripts/usage_capture.py` | `179d7cdd20f913530a4c16240a2fcf96816105013b8007287895a62780a44047` |
| `skills/coders/SKILL.md` | `8be1db0b2c018cb24c050f2fc16ade12ac815fd42c3af9a48c149ca328278622` |
| `skills/coders/scripts/usage_capture.py` | `179d7cdd20f913530a4c16240a2fcf96816105013b8007287895a62780a44047` |
| `tests/fixtures/plugin-parity/documents.json` | `799b7290e9e460b7495c8214eeb2d3de47e8cd0ffb2e3b858a161548d3f9ce3a` |
| `tests/test_plugins.py` | `b0f0ac8ef395efefe1d01668197a85f8649f08c6fb66dfcb4d2be94bd526a315` |
| `tests/test_usage_capture.py` | `16a968c356896db4541526b13454d61fe3fb3b7f6f3bfc521f076d4354080277` |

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
