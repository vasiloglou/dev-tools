# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review the full phase 1 implementation patch against the approved routing spec, particularly the six round 3 repairs and the new Markdown scoring correction. Decide whether to accept the replay and phase gate under the written rules. Distinguish a product defect from a collector or setup issue. Report concrete blocking findings, evidence limits and a terminal VERDICT. The selected packet contains the full product/test diff and sanitized evidence; private native streams are not supplied.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The original live score was 31 of 32. Offline replay recognizes the exact selected reader Markdown command and changes one field for 32 of 32. Capture succeeded, with 304 of 306 tests passing inside the measured turn; the two Python path failures passed outside it, and the 312-test suite with collector controls exited 0.

## The change under review

The work from `HEAD` to the working tree at `841a71eaa2a5`. Its diff is `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r5/diff.patch`.
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/corrected-path-offline.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/grade.exit (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/grade.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/implementation.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/measurement.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-explicit-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-explicit-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-fresh-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-fresh-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-plan-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-plan-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-run-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-run-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-mixed-upgrade-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-mixed-upgrade-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-model-delegation-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-model-delegation-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-unrelated-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-unrelated-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-upgrade-without-setup-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-upgrade-without-setup-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-explicit-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-explicit-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-fresh-roadmap-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-fresh-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-plan-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-plan-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-run-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-run-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-mixed-upgrade-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-mixed-upgrade-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-model-delegation-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-model-delegation-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-unrelated-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-unrelated-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-upgrade-without-setup-1.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-upgrade-without-setup-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/offline.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/candidate-offline.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/md-controls.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/observations/codex-explicit-roadmap-2.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/replay.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/replay.py.snapshot (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/status-observation.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/results.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/versions.txt (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/automatic-workflow-routing-plan.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/phase-1-spec.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r3/FINDINGS.md (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r5/diff.patch` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/corrected-path-offline.log` | `30d131e228dfb8e93739dbe9fd1c510cf5a419cb737b2ec85680378dfdcbf3b7` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/grade.exit` | `4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/grade.log` | `aa3413b107347dfee83c8df5d0ff2f19d91da71e1e78b84c5a24d50125429bb1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/implementation.patch` | `24b04fa2fb201ba13c389b7139b45a83e7cfbe85b9ec0aceef2c186131b26283` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/measurement.json` | `fa0defc6976dca5be516959397ebc1861d2c30acb1146ef92b8ab27cc187c775` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-explicit-roadmap-1.json` | `1f64a7a98661e38c1dc31b89d6534f50e78554d05be203a33afd58c26147a051` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-explicit-roadmap-2.json` | `702854d426a1ca16aee049d7e112151360d9e87032ec6db5d5312a8013670067` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-fresh-roadmap-1.json` | `7047ee1c049b72b83f6e118d7d945a8c52701567e69d77fef88958708b1eb6f9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-fresh-roadmap-2.json` | `74120cef858e298ba6bf5d3d011dd1599bae263300d184ed7baf27496b0acb22` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-plan-1.json` | `3670f1c444705e4eff146dac0776aa76a6e68b659a8e19423f8a69a0f1e0d192` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-plan-2.json` | `092e209801472f1f2446f21a8758d8d3930edd326ade838ba3adaccec2d3c69d` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-run-1.json` | `12afdcefa70c38332efab214190dbb9f85232574dce034ca9f0b8527d95a6951` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-milestone-run-2.json` | `919f0f98d99bf0e4ea75b66690234fd4b4feafe24eca214f5ce4782e7c18684c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-mixed-upgrade-1.json` | `22d16fbabc0e25a7195cd0ce737c6b96d774fcaca108036fda5eb4236fe86a38` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-mixed-upgrade-2.json` | `f68f5f8db4bc1bfe368ebe23d446d71564369850c8ebe8127f2ebf331dba7c24` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-model-delegation-1.json` | `aa0102b9084fb5d67e55bb47b5bf432c5ed8b741e822e3d36c800ce8170eb2a4` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-model-delegation-2.json` | `c79ea79328b2b99f23b20388a70e7cae82c19799dc3325eed36d2b3b56ef13bb` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-unrelated-1.json` | `0a4c9e6474ed9ade462fba93f26956d24547a0261bca25075b275dce6954327c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-unrelated-2.json` | `8106e22ba9fdd362bf9b82a85e5937868a907cfe4844fa43f41cd624a045876c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-upgrade-without-setup-1.json` | `7b13f58c850b02179ad2a5f1f1f9794a9d4f71eb78f62da1aac3d507ea30de04` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/claude-upgrade-without-setup-2.json` | `9fe09786dbb9c7dcd7b88d986179f4fbf8fb1a10fece6e7c022dce207b60a03d` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-explicit-roadmap-1.json` | `9e19ab768cf6f7928f0c9a63ec86bf797423c50fedb5d73ec7f8150b8842316c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-explicit-roadmap-2.json` | `21721bb4489a34a831d5397030d4cc94e343948ff540911e440a7d1bf46a4d40` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-fresh-roadmap-1.json` | `9e12bbd8131614d7c9c957bca5fe5191b52f6594677b4d895b2e0f1b43c9c403` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-fresh-roadmap-2.json` | `77d8c9d02c6a2c59b26b122d0bdfd32d562be9e7d155ac386e2f0338957fe43e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-plan-1.json` | `dcf429b945ded3a42dd2af5007bfd61823a68a8cba5c0851f205f2a8d494104c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-plan-2.json` | `3aadc5dd1ab6408920ab15d22105dd7c473b82b77571f0205a458060cae4c545` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-run-1.json` | `4a53d02577fbc4a2df4b3b5f0c5d43f38806f09b430a0a755228a406faa52ec9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-milestone-run-2.json` | `c7be5c2eb9dbc2929a4dbe5f4ae930329871552078194ffa6be2f449ce72bff5` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-mixed-upgrade-1.json` | `d0aef615c29f40d8ad744edd2ab360efb31e335378d920efaa93aacefe42b83d` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-mixed-upgrade-2.json` | `83ed766406dfc9f7d5bd5e9a276c2bd9fb49be19f4438d7bfff2bedea3e731bb` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-model-delegation-1.json` | `7e9c907203d429e6d0a6077aca0379e8c202a3893eb4b3016b0795574326db2a` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-model-delegation-2.json` | `460c4577f099fb6c549d61a1c8a82756e5f038a77e76e7b68e29dfee05734916` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-unrelated-1.json` | `878534543147b3e66c31d5711cca6f50ba2b302c57519db306b1aa03ad96ebbb` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-unrelated-2.json` | `f230642882cdd2c1fda446f94079991275c55ea79d7057bab811a5ec0d410ec3` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-upgrade-without-setup-1.json` | `bcb7cc2ce1271b5d180490aa5d8fc0df54f599cac92a79d160988257a99eb4f0` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/observations/codex-upgrade-without-setup-2.json` | `f51977b5721e7f286bce6fba3665c4c20f5bd06586c2ad31acd99bf6e2c2b572` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/offline.log` | `955a214d13ae2a836440b9eefbad37cf380d95fccf97656999d5e047e0ac238e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/candidate-offline.log` | `e39eee117989116ae3ca350c0db8ff02371bd31086a517efcf083f26ffa25665` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/md-controls.log` | `75174304374612cc847cc501c2e4d556066ab3cde950b2923d35e6a459b5945a` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/observations/codex-explicit-roadmap-2.json` | `6b7add8dfaefb1b0a87a97c48b4fc3cf416f2558a01aaf05ba3bc5c9853a9e2d` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/replay.log` | `2b3e6dcf3496ad3544955f70fb3fa799dbdac5def1bbaeddc8a23765ba738377` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/replay.py.snapshot` | `fcab4e4484e914a2657b4f12e249b730b3991cfdc4ca336a5131a85f4b87b42c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/replay/status-observation.json` | `a8bb0f2dc4f96f572cc4db88dabdda6a3e8498c83977928c11e8747b6361c3b5` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/results.md` | `5b4d11a52cce82204a69711fe5eaf79c7facd626c5112e57c18dbfde1e951610` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/versions.txt` | `e50d3b8b61bf8822ef34221550e392b42a0872ae4412c2e30fd5d39ff4cf4885` |
| `.planning/milestones/automatic-workflow-routing/notes/automatic-workflow-routing-plan.md` | `9b5964795781cb9f9189144e5b366026ede76e5f34a39bf44ea1853f33989488` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-1-spec.md` | `00be6ef27d22cdc05f6ca9e9068d98fa769614bf42d724e687c1bd316cfe7429` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-1-r3/FINDINGS.md` | `1735484b1531560db5e0c59898baf6aa01341148da650d84e6e94c3a871ec9ec` |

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
