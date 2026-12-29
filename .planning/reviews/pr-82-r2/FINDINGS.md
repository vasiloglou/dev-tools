# PR 82 findings ledger, round 2

Head `4784c1a`. Claude returned CHANGES_REQUESTED after reading the public diff and the driver observations. Deferred dispositions are recommendations for the owner. The driver verified the observations below independently. Open items await the owner's merge decision.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| V1 | Existing root outside classification scope is refused | Yes | blocking | open | — | The actual gate handled this existing policy and detected growth. Preserve working configured roots while reporting scope separately. |
| F1 | Customized range workflow requires manual handling | Yes | completeness | deferred | — | The close explicitly accepts manual integration. Even a project dependency step triggers it. |
| F2 | Adoption installs a duplicate range workflow | Yes | hardening | deferred | — | A renamed stock workflow using equivalent shell variable syntax was preserved, but a second range job was installed. Runs a second check. No false acceptance of missing evidence was demonstrated. |
| F3 | Some valid workflow invocations and Poetry declarations have no diagnostic | Yes | completeness | deferred | — | Manual roots work around discovery limits. Revisit diagnostics when extending discovery. |
| F4 | Sync advice ignores the selected delivery source | Yes | blocking | open | — | With explicit source, repeat sync kept 63 files but reported partial and recommended an inspector that refused enable. A second fixture also confirmed this when automatic upstream resolution succeeded. The unmodified release tree fell back to local because of its symlink. See round 1 evidence/upstream-check.log. |
| F5 | Untracked ignored preference causes trial refusal | Yes | hardening | deferred | — | Refusal was safe and the original Git status stayed clean. Improve the diagnostic. |
| F6 | Base-runner selection alone cannot establish remote workflow governance | No live test | hardening | deferred | — | Template is byte-identical to base. Assurance about required remote checks is outside the milestone. |
| F7 | Later changes to verifier bytes may need a trusted prior release | Conditional | hardening | deferred | — | Seven pinned files match the PR base. A simulated previous probe was refused without a trusted previous release and accepted with one. Revisit the digest map when changing verifier bytes. |
