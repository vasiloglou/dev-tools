# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this diff implement the phase 1 spec, and what does it break or leave unguarded, in particular for an approval that a checkout or pull request could supply itself?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A range check adds the DEVTOOLS_COMPONENT_SCOPE_APPROVAL variable to the clone's approvals and never reads it for a staged check.
- C2. The staged check and --scope-from-index compare scope.json and its rulings with the index, not HEAD.
- C3. An approval may name one digest or a nonempty list of unique lowercase digests; anything else is refused as ambiguous_scope.

## The change under review

The work from `cedf1800d4d3ad8f01cf50beb3c2bf45e05d25a4` to the working tree at `f92d7b5fbe5a`. Its diff is `.planning/milestones/ci-scope-approval/notes/reviews/phase-1-r1/diff.patch`.
- new: .planning/reviews/pr-133-r1/posted.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/reviews/pr-133-r2/posted.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/reviews/pr-133-r3/posted.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/reviews/pr-232-r1/posted.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/ci-scope-approval/notes/reviews/phase-1-r1/diff.patch` | `92dc24bd595e1fccd98b7d61f15bbacce20f1c1b988ae90806ec33e78373d8db` |
| `.devtools/components/COMPONENTS.md` | `f8bca44a3fe6213b6af411a46998bd3da469653d5fd6e2a7af7517ee3814097c` |
| `.devtools/components/modules/skills.md` | `538377768b50c9493be24bfd15baf52e77006300a3dfe723f873912ffc88b79b` |
| `.devtools/components/scope-rulings/ci-local.json` | `e75aff2f111a32593f8ab67a3247296dd710c87a1ce755880b20e936c966ae48` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `cd71ace25c90fb4207c0924c71a083a8b031bcc0fafa99c4a30ecf8b529dbd87` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `380699dd5ec08e1ca29f7d24b98673d16ae3513dedb12a01eca4277c2fca5ad1` |
| `.devtools/components/scope.json` | `a5c168aa16a5bec22259c5ab2414857cb6bd78ef6302e40ae1e55af7fa96e87c` |
| `.devtools/components/verification.json` | `4117c2c111d8176b070422ab455cdee6ae6786c3cce72e5ab6907b5c9e6064f4` |
| `.github/workflows/gates.yml` | `31c807d4889f5df683e87ae7c357e11107d7be9ca734fba619c22e6c564c0b8d` |
| `.planning/milestones/ci-scope-approval/notes/phase-1-findings.md` | `57b2ecd98437a9c474e2ef6e5b854c030350805f35b5c0dd47cb109b0a61d43b` |
| `.planning/milestones/ci-scope-approval/notes/phase-1-owner-waivers.md` | `b8021ee63e9af46ffc645c752922ef43e5937059ad16a2e38d9ee3896ba45f49` |
| `CONTRIBUTING.md` | `1f49e66d7941b4b642fb292d0cda1531094a01231d883f7df92569173915d4b7` |
| `devtools/PLUGIN_VERSION` | `79458421b78f328cd7bf764d6371cf80e237ce5702a16e1c01e59266ee900733` |
| `devtools/ci_local.sh` | `202eb362d71c829d803386125c341e1ec0b43bf3bbce2ed9554404862049c1ca` |
| `devtools/plugin_parity.py` | `09419a616aaf8bd0df1fbb27dda224507bc7c871b9cff3da533491e27b1cf65f` |
| `devtools/release_plugins.py` | `f15c632dd6549e5fa23d2fb4266a18185ccb84d830e41a132c7b3f7da5f7297f` |
| `docs/components.html` | `b5f4371b674c7d4c9c6cc2f3e1447f1c6f7a6484c985057d4690e77b05ed2d7e` |
| `examples/components-check.yml` | `f6b3896d3c66df3494a0f34eea6f64da96c5510c9b8b85d3a49c29990a780716` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `ef20a4cc01068ac735a6fd498dcce821c42afdf65265dcce53b38633900b32e7` |
| `plugins/dvtm/skills/commit-checks/SKILL.md` | `1ac08d6f08daef5f03d5859ac7c4207b3715bd70adc74b3bab772fef8e2eaee1` |
| `plugins/dvtm/skills/commit-checks/references/components-check.yml` | `0f574e31bfc9d371a372720e4dc16de9874459cf97baff7952c19d6cc3792ee0` |
| `plugins/dvtm/skills/commit-checks/scripts/check.py` | `337d8effa47d79797844f58f5b03d380772e38e6a06e7afc1605a0e5559fe616` |
| `plugins/dvtm/skills/components/SKILL.md` | `741ce0b5e8e194c3de9907151099761baff6a0eb0590d11ac0e96e5daff2923d` |
| `plugins/dvtm/skills/components/references/build.md` | `65cd92fa4e89baefde3840f33b7a94a857d2c6fa35c60d1bf579a53a14340f47` |
| `plugins/dvtm/skills/components/scripts/components_index.py` | `c0c384af1159b576ee5f5ad8c56a09b81b77a59ecf25946e17dda03304b03d9a` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `034cc63f334b552dc524c33cf5a6eaabb71061530f609df10a98da5d72c365cc` |
| `plugins/dvtp/skills/commit-checks/SKILL.md` | `739b8ee5cf1c220395a1e41fab9b290d084d0639e18dfc246d373a9d52123cbb` |
| `plugins/dvtp/skills/commit-checks/references/components-check.yml` | `0f574e31bfc9d371a372720e4dc16de9874459cf97baff7952c19d6cc3792ee0` |
| `plugins/dvtp/skills/commit-checks/scripts/check.py` | `337d8effa47d79797844f58f5b03d380772e38e6a06e7afc1605a0e5559fe616` |
| `plugins/dvtp/skills/components/SKILL.md` | `9752cc86f088998e0304b11472509fd758b19c31b62d6cb3a27cb76e58bea800` |
| `plugins/dvtp/skills/components/references/build.md` | `65cd92fa4e89baefde3840f33b7a94a857d2c6fa35c60d1bf579a53a14340f47` |
| `plugins/dvtp/skills/components/scripts/components_index.py` | `c0c384af1159b576ee5f5ad8c56a09b81b77a59ecf25946e17dda03304b03d9a` |
| `skills/commit-checks/SKILL.md` | `2c2ec9efd3e1a195e24b795d3addf8eb998f64b886294c72336361a893031e9d` |
| `skills/commit-checks/references/components-check.yml` | `0f574e31bfc9d371a372720e4dc16de9874459cf97baff7952c19d6cc3792ee0` |
| `skills/commit-checks/scripts/check.py` | `337d8effa47d79797844f58f5b03d380772e38e6a06e7afc1605a0e5559fe616` |
| `skills/components/SKILL.md` | `88cbe696bed96a948d0a07e4763e45adf8f54589fce5b24a1d6d7e949d3acede` |
| `skills/components/references/build.md` | `1c0e6ce17ca80e2f661e5eb9e571a04234bcbe5383a6f7fc5b8011638bf48d5f` |
| `skills/components/scripts/components_index.py` | `c0c384af1159b576ee5f5ad8c56a09b81b77a59ecf25946e17dda03304b03d9a` |
| `tests/fixtures/plugin-parity/cells.json` | `2cdc25acb73fd3e955db524f23299af8e4cb846e88ae1b6f59aecabd9fdd70bf` |
| `tests/test_commit_checks.py` | `feac46fc97ba8aece49cb8c6760c2364eb88a677e188e61f999cfc6f86737069` |
| `.planning/reviews/pr-133-r1/posted.json` | `c066df3b6097d95f9203b61eca24d303c423eba795219c0946da32396e780af7` |
| `.planning/reviews/pr-133-r2/posted.json` | `0e255eb91f1647cd64e945925b3b009e622d626512652aa9faf6ca1a092c8a9b` |
| `.planning/reviews/pr-133-r3/posted.json` | `a99f52503e2c1b752874fad7b4597dd525d898731d333be85edca7f4e047104c` |
| `.planning/reviews/pr-232-r1/posted.json` | `69f3f64b280db23c057b90c6944d7a5cfef4e2b21e156fde4b9436ad489bfeed` |
| `.planning/milestones/ci-scope-approval/notes/phase-1-spec.md` | `1abfb06da296e4a48bf08d47eae1dd57329a66bbbd41ba42bb706380091a5923` |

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
