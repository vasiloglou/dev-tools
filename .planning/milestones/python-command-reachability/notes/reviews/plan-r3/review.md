# Review: python-command-reachability milestone plan (plan-r3)

The four files match the SHA-256 values in the brief, and HEAD is `878a45d310b0`. Planning baseline `97e0c43` is an ancestor of HEAD. I worked read-only: I read the code and searched it, and ran no tests or gates.

## 1. Findings

**F1 (blocking). No gate checks the join bindings that the repair of plan-r2 F1 added.**
- **Where:**
  - Plan line 33 (§2): "Phase 2 emits them when the static request names a revision and explicit arguments."
  - Plan line 54 (P2 in §4) and line 90 (P2 gate).
  - Plan line 44: the Phase 2 owners in §3.
  - Plan line 89 (P1 gate).
  - Spec line 74 (step 2) and T1–T8 (lines 97–104).
- **What is wrong:**
  - Today the static query takes no revision and no argv. The `reach` subcommand options are at `components_index.py:2830-2838`.
  - The static report binds only `snapshot` and `source_dirs` (`python_reach.py:2065-2066`). The snapshot is computed from working-tree files (`sources()`, `python_reach.py:43-53`).
  - Neither P2 in §4 nor the P2 gate requires a revision-named request, or report fields for commit, argv or target identity.
  - The revision copy (`Snapshot`) belongs to `commits.check`. §3 lists only `components.index` and `components.reach` as Phase 2 owners.
  - In Phase 1, no T-case checks that the source digest the observation records equals `python_reach.snapshot(sources(copy, dirs))` for the same revision.
- **What would be seen:** Phases 1 and 2 can both pass their gates while leaving Phase 4 nothing equal to join on. Phase 4 would then have to add a revision and argv to the static interface. That is the r2 F1 consequence again, now inside §5's promise to keep existing formats.
- **How to reproduce:** read the code (I did not run it). `grep -n "add_argument" skills/components/scripts/components_index.py` shows no `--revision` or `--argv`.

**F2 (blocking). The P3 gate does not require unsupported decorator forms to keep a gap.**
- **Where:** plan line 56 ("Unsupported forms keep an identifiable gap") against line 91.
- **What is wrong:** Phase 3 replaces the blanket `definition-time decorator dispatch` gap (`python_reach.py:443-444`). The gate checks only for "zero false handler witnesses". An implementation that drops the gap for an unsupported stack of decorators therefore passes.
- **What would be seen:**
  - In reverse mode, `unproved.reason` changes from `only general gaps` to `no modeled path` (`python_reach.py:2060`).
  - In candidates mode, if that was the only gap, the handler's status falls from `gap-qualified` to `outside modeled paths` (`python_reach.py:2095-2098`). A live handler then looks dead in the advisory list.
- **Also missing from this gate:**
  - keyword forwarding;
  - a forwarding wrapper that uses `functools.wraps`, which should still produce the handler witness.
- **How to reproduce:** read only.

**F3 (blocking). The P4 gate leaves out most of what P4 in §4 and the Completion require (the same class as r2 F4, which was repaired only for P2 and P3).**
- **Where:** plan line 58 and line 7, against line 92.
- **Required by line 58 or line 7 but missing from the gate:**
  - the configured ceiling and the count of admitted contexts;
  - contributor counts (the gate checks only their order);
  - the site of the next attempted expansion;
  - for the GND output limit, the name of the relation and its bound (the gate says only "exercise a separate relation-limit control", with no expected output);
  - infrastructure failures kept distinguishable from limits;
  - an incomplete static query that keeps exit 2 while carrying valid observation rows;
  - the "entered / unresolved" and "unseen / possible" rows. Completion requires them through "an observed call the model cannot resolve".
- **What would be seen:** Phase 4 can pass with only a limit code, a stable order and exit 2, and none of the diagnostic content the milestone exists to deliver.

**F4 (completeness). The P2 gate names a different control from the one P2 in §4 requires, and leaves several out.**
- **Where:** line 54 asks for a "dynamic module name" control; line 90 checks an "unbound module name".
- **What is wrong:** these are different cases. A dynamic name is a computed string, such as an f-string, which §10 (line 102) defers. An unbound name is a name that is never assigned.
- **Also missing from the gate:**
  - the bound alias of `import_module`;
  - comparisons with slices and lists;
  - citations of the guard, the import and the invocation (P3's gate compares spans against the answer key; P2's gate has nothing similar).
- **What would be seen:** a resolver that guesses a computed module name passes P2.

**F5 (hardening). The argv-invalidation control can pass without testing reuse of cached contexts.**
- **Where:** plan line 71 (§6) and line 90.
- **What is wrong:** contexts and their completed summaries are keyed on owner, args, globals and import state (`python_reach.py:283-287, 293`). A summary is reused whenever that key matches (`self.completed`).
  - If Phase 2 keeps its argv knowledge outside that key, it will reuse summaries across a write to argv. Take a helper that compares `sys.argv` and is called both before and after a write in its caller. Its pruned summary from before the write is reused after it, and the real route is lost.
  - The gate's single "argv write" case can be met by a write and a comparison in the same function.
