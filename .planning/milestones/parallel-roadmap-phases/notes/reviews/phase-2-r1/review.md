All 46 SHA-256 digests in the brief match. I ran no project code, tests or SSH; every prediction below is from reading `skills/milestone/process-roadmap/scripts/dispatch.py` (line numbers are in that file unless another is named). The only thing executed was a standard-library one-liner for the F8 and F9 matchers.

The repairs for the three blocking findings (old F1–F3) hold, and I found no regression in the legacy routes. Four hardening-class defects remain, three of them where a repair covers the reproduced input but not its neighbours.

## Findings

F1. **Hardening — writer pins on a phase's own files still never advance in phase mode (residual of old F2).** Lines 919–922 and 934 write the pins; 606 and 1191/1210 enforce them with `evidence=None`.
- **What is wrong:** the repair stopped pinning shared files, but each landed product file keeps a pin that only a later dispatched publication of that same path can move. A change made outside a run leaves the pin stale for good.
- **Consequence:** any later phase whose scope covers that file reports `wait refresh <path> next=refresh-checkout` on every run, exit 0, and never launches. No phase-mode operation clears it.
- **Reproduce** (the old F2 script, varying the file):
  1. Run `numbered_integration` for `17.1` to exit 0, then `git merge --ff-only integration`.
  2. Rewrite `src/p1/out` on `main` and `phase_save`.
  3. Set `s.host["scopes"]["17.2"] = ["src/p1/"]` and start `run-249` on `integration-2` for `17.2`.
  4. Expected: 17.2 launches. Predicted: `17.2 phase-1 wait refresh src/p1/out`, no reserve call.
- **Why the test misses it:** `test_selected_phase_integration_next_run` varies only `STATE.md`.

F2. **Hardening — a failed preparation still strands the shared files (residual of old F6).** Lines 878–880 widen the row; 896–898 raise without narrowing.
- **What is wrong:** `require_candidate` narrows only on a `False` result. If `prepare_integration` returns `None` or raises (the documented "Hold conflicts" case, `dispatch.md:70`), the row stays held with ROADMAP and STATE reserved.
- **Consequence:** every sibling that finishes afterwards is held on `path .planning/ROADMAP.md`, and each resume repeats it until that one phase is resolved.
- **Reproduce** (`test_selected_phase_integration_rejected`, varying the signal): keep `verify_integration` as built and wrap `prepare_integration` to return `None` for `17.1` only. Expected: `released == ["17.2"]`. Predicted: exit 1, `released == []`, both rows held, 17.1's row still holding the shared paths.

F3. **Hardening — bound status still reports a wait as "held", exit 1 (residual of old F7).** Lines 2022–2025 and 2032–2033.
- **What is wrong:** the repair returns exit 0 only when `starting`. The same `Wait` on `status --run-id` or at `resume` entry falls through to `held …`, exit 1.
- **Consequence:** a read-only status says `held stale phase observation` when nothing is held, against `SKILL.md:41`.
- **Reproduce:** in `test_selected_phase_delivery_waits`, after setting the stale `phase_observation`, call `host.execute("status")`. Expected: exit 0 with a wait. Predicted: `(1, "held stale phase observation\n")`.

F4. **Hardening, minor — bound status still refuses some delegating hosts (residual of old F9).** `roadmap.py:1567–1571` against line 2000.
- **What is wrong:** status accepts `saved_run` only if it is statically defined or a routine; `resume` accepts anything callable.
- **Reproduce:** a proxy whose `__getattr__` returns `functools.partial(host.saved_run)`. Status exits 2 `error invalid-option`; resume accepts the same host. Confirmed for the matcher alone: `isroutine` is false, `callable` is true.

Style, no observable defect:
- The `integration == "HEAD"` branches (359, 410, 421–427, 481, 493, 525) still exist only for `test_selected_phase_dispatch`.
- `roadmap.py:1396` folds "the book can reserve it" into the `scope_known` fact, whose model reading is "has a known write scope". A colon scope therefore shows `holds=scope next=declare-scope` for a scope that is declared.

## Checked and found true (by reading)

- **Old F1:** the replay compares writer pins against the merge's parent while the row is still widened, then replaces them. `test_selected_phase_recovery_published[False]` would fail without it, and no second `prepare_integration` or ref update happens.
- **Old F3:** an unused new topic is released once, only when the operation is stopped and settled, the row was never left active, and both checkout and ref are absent under the lock. A stray directory or branch keeps it held.
- **Old F4:** `test_selected_phase_dispatch_bound` runs two real tickets through launch, finish and publication. 17.3 starts from 17.2's merge while 17.1 is live, and 17.1 then lands from the base onto a moved tip.
- **Old F5:** the three model operations still own selection, inputs and slot. One caveat: the unused-topic release is a new multi-fact recovery decision written as a Python chain, which spec §4 would put in the model. I leave that to the owner's reading of the recorded rationale.
- **Old F6, F10, F11:** each works for its reproduced input. For F11, `phase_path` differs from `path_name(scope=True)` only by the colon, so the repair covers the whole class.
- **Old F8:** the key rule now accepts every Unicode space separator inside a key and refuses one at either edge, matching the shared reader's `strip()`.
- **Legacy routes:** the milestone call order in `coordinate` is preserved, and the `refresh`, `saved_owners` and `release_stopped` changes are gated on `PhaseContext`.
- **Publication guard:** the merge must have parents `[integration, topic]`, may change only the worker's audited paths outside the shared files, and moves the ref only by compare-and-swap.
- **Matchers tried:**

  | Matcher | Input | Result |
  |---|---|---|
  | State key rule (`roadmap.py:1021–1023`) | U+00A0, U+202F, U+2007, U+3000 inside a key | accepted |
  | Same | U+200B inside a key; U+00A0 at an edge | refused |
  | Scope colon check | `src/a:b/` | scope hold, no slot |
  | `saved_run` check | proxy returning a bound method | accepted |
  | Same | proxy returning a `functools.partial` | refused (F4) |
  | Merge parent count | single-parent and octopus commits | held |

## Could not check

- Nothing was run, so F1–F3 are predictions, and the six gate commands in spec §8 were not re-run.
- The host's `prepare_integration`, `verify_integration` and `replay` are stubbed in every test, so shared-file regeneration has no product evidence.
- The docs pages, the component index and `reach-evidence.json` were taken on digest only.

No finding contradicts an approved acceptance case (P21–P37); all four are for the ledger to class and dispose.

VERDICT: APPROVE
