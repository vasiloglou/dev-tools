# Local check results

The controller's active phase-04 marker was verified before edits. The same pinned Python 3.12 environment and GND revision as the original verification were used for the recovery gates.

| Gate | Result |
| --- | --- |
| Test-first recovery controls | Exited 1 with 21 failures and 14 passing controls before the repair. |
| Original reader reproduction | Exited 1 as Gate D requires, with the same 15/80 grade and retained observations. |
| Later diagnostic replay | Exited 1 with 37/80 diagnostically verified, three unverified and 40 pending. All 80 slots were represented. |
| Original observer probes | Exited 0 after reproducing numbered-read and wrapper handling, compound and multi-file loss, header-only acceptance, Git-token false positive, path alias, helper argv loss, sequential-hook loss and unenforced mutation. |
| Original package and preflight probes | The package entry exited 1 with ModuleNotFoundError. The original runner exited 2 on the preflight option. |
| Installed setup argument check | Exited 2 for flags before the inspect subcommand. |
| Phase-04 measurement | The marker existed and the journal had exactly one matching open Codex implementation measurement. The controller owns the completed-turn capture. |
| Focused regression suite | Exited 0 with 464 tests in the first pinned run. |
| Final rehearsal controls | Exited 0 with 46 tests after the added shell-refusal control. |
| Generated plugin parity | Exited 0. |
| Strict component index and change comparison | Both exited 0. The change comparison reported zero fixes, warnings and rereads. |
| Staged whitespace and commit checks | Both exited 0 for the implementation, adopter docs and recovery evidence using a private index and object directory. |
| Reachability | Exited 0 with one cumulative obligation and zero missing, and zero phase-local obligations. |

The staged candidate includes the rehearsal code, adoption guidance, recovery evidence and findings ledger. The existing verbatim review input patch stayed outside this candidate after its original context lines triggered the whitespace check in a broader staging attempt. The staged checker reads objects in its own checkout, so the private object directory uses an on-disk Git alternate for the existing repository objects. The repository index was left untouched.

Component searches for native command provenance and for replay, hooks and state led back to the existing fixture, native client, fingerprint, issue/PR, phase and hand-off entry points. The observer and grader extend the Gate D test harness in place. The observer uses the earlier shared argv parser only to identify potential refusal evidence when a command falls outside the narrower attribution grammar. No indexed product component changed.
