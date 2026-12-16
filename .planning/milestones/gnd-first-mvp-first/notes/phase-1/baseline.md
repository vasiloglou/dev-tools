# Phase 1 baseline · 2026-12-15

On beast-3, a disposable Git clone at `31a88c748421527cfab973edaedd1bf3bc7d737a` used a fresh uv environment with Python 3.11.18, pytest and GND with synth at `a3d23770ee9cff395b18614345e26040d0ffb7bf`. The existing plan-rule and scanner checks below exited 0. The cancelled hosted matrix remains incomplete. The new GND prerequisite check has yet to be implemented or exercised.

```text
$ python -m pytest -q tests/test_tools.py -k "test_mvp_first_milestone or test_mvp_roadmap_listing or test_plan_rules_with_real_gnd"
.......................................................                  [100%]
55 passed, 872 deselected in 146.36s (0:02:26)
```

## Planning comparison

The released planning reader exited 0 with `ok=true` after the [spec](../phase-1-spec.md) and [delegated ruling](../phase-1-gate.md) were committed. The initial and current spec SHA-256 at `0371be43d4479bc889dbe850458e2266a5df5afa` was `3a822586e3dbeef028c360c327ef89be19f8f48f50573751540e07cdb172aabb`. The reader counted 2,135 words and five gate rows. O1 and O6 stay in the plan. There was no prior distinct retained spec and no growth warning. The [plan and section measurements](../review-status.md) remain unchanged.
