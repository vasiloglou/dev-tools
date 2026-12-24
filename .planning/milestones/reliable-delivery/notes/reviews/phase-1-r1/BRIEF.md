# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can any submit or stop event, clock, malformed probe file or concurrent hook make the probe open or alter a run, change the journal, leak a path or identity, or report match for another checkout? Does moving the lock body of transaction into private_lock change any existing behavior? Do the skill and docs text match the code? Report wrong behavior with a reproducer first, then missing coverage of the spec's obligations.

## The change under review

The work from `origin/main` to the working tree at `0fdbf9ca0df5`. Its diff is `.planning/milestones/reliable-delivery/notes/reviews/phase-1-r1/diff.patch`.
- new: .planning/milestones/ci-scope-approval/notes/reviews/phase-1-r1/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/reviews/pr-133-r1/posted.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/reviews/pr-133-r2/posted.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/reviews/pr-133-r3/posted.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/reviews/pr-232-r1/posted.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/reviews/pr-237-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/reviews/pr-237-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/reviews/pr-237-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/reviews/pr-237-r1/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/reviews/pr-237-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/reviews/pr-237-r1/run.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/reviews/pr-249-r1/posted.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reliable-delivery/notes/reviews/phase-1-r1/diff.patch` | `276f13210e96feca4093f5d4e71ab38e309c9080c4d5d7985c81ef9d669574a8` |
| `.devtools/components/COMPONENTS.md` | `d04e9bfffc9ea8fd48d7cdd16a20f01d0ce196ba069759f72df1f73f019b211a` |
| `.devtools/components/modules/_root.md` | `dc72268f715474c2622f129696bf0c1e5cb2df8e790ce22899fc61b3b130a48e` |
| `.devtools/components/modules/skills.md` | `ff92015020decb4844bfc1e4e6b33f74915a9e45e75022aae3b9ea68f62e6b8d` |
| `.devtools/components/scope-rulings/ci-local.json` | `75da04fe8bd6e7c49867a71703eaa8d2370ffa9dbdba3ed2b0d4385a1184b064` |
| `.devtools/components/scope.json` | `b3954906f245da0e6aed055feb38e3b8f644e744dc3d21588f88041e1bb8c2fa` |
| `.devtools/components/verification.json` | `5a57b403ccfdd20201ee79523443a84339448433d2164f869d782d2ae6316020` |
| `.planning/milestones/reliable-delivery/notes/auto-intake.md` | `70800c2be59b2fb6fe6fb51a013e47705d76b93b9339a8d742e38e1d2fb62112` |
| `.planning/milestones/reliable-delivery/notes/phase-1-gate.md` | `774e017229fb8192e8ff51857ca9aa3bc8a31d135cfa812688d61a4605d6acb1` |
| `.planning/milestones/reliable-delivery/notes/phase-1-model/model.orm.yaml` | `3237352e4c61b647257c81165e0f8bb5427f4c87b7bf5b11c49ae6d5be90cf4e` |
| `.planning/milestones/reliable-delivery/notes/phase-1-spec.md` | `9c44c7a7d2d73ccb5c3d36c377505a80278f6ef34840f36af3cbe1d047b0d564` |
| `.planning/milestones/reliable-delivery/notes/reach-start.json` | `eab1114d70ba227dd7d9098bd5d6fbf83fad65718c60824c11ff60f9787f02e8` |
| `.planning/milestones/reliable-delivery/notes/scope-approvals.md` | `fc8184e068de3d481bbb071a00487c3dab317bcc3816eabd5ec44f3dc940a9d3` |
| `devtools/PLUGIN_VERSION` | `511a100eedfb9ea66441e5d506392dba2d8aa290f98c4c544c70ae75ec3c3396` |
| `devtools/ci_local.sh` | `85e927d34e653dd7890b7476d9e0c9e08d3b84a888484189d4e22613a2cd57b2` |
| `devtools/plugin_parity.py` | `70a62c0adda9d89b6b2fadda79429e61525d2ff53dc2ebe8f77ba0aa8276a305` |
| `devtools/release_plugins.py` | `5eff50dac79c73de0706b900715c583c2d60d249e72bf4b4058750ec680460aa` |
| `docs/coders.html` | `4df2386b627746eac926d676fdb5885f88123ca6234a235a1c8c91dfba9338af` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `236353ba39941cd200bd7124062676e31955a5a7e9cc0d51659721b4f82d2215` |
| `plugins/dvtm/skills/coders/SKILL.md` | `e86bbf27a596bee49e6e83685c5e0b5e8235337db1c9e4a73d666be66845c858` |
| `plugins/dvtm/skills/coders/scripts/usage_capture.py` | `158778f71d01a5287d370752409784db322a9bba3759f379193fb41d6a2854ca` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `96909b616a3c82475f10085956ae051e436752adffc4c529de77b7fb8f6d96a6` |
| `plugins/dvtp/skills/coders/SKILL.md` | `ec6685bd517de8aa194c633d724253bc233b49222d4bd40f892dc37a2b5be90a` |
| `plugins/dvtp/skills/coders/scripts/usage_capture.py` | `158778f71d01a5287d370752409784db322a9bba3759f379193fb41d6a2854ca` |
| `skills/coders/SKILL.md` | `316bb3d4381492807ecf3bcfa68756d462001dc85ca423c01047372a968c157d` |
| `skills/coders/scripts/usage_capture.py` | `158778f71d01a5287d370752409784db322a9bba3759f379193fb41d6a2854ca` |
| `tests/fixtures/plugin-parity/cells.json` | `6fbc563051477381d3e59750b21c666f4be4a79469ce0f05c0a0c923cb38d7c6` |
| `tests/fixtures/plugin-parity/documents.json` | `0669c67f4e6302094880a15412e06a22ed90d394bbc433e7f615f54970e87154` |
| `tests/test_usage_capture.py` | `988638c8a9050f93db5687416e50451fd0e5c806c7b72bd575e7a47c61f62cdc` |
| `.planning/milestones/ci-scope-approval/notes/reviews/phase-1-r1/diff.patch` | `92dc24bd595e1fccd98b7d61f15bbacce20f1c1b988ae90806ec33e78373d8db` |
| `.planning/reviews/pr-133-r1/posted.json` | `c066df3b6097d95f9203b61eca24d303c423eba795219c0946da32396e780af7` |
| `.planning/reviews/pr-133-r2/posted.json` | `0e255eb91f1647cd64e945925b3b009e622d626512652aa9faf6ca1a092c8a9b` |
| `.planning/reviews/pr-133-r3/posted.json` | `a99f52503e2c1b752874fad7b4597dd525d898731d333be85edca7f4e047104c` |
| `.planning/reviews/pr-232-r1/posted.json` | `69f3f64b280db23c057b90c6944d7a5cfef4e2b21e156fde4b9436ad489bfeed` |
| `.planning/reviews/pr-237-r1/BRIEF.md` | `0addea19ae3b78d9e450b0e27a0ab55aa2eeadb6863ccbe0ff308b5d0bc2e425` |
| `.planning/reviews/pr-237-r1/FINDINGS.md` | `60e4b4e4b084f79ab6af9dbc963c565587067387e8e35cfbd10009304614e5a3` |
| `.planning/reviews/pr-237-r1/brief.json` | `86861ea7b815809efb9aedcf20af686dad2a5a912ecbeb9df03dbbff919cad33` |
| `.planning/reviews/pr-237-r1/diff.patch` | `7045cdb380cbe83a5cfe686c06c412a4fe0c77548e6c3da0515727c1aa861bde` |
| `.planning/reviews/pr-237-r1/review.md` | `48d5e79cd445b8fef3653dee6c3a4b1b95cdcbbfa4933b4b76d3da92ab0a55f8` |
| `.planning/reviews/pr-237-r1/run.json` | `4710442d43bfc139a917debb08e49c8ffcb12be13fa1bb5351ba2026b077f6af` |
| `.planning/reviews/pr-249-r1/posted.json` | `a6bfd88c8c9fb50c748af987bea9c45f03a6cbd3c1f565fd442691f28aa38c9f` |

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
