# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the issue #129 implementation diff against the approved D1 spec. Identify reproducible correctness regressions with inputs and affected lines, focusing on approved gap-wave admission and historical replay.

## The change under review

The work from `303aa99` to the working tree at `303aa999eaf7` with uncommitted changes. Its diff is `.planning/milestones/gap-wave-admission/notes/reviews/phase-1-r3/diff.patch`.
- new: .planning/milestones/gap-wave-admission/001-plan.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/gap-wave-admission-plan.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/phase-1-spec.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/phase-1-verification.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reach-report.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reach-start.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/phase-1-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/phase-1-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/phase-1-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/phase-1-r1/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/phase-1-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/phase-1-r1/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/phase-1-r2/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/phase-1-r2/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/phase-1-r2/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/phase-1-r2/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/phase-1-r2/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/plan-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/plan-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/plan-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/plan-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/plan-r1/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/plan-r2/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/plan-r2/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/plan-r2/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/plan-r2/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/gap-wave-admission/notes/reviews/plan-r2/run.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gap-wave-admission/notes/reviews/phase-1-r3/diff.patch` | `2ec3b15795a59301ee629390f8e1d5f5d378c542d0f5e1786949dd98aa7dceb6` |
| `.devtools/components/COMPONENTS.md` | `76f2b8908a20c4be0610980c72c1c744ceec1b46e0f9b90a5d1d52fe6168c988` |
| `.devtools/components/modules/skills.md` | `4a2a2ad166f5017b633f4f60acb45efb5a9e31fee0a825bd8629c753bb881915` |
| `.devtools/components/receipts/2070a74be9b9471bb81804790dfa2495.json` | `954e7842779394400f71507f97ebe68e5c10df3d31c29e75b667de9576bfaa95` |
| `.devtools/components/receipts/42eded473ced4a92a6a00e9daae383ce.json` | `e79fbefbe2516c41a53f963e8bfc1aab1d4c8c616c0203c2f6b2f0deceaea718` |
| `.devtools/reach-evidence.json` | `d6ad1f8e55b74b5f9a23bb7bd619c35e1afbf7bccc4d1ee8d6018e4acf20262c` |
| `devtools/PLUGIN_VERSION` | `fa4d41cfe3c4259a2b12c4198a0d6406a70a6d45ff5e76e055968e83a48c8594` |
| `docs/phase.html` | `d9b5403a112bb43de6f8c4c685b06ddd10dc3ada6de1ebe630d42919b4557045` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `840f6072cd928279e9ecb3dca403509c725706d143beb1d381bd58c58e078c1f` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `2baaf183787c13b926cf180f8a3c209268e554dcae9f1b087519480dd2341eb5` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `d9cf75da2a4205e193da4d8290ab1e19eaec4805fb031f9e21a3fc3482143ca9` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `2baaf183787c13b926cf180f8a3c209268e554dcae9f1b087519480dd2341eb5` |
| `plugins/dvtp/skills/process-phase/references/implement.md` | `4dfad0da3d718f12dba61e3b516b455b3af9bfff564ab6c01ee947a1e115af9c` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `f6d6f7c8152dc8cee1e8fd901499e7197b955acb922da743874256375550814b` |
| `skills/phase/process-phase/references/implement.md` | `410cb588f78031691a5b9f57caa7b3f2a19e30620b5f9d4f411df65100041cbf` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `f6d6f7c8152dc8cee1e8fd901499e7197b955acb922da743874256375550814b` |
| `tests/test_tools.py` | `087428a10de5be27b33c3cb83fe801e160881614af6ff8d2517ac0d7f0f252ac` |
| `.planning/milestones/gap-wave-admission/001-plan.md` | `410668669caf2370e46affd3f10dda24028bf704bb4e65ab7a617643219fa4e1` |
| `.planning/milestones/gap-wave-admission/notes/gap-wave-admission-plan.md` | `9a65b5e416c72e486ab5fb9b01bdf231d928a4ebf72c959d1690d35ee1353b42` |
| `.planning/milestones/gap-wave-admission/notes/phase-1-spec.md` | `f747f4501c56755c8055a2706d75cca4ae74b35393b82157c191433ff15636a6` |
| `.planning/milestones/gap-wave-admission/notes/phase-1-verification.md` | `4ac590093eb0c6ca3c65aee7687ebff497067ff949d0ce3128ab9a658a30c90c` |
| `.planning/milestones/gap-wave-admission/notes/reach-report.json` | `2392ee7a26a97e6386ef64c17eb3ded5ee35a7750073f3e0a6c32b4ce684e340` |
| `.planning/milestones/gap-wave-admission/notes/reach-start.json` | `59c8ea3783c8eda45dc6777ba0f94be41d34d7a7f465422fdd47a4efe25ae9fc` |
| `.planning/milestones/gap-wave-admission/notes/reviews/phase-1-r1/BRIEF.md` | `d8a2d7baeb2b0319ddd87456f35ee1cba4661765b4628ce388c86d2baf947dca` |
| `.planning/milestones/gap-wave-admission/notes/reviews/phase-1-r1/FINDINGS.md` | `437956488775f121871775a24faec11853c18ed44b418c1a36fc4b1e465ebd29` |
| `.planning/milestones/gap-wave-admission/notes/reviews/phase-1-r1/brief.json` | `708d5f4ce77da055cd65ac71c39fde894f99093845015b0debdae5baea0b70c2` |
| `.planning/milestones/gap-wave-admission/notes/reviews/phase-1-r1/diff.patch` | `04397afa24224a2787a4984a84c6e7f83dcc16e2bf0ad0e56bc037b64007db99` |
| `.planning/milestones/gap-wave-admission/notes/reviews/phase-1-r1/review.md` | `a546682551fcac0fdb27d0325b8824ddf2e581c1ed1c758c54d807b9cc326ad0` |
| `.planning/milestones/gap-wave-admission/notes/reviews/phase-1-r1/run.json` | `c04ae2bbfdcbe3b2845fd9947f3fa6069117f4ee1cf38c4af30b3f291ae9734d` |
| `.planning/milestones/gap-wave-admission/notes/reviews/phase-1-r2/BRIEF.md` | `ad32b4f9a278d25751592f6df082fbf3757d1b5c145ae3b02a4e97f33422c816` |
| `.planning/milestones/gap-wave-admission/notes/reviews/phase-1-r2/FINDINGS.md` | `0565a960b56334fa9299f5970b5472ebfeea7005779d23b8e9a3e1cdf097180f` |
| `.planning/milestones/gap-wave-admission/notes/reviews/phase-1-r2/brief.json` | `ed29584b63ef8efd77aa473a4f14c30e0b1e4e202eefc45a32a15c233b36f203` |
| `.planning/milestones/gap-wave-admission/notes/reviews/phase-1-r2/diff.patch` | `2ec3b15795a59301ee629390f8e1d5f5d378c542d0f5e1786949dd98aa7dceb6` |
| `.planning/milestones/gap-wave-admission/notes/reviews/phase-1-r2/run.json` | `72abd852107bffc17aa200f14c6597a3f8766180afb952c9e0a773049ecd6595` |
| `.planning/milestones/gap-wave-admission/notes/reviews/plan-r1/BRIEF.md` | `974ef17d4baa1d7713826057585366a5e2005439f70b77a9f5bf910e906f527d` |
| `.planning/milestones/gap-wave-admission/notes/reviews/plan-r1/FINDINGS.md` | `5187984719e48cbeb71268fe6ffb5bfba85d6beef9865ef069a1473505c22991` |
| `.planning/milestones/gap-wave-admission/notes/reviews/plan-r1/brief.json` | `2c3c202c0ab9424c643386d794fa6ef27d22634708f9b915c575863116e99022` |
| `.planning/milestones/gap-wave-admission/notes/reviews/plan-r1/review.md` | `a546682551fcac0fdb27d0325b8824ddf2e581c1ed1c758c54d807b9cc326ad0` |
| `.planning/milestones/gap-wave-admission/notes/reviews/plan-r1/run.json` | `082ecb93bdd626bae433ed64a2a71d6ac8c40575ec2f3942bc6ef0abf44d99fb` |
| `.planning/milestones/gap-wave-admission/notes/reviews/plan-r2/BRIEF.md` | `803d3d40589eb75d6c835b043196bf01f0c36c3b83b5d3e93d338449183421f6` |
| `.planning/milestones/gap-wave-admission/notes/reviews/plan-r2/FINDINGS.md` | `f1080a233cc461ed6d7d14c555a38172abb42c764a9f8606c52dab1284620968` |
| `.planning/milestones/gap-wave-admission/notes/reviews/plan-r2/brief.json` | `0ab560a8b4c8f6091b9b0cb7fc9aeae1fee88809b0bc5393f0e9762b596f6f34` |
| `.planning/milestones/gap-wave-admission/notes/reviews/plan-r2/review.md` | `288a323f4937df5cf442ce84ef3d0961fe6a1f2530d4a2cccdd0602ddf668a4e` |
| `.planning/milestones/gap-wave-admission/notes/reviews/plan-r2/run.json` | `b2d3e8a3274ad4bb2ef8e15dc72e501cb30a2ff4663f924cdbdd4f97eccd2a71` |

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
