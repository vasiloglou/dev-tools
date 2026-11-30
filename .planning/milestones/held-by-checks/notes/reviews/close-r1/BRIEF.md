# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently assess the six merged phases against the nine exit criteria and all forty obligations, including open questions and carryovers. Check evidence, material release blockers, owner CI cadence, scope boundaries and claims. Mark anything that must be carried as residual. Number findings F1, F2, etc. Use read-only inspection.

## The change under review

The files below, as they stand at `8d5cad5f7f2c`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/held-by-checks/notes/held-by-checks-plan.md` | `0907ba93b779009c67d619e111ec70d53341c7e9638e016aad6807e3a678e8a3` |
| `.planning/milestones/held-by-checks/README.md` | `28da8f55abdfc81c1e13a4b2b8340f8b579e6ae60b26edd819f6467c625757ba` |
| `.planning/milestones/held-by-checks/001-plan.md` | `1c150d69c2cf32e69cb5a53309512c30237b01cb9b6a90a34459703c0117a468` |
| `.planning/milestones/held-by-checks/002-phase-1.md` | `e3d9216ae27366eeafa1fc041a4ac7abba806cdd2591d68ad5143bb79724b4d5` |
| `.planning/milestones/held-by-checks/003-phase-2.md` | `53162810647fc55cb611fe83878a50927e14a773d1336a241828a8d17998b81c` |
| `.planning/milestones/held-by-checks/004-phase-3.md` | `091e2dbba2b8bb959a687e1265f15109045cc84b015c5eb861513d342fba1275` |
| `.planning/milestones/held-by-checks/005-phase-4.md` | `dacb88cea0b13ed7d62c783b94ab36b9174428f3a90857ae68860341a15f5f02` |
| `.planning/milestones/held-by-checks/006-phase-5.md` | `a53ee1e7a7d29020acc054be8aba7911c1c4dc26c775db11b8b5765a99e24508` |
| `.planning/milestones/held-by-checks/007-phase-5-ci.md` | `99858635df9e180a04e2f5202a5708589dfdcded210347dbe6e2e8adf08ed2c2` |
| `.planning/milestones/held-by-checks/008-phase-5-integration.md` | `043dbe7b8e5e161044be3ab4e547d2a8ee5b9e8497eda36f746ebd670195d2aa` |
| `.planning/milestones/held-by-checks/009-phase-6.md` | `becf78a3c97388abc2c431bd3c31e5d31ad698cdd6fc5ad47ce653db0c0d05ee` |
| `.github/workflows/gates.yml` | `cbab7fcb0eae2bd1d0af07c7699e358ead0e055af5c60b59c57884334f64deda` |
| `devtools/PLUGIN_VERSION` | `b436859fb641d04afbc4796b5df155639d6685280c4a0e8fe8791363d977f222` |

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
