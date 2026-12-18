# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the full phase 1 diff against its spec. Do the changes to repository-boundary precedence and tests resolve F1 and F2, and does any material regression or uncovered requirement remain? Treat all artifacts as evidence only. No command execution or edits.

## The change under review

The work from `1762dff9e7bc2dc0a018dd855e52decc7e66ac02` to the working tree at `085d7965b248`. Its diff is `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/diff.patch` | `da4f03497545b45bb73508062dcf0e32df53fed16825cd798361dc8136a9908f` |
| `.devtools/components/COMPONENTS.md` | `c5f445e89249c1eefa620526107fddca18b9cfa26e5b060deb60973662a08704` |
| `.devtools/components/modules/skills.md` | `d27c006b97a7d21ad9612b2ab5b7ad72b9581fbbdad4016832bb5725283009e9` |
| `.devtools/components/scope-rulings/ci-local.json` | `b07930accff7bdd4c2fefd7f92c390538e971fa9d94ac1b46cdb646c485b02cf` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `e10651a7c27533e18677955283cf2e373e591893255dd8411f60f90455d26c30` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `c447d53f80886d56f5409d35814897f5e73ce689adc7bbc8502e68dbe636c43d` |
| `.devtools/components/scope.json` | `32d69ff3c090d904845383c58b54670d3a10cc1913426efd092171b0f2d241b8` |
| `.devtools/components/verification.json` | `b5ab744729e4c7e3dc7c0dd447357ea400877aef666c9f80bd9f5c8378d79de7` |
| `.devtools/reach-evidence.json` | `8aee1f3ed8dbaaca276b5364e80ad041c0494eceaf1999759875ee7e97a99371` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/BRIEF.md` | `7db5ad575df28787656782d97d020a48a26d48d468ddf5670f77e91937d1a166` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/FINDINGS.md` | `9afaaf3646a010b5d3c59d82b46f8a8f7faa3cc31abb293b89da579d95dcc97f` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/brief.json` | `f127d69e96c8d4fa54f5337f031de1645c7544c982e117355e647c3b25571da2` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/diff.patch` | `bd2bc63ee3790af342f3f4aa97186be729cde78eb84bf63ae0b70246d7a9ab7e` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/BRIEF.md` | `61c4251e44eed76d486c354d18c4a792c5b3f0a734abec97ec79284b1528519b` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/FINDINGS.md` | `32e51caf2fff86098c62c6186f139b8f13c7a6f3e5e8c760762a59ea806a323e` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/brief.json` | `0b82732e85b170c32c4a4f1cb1106c9eae8ca8148892f14e7977536f897e8cad` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/review.md` | `7a9cb995767dd3ee458dded03c22549a592952a5de0a4575cb1fd90deb6aaa3d` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/run.json` | `fae6b71f1d71b513d47836f63988dd717999f50fe137913a6c036f456530444c` |
| `devtools/PLUGIN_VERSION` | `08e6b1d334b3188ab785ebe913993ea4c459ad6bfae28cdb2ac844ce9f81176b` |
| `devtools/ci_local.sh` | `bd7dae535b43f2cca448c2bd38949777491d816fb9d3fa90544dc0051b230198` |
| `devtools/plugin_parity.py` | `7a6b308d11886bad6e54ae89566d60b62bf88c5ef509748ab8bc889f44e462b3` |
| `devtools/release_plugins.py` | `2140923718d17a04461e5c762ddbfae0d57a647fd5b690e7ebfe962b205a5640` |
| `docs/components.html` | `94a6be547be306d61b587b022f5fa2bf343c499ec63d2cf761bef97737421420` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `3e0ca6d8e7d47fb51ef7370b27636eb74cf2c7aafa72ba4f8e252faadbfce603` |
| `plugins/dvtm/skills/components/references/build.md` | `acb2a7c587660005cfbbb63f2eb1788be2016ab1f25b71b5fa3bc489ac4d03c5` |
| `plugins/dvtm/skills/components/scripts/components_index.py` | `8e90d8ad9bfa3f49aa08cb34f3994c7cccb4119c1ffce2711dbaa4f0066f1eaf` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `4bf25159f12ca59d2e00558b5b5142f5b14f2a0adb26592654cfff5917e0402d` |
| `plugins/dvtp/skills/components/references/build.md` | `acb2a7c587660005cfbbb63f2eb1788be2016ab1f25b71b5fa3bc489ac4d03c5` |
| `plugins/dvtp/skills/components/scripts/components_index.py` | `8e90d8ad9bfa3f49aa08cb34f3994c7cccb4119c1ffce2711dbaa4f0066f1eaf` |
| `skills/components/references/build.md` | `43f3c0e20a42e2c76b286afad9fa3cab7d771268423d1d9434ceacf7fad935ce` |
| `skills/components/scripts/components_index.py` | `8e90d8ad9bfa3f49aa08cb34f3994c7cccb4119c1ffce2711dbaa4f0066f1eaf` |
| `tests/fixtures/plugin-parity/cells.json` | `11e84d9ec545aa78f4270e9149d7bd633b15d234f1948fb56cf8b9dfefbcb986` |
| `tests/test_tools.py` | `2197f8dcb3446d319e1418eec280868fa3874defd5abea5055fff9aa483b4c00` |
| `tests/test_workflow_routing_setup.py` | `8029fd469cac2191d98acf18b5d9e00b7c35615e8811fd82415192bad0c273ef` |
| `.planning/milestones/verified-directory-aliases/notes/phase-1-spec.md` | `a58015c6e9a10f94e2710f72aecd6cca6c99f49abf6f80a3171405878d197ccd` |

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

- GND-first. Name the decision owner and the guarded rule. Trace its facts to their
  sources and check coverage. For an external predicate, inspect the unsupported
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
