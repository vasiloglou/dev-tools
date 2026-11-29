# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can each phase of this plan be implemented and tested as written, and would a project that takes the result be able to tell which coding agent wrote its code and what later happened to that code?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The baseline in plan section 3 describes what this repository's scripts and skills do at d878631: who codes in each workflow, what coder_pool.py show --json prints, and what components_index.py facts --modules prints.
- C2. A Coded-By trailer written as the phase 1 spec's grammar says is returned by git's own trailer reader with the format string the spec names, survives git cherry-pick and git rebase, and is refused or accepted by the grammar table with no ambiguous case.
- C3. Under the phase 1 design, check --base with --pending covers every commit of a phase in both workflows, including the commit that carries the phase record, and a project with no trailers in its history can adopt the gate without rewriting history.
- C4. Under the phase 1 design, the lines who reports sum to the line counts of the counted files, and every line whose commit has no trailer is reported as unknown.
- C5. The default locations of the pool script and the index script in the phase 1 spec resolve in a plugin install and in a project synced from each example config, and the sync and the plugin build need only the changes the spec lists.
- C6. The definitions of a repair and a rewrite in plan section 2 and decisions D7 and D8 give every later change to a coder's line exactly one outcome that git history can decide.
- C7. Phases 3 to 6 as outlined can each be specified without a decision the plan does not list, and no phase depends on one the plan lets the owner cut.
- C8. Every completion predicate C1 to C10 has a gate or ruling that can fail it, every criterion of section 4 can be tested without a real coding agent or the network except where the plan says a real run is needed, and every gate command in plan section 9 that is not marked unresolved can run as written from the repository root.
- C9. Each of the nine design rules S0.1 to S0.9 can be discharged by the phases as outlined, and none contradicts another rule, a project standing rule or a criterion.

## The change under review

The files below, as they stand at `d8786310f735`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agent-quality/notes/agent-quality-plan.md` | `0df9d9a5466541e56112142b46715f848e8d26994e80fad31963d95de2583d0d` |
| `.planning/milestones/agent-quality/notes/phase-1-spec.md` | `335cc97d0336164ac5e34b43302d89db75ba43ace6ef9cc7a44064015602c412` |
| `.devtools/project.md` | `407c6dab4a56b6276f17e18efce48b831b35eb7d5b9d92271ebb6a2e64546ca6` |
| `.planning/PROJECT.md` | `d6b274e2937a8e44fa652ba46e4fdf1260460a8fb1a2a28dd37d67eea591df08` |
| `AGENTS.md` | `2aa20beafc95d7fda49583f5c852b8091f40ff64e1d21c5c0ee0c1c3c9730e60` |
| `CONTRIBUTING.md` | `0f359a57bd055a2545989724bf13f6f455ca3887d86c8dfe958a1d4d462bcdbe` |
| `skills/phase/process-phase/scripts/coder_pool.py` | `3f23de0f51ca2d96df305c550c50ff839ab93b48fb1a46611bf6183abd99f585` |
| `skills/phase/process-phase/scripts/codex_gate.py` | `66f9cfeae96b82e6a4b3a757da94278c95a08dba2d8b2ccadcbc1524bae3e698` |
| `skills/phase/process-phase/references/implement.md` | `5b87c07077c8fbc343512f2c5f17fced82b27e712ffbefa5d62afd57bd581066` |
| `skills/phase/process-phase/references/close.md` | `cc5dc9512acf930ffa9099c2f4e4edea88109a0b23def26ed5b27689b52575f1` |
| `skills/milestone/process-phase/SKILL.md` | `103e6f5482493fd631971a89bfb0262c2de7d38b19ad2a91f3e88bff440c12bd` |
| `skills/milestone/process-phase/references/review-tool.md` | `a8658f13966b03f5fa387741fae26cedece0da7fef4b7dc5e2a1e8d9338585d2` |
| `skills/milestone/process-phase/references/milestone-record-format.md` | `972994875107bb610a8b18f262c42ddd1777affd2efd6e1d8583b82c7f5d9f09` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `c95e475d6f4cdaccb10a1a6c7c0681f2079c09c8ed66f90eb23c1486d8ed8422` |
| `skills/components/scripts/components_index.py` | `d002d06876650a2e3a20ae3946361f4f96a91a7e34e9d11dd4a3638082656efb` |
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
