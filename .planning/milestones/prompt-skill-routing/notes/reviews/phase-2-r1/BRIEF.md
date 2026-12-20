# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this diff implement the approved phase 2 spec, and where can a legal Codex or Claude hook event, prompt, journal state or setup input produce a wrong verdict, a skill recorded as used that was not, prompt or command text in the journal, a declaration accepted or refused contrary to the spec, or a broken setup, doctor or existing hook?

## The change under review

The work from `2812dfd3` to the working tree at `f58dad6cd0e2`. Its diff is `.planning/milestones/prompt-skill-routing/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prompt-skill-routing/notes/reviews/phase-2-r1/diff.patch` | `9eb9915e711318a812de60953653ba8cba960f92bb4be22c9e9271023f3239f5` |
| `.devtools/components/COMPONENTS.md` | `86ff2537d3a2888a4fd7c8baced328d678cb9542ee6c62eca2d2a711b07ca0d8` |
| `.devtools/components/modules/_root.md` | `bba0d987cd5a7f4f5969b5574f5cf8252b6c34c53712b9291552b49b429a8f12` |
| `.devtools/components/modules/skills.md` | `d82451e87d699577a22aeedff181e67032366a53fc223e835671d7651742b486` |
| `.devtools/components/scope-rulings/ci-local.json` | `28ae417fb49181d9c04075190510fd746f3e01eb38a282164466c6a4eb8cff3f` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `4f7a9d1ba8ae71d7fcf149ba361820d5b9be79cb158da9800daa2ad43bc75759` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `1f2e7dc69ec9e4175d3eb63dd28a8845360d6f57ae13a8460afbe325aa1afdde` |
| `.devtools/components/scope.json` | `40ec88230da6a7ee02ae461e892964a6179ade2079423ba99e016b6a9c47d784` |
| `.devtools/reach-evidence.json` | `a97d70b4adbac40b55df01923ee7466e92bc4f8b13de07af435ae36fba26d634` |
| `devtools/PLUGIN_VERSION` | `7c00f29df67ea48e5f1c2ce9903ad6f3038b934cb2b81b803174e283a61161ba` |
| `devtools/ci_local.sh` | `12b38caa80b9f45ff79e3c2f55e143979fde2be0bfac188e5770d19e4ffb1d9e` |
| `devtools/plugin_parity.py` | `118960ff355a1c35e2b9078fb07e4e7beac3eaa7571e0288dd86ff68b5770f4d` |
| `devtools/release_plugins.py` | `8f05d20aff92328ffa63b8121c46b47d6b460cbca68393b5a6fc51f176d23a14` |
| `docs/adopt.html` | `5715fb4220942f546c58be233eff38dffa8babddeb962f830ff278414cdccacf` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `184535aad50cf2b666f3c8d46269a069568d6f7a33ecd5445070af6e7ba99e41` |
| `plugins/dvtm/skills/workflow-routing/SKILL.md` | `5f957c3e1c9aeb98586c755155e79e969115b045e76a3fccf325b17e3c6ea9d5` |
| `plugins/dvtm/skills/workflow-routing/scripts/hook_setup.py` | `7e556b89d3eac17ebab2a63e4c6ba5ad59c792d88595057e14c73ccb8f60fef1` |
| `plugins/dvtm/skills/workflow-routing/scripts/prompt.py` | `edab806bc860f5c75048986c449a2da54472db537ad3e2d6ba0d0a2cafdc0e92` |
| `plugins/dvtm/skills/workflow-routing/scripts/setup.py` | `5357e22d9422716cfd8d64fe4089f2bee63f202ec1d8439ed8e11e28e0937f9d` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `89534066f07e6e73134db747f13317642df63f26992c70a388290ef2cf1ab9bb` |
| `plugins/dvtp/skills/workflow-routing/SKILL.md` | `a85842cfb69196c5b290c837c68e0b4e6b1724e2059f3f1c2171400614941aaa` |
| `plugins/dvtp/skills/workflow-routing/scripts/hook_setup.py` | `7e556b89d3eac17ebab2a63e4c6ba5ad59c792d88595057e14c73ccb8f60fef1` |
| `plugins/dvtp/skills/workflow-routing/scripts/prompt.py` | `edab806bc860f5c75048986c449a2da54472db537ad3e2d6ba0d0a2cafdc0e92` |
| `plugins/dvtp/skills/workflow-routing/scripts/setup.py` | `5357e22d9422716cfd8d64fe4089f2bee63f202ec1d8439ed8e11e28e0937f9d` |
| `skills/workflow-routing/SKILL.md` | `de9db8d31240500e2a5d2194a9cf405af935c97485c0b5c2c397205ebc264a3d` |
| `skills/workflow-routing/scripts/hook_setup.py` | `7e556b89d3eac17ebab2a63e4c6ba5ad59c792d88595057e14c73ccb8f60fef1` |
| `skills/workflow-routing/scripts/prompt.py` | `edab806bc860f5c75048986c449a2da54472db537ad3e2d6ba0d0a2cafdc0e92` |
| `skills/workflow-routing/scripts/setup.py` | `5357e22d9422716cfd8d64fe4089f2bee63f202ec1d8439ed8e11e28e0937f9d` |
| `tests/fixtures/plugin-parity/cells.json` | `64caa2ddc43e414f4abdc5d49f5ee5ec573af7a14650411cb02db5aac78e4375` |
| `tests/test_workflow_routing_hooks.py` | `5a5c548dfaccb3f92a3b6c8790c82a55eff38505a1ef6ab51ad4da58afde01a3` |
| `tests/test_workflow_routing_setup.py` | `5b5c795823eb522fd6cd62aea9bfa169c03416886b7c62c3e3d0f4af7402afea` |
| `tests/test_workflow_routing_turns.py` | `fa66b02039aeb5200e0ef45745124ec4123ae34fd2c1a079b6550b5d5a1bcff6` |
| `.planning/milestones/prompt-skill-routing/notes/phase-2-spec.md` | `0169ee438442d33f087baed72ffef961cd4b333a0a303c9271224460653db9b6` |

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
