# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

What reproducible defects or acceptance gaps remain in the #120 changes?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The 13.5 fixture reaches complete through an exact DEC and retains audit provenance
- C2. Independent committed ontology rulings remain bound to source without SSH signature verification

## The change under review

The work from `9dcf832c` to the working tree at `2c579482eb38`. Its diff is `.planning/milestones/wave-adoption/notes/reviews/phase-1-r1/diff.patch`.
- new: .planning/milestones/wave-adoption/notes/reviews/plan-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/wave-adoption/notes/reviews/plan-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/wave-adoption/notes/reviews/plan-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/wave-adoption/notes/reviews/plan-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/wave-adoption/notes/reviews/plan-r1/run.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/wave-adoption/notes/reviews/phase-1-r1/diff.patch` | `c9ffe07b1a1b0dfba7bee16c3a72ee23498aa7bfd88b95b291ff97bd72a2bbec` |
| `.devtools/components/COMPONENTS.md` | `646b2b9786b154e433f5917c5d4480c9572904d40b9b259d1cadebd3efc43804` |
| `.devtools/components/decisions/12a9659454304bdbb4b33e6c054a4a4f.json` | `e23572641ac4ce141c57977ba3756393354bf566c2b3a03a1a50e75bde919a2f` |
| `.devtools/components/decisions/d19d9117a1e14130a9a2d815cfb8ee40.json` | `12ef8065f0b0d218bd589877630d677479052e8a0e649a94591bd83b4289857a` |
| `.devtools/components/modules/skills.md` | `45105457ad7f391a1afdcf02864d97ac2b7f60c072d5e6a05398f6aab3d71e5d` |
| `.devtools/components/receipts/70c2f93008d146509ac89aaaa8892d3d.json` | `3992d3467eeb61f38daa8ed3d8ed280aa07085e34c89158bf07141d637f90f83` |
| `.devtools/components/receipts/c6059075c33c415badb414733264727b.json` | `d00abb7524fade1510fc756e0c3c7ccc695a8c9aa427f2826205575546cefd0a` |
| `.devtools/ontology-policy.json` | `dd5dbe21e743d095de019303421d0337a3c062a2d8e074057af3069ea21883fb` |
| `.devtools/ontology/REVIEW.md` | `b8fbb031c78c243f32c7111f7e41fc0ae57fc2c5cf4132abe9dc6308eb2d888d` |
| `.devtools/ontology/mappings.json` | `8dac778b7835ece7097a0877387ca8aceff79b9a59bcf89e3235ce7715dedb67` |
| `.devtools/ontology/reviews/cleanup.scan.json` | `dfb7dc152916a4a29144090db56bc1c9cdcd31b1f8015df69933e7e7c9768982` |
| `.devtools/ontology/reviews/coders.attribution.json` | `d7afecb47ab9c9e8a5b84094a5fd312bda3a4ef3fbfaa064e5009da2f7a97ad2` |
| `.devtools/ontology/reviews/coders.capture.json` | `25bee42247ec65297174772aefefbd891fc2c2c81a1a26b92fceb7c8ededd344` |
| `.devtools/ontology/reviews/coders.usage.json` | `3feb36956550fedf4adf0c9e47de7c6e319567ea1938a9a343c234130630cb89` |
| `.devtools/ontology/reviews/commits.check.json` | `10a83893d7a57b3a1b4773c0c6aff6e78666b4f632b19cd60779a8c8adfa1883` |
| `.devtools/ontology/reviews/commits.install.json` | `3cc136a3e1501fac703f93dfd9954753e8ca090d0661fe7a16c07dc05e59ccaf` |
| `.devtools/ontology/reviews/components.index.json` | `0078ed9dacc4de018cd5a327ca01537f1a631403898697ad0c061c2336b451b5` |
| `.devtools/ontology/reviews/components.ontology.json` | `d8c501788f45e9517c66b3d5c102887b0f20afc241e82c25c3c48e49462eae76` |
| `.devtools/ontology/reviews/components.reach.json` | `3143d5ee961540cc778a2af7ff3275e90e136e7a32628076c32f389dc8449be0` |
| `.devtools/ontology/reviews/components.rules.json` | `ac9017ea590e9f10c17a0c7e744da8b41045448ba50767002d74ab58a7c3e220` |
| `.devtools/ontology/reviews/handoff.notes.json` | `c51e331515cb2561ea9221e98408a2ab3bd511f47b2fa4e090dc99f3f7d25f7a` |
| `.devtools/ontology/reviews/migrate.from_gsd.json` | `5a9252c9075517b221dbe29a56d715120185d52b70ce3b262a2cccf0053ffca8` |
| `.devtools/ontology/reviews/phase.coder_pool.json` | `29721c2a57582a1888690915f5c5c30a04438e7b49ce5765865e7fed8342efea` |
| `.devtools/ontology/reviews/phase.codex_gate.json` | `2b4c08796c48689de532e7aaafc4f2f3d72aa1941b4fbd3b7c8c2c33d5f31889` |
| `.devtools/ontology/reviews/phase.state.json` | `6d765920701f745fcd85b88ed924b5259101b1dd31788c959cd1217744fe481e` |
| `.devtools/ontology/reviews/phase.test_selection.json` | `9a03f671b7785be89e801930d1084b6878e949867c91911403e9361f73e6547f` |
| `.devtools/ontology/reviews/plugins.build.json` | `5d72e18618181776298d84cfab9288bb4f2882159d520d8a00aff3f534d8b43f` |
| `.devtools/ontology/reviews/plugins.release.json` | `beaa57a7d3a4c4a076d67fb5fd33e2166ed1b492c0e68a219aa40936fd89ef07` |
| `.devtools/ontology/reviews/review.rounds.json` | `0df2deb3f407027ace3c5a6ee87dd74031485c05881272523ae1c2af0a125584` |
| `.devtools/ontology/reviews/sync.copies.json` | `53b0e534ee6276e706e947049317a5e0e5af29f8e797f37c4a3f10f810e6b095` |
| `.devtools/reach-evidence.json` | `542f23231c7d21d7c0b4b027535edb17b385f740d018d538087098e20772ce20` |
| `.planning/milestones/wave-adoption/notes/phase-1-spec.md` | `4ad332be190af42cab2adefda02b1e6ee73f885f4d50536307d18c385b4e5fe5` |
| `.planning/milestones/wave-adoption/notes/reach-start.json` | `114be0d81a504084c2c2f660205a1770509191d0fc81455c4a764fe361979b74` |
| `.planning/milestones/wave-adoption/notes/wave-adoption-plan.md` | `54fc795810c952d583d4af9afcbbe7c7826c3e402345d6e8ba7e6259d31a05b5` |
| `devtools/PLUGIN_VERSION` | `08f2bc419c1cbc3521935975a0892f29bbb16e994eff9e0a6fde5af95eaccd5f` |
| `docs/adopt.html` | `fad65c197ffc3d4410416a26bc7be151e7bd57d4bdcffcea31fedc1ac55b0320` |
| `docs/ontology.html` | `16cf6bb606c0c82969b601ee519c3f23b46dbb9022465075bd7697af2e52a9ff` |
| `docs/phase.html` | `0f47994dd2c935c001dbe2025d5d038ce24e0c87ce66aa69d284e714c62b76e4` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `9b6c8825872bfb991da6041aa5d488e9f1c3dd7cf38a9e349bf35b78abc82a7c` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `b52f3031641b366e736b63b980819eed1753d7e1d659ae2fe2daa8aa89af121d` |
| `plugins/dvtm/skills/components/scripts/ontology_admission.py` | `f4577c238b09ea9e92c199b7280612b1f34b4881f248d3859b85eec48d142d34` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `60f2b10576a17adc60f9a71e981530acc4dc05c9241d99487e591527f717127b` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `b52f3031641b366e736b63b980819eed1753d7e1d659ae2fe2daa8aa89af121d` |
| `plugins/dvtp/skills/components/scripts/ontology_admission.py` | `f4577c238b09ea9e92c199b7280612b1f34b4881f248d3859b85eec48d142d34` |
| `plugins/dvtp/skills/process-phase/references/implement.md` | `4e8cf404db8a71fa82d652a3fc594bb9a708a61990142658f688f88dff1a0410` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `a981a0d5fdc0a1d6b610129dd627778c0a9287e2713c2bc6c09c72763396c2b0` |
| `skills/components/scripts/ontology_admission.py` | `f4577c238b09ea9e92c199b7280612b1f34b4881f248d3859b85eec48d142d34` |
| `skills/phase/process-phase/references/implement.md` | `798b867a2e8689aced3ee158d3ebc70ede1ad9a1bb9ece7eeebb100172d3efca` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `a981a0d5fdc0a1d6b610129dd627778c0a9287e2713c2bc6c09c72763396c2b0` |
| `tests/test_ontology_admission.py` | `3ebfe837fcb911037ca493c261d4c58dbbd5896a8b9e7ea314ac7c96a1362e41` |
| `tests/test_phase_branches.py` | `2b819c631aa9dbf17e09c2b1e1443e7ce95af6d9878a5c7b35a00abe2a493e24` |
| `tests/test_plugins.py` | `be8ff7a677f03218e70bab0676badffd2294b521edd568484c738d1b3d1746fe` |
| `tests/test_tools.py` | `b59ceda4edbbf81209959f6ac1b617f6366af0913434ab43947de84c9688f6f4` |
| `.planning/milestones/wave-adoption/notes/reviews/plan-r1/BRIEF.md` | `eeb7ddb51bda62f785fc284a3966f84931c68250f1b845845f7980c363213aba` |
| `.planning/milestones/wave-adoption/notes/reviews/plan-r1/FINDINGS.md` | `5187984719e48cbeb71268fe6ffb5bfba85d6beef9865ef069a1473505c22991` |
| `.planning/milestones/wave-adoption/notes/reviews/plan-r1/brief.json` | `210afc586d255343970575b29f24f02630c09566461f889fad44791d0b4a3519` |
| `.planning/milestones/wave-adoption/notes/reviews/plan-r1/review.md` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/wave-adoption/notes/reviews/plan-r1/run.json` | `4a0d4a74eae0cc65ffe729d106360049d9821a072a56f6797c38a4868fd58637` |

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
