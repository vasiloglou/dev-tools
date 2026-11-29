# Phase 2 spec gate

**Delegated approval (auto=true), 2026-11-29.** The owner requested phase 2 of
`held-by-checks` on updated main and explicitly retained auto=true. The scope is
the hand-off inventory, optional verified prose and rule checks in the phase 2
spec, at merged base `1ce90b842fd6b89e93d053109c35c06c1cd1469e`. The owner
personally authorized the administrator merge of PR 56 only. This ruling
covers spec decisions D1–D6 and the six spec amendments. It grants no posting,
push, commit or merge permission.

The instrument is the executable acceptance corpus plus the focused gates in
the spec. Review `phase-2-spec-r1` used read-only Codex with high reasoning.
The driver was also Codex. Six findings were checked and addressed in the spec.
The repaired spec bytes have not had a second review. A different harness is
required for the independent diff review. Additional paid API budget is zero.

| Artifact | SHA-256 |
|---|---|
| notes/phase-2-spec.md | f733e9712d77f79e52ab3de89a62187cf66eca3d66dfdaea7867280fb5200bc8 |
| notes/phase-2-corpus/inventory.json | a704388172a2827ad5aa4af0e8263c9b6b9462f6f22f9446fbafbd8c3546c2fb |
| notes/phase-2-corpus/cases.json | 93806b24657283195e5fa1ee17934492be985f0d9154df1e7de922cccd1e4731 |
| notes/phase-2-corpus/check.py | 48304d936814239e09c936f4e21f7d61ae8bdb00e7dfcc77a810c3b024ebc4ac |

The existing hand-off pytest suite exited 0, 115 passed. The executable
corpus exited 1 on the unchanged writer at its first new-format assertion,
`write must create topic.inventory.json`. The other corpus answers are
expected results. Implementation must verify each one. GND installed from
tag `v0.5.2` (commit `9c051d52a970b82b81940a7125b393f41741013d`)
reported `gnd 0.5.2` under Python 3.11. The receiver also has a Python 3.9
control. The old-reader fixture is the script at `plugins-v0.1.9`.

The owner subsequently authorized phase 2 local commits, beginning with the red corpus, and selected Claude Code for the independent diff review on 2026-11-29.
