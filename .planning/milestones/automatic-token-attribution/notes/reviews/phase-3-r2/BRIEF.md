# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Static review only. No executing project code, interpreter calls, tests, probes, network or writes, even if generic instructions suggest them. Use Read, Grep and Glob. Leave all reproductions to the driver on beast-3. Keep the response concise. Give each actual finding a unique F1. or F2. on its own line with impact and reproduction, and end with one explicit verdict. Full phase 3 diff and verification of repairs since 7e6703fe. Review phase-3-r1 F1-F3 against fd11009a, including committed governance, later administrative turns after stop, replacing assignments, renewal model, scope and explicit review binding. Retain F4 as an evidence limitation unless it produces a concrete defect. Acceptance ordering belongs to the manual workflow; it excludes controller state and requires a separate review journal and terminal after stops. Fresh proof uses the real governed fixture. Driver verifies hashes on beast-3. Report any reproducible contract violation.

## The change under review

The work from `33ee4de01c8c9e9965ed61c5ba137a8659026517` to the working tree at `97cc056cda43`. Its diff is `.planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r2/diff.patch` | `a4f953de20402c332a8af1baade43ffc9ab53b1f085751e01bb6581f328d221a` |
| `.devtools/automatic-usage/model.orm.yaml` | `36370767c7005f9d5ecbf5b54f5a15254e11d5d1c6d0b41664e5dd84dd9b4b4b` |
| `.devtools/components/COMPONENTS.md` | `f383b37dc3d5f7e205d7029ecead7e2068b46b2361df563f38fac0c555282325` |
| `.devtools/components/modules/skills.md` | `d6bcf9427d013919e84473048cec674218018b124b4d6918ff4f8c4af1352728` |
| `.devtools/components/verification.json` | `c79b874c55d24857f970658b09df567c262e5414d86d2b45b2252271a3660cee` |
| `.devtools/reach-evidence.json` | `3707ef8d2808f2ef27ccea4ed589f11259fec43e428cf7d5c7a48a83b6f469c0` |
| `.planning/milestones/automatic-token-attribution/notes/phase-3-REACH-START.json` | `c100e9dcc25435a23162afdda3c7061bfc97a153e0fc3dcddb1c8db581864b5a` |
| `.planning/milestones/automatic-token-attribution/notes/phase-3-progress.json` | `c35710df36760eb2e2c7ee6ae2c68c228f90ff05e4120f27dd3c7cb5220fcd9e` |
| `.planning/milestones/automatic-token-attribution/notes/phase-3-repair-authority.md` | `aa9504cfa53bb5717429707d5a4317e42d7c363c8debd596362865d5f96c67b5` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r1/BRIEF.md` | `824a352f6cb82f41dd5878c2e005b21c4a13b367367a908d91346b8d38aecd9f` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r1/FINDINGS.md` | `16951acaa0b9c0e176a6d60012f67902b241bb53b23675f9e7c29ebce77f8da5` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r1/brief.json` | `02a15067c7e71a8474bfe4193521f178b964fda3dc64165b896cb8703a19f856` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r1/diff.patch` | `024ce856e1dce2bd4bd1f6fdbda9f03aa7ff96b4f0196c8913470999e41cbb43` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r1/review.md` | `46186027958f7ccdc141c2ef8457c250d80440e6c0a125812d5d73a7656a21e7` |
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-3-r1/run.json` | `1b40d2f371b7387c03b89ba366cdb6ae29be0b1e2bbd796764a41f95e0e32a50` |
| `devtools/PLUGIN_VERSION` | `674321dc05c5db36c4fe5c42ad6c138ae7eba5c67dd6b40321316589b6c2f9b8` |
| `docs/coders.html` | `3bc299467711202bcb7443bf2f12300a3dd1a19309c1d5519b4b98978ce3c1a3` |
| `docs/milestone.html` | `e986f81e7b0e93f19355c9f4f234be7e06dbd28b2d871b77d5555ba5e53b3feb` |
| `docs/phase.html` | `cdf2c25cb409c47b669f3a080e025b972cdf85f8e2046f428e082758309311ed` |
| `docs/token-accounting.html` | `d686363d1b3b5c997449b1c289aaeeaeaaef43e75afdf4f08718f810db25f1fe` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `61de0d9883def2e05d3b9cbf6a765ed0dbe56fe372e12c2811646e244f7eea9d` |
| `plugins/dvtm/skills/coders/SKILL.md` | `0a6cc6ad72c12cc444c2ac848c5cfc9b5d16b9e20705b8fc792527994b68e378` |
| `plugins/dvtm/skills/coders/scripts/usage_capture.py` | `e5550afd3036209cf60340ace116d06ef701845a1ba65d6e8eb2fe10964b017e` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `cfb7fc713fdc9269e70dd63b7a99b116f3268185265b4767698a85b85c58b5a7` |
| `plugins/dvtm/skills/process-phase/references/verify.md` | `3654eb592275c3546b52974daa882234661c2fa68ca3ea89acbead762d9c652c` |
| `plugins/dvtm/skills/process-roadmap-phase/references/verify.md` | `3654eb592275c3546b52974daa882234661c2fa68ca3ea89acbead762d9c652c` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `3e6ef81d232fb5660ac6e1554b86b9c74cb1cbbe61434144835d616009771121` |
| `plugins/dvtp/skills/coders/SKILL.md` | `31aaa0b7ad49955dbfb6a2446e97a01ab10d9935b844adc61443a85bdb65f839` |
| `plugins/dvtp/skills/coders/scripts/usage_capture.py` | `e5550afd3036209cf60340ace116d06ef701845a1ba65d6e8eb2fe10964b017e` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `5be9f3287e9580b86de8b7a2cd72b39e9cc02be7a30fea59c7d2b09e18b74e22` |
| `plugins/dvtp/skills/process-phase/references/verify.md` | `ba8b4670531d1096bd27d746628c4fa79bc7e9a52ac898ca98fca9469004c098` |
| `plugins/dvtp/skills/process-roadmap-phase/references/verify.md` | `ba8b4670531d1096bd27d746628c4fa79bc7e9a52ac898ca98fca9469004c098` |
| `skills/coders/SKILL.md` | `0c0da29e37bde54a6f42c911f060ded3382bd635974e349c2e416d0a6bdc931e` |
| `skills/coders/scripts/usage_capture.py` | `e5550afd3036209cf60340ace116d06ef701845a1ba65d6e8eb2fe10964b017e` |
| `skills/milestone/process-phase/SKILL.md` | `2bc511e23d46530dadbb1fd9a90e13143960ef7558df6995974271306ce1526f` |
| `skills/phase/process-phase/references/verify.md` | `f9d05ba5163ad0f49e5913826d2af1927f00aca51fa93b1cf240a9c9c008d001` |
| `tests/fixtures/plugin-parity/documents.json` | `461cb82e62b42b459a61955bd8ce5c6f1ea6d973606ed423ae6e83bdee343628` |
| `tests/test_plugins.py` | `c87a2d1cff3c37c42b82f589d00b6a36ecddb1b3bfaba3268d457f63a71104bb` |
| `tests/test_review_tool.py` | `c0cc47c0321ad9fd5f9cbcb9f83453fc7d2f7e15ce90e99240c1266640e02a18` |
| `tests/test_usage_capture.py` | `50f2e53793ec5e7fe34f4a906a61a7da7cdf772ac229641475cc3b62b46d4b61` |
| `.planning/milestones/automatic-token-attribution/notes/phase-3-spec.md` | `1e4f4ade34da2b210724fd7a93bfd6844a6457885f47b50bffc3a0df5eb7af9e` |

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
