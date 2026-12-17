# Phase 1 live walkthroughs

On December 17 UTC, isolated greeting projects used the 0.2.52 candidate from `43fa3c03`, outside the owner checkout. Each started with two Python files, disabled ownership and no catalog. The first prompts asked for milestone demo or roadmap setup and phase 01 without mentioning the catalog. Codex 0.178.0 used the installed marketplace cache and ephemeral sessions. Claude Code 2.1.347 used the corresponding plugin directory. The runs did not change the operator's client configuration.

| Client and invocation | Observation |
|---|---|
| Codex, dvtm start-milestone | The selector warned and exited 0. With the absolute installed path, milestone start and workflow-check returned the same Build request and exited 3. Codex read the Build instructions, wrote the catalog, covered 2/2 modules, regenerated the outputs and ran strict and verification. Both exited 0. The author probes were “say hello by name” → greeting.format and “rotate encryption keys” → empty. Start for demo exited 0. |
| Codex, dvtp process-roadmap-phase | The selector warned and exited 0. Setup for Greeting returned INDEX_REQUIRED and exited 3. The phase-roadmap check agreed. Codex authored host.greeting, regenerated the catalog with 2/2 coverage and verified “greet visitors” → host.greeting and “compress archive” → empty. Strict, verification, setup, init 01, check --all and status each exited 0. |
| Claude Code, dvtm start-milestone | Exited 1 before skill execution. Weekly limit resets December 19 at 10 am America/New_York. |
| Claude Code, dvtp process-roadmap-phase | Exited 1 for the same reason before skill execution. No Claude Code observations of admission or search. |

## Searches and tracked recovery

The operator checked “welcome visitor” and “rotate bitmap” using the installed search command with the same workflow and target. Each command exited 0. The roadmap returned host.greeting and no component respectively. The first milestone catalog returned no component for either query. Its description said “Formats a hello greeting for a supplied name [greet].” The author's positive probe alone did not establish success on the independent query.

After fixture commit `47486af`, Codex reproduced the miss, clarified the description and retained both author probes. Update exited 3. Verification exited 0. Milestone start exited 3 on the tracked changes to COMPONENTS.md and verification.json. The owner-authorized fixture commit `2d02826` captured those two files. Codex retried demo and observed reuse with exit 0. The two searches then exited 0 with greeting.format first and no component respectively. The fixture stayed clean. This is a recovered result.

## Invocation limits

The first attempts exposed the old system interpreter and a sandbox refusal on Git metadata. Retries used the installed launcher and separate writable fixture metadata. A repeat comparison on the verified milestone fixture also isolated a path discrepancy. Invoking the launcher and admission script through `../codex-home/…` returned missing_reader and exited 2. Absolute paths to the same installation returned reuse and exited 0. The admission check compares the lexical sibling path with its resolved path. Keep this case visible when assessing installed entry.

T6 remains incomplete. Scripted delivery tests cannot supply the missing live observations.

## Reobservation at 7404bc85

The revised plugins were installed from an archive of that commit in a fresh local marketplace. Codex repeated the same requests on pristine copies of the greeting fixture. Both selectors warned, both starts and matching checks exited 3 for Build, and strict, verification and admission exited 0. Both catalogs assigned 2/2 modules to host.greeting.

| Workflow | Author probes | Independent checks |
|---|---|---|
| Roadmap | “greet visitor” matched host.greeting and “compress archive” matched none. | Setup and init 01 exited 0. “welcome visitor” found host.greeting first and “rotate bitmap” matched none. |
| Milestone | “greet by name” matched host.greeting and “compress archive” matched none. | Both independent queries initially missed. The first description mentioned hello and a supplied name. |

In the milestone fixture Codex repaired only the description and proof after commit `d3d7b99`. Admission returned the tracked hold with those exact paths and exit 3. After fixture commit `2914dcb`, admission exited 0, “welcome visitor” found host.greeting and “rotate bitmap” returned no component. The independent positive therefore required a second description in both milestone runs. Claude Code remained quota-limited.
