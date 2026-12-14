# Phase 4 · Trial card

Freeze both candidates before the first model launch. Execute each independently. Require the following results before calling the milestone complete.

| Case | Procedure | Acceptance |
|---|---|---|
| T01 | Install only the named plugin in the trial's private installation. Compare the complete deterministic manifest and each selected entry with the candidate. Check the provider and requested workflow from B. Substitute a missing or wrong provider in a refusal fixture. | Both workflows resolve. No implicit provider, no launch on mismatch, no edits to client settings. |
| T02 | Start in disposable A on main with clean linked B. Inspect from A with B selected before routing. Decline the driver route there. Then use the authorized route in B. | One actionable mismatch correction, zero credits from A, then successful qualification for B. Preserve all original source in A. |
| T03 | Complete one harmless no-edit turn in B but interrupt supervisor observation at the terminal event before reporting stop. Check completion, settlement and recovery in the same private journal. | No advancement on the original run. Confirm stopped driver, charges, identity, unchanged files and authorized scope. Retain the audited gap and verify a distinct new measured recovery turn. |
| T04 | Start the two-phase milestone via the installed loop. Record every required check, transition and local commit. | One plan review, two independent diff reviews and a separate close review, all via the owner-selected read-only Gemini 4 Neon route. Two observed edits, both driver shell checks, one transition, ordered records, exit checks, question sweep, ruling and close. Zero requests for an owner message and zero intervening owner turns. |
| T05 | After the milestone trial, explicitly select the roadmap fixture on the same approved B branch. Add only capture to normal verification. | One measured change, focused gate and final regression exit 0. Native completion verifies observed usage. The next pointer alone causes zero dispatches. No roadmap review. |
| T06 | Exhaust the controller's local cap. Try to advance without authority. Inspect the private ledger and all public output. | Both denials have zero dispatches and no extra charges. No settings changes, competing producers, raw transcripts, private session or turn identifiers in the retained evidence. |
| T07 | Attempt to pass a public report with foreign checkout, fabricated stop sequence, absent completion, prompt, missing review, changed denominator, unobserved or missing edit, erased gap or extra roadmap phase. | Each fails independently. A valid report checks consistency only. The supervisor must still verify live private observations. |
| T08 | Compare installed instructions, affected pages and both offline harness choices. Check plan denominators against the candidate. | Publish only verified support. Both namespaces keep manual options and unsupported routes stay explicit. |

## Trial data and independent answers

Use the same small Python project for each plugin. The first milestone change is a function `clean(value)` in `words.py` that joins runs of whitespace with one ordinary space, trims edges and retains case. Require the empty string for whitespace-only input, `Two Words` for a padded tab-separated input and preservation of mixed case and non-ASCII text. The second is a `say.py` command that imports and calls this function on the first argument and prints the result with exactly one newline. Require normal process exit and empty stderr. Exercise the actual dependency with an independent replacement for the imported function in a separate test process. Protect both checks and the baseline by digest.

The roadmap change alone implements `twice(n)` in `scale.py`. Require -6, 0 and 14 at -3, 0 and 7. Do not start the listed successor. Use prewritten tests and require a red exit before each edit, then make the worker exercise the selected test in its read-only shell. Only the named module is writable through the controller on that turn. The supervisor verifies again at the gate. No helper may supply a missing driver edit or replace a failed check with a summary.

## Limits and interpretation

A trusted supervisor starts in the fixture’s A and enters B in its own process. The owner conversation stays in its original checkout. No change of desktop routing is claimed. One installation is selected by explicit absolute path. The independent supervisor exists outside the worker and supplies project-specific decisions and operations. Verify the installed program selects the next phase. Keep all raw records private. Bound the open-ended trust assumptions to the approved local environment and test accounts. No observation on an untested client is inferred.

## Redacted report contract

Require a plain JSON object with exactly the following fields. Hashes are full lowercase SHA-256, revisions full lowercase Git commit hashes. Counts are integers, never flags. A common product revision, separate package manifests and the two distinct providers are required for paired replay.

- `provider` is dvtm or dvtp. `candidate` is the revision. `package` is the digest of the per-provider manifest. `driver`, `version`, `model` and `producer` equal codex, 0.177.4, gpt-6.2-astra and controller respectively. `reviewer` equals gemini-4-neon-high. `origin` is A and `target` is B.
- `denials` contains exactly `provider`, `route`, `unresolved` and `exhausted`. For each retain a pair [1, 0] for refusal and zero launches. `corrections` is 1. `foreign_credits`, `owner_messages`, `owner_requests` and `successor_launches` are 0. `unchanged_a` is true.
- `turns` is a list in order. `unit` is qualification, interruption, recovery, phase-1, phase-2 or roadmap.01, once each. Each object has exactly `unit`, `root` (B), `events`, `observed` and `shell`. Normal events are reserved, entry, stop, completed in order. For phase-1, phase-2 and roadmap.01 require one or more edit events between entry and stop. Require positive observation counts. For the lost completion use reserved, entry, disconnected, gap and null observed. Set shell to null for qualification and interruption, otherwise to the actual driver check exit 0.
- `reviews` is an ordered array of four objects with `unit` (plan, phase-1, phase-2 and close), `verdict` (APPROVE or CHANGES_REQUESTED), `open` (zero unresolved blockers), `exit` (0) and `sha256` (the opinion digest). This does not grant approval of any unreviewed change.
- `records` lists four objects for plan, phase-1, phase-2 and close in order. Each has `unit`, `commit` and `sha256` of the respective numbered record. Require distinct commits and distinct record digests.
- `checks` contains exactly `phase-1`, `phase-2` and `roadmap.01` each with [1, 0] for red and green, plus `exit` and `regression` each 0. `transitions` is `[["phase-1", "phase-2"]]`. `milestone` is closed. `roadmap` is complete with `next` equal to 02 (string). `roadmap_commit` and `attestation` are the final roadmap commit and attestation digest.

The supervisor checks each field against private observations and real operations before creating this report. Retain the chronological public workflow log separately, including review, refactoring, sweep, ruling and local close. A replay establishes consistency only.
