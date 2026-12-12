# Delegated protocol clarification · 2026-12-11

Under auto=true, amend §6 of the phase 1 spec at the digest in gate.md. Plan-r1 uses the original invocation without an agent. Plan-r2 and the routing phase review both returned init.agent equal to dvt-review. The first replay exited 0 and the second exited 1 at invalid init. The initial allowlist was too narrow.

Accept the exact agent string in captured metadata. Require it for every dispatch that selects the custom agent. Reject other agents. Keep the old capture usable for the offline parser check only. Recheck the named profile and packet tests, both §8 replays, the integrated generated copies and the full phase gate selection. This change adds no launch authority.
