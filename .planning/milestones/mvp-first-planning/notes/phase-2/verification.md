# Phase 2 verification

The owner approved the plan in 001 and delegated the phase gate in auto-intake.md. The spec and corpus were committed at a0c6d70a. The failing tests in 4330e4bd exposed the uncovered approval, silent scanner omission and missed installation drift. See [implementation findings](findings.md).

| Case | Observation |
|---|---|
| A | The single-plan check still exits 0. The complete set names test_skips_hidden and the actual transition now refuses, including with a decision override. The same plan set with a valid claimant advances. A guard and an independent leaf remain admissible. |
| B | Each scanner process exited 0. The listing assertion refused output containing only a.txt. Neither the missing permission nor the failed test moved the branch. The candidate printing a.txt and b.csv on separate lines was admitted. Both original and suffix-filtered invocations continued to work. |
| C | Skipped, deselected and collection-only results did not count. Candidate, case, report, lock and plan changes blocked replay. Retry reused intact observations. Adoption required a reviewed candidate and explicit test permission. Gap registration and reapproval preserved the approved contract. |
| D | Removing the version, changing its value, stripping the three markers from committed history and renaming the directory did not grant legacy status. The historical writer at f1b498de remained usable in full clones. The installed probe detected one-sided loss of refusal. Both entry names, managed clients, paths and exports stayed in scope. No scanner-specific rule applies to consumers. |

## Reviews and verification scope

Gemini 4 Neon reviewed 1b5b7569..816fb60b, then be216bc7..ddf04934. The [first reproduction](reproduction.md) covers the original approval and formatting findings. The repair review isolated a joined parameter ambiguity. Apply [the final red controls](final-red.patch) at c47386c4. Both readers and all four transition checks failed. The repaired code in 41d00c7c requires separate quoted IDs, while balanced nested parameter brackets, class names and ordinary commas remain valid. No third review. The ledgers distinguish the partial visibility of generated copies in the initial round and unchanged definitions in the second round.

The final installed, impact and packaging tests used 6, 4 and 7 workers respectively on beast-3. The tested Git delta from c47386c4 had SHA-256 351cd0de919e2c2f4231ee360890c119bc2205fdfa36aa81bfac02b13d5f326e. All code and test bytes matched 41d00c7c. Two component index documents were regenerated separately and checked against the base. Earlier exploratory packaging results include a failed one-sided failure diagnostic, fixed before 816fb60b. An invocation with the pytest prefix repeated exited 4 before collection and was corrected. The 26 historical and 16 rehearsal and shared-reader checks are earlier observations. Final acceptance uses only the concluding focused groups.

The paired status is an executable comparison of generated files and isolated behavior. It cannot judge usefulness or prove that a test truthfully implements the owner's intention. Test execution remains explicitly authorized. The project requires full CI when the close record reaches main.
