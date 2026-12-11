Both files match the SHA-256 values in the brief, at `644af0b156fb`. I changed nothing in the repository and wrote no files.

**How I ran things.** `gnd` is not on `PATH` on this machine. I used the cached `get-nick-done 0.7.1` package, whose per-file hashes match the record of an install that names commit `391db8de`. I ran it in memory under Python 3.14 with a venv built for GND 0.7.2, so the dependency versions are not the pinned ones. The author's scratch probe (`/private/tmp/gnd-named-predicate.ADiWSQ/`, outside the repository) supplied the prime model.

## 1. Findings

**F1 (blocking). The coverage contract cannot be expressed at the pin, and it contradicts Phase 2's required plan.**
- **Where:** plan line 29 ("a covered empty relation for that input", "Claim coverage only for the completely evaluated input domain"), plan line 39 (P2.1), spec line 47 (D2: "coverage describes exactly that candidate").
- **What is wrong:** at the pin `covers` is a list of fact-type ids that claims the full population of each type (packaged `gnd-orm-core/references/population-format.md` line 48). There is no per-input coverage.
- **Reproduced on the prime model:**

  | Pre-population | Result |
  |---|---|
  | `is_prime` covered and empty, select 15 | `violated`, exit 1 |
  | `is_prime` not covered, no rows, select 17 | `violated`, exit 1, same message |
  | `is_prime` not covered, row present, select 17 | `accepted`, exit 0 |

  So GND's verdict does not use the coverage claim for a direct precondition.
- **Reproduced with a derived rule** `eligible(n) :- is_prime(n), registered(n)` read by the precondition:

  | Pre-population | Result |
  |---|---|
  | `is_prime` not covered | `ill_formed`, exit 3: "the pre-population does not cover ['is_prime'], which are asserted dependencies of static derivation(s) ['eligible']" |
  | Dependencies covered, `eligible` not covered, 17 prime and registered | `internal_error`, exit 70 (`population:uncovered-structured-derived-facts`) |
  | `eligible` covered and its extension supplied | `accepted`, exit 0 |

- **Consequence:** P2.1's "native eligibility rule and a host predicate" has two options. Written as a derived rule, it must claim whole-relation coverage of a predicate evaluated on one input, which line 29 forbids, and the application must also supply the derived extension. Otherwise the "rule" reduces to a second precondition atom. Evidence populations kept at close would state that `is_prime` is complete when one integer was evaluated.

