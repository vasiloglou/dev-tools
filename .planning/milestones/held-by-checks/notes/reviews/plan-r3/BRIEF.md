# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

The plan was amended on 2026-11-29, after reviews plan-r1 and plan-r2 (their review.md files are listed), to have GND judge the checks of phases 2 to 5 and to make a trial a GND experiment; the phase 1 spec was not changed. Can each phase be implemented and tested as now written, and what in the amended plan is wrong, missing, unprovable, or contradicts another part of it or the code and tools it names? GND 0.5.1 is installed as 'gnd' on this machine and may be run read-only (for example 'gnd --help', 'gnd exp --help', 'gnd check --help').

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. K1. Rule S0.8 and the three-part table of section 2 (gather, judge, hold) are consistent with rules S0.1 to S0.7 and with how rules_check.py, components_index.py, phase_tool.py and handoff.py work at these bytes: each named script can gather the facts assigned to it, and rules_check.py can judge them, without one shipped script importing another.
- C2. K2. Every check the amended plan assigns to a GND rule (the search requirement, the brief, the prove step, the spend check, the branch check, the three hand-off rules) can be written in the constraint language rules_check.py passes to 'gnd check', over facts a script or a verified extraction can supply; none needs something a guarded rule cannot express.
- C3. K3. Exit 2 for a check that did not run is kept apart from 0 and 1 on every path the plan names (the commit hook, the pull-request job, the phase tool's transitions, the launcher's call, takeover), and with default settings no command changes its lines or exit from d878631.
- C4. K4. Phase 2 as amended still answers issue 40: takeover's verdict comes from data a script wrote and reads with a parser, an old note and an old reader are each handled as S0.6 asks, the prose facts can only do what D24 says, and takeover works with no GND as D23 proposes.
- C5. K5. Phase 4 as amended agrees with D16 and D18 as the owner ruled them, with what 'gnd exp' does at 0.5.1, and with its own criteria: the experiment and the trial log's row cannot disagree in a way no criterion catches.
- C6. K6. The completion predicates (C1 to C9, C3b, C4b), the criteria of section 4, the gates of section 9, the decisions D22 to D25 and the obligation map agree with one another after the amendment, and the dependency table names every ruling each phase waits for.
- C7. K7. What the plan says the three trials of section 3 showed is no more than such trials can show, and nothing in sections 2 to 10 relies on a property of GND that the plan marks as read and not run.

## The change under review

The files below, as they stand at `d8786310f735`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/held-by-checks/notes/held-by-checks-plan.md` | `53f9bf2f9b9f64bc052448623aefeac0c85adee051c10ef29d4b824927578d8d` |
| `.planning/milestones/held-by-checks/notes/phase-1-spec.md` | `8abfa3d42d985d697b2e36372e7b6969a1fa601c143ebac06242f3359ef83f8c` |
| `.planning/milestones/held-by-checks/notes/issues-2026-11-28.md` | `93f918bb2f981322b4a7ec39d329468369b028da647e543735170c36d4293536` |
| `.planning/milestones/held-by-checks/README.md` | `7b2c7d571ce9328865496c62daa7741fef03a5bb4c377051be013396d10f7d46` |
| `.planning/milestones/held-by-checks/notes/reviews/plan-r1/review.md` | `7635bde9a667772998fe465adf5cdf09d6f43a4bb7d147e0e6763e289d772c45` |
| `.planning/milestones/held-by-checks/notes/reviews/plan-r2/review.md` | `5e4058fa2285afe758af6e3c5286c90b680b81595e076ef5612a6d2a3176ed0a` |
| `skills/components/scripts/components_index.py` | `d002d06876650a2e3a20ae3946361f4f96a91a7e34e9d11dd4a3638082656efb` |
| `skills/components/scripts/rules_check.py` | `406421faffc39d0bc2461011c19e21e8d9fd366002aa679490bd60203d2f1203` |
| `skills/components/references/rules.md` | `ef9f5fbc1a5334f27ac06c9c65cb151b70e2cf9c2b9c9e404c691777deaade3d` |
| `skills/components/SKILL.md` | `42a9dfa332466aa49a1342792457aed7380b0b6c41f87b342f475464a94bdb18` |
| `skills/dev-handoff/scripts/handoff.py` | `49836ced0ebfb9526c4c1f457f8e8c150f711ba0e738a64ed113883ce9703fd9` |
| `skills/dev-handoff/references/handoff.md` | `4ab09c9621c60c1f7afdef00aa1eba4d4626d6490cf39fa8bc3222ec55a85629` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `25a1d5cc83853f40c42ebb0edfc682384b332e73971de9b8b6673bab28dbe445` |
| `skills/phase/process-phase/scripts/codex_gate.py` | `66f9cfeae96b82e6a4b3a757da94278c95a08dba2d8b2ccadcbc1524bae3e698` |
| `skills/phase/process-phase/references/discuss.md` | `3d1fccf4725d39ddb2c41b68dd1912601fbd85c27b9903d5c6cdd373d475985e` |
| `skills/phase/process-phase/references/implement.md` | `5b87c07077c8fbc343512f2c5f17fced82b27e712ffbefa5d62afd57bd581066` |
| `skills/phase/process-phase/templates/PROVE.md` | `46c72996b64727ea360f4d7b9e666c191b6d6c1692ebdd77bc88154b276b44ec` |
| `examples/milestone-project.devtools.toml` | `7221089d737f9e94711e1da7eed26a1140d4e5e50d41b139e376f5351945a2e3` |
| `examples/phase-project.devtools.toml` | `71caa4a90c9d365c5a9e77dde8267fa6a74a962ca9c085bc82074b58647b8769` |
| `.devtools/project.md` | `407c6dab4a56b6276f17e18efce48b831b35eb7d5b9d92271ebb6a2e64546ca6` |
| `.github/workflows/gates.yml` | `c508800e07d1b319edd109a1a3db746cc1a3dc5f7ad5f3dafa0497c79e3ef5df` |
| `devtools/ci_local.sh` | `f56c608e64a410b5123cf70fe50b7c24fdb554d1467f07d5ecb9338105017c3b` |
| `README.md` | `914ffdefc044d530c3042298f4d3d4ebc6be111abacc6311e4a75c7b294f4be4` |

You may read anything else in the repository that helps you answer.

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