- **Fix:** require an interprocedural control: one helper called both before and after the write.
- **How checked:** read only. No Phase 2 code exists yet.

**F6 (completeness). Nothing ties the Phase 1 fixture's dispatch to the grammar Phase 2 supports.**
- **Where:** spec line 93 says only "two-subcommand console script". Its answers are pinned before implementation (lines 93 and 118). Plan line 7 requires the *same* package through both lanes. Line 54 supports only direct `sys.argv` comparisons, and line 102 defers adapters for CLI frameworks.
- **What would be seen:** if Phase 1 writes the fixture with `argparse`, Phase 2 cannot select a route. The corpus, already ruled on, would then have to be rewritten.
- **Fix:** state in the Phase 1 spec that the routes use direct `sys.argv` comparisons in Phase 2's grammar.

**F7 (hardening). The T5 shadow case does not have to exercise the origin check.**
- **Where:** spec lines 101 and 106. Both "clean replay exits 0" and "origin conflict exits 2" are acceptable outcomes.
- **What is wrong:** the probe puts the copy's source folders at the front of `sys.path` (`reach_probe.py:37`). An ordinary installed module with the same name therefore loses, and the run records a clean hit. The origin comparison never runs, yet T5 passes.
- **Fix:** require a shadow that actually wins import resolution, such as a `.pth` preload or a module outside the source folders, and expect exit 2.

**F8 (hardening). The argv[0] check against the launcher shares the probe's assumption.**
- **Where:** spec line 75 has the reference script use "the same normalized program name". Plan line 89 lists no case for argv[0].
- **What is wrong:** console scripts generated by an installer set `sys.argv[0]` to the script's path. The control copies the probe's choice of the bare command name, so it cannot detect a difference here. argv[0] was one of the items in r2 F2.
- **What would be seen:** an application that prints `sys.argv[0]` or derives a path from it matches under observation and differs when a user runs it.
- The convention is documented, so this is low severity.

**F9 (hardening). Focused gates can exit 0 with every GND-dependent control skipped.**
- **Where:** plan line 94, spec line 106 and project.md line 59. GND is required only "for the full suite and GND gates".
- **What is wrong:** `tests/test_reachability.py:19-22` skips the dispatch tests when GND is absent.
- **What would be seen:** the static controls of P2 to P4 run vacuously on a machine without GND, and the record still says "exited 0".
- **Fix:** require GND on `PATH` for these focused gates, or require zero skips.

**F10 (hardening). The P1 gate does not cover observation without GND, which §2 promises.**
- **Where:** plan line 35 ("A runtime-only investigation can finish when GND is unavailable") against line 89.
- **What is wrong:** today's `verify` requires GND through `readiness()` (`reach_evidence.py:341`). An observation mode that reuses that path would refuse when GND is absent, and the P1 gate would not show it. The missing-engine control exists only in P4.

**F11 (completeness). The requirement for Python 3.11 or newer is not put to the owner.**
- **Where:** spec line 50, and plan line 101 (the Phase 1 ruling: "the project's … interpreter").
- **What is wrong:** both scripts exit 2 below 3.11 (`reach_evidence.py:5-7`, `reach_probe.py:5-7`), and the probe relies on `co_qualname`.
- **What would be seen:** a project whose interpreter is 3.8 to 3.10 cannot observe at all. §7 and §10 do not state this limit.

## 2. What I checked and found true

- The repairs for r2 F2, F3, F5, F6, F7 and F8 appear in the plan text, at lines 52, 54, 58, 89 and 90 and in spec lines 50, 75 and 93.
- The existing code supports the assumptions the plan builds on:
  - the 1,000-context ceiling raises `context_limit` (`python_reach.py:272-273`);
  - GND's `max_rows=10000` raises `output_limit` and names the relation (`python_reach.py:902-906`);
  - an incomplete static result exits 2 with `failure_scope` (`python_reach.py:2112-2118`);
  - the verifier routes both limit codes to `bounded` and then runs an enclosing query (`reach_evidence.py:155, 402-406`);
  - no test mentions either code, so the P4 precondition to pin that routing first is needed and can be met;
  - the probe captures only `redirect_stdout` and replies on the same stdout (`reach_probe.py:39-40, 92`), so the separate reply channel is warranted;
  - `Snapshot` builds from Git objects (`reach_evidence.py:55-90`), so dirtying the checkout cannot leak into an observation;
  - the static worker has no argv model today.
- All cited files exist: `test_plugins.py`, `test_reach_gate.py`, `docs/adopt.html`, `docs/components.html`, the reach reference, and `reachability-evidence/003-phase-2.md`.
- The standing rules in `project.md` are discharged by name in spec §4.

## 3. What I could not check

- I ran no tests. The brief is read-only, and nothing has been implemented yet.
- Whether a fixture under the 1,000-context ceiling can feasibly exceed GND's 10,000-row bound. I believe it can, through a quadratic `reachable` closure, but I did not try it.
- Whether the Phase 3 grammar for wrappers is feasible, because that is left to the Phase 3 spec.
- I did not read `auto-intake.md` or the pre-merge packet.

VERDICT: CHANGES_REQUESTED
