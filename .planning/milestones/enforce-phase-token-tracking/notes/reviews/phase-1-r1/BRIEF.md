# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can any ordinary driver action cause false acceptance or prevent legitimate completion? Check privacy, compatibility, installed paths and phase transitions.

## The change under review

The work from `HEAD` to the working tree at `d87dd092315d` with uncommitted changes. Its diff is `.planning/milestones/enforce-phase-token-tracking/notes/reviews/phase-1-r1/diff.patch`.
- new: .planning/milestones/enforce-phase-token-tracking/001-plan.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/enforce-phase-token-tracking/notes/enforce-phase-token-tracking-plan.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/enforce-phase-token-tracking/notes/phase-1-spec.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r1/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r2/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r2/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r2/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r2/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r2/run.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/enforce-phase-token-tracking/notes/reviews/phase-1-r1/diff.patch` | `4793a9c3bb72839bf9ec9167675105db6b3de4d566fcac8de057eedfcfad2fb2` |
| `.devtools/components/COMPONENTS.md` | `159a3cc19a4de874bfe737bbfa93c75b1891425dcddfa9d9092352acecd73ff0` |
| `.devtools/components/modules/skills.md` | `1dab3ccb989552415e2864572f07777b955c38dc3242a63456681bdc07a87822` |
| `devtools/PLUGIN_VERSION` | `3aa418ab30765dfee78f04862e72d9800c392edff27b8e43e85d75faed37d0fd` |
| `docs/coders.html` | `571233d026640e7c78d6c0af8634c7764d466103a787d536c70ed63a46767b98` |
| `docs/milestone.html` | `58180207310ff63cd98331a7f4cbd9ee732cf3383e7d4a3563330751a398ae31` |
| `docs/token-accounting.html` | `362fa07f2dabc7c888b1b6061cf14f99d17c0630a8ebf6374f5dc8c4b5626de4` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `3e6a7dacc37242881d69a1acdd289863b2ee48ba0b1f8e0a8a4f4cf58c6206db` |
| `plugins/dvtm/skills/coders/SKILL.md` | `000467769d28f291103f8807deb3e8d5e2a88da8c9ccf7aa4887a88fca13cdc1` |
| `plugins/dvtm/skills/coders/scripts/usage_capture.py` | `402c49bc63490237c2c8273302ca276a5a9be42763e3e423001c56f842f366e3` |
| `plugins/dvtm/skills/process-milestone/SKILL.md` | `96c6c6de76d90c4cf32ed11e6b04b3229f6278f9245656424a64623fa8786bfb` |
| `plugins/dvtm/skills/process-phase/SKILL.md` | `d1c603c6dbad786e03794ce28c22d777e36f3f3a15b89aa7290fd7741272cceb` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `6f34ea06a164fa91ed1ca4ca64f6e13f6ec2ae363c4e84cb1ab9ef33f10136d0` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `f9bff3e6894492d72251195c919daf78c7810af7d6ac2b67f0071e3d3745f8d5` |
| `plugins/dvtp/skills/coders/SKILL.md` | `1f88370b0b42c84ad193affdd05b85a10aa83e91bce4c0aebe2cb09da32001bc` |
| `plugins/dvtp/skills/coders/scripts/usage_capture.py` | `402c49bc63490237c2c8273302ca276a5a9be42763e3e423001c56f842f366e3` |
| `skills/coders/SKILL.md` | `ba341c0793485d548af874fb7ae4d0b8e2cb0f09953510334a4bef9733dbf0a2` |
| `skills/coders/scripts/usage_capture.py` | `402c49bc63490237c2c8273302ca276a5a9be42763e3e423001c56f842f366e3` |
| `skills/milestone/process-milestone/SKILL.md` | `2ccef94b9c15a4ff77ac6f3f5e4f7728b03d1f5979a01b59b0ec96495da2ae68` |
| `skills/milestone/process-phase/SKILL.md` | `27bf61b1d38c4a099df8a809157651de2513cbc246acd33e97ba9c8a81c9c133` |
| `skills/milestone/start-milestone/SKILL.md` | `03bd3038065b1f43154530248b28e9dca40accfbc941cc587dfe92f802ea10aa` |
| `tests/test_usage_capture.py` | `4774eb9cf71ac36b51f04ffe155afb84f5f96829d7b0c5eaad1d363d5b8d71a2` |
| `.planning/milestones/enforce-phase-token-tracking/001-plan.md` | `12904c052c75976f0a2a16a5bd03dc88e0d397d427ca32b1f23a29c5e70dbd76` |
| `.planning/milestones/enforce-phase-token-tracking/notes/enforce-phase-token-tracking-plan.md` | `8ac9540185bfb52eb2e6740a4db6dc9a8ded4442a766c90cf552c9d135a0ee9c` |
| `.planning/milestones/enforce-phase-token-tracking/notes/phase-1-spec.md` | `3f6f964a21e28d366dcad5574784d621317c5b5a52bc70284e028c36e5622692` |
| `.planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r1/BRIEF.md` | `c6206a43954241153fec13c8a2f83d125ae2a92341228fc15f8e1ac0ed9cacaf` |
| `.planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r1/FINDINGS.md` | `5aeba0f5860e040cb12b5b28f49be5144ad6aa95ad6e0f01e4125301c631d329` |
| `.planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r1/brief.json` | `c9bffd82d2a217c519491a5c6f06936f374a019939048b49586ff4eedff4c64b` |
| `.planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r1/review.md` | `57e77dc92d8de255cead26d9d0e48ca31293dd6b2d4d0b3fa62f3c739372463c` |
| `.planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r1/run.json` | `4d0e7e033345a3f8f0256edc4dd7da775ddc03220482a3f4015d5ef5da5784d4` |
| `.planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r2/BRIEF.md` | `75b3adff7fd8575f2cd1e29259840e412e41ceb9a6a209e294cb6403c2a7c1b5` |
| `.planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r2/FINDINGS.md` | `39f338d478a2cf87990b2d1b70843c86edc08f3d251472bd7ba0de4c6f74d4e6` |
| `.planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r2/brief.json` | `05a8c551703889fa748f13c6f417aeaed6e302d4f7a32ee95f5bb31f70895ba8` |
| `.planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r2/review.md` | `7861a6b5942f5e4fdf799677372b0e9b5f71fc330d610e5b34047a59757b8700` |
| `.planning/milestones/enforce-phase-token-tracking/notes/reviews/plan-r2/run.json` | `a0fe63c425fd6511fa33955477209a2bfd1abbf50b94fd55d9c8e5e294cf14f4` |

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