**F2 (blocking for the issue's necessity requirement). Primality is expressible natively at the pin.**
- **Where:** plan line 9 ("Python only for a named computation the selected GND revision cannot express directly"), plan line 18 (necessity assigned to P1.1–3), plan line 37, spec lines 40 and 52.
- **Reproduced:** a model with `divides(d, n)` derived using `{"fn": "mod"}` and comparisons, and `is_prime(n)` derived with `negate: divides(_, n)`, validates at the pin. With trial divisors 2..11 supplied as facts:

  | Case | Result |
  |---|---|
  | 17, true claims | `accepted`, exit 0 |
  | 15, true claims | `violated`, exit 1 |
  | 15, false claim "15 is prime" | `violated`, exit 1 |
  | 17, false claim "17 is not prime" | `violated`, exit 1 |

- **Caveat:** the host still supplies a finite divisor range and the derived claims; the decision is GND's.
- **Consequence:** the shipped example would use Python for something GND can decide. Issue 113 asks that a reviewer can see why each Python predicate is needed. Neither P1.1–3 nor the spec's tests contain a necessity record or a check of one, although line 18 assigns it to Phase 1.

**F3 (blocking for C1 at the command boundary). The exit map has no code for verification that is unavailable for a reason other than the provider.**
- **Where:** spec line 31 (0, 1, 2) and line 48 (D3).
- **What is wrong:** an uncaught Python exception exits 1, which is the "refused" code. The pinned transition also returns 2 (vacuous), 4 (unchecked), 3 (`ill_formed`) and 70 (`internal_error`), and none is mapped. GND's own 2 collides with "provider error" if passed through, as the probe does at `probe.py` line 59.
- **Reproduced:**
  - `python3 -I -B probe.py 17` with no GND importable: `ModuleNotFoundError`, exit 1.
  - The probe's `select(17, {'is_prime': lambda number: 1})`: `TypeError`, exit 1. The probe catches only `RuntimeError` and `ValueError` (line 53).
  - A string binding: `ill_formed`, exit 3.
- **Consequence:** a caller reading the exit status sees "not prime" when verification never ran. The spec's tests cover the three provider failures but no GND-side failure.

**F4 (completeness). The P1 gate is not a command and can exit 0 with nothing run.**
- **Where:** plan line 61 ("Pinned-environment pytest … exits 0"), spec line 52.
- **Read, not run:** the project's focused gate (`uv run --no-project --python 3.11 --with pytest …`) has no `gnd` module, because CI installs GND as an isolated uv tool (`gates.yml` lines 60 and 115). Existing GND tests skip when `gnd` is absent (for example `tests/test_commit_checks.py` line 178). `python_for_gnd` falls back to `sys.executable` (`skills/commit-checks/scripts/reach_evidence.py` line 125).
- **Run:** `which gnd` here returns not found.
- **Consequence:** if the new test follows the precedent, the gate exits 0 on this machine with every case skipped. The spec does not say how `select_number.py` or the test reaches a Python that can import GND, or that a skip fails the gate.

**F5 (hardening). The post-state assertion for 17 cannot fail on its own.**
- **Where:** spec line 52 ("computed post contains selected(17)"), plan line 61.
- **Reproduced:** for the rejected case the report's `computed_post.facts.selected` is `[{'number': 15}]`.
- **Consequence:** the assertion adds no evidence beyond the exit code, and an implementation that reads the post-state without the verdict would publish 15. The "no published selection" test for 15 does cover that hazard.

**F6 (hardening). The rename test needs an input the specified surface lacks.**
- **Where:** spec line 52 against line 40 (`select_number(number: int, *, providers)`).
- **Read only.**
- **Consequence:** with no model parameter, the test must edit the shipped model file or widen the public surface beyond the spec.

## 2. Checked and found true

- **Prototype on 391db8de:** 17 gives `accepted`, exit 0, `selected [{'number': 17}]`; 15 gives `violated`, exit 1, naming `prime_only`. A missing provider and a raising provider both exit 2 with distinct messages.
- **Direct call refused:** the pinned validator rejects a project function name in a rule (`{"fn": "is_prime"}` gives `ModelValidationError`). This supports spec D1 and plan line 68.
- **Pin and CI:** the pin in `CONTRIBUTING.md` equals the CI pin, and GND 0.7.1 declares `requires-python >=3.11`.
- **Upstream workflow page:** `docs/agents/index.md` and `codegen-conformance.md` exist at the pin and say conformance is structural only, as plan line 47 says.
- **Codegen on the prime model:** pinned codegen renders two fact constructors, `is_prime(number)` and `selected(number)`, and nothing for the operation. The constructor shares the predicate's name.
- **Components and prior art:** `components.rules`, `components.reach`, `plugins.build` and `sync.copies` exist in the index. No plan-to-application implementation was found under `skills`, `agents`, `devtools`, `docs` or `examples`.
- **Packaging:** `examples/` is not a counted index directory and is not bundled wholesale into the plugins, so Phase 1's "example and tests only" discharge holds.
- **Issue 113:** the proposed contract meets "a missing or failing predicate prevents successful verification" at prototype level. Treating application-side binding as "a predicate GND can call" is flagged for the plan gate at line 68 and is the owner's ruling to make.

## 3. Could not check

- The prototype on `69abaff` (spec line 7): I ran only the pinned revision.
- Python 3.11 with the pinned dependency set: I used 3.14 and 0.7.2's dependencies.
- Anything in Phase 2 that needs the skill, the second plan or an installed-plugin run: none exists yet, and the plan defers the exact invocation to the phase 2 spec.
- The "agreed scope" from the owner discussion: only `auto-intake.md` is in the repository.
- The admission receipt on plan line 3.
- `gnd codegen` and `gnd conformance` end to end: they write a project directory, so I rendered the tools module in memory only.

VERDICT: CHANGES_REQUESTED
