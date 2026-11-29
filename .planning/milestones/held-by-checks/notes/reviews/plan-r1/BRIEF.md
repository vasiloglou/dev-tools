# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can each phase of this plan be implemented and tested as written, in the order given, and what in the plan or the phase 1 spec would be wrong, missing or unprovable when someone tries?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. K1. Every row of the baseline in plan section 3 that is marked observed describes what the code at these bytes does, including the seven run-time loads and their file and line.
- C2. K2. Each numbered part of issues 39, 40, 54 and 55 (notes/issues-2026-11-28.md) has a criterion in plan section 4 that would fail if it were not delivered, and no part is dropped or contradicted without a decision row or a conflict row that says so.
- C3. K3. Each of the owner's three requests about the prove step, as quoted in the plan's status, has a criterion in phase 4 or phase 5 that would fail if it were not delivered.
- C4. K4. Under the phase 1 spec, the path grammar reads the three loads the plan says are built from __file__ and literals, reads none of the three that go through a setting, and every branch of the spec has a test in its test list that fails when the branch is wrong.
- C5. K5. Each behaviour plan section 2 proposes for phases 2 to 6 can be implemented in the script or file the plan names without breaking the plan's own rules S0.1 to S0.7.
- C6. K6. The phase order and the dependency table of plan section 3 hold: no phase needs something a later phase delivers, including the trial branches of phase 4 and the branch registration of phase 5.
- C7. K7. Every completion predicate C1 to C9 and C4b has a gate or a ruling that can fail it, and every check the plan calls enforced hangs on a path the work must take, as rule S0.5 asks.
- C8. K8. The decision rows D16 and D18, marked ruled, are consistent with every other section of the plan, and no section still describes the alternative that was not ruled.

## The change under review

The files below, as they stand at `d8786310f735`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/held-by-checks/notes/held-by-checks-plan.md` | `133d3326901c06942e1f142be67133c0ff28d3a486c44a8c6831d217d4d8ec70` |
| `.planning/milestones/held-by-checks/notes/phase-1-spec.md` | `dff2d824a704bcdd50f5269de80b06ea4cd07dabf7b92e4da8ece5fe83038c9f` |
| `.planning/milestones/held-by-checks/notes/issues-2026-11-28.md` | `93f918bb2f981322b4a7ec39d329468369b028da647e543735170c36d4293536` |
| `.planning/milestones/held-by-checks/README.md` | `89c28f4ddf588deb880423c43ef2e3b6165c03f7c08c6afbc350d3906b378a98` |
| `skills/components/scripts/components_index.py` | `d002d06876650a2e3a20ae3946361f4f96a91a7e34e9d11dd4a3638082656efb` |
| `skills/dev-handoff/scripts/handoff.py` | `49836ced0ebfb9526c4c1f457f8e8c150f711ba0e738a64ed113883ce9703fd9` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `25a1d5cc83853f40c42ebb0edfc682384b332e73971de9b8b6673bab28dbe445` |
| `skills/phase/process-phase/scripts/codex_gate.py` | `66f9cfeae96b82e6a4b3a757da94278c95a08dba2d8b2ccadcbc1524bae3e698` |
| `skills/phase/process-phase/references/discuss.md` | `3d1fccf4725d39ddb2c41b68dd1912601fbd85c27b9903d5c6cdd373d475985e` |
| `skills/phase/process-phase/references/implement.md` | `5b87c07077c8fbc343512f2c5f17fced82b27e712ffbefa5d62afd57bd581066` |
| `skills/phase/process-phase/templates/PROVE.md` | `46c72996b64727ea360f4d7b9e666c191b6d6c1692ebdd77bc88154b276b44ec` |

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
