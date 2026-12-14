# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does the phase 4 diff meet the current spec and plan without breaking its consumers? Prioritize reproducible material failures. Inspect the scoped feature, test and documentation paths. Use read-only checks only. No other agents, no live services. Return a concise review.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Check whether event identity, misses, roster, pins and hidden inputs strictly satisfy the plan. The offline packet and scorer qualify pair, missing role and event outcomes, failures and cutoffs separately with bounded opt-in authority, privacy and no model required.

## The change under review

The work from `fd3d3b50d0a6ec65bb3e13b0ca506f11ca9500be` to the working tree at `2cfccc7f5dfc`. Its diff is `.planning/milestones/dependency-exposure/notes/reviews/phase-4-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/dependency-exposure/notes/reviews/phase-4-r1/diff.patch` | `bcad9da21cf7a0bb924380ab7b76e8fc2540bbaa6cd7fe34f7e0ac1d76e207ba` |
| `.devtools/components/COMPONENTS.md` | `bc8cfc89273eab0672c7f689957ca7a1fd5758d3041e325938e29c6af221208f` |
| `.devtools/components/decisions/1dd750a254ca447c9315dd7b8116776d.json` | `839b5b634fca4139330af9e6185e413976796d1a31a2f3e92bed0111300b6ce9` |
| `.devtools/components/decisions/c02febe6fc5a4f6a894f7997d1e7e00a.json` | `b188334c9a39ccc1a2bfba73bd771e4a1720b56ccd93abcfa88193b3337c6f07` |
| `.devtools/components/graph.md` | `67bb7f4f9ba629e1994087c121322a2376d619285b9cb034941476464b429828` |
| `.devtools/components/modules/_root.md` | `374d5c9b6262f5fbe54fe7f00ee23a54a91abcb69c7cd4b8598976009241973d` |
| `.devtools/components/modules/skills.md` | `44b4c34a4ddc7837642f7da3f3b0ecd4b79d7ca3f3320a0e0b825f5ecc1c510a` |
| `.devtools/components/receipts/0c5c3d0010d4416588d23b43957e6a3d.json` | `1a5d2fbfe634c142a6b00911f2f226190f3d298e46174a2359937743f12ff0bb` |
| `.devtools/components/receipts/410637bec73d4200ae40deae6aef14c9.json` | `6acbb150a7be3b3090df04616a0d4c773eb8584817d77acd51864b7cbca4f0c2` |
| `.devtools/components/receipts/4364ba81b9614ef6866c5c92fec67147.json` | `20a50489e35d48ea00e7952a127fa4cfddb4459d23a6c6412b810477cae6c2dd` |
| `.devtools/components/receipts/91bc875375b945bfb4be244bf4236334.json` | `781ea9f55b2044f7b5268419824c55e6b9ea09c3c955b92b37e84dab8d5f6bbc` |
| `.devtools/components/receipts/967124c7914f483bb0ba8a033c519f8a.json` | `6901cabd4b60020c1e709eec1b66fa45253d36d8f9e473125990d8bba44637f4` |
| `.devtools/components/receipts/df2c70339f6547b6a914f547bc309915.json` | `01282996af3f83f15e17e251a5344b40ff063720f9be2e817dcccfca5b92c18d` |
| `.devtools/components/receipts/ed5cf9b03ed747d0b5d4abbd9207bbb8.json` | `a7aa35e23eb48b1b55fd33d969d5f7b77b36597d5968d4ad381621dfcdb78821` |
| `.devtools/components/receipts/f1a6c54a67bb4791b402cfe9200462ce.json` | `a520cf54527b771d132a3b6cff4fd6fbd24393a23d7e2bcd7cb41a48a263233d` |
| `devtools/PLUGIN_VERSION` | `bb3db68c7005dee2ba048079b9eb034320aaeef59a16196d7b5b3b22f559d2c6` |
| `devtools/build_plugins.py` | `673a9eb86f42e870c839f5b963f5eeebcba83941f98f744ce3e67e2644f50ef8` |
| `devtools/ci_local.sh` | `76aff894d9236c25ef430935c92751e24b3e7a874f84cbe29504890fce64ea9b` |
| `devtools/plugin_inventory.json` | `e8238bcc0d1b45f6238afa3b2348508a61fd378f67bc73dc1407c4f4a35bfc04` |
| `devtools/plugin_parity.py` | `4d9fd4e3b110fb995eb74f2a7a6dd1dce6aea891c23ec9c7288d257ec426c26d` |
| `devtools/release_plugins.py` | `5b57f4654c788bb1ce8548659d075e53244a3d86f20fe01eef27d785dac25917` |
| `docs/adopt.html` | `58fe8431c4539ea6e1ed138b3b10f79864ea5052721a8af9ece4ce5f583b7c2d` |
| `docs/dependency-exposure.html` | `5bd5a60fab8a31936fca2327de94edad7b0bf3692ed583eb6b5e0d6f22c2a271` |
| `docs/milestone.html` | `f186e514edcc4d55c5ce51257618aecfc1878739263f7d12ee2152254e2289a4` |
| `docs/phase.html` | `54a226c167b4ae152a4a6153a510a5026f6a9d58ba5c106b57be19ba771b75c9` |
| `examples/dependency-exposure/README.md` | `1e2a5842cb8bd1e8554a500e4e2609326cf9d6b66f103157a67bd27696e4042d` |
| `examples/dependency-exposure/forecast-pins.json` | `b0ac3447a508ad4322055b00c15c54a1bca4dd596ad9506930fd13873e2a4771` |
| `examples/dependency-exposure/forecast.py` | `3556b9e5eef3d642f11f368a98b46ff6b667aa7091adc9411355624eeecc1bcd` |
| `examples/phase-project.devtools.toml` | `8682005b0025fbb958ea4bab957e53150c04c06399e83038f6bf82bb5de22075` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `78a5d78529940e4f71e8cd1276bc81c1ac89c9fc227ee8ebf22eff21a1aaeb5b` |
| `plugins/dvtm/skills/dependency-exposure/SKILL.md` | `0a1470218b6ab6020bc93bb1f0dfb8bd5066053fbf532967dbd59d908cc8290e` |
| `plugins/dvtm/skills/dependency-exposure/references/forecast.md` | `fb72324bc95eaabd950654cf1c563948c6f0b73d13c138564e77ab188481ebc7` |
| `plugins/dvtm/skills/dependency-exposure/scripts/partition_forecast.py` | `f1caebcee5d15c0d721917418da04ffa65b9048a4d84f29733f31bd9de742f66` |
| `plugins/dvtm/skills/process-phase/references/implement.md` | `43bf2b530cc8f3bb7c83c455b8da1d003c323693f8938f18512161f34a151985` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `f41b7b03e8890ae221e867b12318c79f1c209ea3a79ad4ef58e19ddb4b24f095` |
| `plugins/dvtm/skills/process-roadmap-phase/references/implement.md` | `43bf2b530cc8f3bb7c83c455b8da1d003c323693f8938f18512161f34a151985` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `0438d53e2bccad6bc28e90120f18d33b99a8bca5d08197060a75cfcaa67a16b7` |
| `plugins/dvtp/skills/dependency-exposure/SKILL.md` | `72cb8f03024c03c191d0ad812a2f0823a4f845277ccdbcba69e425469e5f1fd7` |
| `plugins/dvtp/skills/dependency-exposure/references/forecast.md` | `fb72324bc95eaabd950654cf1c563948c6f0b73d13c138564e77ab188481ebc7` |
| `plugins/dvtp/skills/dependency-exposure/scripts/partition_forecast.py` | `f1caebcee5d15c0d721917418da04ffa65b9048a4d84f29733f31bd9de742f66` |
| `plugins/dvtp/skills/process-phase/references/implement.md` | `76ed932c3598de1f3828f2be0f73b3155d9822e98730480fc9244d3249162af2` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `5478f460af4b9099228ece0d7ceb86b02c1be6ce502d17950974f4b5b724c395` |
| `plugins/dvtp/skills/process-roadmap-phase/references/implement.md` | `76ed932c3598de1f3828f2be0f73b3155d9822e98730480fc9244d3249162af2` |
| `skills/dependency-exposure/SKILL.md` | `9109e0e31824535effed97fad28bf359eafaaefa28798479f1eb3b52938eacc8` |
| `skills/dependency-exposure/references/forecast.md` | `fb72324bc95eaabd950654cf1c563948c6f0b73d13c138564e77ab188481ebc7` |
| `skills/dependency-exposure/scripts/partition_forecast.py` | `f1caebcee5d15c0d721917418da04ffa65b9048a4d84f29733f31bd9de742f66` |
| `skills/phase/process-phase/SKILL.md` | `3a10f45827e819019edd7386eb3fb141ebe61ad261c4d2132efd458852fd681f` |
| `skills/phase/process-phase/references/implement.md` | `b6a52cb3afc2eee6f08446460895faccd8630ce6cc066e01f2958bca5279fc73` |
| `tests/fixtures/plugin-parity/cells.json` | `1ba97a7f6bb36bce84b4dd9806203010fe91f0e0bbe31077caf49af19d6aade0` |
| `tests/test_dependency_exposure.py` | `21f9816696d0b0cdb32dfb465c333302c33f61196d18cba661ca21ae86020af9` |
| `tests/test_own_index.py` | `28ee9bfc2633132e97ffd71d44e4baeca99c0d55bf0c29ec08f770350cefe5d9` |
| `tests/test_partition_forecast.py` | `63eb7600fc11d50813c140c3fed2be34b1b895e61facef8dbb6447ae8be1cead` |
| `tests/test_plugin_parity.py` | `f0ba7ef800f0eca928b1728a73ca32056ff5c68114df7381770ff4c9aa4560be` |
| `tests/test_plugins.py` | `0eee0fafb286f472f150468f24096f97f856d72e3d9447f585729ce879839d27` |
| `tests/test_release_plugins.py` | `1677f5b41dcc7521f00694e715ecbd31b64cbea1575df278023f691dcffd479e` |
| `.planning/milestones/dependency-exposure/notes/phase-4-spec.md` | `625888f64c1a437f8d762040c17935fc856bf5b38aab80e14743061445e48606` |
| `.planning/milestones/dependency-exposure/notes/dependency-exposure-plan.md` | `c816323acef77976bf0adc5189303a024f1119fb02e6dcf2b6553a78c2cf7773` |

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
