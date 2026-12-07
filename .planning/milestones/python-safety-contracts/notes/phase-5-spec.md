# Phase 5 · Trial adoption, deadlines and memory retention

**Status — delegated approval (auto=true), 2026-12-07.** See [the workload spec gate](../012-phase-5-spec.md).

## Obligations and standing design rules

C5 and plan §9 require the dev-tools and independent fixture pilots, a positive and negative deadline case, a growing and bounded retention case, added wall time, reviewed findings and an explicit rollout decision. The plan-review carryovers require keeping a deterministic adopter recipe and replayable seeded Phase 4 scenario for Fable’s Phase 6 guide. Use actual runs with a common denominator and preserve unavailable field measures explicitly. Focused tests accompany the workload scripts, documentation carries measured results and commands, and any changed product skills or agents trigger rebuild and bump.

## Design proposal

- Deliver a standard-library workload recipe with one normally exiting child and one sleeping child. Use a bounded `Popen.wait`, terminate a timed-out child and wait for its exit. An independent harness deadline is 10 seconds. The local worker deadline is 2 seconds.
- Measure the retention control in one process. Warm up twice at 20 jobs per batch, then observe five equal batches. The faulty registry adds 20 unique retained objects per batch. The fixed registry holds at most 20 live objects per observation. Record tracemalloc differences at equivalent post-warm-up points as corroboration.
- Run the existing public safety compare in disposable Git repositories using pinned product source and a selected Python with pytest. Exercise the two stable Phase 1 public case IDs on dev-tools and a small independent Python application. Demonstrate disabled, first trial, a valid required replay, and a seeded regression. Keep the exact input fixture or deterministic reconstruction executable without a network connection.
- Measure five warm paired runs and one named cold pair. Time the same operation with the policy enabled or absent while keeping the product, cases, host and interpreter identical. Retain per-run data. Compare paired medians against the proposed 5-second no-selection and 30-second selected-case ceilings.
- Label seeded versus naturally observed candidates. Count reviewed, confirmed, dismissed and unresolved findings separately, and include median triage time only for reviewed field candidates. If none are reviewed, leave field precision and triage median unavailable. The owner’s delegated ruling names which checks to enable, retain as advisory or defer, with the evidence used.

## Corpus and verification

Pin each command, health and fault oracle, batch counts and timing denominator before running. The targeted workload and adopter cases must include both healthy and failing behaviour. Exercise the retained Phase 4 scenario or explicitly link its deterministic reproduction. Keep the claims local to the measured workloads and tool/runtime. A separate independent review judges the measurements and the disposition.

The public recipe is `examples/python-safety/workloads.py deadline|retention`. The pilot runs via `examples/python-safety/pilot.py --repo REPO --python TEST_PYTHON` and emits one JSON report including the paired measurements and controlled adoption cases. Test the workloads through `tests/test_python_safety_workloads.py` and exercise the live compare and the Phase 4 seeded recovery scenario.
