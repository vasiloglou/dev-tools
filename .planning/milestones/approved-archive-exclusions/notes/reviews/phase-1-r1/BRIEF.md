# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does the changed overlap rule meet #238 and the spec without extending authority to other links or source roots? Check both deliveries and guards, including scope-refresh. Evaluate by reading only. Do not run project code, tests or remote commands. Use concrete counterexamples and give a concise verdict. Treat generated search proof as pending owner scope approval.

## The change under review

The work from `cece7182` to the working tree at `cece71820bd6` with uncommitted changes. Its diff is `.planning/milestones/approved-archive-exclusions/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/approved-archive-exclusions/notes/reviews/phase-1-r1/diff.patch` | `d9caa6e7392bf45e2c2bc3ceb2a3349aeafab4c3adb9aae1f775261eaec37b83` |
| `.devtools/components/COMPONENTS.md` | `824dd671f1b43f68e72ae90e511106935701dcfb651120d71ddb5b1af7cd7ad7` |
| `.devtools/components/modules/skills.md` | `77d0d211c238cbd5fc313525212cef039e57e363708b31aec3b4012ec60f0b52` |
| `.devtools/components/scope-rulings/ci-local.json` | `4ab52fcf50d6ff15fdd3e2687910c957f21f12c71a31280b40cdded56a7a79a0` |
| `.devtools/components/scope-rulings/generated-dvtm.json` | `28c89f509e6b9a0d7ceb1563696472f398774340ca9f27f27f43e24b2d439f4b` |
| `.devtools/components/scope-rulings/generated-dvtp.json` | `632c72504d87a0a9d10bf01726b283518653a7a974b88c01d24e7bbe2fbb7cbf` |
| `.devtools/components/scope.json` | `bc51ae8d089a2a79e13224cd9eee739fdab533d1f87a82cade5a25945d36b10a` |
| `.devtools/reach-evidence.json` | `b12f09fd539d9763b5c15d813ad07c1ef7d2ae5dcfa125aa277e6ff1c3ef9e83` |
| `devtools/PLUGIN_VERSION` | `e66339f385a3b63070c9026979eebdc697fa1ed851b28030cca4564cec2f827b` |
| `devtools/ci_local.sh` | `1fbdaf37c23517d46a22d38bbef65be9e2fb84e024f7c4f5f923b40cd49d7667` |
| `devtools/plugin_parity.py` | `442d6ce291c71ab40218b9192cdd07d983de6e788bfb53d5fd60dbd5a015ce6c` |
| `devtools/release_plugins.py` | `fe632f1e2b041877d1895f81221f4176bc518e7e205fc4dc3ed4a0ad1c466a0c` |
| `docs/components.html` | `048182761570723ee0032191a6efabbdec6500398fef14389dbbb97ccc86ba9d` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `588325c2635c776666691bd5c38afb1c859d0b631dbfd8e7d8c952684a2f7121` |
| `plugins/dvtm/skills/components/references/build.md` | `761d02f37e688b1ce628ae1b97f4ce75bc24268226f968f746856d3808cd5280` |
| `plugins/dvtm/skills/components/scripts/components_index.py` | `00546ae1ed8857df3f0694146d338b7b312dc070459443365979516c53866a47` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `c8c78e5fe95bd18b2f01789a850d4271709d28bf98bee609752a8d4138bde65d` |
| `plugins/dvtp/skills/components/references/build.md` | `761d02f37e688b1ce628ae1b97f4ce75bc24268226f968f746856d3808cd5280` |
| `plugins/dvtp/skills/components/scripts/components_index.py` | `00546ae1ed8857df3f0694146d338b7b312dc070459443365979516c53866a47` |
| `skills/components/references/build.md` | `4af7e98b5e90111258bd08b430dbb420cd3e76211524fd049d02fd99e778732c` |
| `skills/components/scripts/components_index.py` | `00546ae1ed8857df3f0694146d338b7b312dc070459443365979516c53866a47` |
| `tests/fixtures/plugin-parity/cells.json` | `76662f6c76d79208914d8e30f21efe7cf4d1bcbb0f7945ffbd43974396a773a1` |
| `tests/test_tools.py` | `7702c81b3aaf7026cb8757d3e8d41d07033c17b049b2c77c558cdde6831bcfc8` |
| `.planning/milestones/approved-archive-exclusions/notes/phase-1-spec.md` | `7e8e97e903e60265d47ca89d903a03b72a4273f7ddda28a8cb4616d25ab154e9` |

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
