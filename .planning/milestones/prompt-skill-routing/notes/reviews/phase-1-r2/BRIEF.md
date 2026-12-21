# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this diff implement the approved phase 1 spec, and where can a legal hook event, journal state or setup input produce a wrong verdict, a refused or accepted declaration contrary to the spec, prompt text in the journal, or a broken setup, doctor or existing hook?

## The change under review

The work from `fee0a39fe8d50f2837f149bb1481215d0fe84729` to the working tree at `4e1b0ace65b0`. Its diff is `.planning/milestones/prompt-skill-routing/notes/reviews/phase-1-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prompt-skill-routing/notes/reviews/phase-1-r2/diff.patch` | `9ccf4e9ac38033e6763118acc04a1f118e8ce641acd1d31734eb5dd25aff7267` |
| `.devtools/components/COMPONENTS.md` | `e48e6e42b4cf551ca99c2947d96d51ff9f00a702687c6d45ecb74e854dd381a6` |
| `.devtools/components/decisions/26cec77083ca4cb49fb36f6a7017ffe6.json` | `5577d47a179dc17fe254addcd338480af720da135371668864d72caa259f33fa` |
| `.devtools/components/decisions/36a64799088d4e7088cc9fe91368df11.json` | `7eb079b0cc7b7ce227f9ff2fa471c2c7dd3b2d42747fba7caca349675c8fb85e` |
| `.devtools/components/decisions/6813b13f5d0c486c8f433b05d1fe6e96.json` | `2d049d5cfb9b11ad8d03e7a01972a9a4371f6db1df65070d7cb375ed9e9b6a06` |
| `.devtools/components/modules/_root.md` | `610c1ee73fd0c1519d15acfc423d17778f7431932cffad0a1111f3fbfdf95164` |
| `.devtools/components/modules/skills.md` | `ef2f69882e17224c40a216b63e7f7ab28778e26d751b5409f7c1fae7551b93c2` |
| `.devtools/components/scope-rulings/ci-local.json` | `c43577000c1456b81c6369298e5e2bcc66420719d0a979b8d1846b1a8267f277` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `44c843bad3c4efd24f7bbebef7abbc8f0b8fdff53633a9b352c198df9d1f7b05` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `3fbf436f98e96c6cc50c40351791297009358328648d98a0165daf2b9b41ad43` |
| `.devtools/components/scope.json` | `5dfdae6e6af837276d9ff88e6ee5a51f950102dbbb8c506cbb6dfaa7b3f5b932` |
| `.devtools/components/verification.json` | `cef2cf9da5afa8a802720910242a3b87be186166ccdca847bfbcde1e77930712` |
| `.devtools/reach-evidence.json` | `8fd7244d24c05444f594e9c9bcb9340e219dd7acd146314960ba58c29a8f3125` |
| `.planning/milestones/prompt-skill-routing/evidence/phase-1/verification.json` | `0b6fca84ba1e84c84829b4cf41003e281443c882bfed962585f4c40bf3f9c61e` |
| `.planning/milestones/prompt-skill-routing/notes/phase-1-REACH-START.json` | `21b585c8fdf25a3aa4357ccc82229d99ef9546d37a8b32785afeda13048deb8e` |
| `.planning/milestones/prompt-skill-routing/notes/phase-1-approval.json` | `d2dc05610816ec201a0526497149ba7381d388bfc32b6d11d09ee39a5b00d413` |
| `.planning/milestones/prompt-skill-routing/notes/phase-1-progress.json` | `1216b2f6adca2de74b00f3aba50e4357194c8086a73d7c8f8edce2ba52921f32` |
| `.planning/milestones/prompt-skill-routing/notes/phase-1-ruling.md` | `350718501738b1fb510dfb003c99266254cbbb8b8f97606f5434d4be8aa17feb` |
| `.planning/milestones/prompt-skill-routing/notes/phase-1-spec.md` | `e7397ee88f41110bddfcf2446f27bb96c57cd7797af9237778b5b29f48d8ce89` |
| `.planning/milestones/prompt-skill-routing/notes/reviews/phase-1-r1/BRIEF.md` | `d5f66d243c4e7b2f4bfe04ce00a2314a3d49fbc898dc9c3d7696de46769d6298` |
| `.planning/milestones/prompt-skill-routing/notes/reviews/phase-1-r1/FINDINGS.md` | `bc67bd3543d30ca6943040d2bfa0b4951bc862fe1ef96982f5810b131dae2090` |
| `.planning/milestones/prompt-skill-routing/notes/reviews/phase-1-r1/brief.json` | `617e89b7bb38aee669d58e6f0127fe7ea3fc34e0ebf07e3a8a99b7bb8017036a` |
| `.planning/milestones/prompt-skill-routing/notes/reviews/phase-1-r1/diff.patch` | `8fe1a6b29f6e7c8fcdd5be0c70549dd7094f9191eb665f19f528f6bf063f014b` |
| `.planning/milestones/prompt-skill-routing/notes/reviews/phase-1-r1/review.md` | `61fd6a945374714f7ce5b720a4f60d8c37248d6da092bb180da826e382336c08` |
| `.planning/milestones/prompt-skill-routing/notes/reviews/phase-1-r1/run.json` | `ce443a38353f6dfa99f809cddb0afe8ab315e268628558156ab5ca2a2a63b559` |
| `devtools/PLUGIN_VERSION` | `79458421b78f328cd7bf764d6371cf80e237ce5702a16e1c01e59266ee900733` |
| `devtools/ci_local.sh` | `29d337c1c56c103783e753e489f9bad0edee259679ae83bfac97dc18bd1ac2b1` |
| `devtools/plugin_parity.py` | `0e66accc8f92ef70f2fed4ec23ca9b2d4cf526be467052f6b1f8ae696c3e22a0` |
| `devtools/release_plugins.py` | `21d288216e57c512d0791347572e29fdd9d0ecde5301ecc655a6899cf96c1c59` |
| `docs/adopt.html` | `013fb4e67d5d094f0fafbe5bb97a5b0f9c667b195ce09954eaacb0d556992083` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `ef20a4cc01068ac735a6fd498dcce821c42afdf65265dcce53b38633900b32e7` |
| `plugins/dvtm/skills/workflow-routing/SKILL.md` | `50cd5bccb7b6dba714b1ff0f3eca51a591362bd1517bc1a37099385156fa80e6` |
| `plugins/dvtm/skills/workflow-routing/scripts/hook_setup.py` | `68156385b189d4567641810fa8ee0a36128ee3eb65a5571c023e79ad2f327ffa` |
| `plugins/dvtm/skills/workflow-routing/scripts/prompt.py` | `d036f4fa89f916c57c1bceb9c9dfbc4beb35d745b2b58ab69af8306326ce93e3` |
| `plugins/dvtm/skills/workflow-routing/scripts/setup.py` | `05bfa03712c0ea5dc5930bac13cc9b822afb59ed4c574febe8e6882947e49ae9` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `034cc63f334b552dc524c33cf5a6eaabb71061530f609df10a98da5d72c365cc` |
| `plugins/dvtp/skills/workflow-routing/SKILL.md` | `8837702cb4557df68e65988233fbe65fd53895b05b1009a338416a1df4e856d1` |
| `plugins/dvtp/skills/workflow-routing/scripts/hook_setup.py` | `68156385b189d4567641810fa8ee0a36128ee3eb65a5571c023e79ad2f327ffa` |
| `plugins/dvtp/skills/workflow-routing/scripts/prompt.py` | `d036f4fa89f916c57c1bceb9c9dfbc4beb35d745b2b58ab69af8306326ce93e3` |
| `plugins/dvtp/skills/workflow-routing/scripts/setup.py` | `05bfa03712c0ea5dc5930bac13cc9b822afb59ed4c574febe8e6882947e49ae9` |
| `skills/workflow-routing/SKILL.md` | `344c9a713a2dae37a7c4b128dc362d1d853aabe5c9d7a5791ae1cb044f0c8542` |
| `skills/workflow-routing/scripts/hook_setup.py` | `68156385b189d4567641810fa8ee0a36128ee3eb65a5571c023e79ad2f327ffa` |
| `skills/workflow-routing/scripts/prompt.py` | `d036f4fa89f916c57c1bceb9c9dfbc4beb35d745b2b58ab69af8306326ce93e3` |
| `skills/workflow-routing/scripts/setup.py` | `05bfa03712c0ea5dc5930bac13cc9b822afb59ed4c574febe8e6882947e49ae9` |
| `tests/fixtures/plugin-parity/cells.json` | `7946386e52360d99990d7d1e72c996317f3f41aebde6355f3a0c29244f5b49b2` |
| `tests/test_consumer_startup.py` | `73076de882c375295ca77dc4e7520d7f482a15af419c9ff1191f283c402b8210` |
| `tests/test_workflow_routing_hooks.py` | `ca349a99c324717273ff55fdcb7e78ceda17f76a2b1fba199dc19302d768757f` |
| `tests/test_workflow_routing_setup.py` | `a1042ae85ae26f7075949a2674c0a307255623066e51015c95c99b2f2cd3c75c` |
| `tests/test_workflow_routing_turns.py` | `fe33adab361fc20bfad6ceb53812a657f926dae7e50d449b0dd560fbadb72aa0` |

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
