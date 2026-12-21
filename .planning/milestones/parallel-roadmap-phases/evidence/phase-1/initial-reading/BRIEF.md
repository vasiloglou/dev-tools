# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Which Phase 1 obligations of #248 fail on the actual diff? Trace a legal untested input, malformed inputs, dependency closure, evidence freshness, conflicts, capacity, read-only operation and delivery in both plugins. Respect project rules. Read-only inspection only on this Mac, no execution of tests or project code here, no SSH, no edits. Give exact repro inputs for execution on beast-3 by the driver. Distinguish uncovered risks from demonstrated failures.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The selection uses explicit dependencies, rejects invalid requests without partial rows and keeps the named milestone and single-phase routes.
- C2. Recorded completion, verified outputs, eligibility, tentative slots and authority are distinct and fail closed on unavailable or moving observations.
- C3. Installed and synced phase previews agree across both harness selectors, with no launch or state change.

## The change under review

The work from `585e0b33109fbdab6b7a760a3d0ee7d2cffec896` to the working tree at `a26bfe62670d` with uncommitted changes. Its diff is `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/diff.patch`.
- new: plugins/dvtm/skills/process-roadmap/phase-preview/model.orm.json (not tracked yet, so not in the diff: read it whole)
- new: plugins/dvtp/skills/process-roadmap/phase-preview/model.orm.json (not tracked yet, so not in the diff: read it whole)
- new: skills/milestone/process-roadmap/phase-preview/model.orm.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/parallel-roadmap-phases/notes/reviews/phase-1-r1/diff.patch` | `94313c33dd15b5d2d94b251e821f38dcf5bafe39a1444d8743f495799fa618df` |
| `.devtools/components/COMPONENTS.md` | `a78828484a7e7a6c9088fc9e5d13cd5e92db03b2872ec785a8145b45c966d34b` |
| `.devtools/components/modules/_root.md` | `f9ca285cdcd5cc8b3409ac04f341572f7798d6543d897a6f7e4b91b78f5c2472` |
| `.devtools/components/modules/skills.md` | `38f22d1d9edef9fe62cf24782a5e94869e9c37cfbf9f820ae44746752f6d14f4` |
| `.devtools/components/scope-rulings/ci-local.json` | `6fdc9eadea2248e120da77f599885cb9f330ea88f5fa63f2e0c7098817ccaa00` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `5107e444bbf2316309cc8ec2f8303c7d5c12662caa6d05c51f8f5f9ed2c57384` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `a99a7d030b19b16578b9785af48a97634fff05236e8d34d60ad3975363442273` |
| `.devtools/components/scope.json` | `9438a9164fdd4d3badd28e3c5cdeb9f68fa98e2fbad7bac8b2effc4b5f7fddc5` |
| `.devtools/components/verification.json` | `01f3419aeaee88d9ca92a6470952e9eda3bb027d88f2ab6feedf48366a5e0da7` |
| `.devtools/reach-evidence.json` | `5f48744c4d7eb4198a1044eb8db7e44c94125e435d9dd7d75fd447c43cc6c607` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-1-REACH-START.json` | `5678e8cf3adeec757290b603d10b9bcf005b5d5ac25513c11e6fcfc539cfcf46` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-1-progress.json` | `5cd5c9b43ae0da9131d8c5f784606ae4d4dc7d4f6a9c157adbcad9ea48ff27bc` |
| `devtools/PLUGIN_VERSION` | `5c4a143e5b3305de27e0a1415e559b392899dedb99bc2f0d12286ac8e45b1a48` |
| `devtools/build_plugins.py` | `611cd4e2fc124bdcf90a901f8d6d46a09c2ba879a869a3b73b0c3953e3a93596` |
| `devtools/ci_local.sh` | `f7fba7c669e9a661485a2b0d4dd24a22a0678980052563814745c066cabff0f9` |
| `devtools/plugin_inventory.json` | `4f092deb2012d1194caf2d723fa9e9004c69cf758802b3309bb5c56268c9585d` |
| `devtools/plugin_parity.py` | `f4a2a0dae7c38dc174925a1a0dd5bab4f64ff785198fd8e5f6ffc0d4b015ee75` |
| `devtools/release_plugins.py` | `5db8f68138cd221b343824836e110ca5fce8c43f4dc900fa5ee3833a8e06c471` |
| `docs/milestone.html` | `c7822083308b4199c02afd1186d42a2c46b20aff2a56277c8b12eea6fd0a2738` |
| `docs/phase.html` | `5bac45c59388c976e07b81c229e43edfe611f60c37ad500a6db53b4b85906470` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `343fc0bf38da3cff260ebcfad710a0264f5583852d0717ef405751b8d72cec72` |
| `plugins/dvtm/skills/process-roadmap/SKILL.md` | `7aac39f622d475e7803cff0a9a696efe0b6ff120c26ce1b10405e746f2a88681` |
| `plugins/dvtm/skills/process-roadmap/references/preview.md` | `21ad4e19297a328b74a6098af09aebac89eac571bcfd68f3ef83f9aa4bc1bb83` |
| `plugins/dvtm/skills/process-roadmap/scripts/roadmap.py` | `f917d1ef432915c347994be39aaa509882ba109728bfcceb6162e22943b5dfdb` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `f8027d74c874ac0766d475f680b3ff67af7a41b1a3245ee9a4f88e485bc978ae` |
| `plugins/dvtp/skills/process-roadmap/SKILL.md` | `f06041e26a1a3f02e22b6ab94f780b7bc584a6201e997770306354e7d6499428` |
| `plugins/dvtp/skills/process-roadmap/references/preview.md` | `21ad4e19297a328b74a6098af09aebac89eac571bcfd68f3ef83f9aa4bc1bb83` |
| `plugins/dvtp/skills/process-roadmap/scripts/roadmap.py` | `f917d1ef432915c347994be39aaa509882ba109728bfcceb6162e22943b5dfdb` |
| `skills/milestone/process-roadmap/SKILL.md` | `1d7928bb860a4f9671a4bade5cb3a3bc01b6f5303ddbc595891d0267739d413e` |
| `skills/milestone/process-roadmap/references/preview.md` | `dd4688720a505abf493c5b9f875d8dfaad24a0e1b16e0dc103870582df18efd4` |
| `skills/milestone/process-roadmap/scripts/roadmap.py` | `f917d1ef432915c347994be39aaa509882ba109728bfcceb6162e22943b5dfdb` |
| `tests/fixtures/plugin-parity/cells.json` | `9d0726c87f20b73d996b62137a697631ffb202ac7d277f381bef57ccd16fc479` |
| `tests/test_dispatch_delivery.py` | `95457917a6c74596d0d88d8aea1c0bb31aceecf293bf69b06a7ac746a1143438` |
| `tests/test_plugin_parity.py` | `80f4ce195b3ed8351dad6613e4270875a2710cac7300f16521647e50a0926415` |
| `tests/test_plugins.py` | `4eb03601c42dfcbd3c414749c64374027623e554dbb1c913a5b081f73be5338a` |
| `tests/test_process_roadmap.py` | `ad45419140b85a0e07ad35634c9e580553959109657f6b6fd979cf0e38675989` |
| `tests/test_release_plugins.py` | `26e8ac955633c66be677d0b54911d0b8e52587b72dba881dd76bce7528b78708` |
| `plugins/dvtm/skills/process-roadmap/phase-preview/model.orm.json` | `c043803a1e2dad5adbd070e9f94e2159c610366a8cf6c0f7c484b138f6f8ca66` |
| `plugins/dvtp/skills/process-roadmap/phase-preview/model.orm.json` | `c043803a1e2dad5adbd070e9f94e2159c610366a8cf6c0f7c484b138f6f8ca66` |
| `skills/milestone/process-roadmap/phase-preview/model.orm.json` | `c043803a1e2dad5adbd070e9f94e2159c610366a8cf6c0f7c484b138f6f8ca66` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-1-spec.md` | `263a87847a49faaf92c760c122c8143d741eaaa6be5d84ed5aa77c56383dc593` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-1-ruling.md` | `fdf489ee5feeb91d2b7c6b0c23abc5a315384a2e54c483fbf841328f36c0d696` |
| `.planning/milestones/parallel-roadmap-phases/notes/phase-1-cases/answers.md` | `c9427ecc949ed6058f59837e9ffba4d2589b5e67134c3e8dbcd2aa4b180099fa` |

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
