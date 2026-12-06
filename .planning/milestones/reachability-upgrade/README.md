# Reachability upgrade

The project upgrade discovers missing reachability wiring, helps the maintainer choose Python roots, refreshes the configured component index and runs an immutable adoption trial. The existing GND verifier handles reachability evidence.

| Record | Scope |
|---|---|
| [001](001-plan.md) | Owner's plan decision |
| [002](002-phase-1.md) | Read-only inspection and root discovery |
| [003](003-phase-2.md) | Selection, delivery and index refresh |
| [004](004-phase-3.md) | Ordinary upgrade and GND replay |
| [005](005-phase-gates.md) | Phase commands, exits and evidence digests |
| [006](006-close.md) | Close ruling, verification and residuals |

The [milestone plan](notes/reachability-upgrade-plan.md) and [question sweep](notes/close-sweep.md) trace the owner rulings. The [witness recipe](notes/replay-witness.py) reproduces the [0.1.51 adoption result](notes/pr-82-witness.json). The [0.1.50 capture](notes/close-witness.json) remains the evidence for record 006. The [review rounds](notes/reviews) retain the exact inputs, findings and dispositions.
