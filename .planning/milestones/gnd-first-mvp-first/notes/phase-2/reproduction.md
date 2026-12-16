# Findings against 742566d4

The independent reviewer reported CHANGES_REQUESTED and returned the complete coverage marker GND2-44-197-56. The released helper recorded gemini-4-neon-high at high effort. The reviewer read the diff and supplied evidence. The supervisor ran the reproductions.

## F2 — Git ordering and phase names

On beast-3 create a fresh temporary Git project. Under .planning/phases/01-x/01-EVIDENCE/dedup/plan-sets commit 1.json at 2026-11-30T01:00Z, then change the default, then add 2.json with a backdated committer date of 2026-09-03T01:00Z. Run the same path-limited traversal as roadmap_approval and display the message and committer time.

```text
git log --full-history --simplify-merges --no-renames --reverse --format='%s %cI' HEAD -- ':(glob).planning/phases/01-*/01-EVIDENCE/dedup/plan-sets/*.json'
original 2026-11-30T01:00:00Z
amendment 2026-09-03T01:00:00Z
```

The ancestor came first in this reproduction. The supported phase directory lookup uses nn followed by a hyphen and a slug. The creator supplies a slug even when one was omitted. The fallback path for a missing context does not make an unsuffixed plan-set directory a valid approval location. Reject F2 on those grounds. This experiment makes no claim about independently created approvals on divergent histories.

## F1 and F4 — Reproduced behavior

Against 742566d4 apply just the new tests. On beast-3 the 16 cases exited 1 with 4 failures and 12 successes in 58.63s.

- A historical phase in plan_approved with committed numbered plans and no plan set failed check --plans after the project opted into Incremental. It demanded a declaration. In the inverse control, the only original approval belonged to phase 02. Phase 01 entry reported unrelated missing artifacts and failed to report the missing Native evidence. This narrows the repair to earlier approval of this phase and its plan, independent of a later default. The control also removes the phase folder.
- In both installations a self-referencing selection symlink produced INTERNAL on check --prerequisites. The command caught the exception at the outer boundary. The reported unhandled public traceback did not occur. A settings refusal now occurs before resolution. The same fixture exercises preview and the prerequisite command.
- With the implementation the four failing cases exited 0 in 23.96s. The older unit now also exercises dedup initialization, admission, amendment and re-entry with its Legacy obligations. A new unit must satisfy its original selection. Use the history of STATE and the plans to check identity. The suggested wave_approved_plan_additions helper compares existing sets. The affected historical project has no such sets.

## F3 — Coverage

Read the earlier tests. They lacked a complete omission, an uncommitted settings change, both reverse transitions and removal of adoption at a gap. Those are real omissions from the selection. The 12 added cases that already exited 0 on the original product cover pre-existing judgments. A new refusal with no declaration and an altered setting before roadmap approval test the two guards independently. The additional workflows keep a cataloged Legacy unit working after opt-in and refuse removal of the selected contract at an amendment. The review did not establish a separate product failure in each of those paths.

## Verification after repair

The controller confirmed 32 observations in the repair turn. Rechecking all four phase 2 turns found no trace issues. The reviewed packet remains bound to the preceding candidate. The owner selected one independent phase review. The final bytes have regression evidence without a second opinion.
