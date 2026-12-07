# Phase 5 expected outcomes

- The normal child exits 0 within its 2-second deadline and the stalled child is killed and reaped. A separate 10-second harness bounds either outcome.
- After two warmup batches of 20 jobs, the growing control retains 60, 80, 100, 120 and 140 objects. The bounded control retains 20 each time. Keep allocation differences separate from object counts.
- On each adopter, no-selection and selected-case paired runs use the same product edits, runtime and host for enabled and disabled policy. Report one initial pair and five warm pairs. Report both medians and the 5-second and 30-second target comparisons.
- A first trial can report a violation with exit 0. The required check must exit 1 on a seeded violation and 0 on the healthy selected case. Report natural findings separately and say when their denominator is empty.
