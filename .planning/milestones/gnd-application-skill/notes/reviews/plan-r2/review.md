Both files match the brief's SHA-256 values at `754f4c71143a`. I changed nothing in the repository. The only write was outside it: one offline `uv run` of the spec's gate environment built a cached environment in the uv cache.

**How I ran things.** `gnd` is not on `PATH` here. I ran everything in memory against the pinned package (`get-nick-done 0.7.1`, commit `391db8de`), first in a cached Python 3.12 environment and then in the spec's exact gate environment (Python 3.11.15, pytest 9.2.0), which resolved offline. The author's scratch probe at `/private/tmp/gnd-named-predicate.ADiWSQ/` supplied the prime model.

## 1. Findings

**F1 (blocking for verifiability at close). The new test file breaks the full-suite gate the plan's close depends on.**
- **Where:** spec line 52 ("Import GND normally in the test module so that a missing dependency fails collection"), spec line 54, plan line 64 (close: "full-suite gate per project policy").
- **What is wrong:** the file lives in `tests/`, and the full suite runs with pytest only: `uv run --no-project --python … --with pytest python -m pytest tests -q` (`.devtools/project.md` gates table, `gates.yml` line 142, `devtools/ci_local.sh` `GATES`). GND is installed there as an isolated uv tool, so `gnd` is not importable.
- **Reproduced:** `uv run --offline --no-project --python 3.11 --with pytest python -c "import gnd"` gives `ModuleNotFoundError: No module named 'gnd'`. A search of `tests`, `devtools` and `skills` found no existing test that imports `gnd` as a module.
- **Read, not run:** pytest stops on a collection error (exit 2, no tests run) unless told to continue.
- **Consequence:** once Phase 1 lands, the "All tests" gate fails on all three CI jobs and in `ci_local.sh`, with zero tests run. Neither file plans a change to those commands, and a change to `gates.yml` is itself evidence-lane work. The r1 F4 repair is sound for the focused gate only.

**F2 (completeness). The evaluation evidence the contract requires has no surface and no test.**
- **Where:** plan line 29 ("Retain the evaluated tuple and its Boolean in application evidence, so it can be distinguished from a skipped evaluation"), spec line 47 (D2), against spec line 40 (surface) and line 52 (tests).
- **What is wrong:** `select_number` returns "the checked transition report or raising a named binding error". Nothing says where the candidate and its Boolean are recorded, and no listed test asserts it.
- **Reproduced:** for 15 with no `is_prime` row the report is `violated`, exit 1, `is_prime` coverage `undeclared` with 0 facts. The report is identical whether the provider returned False or was never called.
- **Consequence:** every listed test passes for an implementation that keeps no evidence, so exit 1 cannot be attributed to a false predicate rather than a dropped row (the plan line 47 risk). Phase 2 also needs this record: with both atoms in one precondition and both failing, GND reports only the native atom.

**F3 (hardening, Phase 2). An empty constrained fact type makes the first transition `inadequate`, exit 2, and the plan does not name this.**
- **Where:** plan line 22 (both phases begin empty), line 39 (P2.1), line 47 (risks); spec line 52 ("vacuous … reports").
- **Reproduced:** the prime model with a uniqueness constraint on `selected`, empty before the step, selecting 17 with a true predicate, gives outcome `inadequate`, exit 2 (pre-snapshot verdict `vacuous`). With `selected` populated beforehand it gives `accepted`.
- **Consequence:** a generated application with any native constraint on a fact type that starts empty never gets `accepted` on its first operation. Under the Phase 1 mapping that reads as unavailable verification. The Phase 2 spec needs a ruling before P2.1 runs.
- **Wording:** the outcome string at the pin is `inadequate`, not `vacuous`; a test keyed on `vacuous` would never match. The same model variant gives the spec a real path for that mapping test.

**F4 (hardening). The gate's exit code does not enforce "zero skips".**
- **Where:** spec lines 52 and 54, plan line 61.
- **Read only:** `-rs` lists skips but pytest still exits 0.
- **Consequence:** a skipped case passes the gate unless someone reads the output and counts cases.

**F5 (style). "Partial is_prime rows never appear in covers" (spec line 52).**
- `covers` holds fact-type ids, not rows. The assertion is checkable in the report at `transition.computed_post.population.covers` and `transition.pre_snapshot.coverage.is_prime.declared == "undeclared"`.

## 2. Checked and found true

- **C1 holds at the pin.** With `covers: ["selected"]` and `is_prime` omitted:

  | Case | Result |
  |---|---|
  | 17, row supplied | `accepted`, exit 0, post `selected(17)` |
  | 15, no row | `violated`, exit 1, verdict names `prime_only` and `is_prime` |
  | 15, only a row for 17 | `violated`, exit 1 |

  The report shows `is_prime` as `undeclared`. The pinned precondition code evaluates a direct atom against supplied rows without reading coverage.
- **Spec test details.**
  - The rejected 15 report still carries a hypothetical `selected(15)`, so the stdout-empty test is meaningful.
  - String and Boolean bindings give `ill_formed`, exit 3, which the spec maps to 2.
  - `covers: []` gives `ill_formed`, so `selected` must stay covered.
- **C2 holds at the pin.** A badge model with native `enrolled` (covered) and external `on_roster` (uncovered):

  | Enrolled | Roster | Result |
  |---|---|---|
  | yes | true | `accepted` |
  | yes | false | `violated`, names `on_roster` |
  | no | true | `violated`, names `enrolled` |
  | no | false | split preconditions name both; one combined precondition names only `enrolled` |

  Unavailable verification is decided by the application before GND runs, so the three outcomes are separable, subject to F2 for the combined form.
- **The exact gate environment** on spec line 54 resolves on Python 3.11 and imports `gnd.api`, the model and population loaders and the digest functions. The 17 and 15 results repeat there.
- **Issue 113.** Each body bullet and acceptance criterion has a row in plan section 1 and a P-criterion.
  - The application-side binding is put to the plan gate at line 68.
  - I found no blocking discrepancy with the issue.
  - The roster necessity row should say why the roster is not loaded whole as a covered native relation; plan line 47 already requires that review.
- **Nothing polices `examples/`.** The shipped-entry inventory test covers `devtools`, `skills` and `plugins` only.
- **Upstream prior art.** The pinned package ships `gnd/examples/plan_apps/core.py`, a host loop around `api.transition`. It is example code, not API, and is consistent with the spec's reuse decision.

## 3. Could not check

- The prototype on `69abaff` (spec line 7).
- The gate itself: `tests/test_gnd_application.py` and the example do not exist yet.
- pytest's collection-error behaviour in this repository, because showing it needs a file written.
- Anything in Phase 2 that needs the skill, the second plan, the roster fixture or an installed-plugin run.
- `gnd codegen` and `gnd conformance` end to end, because they write a project directory.
- The owner discussion behind "agreed scope" (only `auto-intake.md` is in the repository) and the admission receipt on plan line 3.
- A network install of the pin; I used the offline cache.

VERDICT: CHANGES_REQUESTED
