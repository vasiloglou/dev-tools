# Phase 1 synthetic input corpus

The inputs under `inputs/` are fictional provider-shaped records. Each case specifies the harness and source version and supplies all records for a single verification story.

- The Claude cases exercise terminal request grouping, inherited history, truncated records, disjoint cache buckets and pricing gaps.
- The Codex cases exercise inclusive input, nested reasoning, repeated snapshots, copied identities, synthetic events, explicit stream resets and conflicting phase bindings.

Run `python3.12 verify.py` here. For the negative controls, add `--mutate usage` and `--mutate scope` in separate executions. Both should exit 1 and identify the changed event. The answer key lives in a separate file. Its quantities were computed directly before the runner was written. Pricing tests use a fictional schedule with separately specified expected status and amount.

Fixture identifiers and provenance are synthetic. The cases exercise proposed rules independently of claims about which native versions implement the witness shape.
