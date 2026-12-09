---
milestone: enforce-phase-token-tracking
station: phase-1
skill: process-phase
scope: phase-1
date: 2026-12-07
---

# Pull request review repairs

The PR #106 review rounds found and reproduced writer-version and native turn-boundary refusals. The versioned trace adapter now validates required usage fields and counters, preserves each source version, and accepts the active Codex and Claude trace formats. Delegated approval carries across the required prompt boundaries. A native driver resumes at the next prompt after arming, and a controller can supply the turns under the existing delegation.

## Gates

- Focused usage and plugin tests exited 0, 67 tests after the first repair and 67 after the second.
- The plugin build check and strict component change check exited 0.
- The staged commit check exited 0.
- The hosted phase check exited 0 at dca2dc7.
- The independent third PR review returned APPROVE for dca2dc7 and found no blocking issue.

## Review dispositions

Round one F1 and F2 and round two F1 and F2 were fixed. Round three F2 identified the earlier edit to 002-phase-1.md. This record replaces those appended sections and restores the original committed record bytes. The version grammar hardening, early Stop handling and shared-journal performance remain in their review ledgers for later work.

## Boundary

The private journal retains observed usage and explicit gaps. GitHub still requires the owner's merge action. Release tagging remains separate from merging.
