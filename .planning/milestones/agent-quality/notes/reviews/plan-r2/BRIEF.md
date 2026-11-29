# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can each phase of this plan be implemented and tested as written, and would a project that takes the result be able to tell which coding agent wrote its code and what later happened to that code?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The baseline in plan section 3 describes this repository at d878631: who codes in each workflow, what the default coder pool entry holds, what the SUMMARY template records of a round, and how many commits git's trailer reader finds a co-author on.
- C2. The format string of the phase 1 spec makes git return every Coded-By trailer of a commit as one line with its key, for an empty value, a value holding any byte a commit message can hold, and a folded trailer; and the rule that every such trailer must be accepted gives each commit exactly one outcome.
- C3. The order of a commit in the phase 1 spec leaves no commit of a phase unchecked in either workflow, the commit that carries a phase record included, and each row of the table Who writes the trailer matches a commit the workflow skills actually make.
- C4. The three rows of the spec's table of commits (one parent, a root, a merge) give every commit in a range exactly one set of changed paths, and a merge that changes a counted file by its own resolution cannot pass without a trailer.
- C5. Under the phase 1 design, the lines who reports for each text file sum to the count git diff --numstat against the empty tree gives for it, for every regular file git can hold, and no file or line is counted twice in any grouping.
- C6. stamp --from-pool as specified names the model that ran for the default pool entry, for a round on another model, and in each of the four layouts of the spec's layout table, with the exits the spec states.
- C7. Under plan section 2 and decisions D7 and D8 as repaired, every line a later commit replaces is counted as repaired or as rewritten and never both, from git history and commit trailers alone.
- C8. Phases 3 to 6 as outlined can each be specified without a decision the plan does not list: where versions learns its agents (D18), how a round finds its task commit, what a trial row records, and what the cap on trials counts.
- C9. Every completion predicate C1 to C10 has a gate or ruling that can fail it, every criterion of section 4 can be tested without a real coding agent or the network except where the plan says a real run is needed, and every gate command in plan section 9 that is not marked unresolved can run as written from the repository root.
- C10. No repair marked (r1 Fn) in the plan or the spec contradicts another sentence of the same file, the other file, a design rule S0.1 to S0.9 or a project standing rule.

## The change under review

The files below, as they stand at `d8786310f735`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agent-quality/notes/agent-quality-plan.md` | `97f22d4a8e2601a1fb5b2d535fc86fa133cebd44acfda800e9a0ca2a2bd499ad` |
| `.planning/milestones/agent-quality/notes/phase-1-spec.md` | `29d311896449045a2b0815f41667458fcece0e38fa2500dafb9dcd347f55504f` |
| `.planning/milestones/agent-quality/notes/reviews/plan-r1/FINDINGS.md` | `bf270e70a2d8555ca93a7254efd07a952d9f430c46a83558c3f824031063090d` |
| `.devtools/project.md` | `407c6dab4a56b6276f17e18efce48b831b35eb7d5b9d92271ebb6a2e64546ca6` |
| `.planning/PROJECT.md` | `d6b274e2937a8e44fa652ba46e4fdf1260460a8fb1a2a28dd37d67eea591df08` |
| `AGENTS.md` | `2aa20beafc95d7fda49583f5c852b8091f40ff64e1d21c5c0ee0c1c3c9730e60` |
| `CONTRIBUTING.md` | `0f359a57bd055a2545989724bf13f6f455ca3887d86c8dfe958a1d4d462bcdbe` |
| `skills/phase/process-phase/scripts/coder_pool.py` | `3f23de0f51ca2d96df305c550c50ff839ab93b48fb1a46611bf6183abd99f585` |
| `skills/phase/process-phase/scripts/codex_gate.py` | `66f9cfeae96b82e6a4b3a757da94278c95a08dba2d8b2ccadcbc1524bae3e698` |
| `skills/phase/process-phase/references/implement.md` | `5b87c07077c8fbc343512f2c5f17fced82b27e712ffbefa5d62afd57bd581066` |
| `skills/phase/process-phase/references/specify.md` | `1adff21e5e58acf77bf7ea50ffc9a2e6096cf935c68f01096eccd09f44dce97f` |
| `skills/phase/process-phase/references/close.md` | `cc5dc9512acf930ffa9099c2f4e4edea88109a0b23def26ed5b27689b52575f1` |
| `skills/phase/process-phase/templates/SUMMARY.md` | `e593ff00c2910689caffebfe6b5df4fd5defbf8618877d4db5eed4d70e77f3a5` |
| `skills/milestone/process-phase/SKILL.md` | `103e6f5482493fd631971a89bfb0262c2de7d38b19ad2a91f3e88bff440c12bd` |
| `skills/milestone/process-phase/references/review-tool.md` | `a8658f13966b03f5fa387741fae26cedece0da7fef4b7dc5e2a1e8d9338585d2` |
| `skills/milestone/process-phase/references/review-and-record.md` | `e88babdc4ec74686c43204f5af27075ae277a62c7b97bb60c116635003c4c795` |
| `skills/milestone/process-phase/references/milestone-record-format.md` | `972994875107bb610a8b18f262c42ddd1777affd2efd6e1d8583b82c7f5d9f09` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `c95e475d6f4cdaccb10a1a6c7c0681f2079c09c8ed66f90eb23c1486d8ed8422` |
| `skills/components/scripts/components_index.py` | `d002d06876650a2e3a20ae3946361f4f96a91a7e34e9d11dd4a3638082656efb` |
| `skills/components/scripts/rules_check.py` | `406421faffc39d0bc2461011c19e21e8d9fd366002aa679490bd60203d2f1203` |
| `devtools/build_plugins.py` | `a98b0d93ef4df6286c4c72d74986464d2f80c4b9c7d4b80eb09fc3e0b04ca674` |
| `devtools/sync.py` | `c3632fc092eb44208e20e04a3124e2a109c3a6031b6c6a0b58b3fc85160d27fd` |
| `examples/milestone-project.devtools.toml` | `7221089d737f9e94711e1da7eed26a1140d4e5e50d41b139e376f5351945a2e3` |
| `examples/phase-project.devtools.toml` | `71caa4a90c9d365c5a9e77dde8267fa6a74a962ca9c085bc82074b58647b8769` |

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
