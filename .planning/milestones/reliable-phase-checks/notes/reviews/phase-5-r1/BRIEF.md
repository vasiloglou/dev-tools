# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

For which valid Python source and inspection cases, if any, do the approved dispatch context claims fail?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Both examples identify the relevant source span and establish a conditional relationship in the same reverse query with the supplied context. Unsupported dispatch remains visible.
- C2. Grouped counts reconcile to distinct raw rows, and the inspector queries only a selected committed root.

## The change under review

The work from `077f14a` to the working tree at `077f14a95c8f` with uncommitted changes. Its diff is `.planning/milestones/reliable-phase-checks/notes/reviews/phase-5-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reliable-phase-checks/notes/reviews/phase-5-r1/diff.patch` | `0bfc19b8019bdb4f02c1814e23ed13483877ff0be21b8beb59e314f24a196481` |
| `.devtools/components/COMPONENTS.md` | `34abe536e0d2985675377011a4ad0023967101fee1b1c6e3e7ce3706e63ca09e` |
| `.devtools/components/decisions/b2599e4439f24284a2317f1a94b69d88.json` | `46cf022014d096b61f3c07254c7c0d62c13f4868a1cb48602d7ff875a63e8735` |
| `.devtools/components/decisions/e769bb36d6914c46a8557c0f1eefe698.json` | `b2e0899e58d72c9fd421c862ad54f58ca378d6f9b9ec0f2089b641bc1f11afd5` |
| `.devtools/components/modules/skills.md` | `2634e34e87e024acf85ec5d2f5305815c06f668df6cb299e86c84421eb1193c9` |
| `.devtools/reach-evidence.json` | `5b12c0085acc14274f33382e0422691740002d91397f8787e20d8403f8948737` |
| `devtools/PLUGIN_VERSION` | `286efde49a317bfa3895b15a1e782bc090c5ba40f71ca0f9c6eaae470d1dfb68` |
| `docs/adopt.html` | `9b990a16698ddac2f54534dfae559cc23a6eb4e4c5b46b5543da71424797eef0` |
| `examples/dispatch-context/README.md` | `4780f35421f35b9ac87d8d7eb13c8b90434bc2c2ae236589d34720c2c94807de` |
| `examples/dispatch-context/decorator_registry.context.json` | `86ea2707d77d76fb5d9ee3c4e06c85bb1e670ea5d4a98981ea10f9de425f753c` |
| `examples/dispatch-context/stage_table.context.json` | `02e7ff49f5fb1d91fd26f0c92ea840b4eb227e6b6f5e9d4fbee81011dbc2ecc9` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `98fe84ca20ed9113c06e613dae7eab2cfc75836baea9c74c34a408905580359a` |
| `plugins/dvtm/skills/commit-checks/references/upgrade-prior.json` | `c8ecdec366f111355a7b212352cfcb2da6e6b69876cffd3e6b5a14041a5123ae` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_upgrade.py` | `1a3f491917c2b4883c69d00914aea35f6cf7bf35711dbd449b5d11c37409a2a9` |
| `plugins/dvtm/skills/components/references/reach.md` | `870130733e8d5b36e415e0d519f5e74b614fbab4c0edb9a97cbddd13ed4a69c9` |
| `plugins/dvtm/skills/components/scripts/components_index.py` | `2dc3ba36d8a95d60f7744b50dfe431951a10352a2b96f9bae2c500500ee3ffda` |
| `plugins/dvtm/skills/components/scripts/python_reach.py` | `77aeedf7a33b755f66e49bbcecfdc925aa7ab54bd6008b381fe13517d84be020` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `b386081e37f192e69407569c19968d4a96df2b4e613700e57c87f3ed2d7d5f08` |
| `plugins/dvtp/skills/commit-checks/references/upgrade-prior.json` | `c8ecdec366f111355a7b212352cfcb2da6e6b69876cffd3e6b5a14041a5123ae` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_upgrade.py` | `1a3f491917c2b4883c69d00914aea35f6cf7bf35711dbd449b5d11c37409a2a9` |
| `plugins/dvtp/skills/components/references/reach.md` | `870130733e8d5b36e415e0d519f5e74b614fbab4c0edb9a97cbddd13ed4a69c9` |
| `plugins/dvtp/skills/components/scripts/components_index.py` | `2dc3ba36d8a95d60f7744b50dfe431951a10352a2b96f9bae2c500500ee3ffda` |
| `plugins/dvtp/skills/components/scripts/python_reach.py` | `77aeedf7a33b755f66e49bbcecfdc925aa7ab54bd6008b381fe13517d84be020` |
| `skills/commit-checks/references/upgrade-prior.json` | `c8ecdec366f111355a7b212352cfcb2da6e6b69876cffd3e6b5a14041a5123ae` |
| `skills/commit-checks/scripts/reach_upgrade.py` | `1a3f491917c2b4883c69d00914aea35f6cf7bf35711dbd449b5d11c37409a2a9` |
| `skills/components/references/reach.md` | `4c69e3132ce2b72590abad1e8cc2791b15f8a261ccc8226a2dfeb54197bdaf09` |
| `skills/components/scripts/components_index.py` | `2dc3ba36d8a95d60f7744b50dfe431951a10352a2b96f9bae2c500500ee3ffda` |
| `skills/components/scripts/python_reach.py` | `77aeedf7a33b755f66e49bbcecfdc925aa7ab54bd6008b381fe13517d84be020` |
| `tests/test_reachability.py` | `099463dce79ea3c826c07dcece4d0f5d3c031a790ddc37ed86031e882b6661db` |
| `.planning/milestones/reliable-phase-checks/notes/phase-5-spec.md` | `a4fd337386056e93d961eadfaae5503917be1e548cca8f44fad251785c122af5` |
| `examples/dispatch-context/stage_table.py` | `0f8917d99dce91ddb4b732ebee57668e64a602f092173257ab585cc7c65a28e5` |
| `examples/dispatch-context/decorator_registry.py` | `144f781d61059180a1ddf65c3058d5b6b5b6d385d86c3d39c7e6be7aed1a6216` |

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
