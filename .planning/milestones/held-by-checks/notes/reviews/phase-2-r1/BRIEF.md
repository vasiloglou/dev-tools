# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review phase 2 against its approved spec, acceptance corpus, both generations of readers, and the GND 0.5.2 contract. Inspect changes defensively for correctness, incomplete coverage, unsafe file handling and error semantics. Use source inspection or benign data. Do not create or reproduce exploits.

## The change under review

The work from `1ce90b8` to the working tree at `a6df0b88bd82` with uncommitted changes. Its diff is `.planning/milestones/held-by-checks/notes/reviews/phase-2-r1/diff.patch`.
- new: plugins/dvt-milestone/skills/components/references/handoff-rules.json (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvt-milestone/skills/dev-handoff/references/handoff.orm.json (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvt-phase/skills/components/references/handoff-rules.json (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvt-phase/skills/dev-handoff/references/handoff.orm.json (not tracked yet, so not in the diff: read it whole)
- new: skills/components/references/handoff-rules.json (not tracked yet, so not in the diff: read it whole)
- new: skills/dev-handoff/references/handoff.orm.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/held-by-checks/notes/reviews/phase-2-r1/diff.patch` | `019674470e24be78b834da3a60170e870f39fb32dbf4b3e89f7d61efddf2994f` |
| `.devtools/components/COMPONENTS.md` | `5e745789324cdbc3ccb0ca8056245e00eb775904ee3c919ce3b216f58205e952` |
| `.devtools/components/modules/skills.md` | `27a76b65496734cf6cc50e95987573afacc01d18d24b157389d517857ffeacf8` |
| `.devtools/project.md` | `a381433822c04c63f807d54946c1cca486ac89073b2911bc8b59774bef2f4aa1` |
| `.github/workflows/gates.yml` | `169ee34a4804388fc9eebafa97c922fe4285ba4df53e1b93667f4e3c06c76765` |
| `.planning/milestones/held-by-checks/notes/phase-2-corpus/cases.json` | `93806b24657283195e5fa1ee17934492be985f0d9154df1e7de922cccd1e4731` |
| `.planning/milestones/held-by-checks/notes/phase-2-corpus/check.py` | `48304d936814239e09c936f4e21f7d61ae8bdb00e7dfcc77a810c3b024ebc4ac` |
| `.planning/milestones/held-by-checks/notes/phase-2-corpus/inventory.json` | `a704388172a2827ad5aa4af0e8263c9b6b9462f6f22f9446fbafbd8c3546c2fb` |
| `.planning/milestones/held-by-checks/notes/phase-2-spec-gate.md` | `89cae362aa119bc7a76994b4b97093f7976cb557aef3863beb304a4dc99d2e32` |
| `.planning/milestones/held-by-checks/notes/phase-2-spec.md` | `f733e9712d77f79e52ab3de89a62187cf66eca3d66dfdaea7867280fb5200bc8` |
| `.planning/milestones/held-by-checks/notes/reviews/phase-2-spec-r1/BRIEF.md` | `537657dd3a92a89ba06892af166545467e377094b86a1ec4778c63e62fd2ab14` |
| `.planning/milestones/held-by-checks/notes/reviews/phase-2-spec-r1/FINDINGS.md` | `77c7420e2e58e80bfad0e14b393eab48ab7b4db7c8a3c5cb01b78aa7fe5c379c` |
| `.planning/milestones/held-by-checks/notes/reviews/phase-2-spec-r1/brief.json` | `6c5bd6a34ed33d4403e5b28eab9d2406c545d6022b6bbb746ff487704eb11071` |
| `.planning/milestones/held-by-checks/notes/reviews/phase-2-spec-r1/review.md` | `578ba70785f635a8f4374908f923f2ea94c0a998b2a06f9fceb9032a0161669f` |
| `.planning/milestones/held-by-checks/notes/reviews/phase-2-spec-r1/run.json` | `8e4d8e5d12482a24196318721e4f069faf2ad4703a23a7c4b91cfbbec8137cca` |
| `README.md` | `836dad5ddeb899a5ed2dc14d6188c0bf7e965e7eb51889a2840c60af3d877b57` |
| `devtools/PLUGIN_VERSION` | `66d60356172ccafdd334fca9bf33243c8409216a733dcde0d66a24fd70ee8132` |
| `devtools/ci_local.sh` | `7413f287b1e062f6ee02d2c8eef567fc4e46a168402e9f7cb85fd8dcaea52771` |
| `docs/handoff.html` | `3055658caf333958da66c436a7d2fb7483e759d2ec739a5b5455296eb0e8ce9e` |
| `docs/rules.html` | `7b4a7325a2cf74500909bd87472d592392d2c6e1e5c37295b82d0e047fba5142` |
| `examples/rules-check.yml` | `c3929959ba03cadf985d5340c257e13c2d8eebe9f65cb3039a561430a3e98f75` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `bb46b3eb14abae7d59a8d5b2d56254ce1724c987f22227105cfab69ae3ea14cd` |
| `plugins/dvt-milestone/skills/components/SKILL.md` | `4527008fe95e8bce570d0496923bd272341be8a58d5a8e471eaf107bb41a1359` |
| `plugins/dvt-milestone/skills/components/references/rules.md` | `abafbeb04162b4b998f198c03bef8c4e02e45591b0439e7841f648e2b1f534ec` |
| `plugins/dvt-milestone/skills/components/scripts/rules_check.py` | `ecfa0c85bc46172c98cf66f4639e9f18f18c38afa992e578c851968abab55eb4` |
| `plugins/dvt-milestone/skills/dev-handoff/SKILL.md` | `a0123ed29d37348e86cb481c2e9df7b728da347c43701c6c9bba0fdd6738632d` |
| `plugins/dvt-milestone/skills/dev-handoff/references/handoff.md` | `bb5db34653593d3ff337f65872221b535456d63ac4fc232fc430c2f6b6a29e67` |
| `plugins/dvt-milestone/skills/dev-handoff/scripts/handoff.py` | `3bc28f3e31211c08339ef995db3005d908432defc1e690fd63bd7c4068c8aeb1` |
| `plugins/dvt-milestone/skills/dev-takeover/SKILL.md` | `43384fb3de39d35962647dc0c55378aec01df85705bc96de4260f9456eeeace5` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `87d434c80bdf6157dceead3bcb8d40340ab7e05854e6471491889d90dce4ea10` |
| `plugins/dvt-phase/skills/components/SKILL.md` | `2ed61ee9d8fc952fec17e340ed06822bf4c2f3212dfb83e59ac18dd9114045c4` |
| `plugins/dvt-phase/skills/components/references/rules.md` | `abafbeb04162b4b998f198c03bef8c4e02e45591b0439e7841f648e2b1f534ec` |
| `plugins/dvt-phase/skills/components/scripts/rules_check.py` | `ecfa0c85bc46172c98cf66f4639e9f18f18c38afa992e578c851968abab55eb4` |
| `plugins/dvt-phase/skills/dev-handoff/SKILL.md` | `834237284bb7a2c73a46a84d7930e7e3ecddc7624e47547986020a81845ad28e` |
| `plugins/dvt-phase/skills/dev-handoff/references/handoff.md` | `bb5db34653593d3ff337f65872221b535456d63ac4fc232fc430c2f6b6a29e67` |
| `plugins/dvt-phase/skills/dev-handoff/scripts/handoff.py` | `3bc28f3e31211c08339ef995db3005d908432defc1e690fd63bd7c4068c8aeb1` |
| `plugins/dvt-phase/skills/dev-takeover/SKILL.md` | `18d5d0678bda13a8d48a8508d187dfa2744cfae149971902ea5fe6134a0e5156` |
| `skills/components/SKILL.md` | `c50426ef47e7375a41bd622e7c14efefa7f38ec0b7242ec9f205bcbb63770a57` |
| `skills/components/references/rules.md` | `e01e4d0359a86d82009169334124ff35db972f142b755eb48d01025d5169dd6d` |
| `skills/components/scripts/rules_check.py` | `ecfa0c85bc46172c98cf66f4639e9f18f18c38afa992e578c851968abab55eb4` |
| `skills/dev-handoff/SKILL.md` | `90e092635ec267b2e8cc5d54a63d2e264f63c272a2ff055458c3eb72bd69d8dc` |
| `skills/dev-handoff/references/handoff.md` | `6e61fc34c4b67366a4a331e488e114466e6df99e2801a6e81ddd84ba908d4871` |
| `skills/dev-handoff/scripts/handoff.py` | `3bc28f3e31211c08339ef995db3005d908432defc1e690fd63bd7c4068c8aeb1` |
| `skills/dev-takeover/SKILL.md` | `fb6391887a6c3eeb0f68bd51fad312e128ca0ba591de61c98a154b5350220ef5` |
| `tests/test_ci_local.py` | `70b092c7d22c670702faa7e00562f4797faec9b9989fb01ff738e7169705d481` |
| `tests/test_handoff.py` | `7a8ff5d8525853505098ad7fd0eafac6e2f3ddaf899f4d4932c6b600670749df` |
| `plugins/dvt-milestone/skills/components/references/handoff-rules.json` | `ae8198a88dd68069dbf01b82f0e024683028d844f3c5c66ecaaa0be48aca526b` |
| `plugins/dvt-milestone/skills/dev-handoff/references/handoff.orm.json` | `1da98a2a95c6e1ca844ba3de19a0399e3df10d80ec7f5050ebc611a39e5b6b99` |
| `plugins/dvt-phase/skills/components/references/handoff-rules.json` | `ae8198a88dd68069dbf01b82f0e024683028d844f3c5c66ecaaa0be48aca526b` |
| `plugins/dvt-phase/skills/dev-handoff/references/handoff.orm.json` | `1da98a2a95c6e1ca844ba3de19a0399e3df10d80ec7f5050ebc611a39e5b6b99` |
| `skills/components/references/handoff-rules.json` | `ae8198a88dd68069dbf01b82f0e024683028d844f3c5c66ecaaa0be48aca526b` |
| `skills/dev-handoff/references/handoff.orm.json` | `1da98a2a95c6e1ca844ba3de19a0399e3df10d80ec7f5050ebc611a39e5b6b99` |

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
