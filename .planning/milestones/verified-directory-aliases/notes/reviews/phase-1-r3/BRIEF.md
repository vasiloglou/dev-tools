# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently assess the entire phase diff against the spec. Do the prior findings still reproduce? Are there unresolved user-visible failures? Report actionable findings with concrete reproducers, distinguish advisory limits and avoid any command execution.

## The change under review

The work from `1762dff9e7bc2dc0a018dd855e52decc7e66ac02` to the working tree at `f6dc290e462c`. Its diff is `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r3/diff.patch` | `35f9e8b70030c71175dac649f49288eab7c2bea5a70553b2959e0d5b6d6fbe0b` |
| `.devtools/components/COMPONENTS.md` | `095d19216794d2113994d270aa25445b68e921226aa38fa23dadce717087e4a0` |
| `.devtools/components/modules/skills.md` | `2e1af211050fe20c0bd11c1768bb9c80f57ef9eb7f0e797aa23628683ad4053b` |
| `.devtools/components/scope-rulings/ci-local.json` | `b07930accff7bdd4c2fefd7f92c390538e971fa9d94ac1b46cdb646c485b02cf` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `7627abb0cc95d7dd4133ea22724e56146e1755089743d887a4e39269d743f601` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `bcd8cc342b1cae540a01d12db73c4e2bd142f292e920a0d5475a71a30b2e80e8` |
| `.devtools/components/scope.json` | `39554c0f9ab7f88fae6c74403ab2acef5939231c6bff70cc9cff0e31a78da09e` |
| `.devtools/components/verification.json` | `bdecef9da0f41d39fb09aa975958c8992816a2b24be3bc6f73853ef76008815f` |
| `.devtools/reach-evidence.json` | `38952e6395a6174dcddab6863f2a6eb7f45f313938856aea94694178c828d71a` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/BRIEF.md` | `7db5ad575df28787656782d97d020a48a26d48d468ddf5670f77e91937d1a166` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/FINDINGS.md` | `9afaaf3646a010b5d3c59d82b46f8a8f7faa3cc31abb293b89da579d95dcc97f` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/brief.json` | `f127d69e96c8d4fa54f5337f031de1645c7544c982e117355e647c3b25571da2` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/diff.patch` | `bd2bc63ee3790af342f3f4aa97186be729cde78eb84bf63ae0b70246d7a9ab7e` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/BRIEF.md` | `61c4251e44eed76d486c354d18c4a792c5b3f0a734abec97ec79284b1528519b` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/FINDINGS.md` | `32e51caf2fff86098c62c6186f139b8f13c7a6f3e5e8c760762a59ea806a323e` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/brief.json` | `0b82732e85b170c32c4a4f1cb1106c9eae8ca8148892f14e7977536f897e8cad` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/review.md` | `7a9cb995767dd3ee458dded03c22549a592952a5de0a4575cb1fd90deb6aaa3d` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r1/transport/run.json` | `fae6b71f1d71b513d47836f63988dd717999f50fe137913a6c036f456530444c` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/BRIEF.md` | `25d014459ec52c38e47b8d07ba491c21bcf1c069e06ecd5681d4da735d05ff23` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/FINDINGS.md` | `5af1e26a1cb2adfdd9446fd8fde2dd51f24c84ed50aea3af0df515376aaa75d2` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/brief.json` | `a77d0913ca7f5a5532b9a3c3a359ee3a1df13028fdc5f8c5fffc2b75b008635c` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/diff.patch` | `da4f03497545b45bb73508062dcf0e32df53fed16825cd798361dc8136a9908f` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/product.diff.patch` | `0d8223d2960074e67fa70a1812fbbaa539acd7f5f93b27d9b792815243e29e5c` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/reader-extract.txt` | `4e68749efdbcb24be83dfa365386a0f215ae4245633cbe4652dea21e9fc85632` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/transport/BRIEF.md` | `4fbb7244125cd9906f75395e537b2cb1fd0e0dd043d72024afff4039c3f21390` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/transport/FINDINGS.md` | `fab4ac15ebc1235ce1f58c460b7a0e37bef388a0901c28ed80613569b66dea08` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/transport/brief.json` | `dd97da3d25a9b5f2811d49ae0bf3abc1d8c40df6f314dc8b2ccce1909fc6eae6` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/transport/review.md` | `ea43542a022837fb712ccd56e4a35b47ee765c9215426103280c0c11051408f5` |
| `.planning/milestones/verified-directory-aliases/notes/reviews/phase-1-r2/transport/run.json` | `97cc68435011bd8bc0b8b82f036b80eedf72a5cb0dea31e886cccc3ef651c2fa` |
| `devtools/PLUGIN_VERSION` | `08e6b1d334b3188ab785ebe913993ea4c459ad6bfae28cdb2ac844ce9f81176b` |
| `devtools/ci_local.sh` | `bd7dae535b43f2cca448c2bd38949777491d816fb9d3fa90544dc0051b230198` |
| `devtools/plugin_parity.py` | `7a6b308d11886bad6e54ae89566d60b62bf88c5ef509748ab8bc889f44e462b3` |
| `devtools/release_plugins.py` | `2140923718d17a04461e5c762ddbfae0d57a647fd5b690e7ebfe962b205a5640` |
| `docs/components.html` | `94a6be547be306d61b587b022f5fa2bf343c499ec63d2cf761bef97737421420` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `3e0ca6d8e7d47fb51ef7370b27636eb74cf2c7aafa72ba4f8e252faadbfce603` |
| `plugins/dvtm/skills/components/references/build.md` | `acb2a7c587660005cfbbb63f2eb1788be2016ab1f25b71b5fa3bc489ac4d03c5` |
| `plugins/dvtm/skills/components/scripts/components_index.py` | `dcf2481a0bbba7530714d246e955d87f64316f8edb352ca25167c3605e98cffd` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `4bf25159f12ca59d2e00558b5b5142f5b14f2a0adb26592654cfff5917e0402d` |
| `plugins/dvtp/skills/components/references/build.md` | `acb2a7c587660005cfbbb63f2eb1788be2016ab1f25b71b5fa3bc489ac4d03c5` |
| `plugins/dvtp/skills/components/scripts/components_index.py` | `dcf2481a0bbba7530714d246e955d87f64316f8edb352ca25167c3605e98cffd` |
| `skills/components/references/build.md` | `43f3c0e20a42e2c76b286afad9fa3cab7d771268423d1d9434ceacf7fad935ce` |
| `skills/components/scripts/components_index.py` | `dcf2481a0bbba7530714d246e955d87f64316f8edb352ca25167c3605e98cffd` |
| `tests/fixtures/plugin-parity/cells.json` | `11e84d9ec545aa78f4270e9149d7bd633b15d234f1948fb56cf8b9dfefbcb986` |
| `tests/test_tools.py` | `2a5eb2c2f4a184c926d9c03ee5dae4a61fb09efb47a3e766c248979051effd4c` |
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
