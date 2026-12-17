# Findings ledger for plan-r1

The owner selected agy in place of Claude Code. The [original answer](review.md) uses headings 1 through 6. The released helper expects F-prefixed IDs and cannot validate this round. Preserve the answer verbatim. These classifications reflect inspection of the plan and existing code. No implementation or timing experiments ran.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes | Seat | Action | Obligation | Target | Why now | Prior repair |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | History selection | yes | blocking | fixed | 6f5f82648cad541aa38ef6da009df4dc6ffdf00f | Lines 44–47 require rejecting reverted edits. A merge with identical tip bytes but a reverted side-branch edit lacks an explicit acceptance rule. Specify supported ancestry and a bounded refusal case. §2 bounds the linear walk and tests merges, reverts and depth. | agy | add | O2 | | | none |
| 2 | Relevant activity | yes | blocking | fixed | 6f5f82648cad541aa38ef6da009df4dc6ffdf00f | Lines 44 and 47 leave an untracked successor plan versus unrelated roadmap edits unresolved. Define event paths and dirty states. §2 covers event paths and dirty file classes. | agy | add | O2 | | | none |
| 3 | Sweep and corrections | yes | blocking | fixed | 6f5f82648cad541aa38ef6da009df4dc6ffdf00f | Lines 40 and 46 leave the legacy discriminator and residual precedence unspecified. Original-close binding is already explicit. Separate valid correction scope from a reopening that cites the same hash. §2 distinguishes legacy fallback and checks consecutive corrections. | agy | add | O2 | | | none |
| 4 | Native parity | yes | blocking | fixed | 6f5f82648cad541aa38ef6da009df4dc6ffdf00f | Line 114 runs the native test separately. The phase filter in phase_verification.py lines 525–530 cannot establish AB2 as a native phase. Compare shared native fixtures directly and isolate the legacy example. §9 compares both clients to native replay on identical trees. | agy | add | O2 | | | none |
| 5 | Observable expectations | yes | blocking | fixed | 6f5f82648cad541aa38ef6da009df4dc6ffdf00f | Lines 36–38 and 78 only require agreement for the first two commits. Pin both outputs, custom-root behavior, bounded reference fields and overflow. Existing regular-file checks in prompt.py should be reused. §2 and §6 pin revision outputs, roots, modes and overflow. | agy | add | O1 | | | none |
| 6 | Reviewer and release wording | yes | hardening | fixed | 6f5f82648cad541aa38ef6da009df4dc6ffdf00f | Lines 3 and 103 name Claude Code. The owner selected agy after drafting. Record that choice and distinguish local bump from publication, already excluded by §7. Status and §§5, 8 record agy and local-only release preparation. | agy | simplify | O4 | | | none |

## Planning measurements

First retained revision dc072e553388ad135a0c8d80d1a7bba9defeebba and current plan SHA-256 93880739d9a0bd8e72a8fa46bf1fff1505a5ea453933a1f628341cf590e3c31a match. The plan has 2,066 words, four gates and four obligations. Phase 1 has 193 words, zero gate rows and four obligations, SHA-256 9faccb0ef4f6d4a5ffa54c85d84dea19a9d031a86eb87fd404be44c4b8901926. No previous distinct revision, growth warning or spec.

The amended plan has 2,682 words against 2,066 initially and previously. The growth warning reflects explicit history, evidence and output cases for the six findings. The phase section, obligations and scope are unchanged. Fixed denotes a plan repair only. Review history validation remains unresolved.
