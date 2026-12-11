No file's SHA-256 differs from the brief. One thing changed under me, though: about 28 seconds after this review started, the change was committed as `cb0fe2b3` ("feat(phase-1): Verify named Boolean predicates in a new GND application"). The brief describes it as uncommitted on `75051be1`. The bytes are identical, so the review stands, but the commit landed before any finding existed.

The shipped command meets the goal, C1 holds, and the tests exit 0 in both interpreter layouts with 13 cases and zero skips. I am requesting changes for one reason: F1 falsifies decision D3 through the injected handler the spec names.

## 1. Findings

**F1. A provider that raises `SystemExit` leaves with exit 1 or 0, and GND is never called (hardening; the one I would hold the phase for).**
- **Where:** `examples/gnd-application/select_number.py:41` catches `Exception` only, and `:88-92` likewise.
- **Consequence:** a broken provider is indistinguishable by status from "not prime" (exit 1) or from success with empty stdout (exit 0). The Design says exit 1 is "only for a GND violation" and exit 0 "only for an accepted transition with a valid selected output". D3 says "A broken provider cannot masquerade as a composite number."
- **Reproduction:** from the example directory, call `app.main(['17'], providers={'is_prime': broken})` under `patch('gnd.api.transition')`, then `sys.exit(status)`:

  | Provider body | Process exit | stderr | Checker called |
  |---|---|---|---|
  | `sys.exit(1)` | 1 | empty | no |
  | `sys.exit("lookup unavailable")` | 1 | `lookup unavailable` | no |
  | `sys.exit(0)` | 0 | empty (stdout also empty) | no |

- **Reach:** injected providers only; the default `is_prime` cannot do this. The spec's "without catching interrupts" covers `KeyboardInterrupt`, which correctly propagates; it is silent on `SystemExit`.
- **Missing test:** `test_binding_failure` has no such case.

**F2. `removeprefix("$")` is looser than GND's term grammar (hardening; standing check).**
- **Where:** `select_number.py:34`. GND at the pin treats a term as a variable only when it is a string longer than one character starting with `$` (`gnd/terms.py:296`); anything else is a constant.
- **Input 1:** the model with `bind: {number: "number"}`, which `load_model` accepts. `main(["17"])` returned exit 1 with `requires is_prime to hold for {'number': 'number'}, and it does not`. The app called the provider with 17 while GND checked the constant `'number'`. It should have returned exit 2 with a binding diagnostic.
- **Input 2:** `bind: {number: 17}` returned exit 2 with `GND error: AttributeError: 'int' object has no attribute 'removeprefix'`. This fails closed, but with the wrong category.
- **By reading only:** in input 1 the `evaluations` list would record `is_prime {number: 17} true`, an observation GND did not use.

**F3. Parameter name and effect fact are fitted to the fixture, and app-side failures are labelled "GND error" (style to hardening; standing check).**
- **Where:** `select_number.py:33` hardcodes `{"number": number}`; `:48-49` and `:83-84` hardcode `selected` and its role; `:90-91` is the catch-all label.
- **Input 1:** the shipped model with the parameter renamed (`parameters: [{name: n, …}]`, binds `"$n"`). `main(["17"])` returned exit 2 with `GND error: KeyError: 'n'`. It should print 17 and exit 0, or name the unsupported shape.
- **Input 2:** `selected` renamed to `chosen` returned exit 2 with a `PopulationValidationError`.
- **Scope:** the spec's rename test covers the fact name only, so this is outside the tested contract. The label matters because the spec says "Write the error category to stderr", and GND raised nothing in input 1.

**F4. Provider stdout is not separated from selection output (hardening).**
- **Where:** `select_number.py:40`.
- **Reproduction:** a provider that does `print("99"); return False` under `main(["17"])` gave exit 1 with stdout `99\n`. The Goal says "Only the successful case outputs a selected number." Injected providers only.

**F5. Three guards have no test (style: no observable consequence on real GND reports).**
- **Where:** `select_number.py:73` (exit pairing on `violated`), `:80` (`acceptance_ready`), `:84` (`type(...) is not int`).
- **Evidence:** removing each one in a scratch copy left all 13 tests green. On real reports `acceptance_ready` is `exit_code == 0` (`gnd/payloads.py:199`), so the guards are redundant there.

**F6. `python_for_gnd` accepts any importable `gnd` (style; read only, no breaking input run).**
- **Where:** `tests/test_gnd_application.py:17-27`.
- **Consequence:** the fixture probes `from gnd import api` and never checks the revision, so a different GND in either layout would be used silently.

## 2. What I checked and found true

- **C1 holds for the command.** The only stdout write is `select_number.py:86`, reached only when the report is `("accepted", 0)`, `acceptance_ready is True` and `selected` is exactly `[{"number": n}]`.
  - For 15 the real report is `violated`/1 with `computed_post.facts.selected == [{'number': 15}]`, and stdout is empty.
  - Stdout stayed empty and exit was 2 for real `inadequate`, and for mocked `accepted/0/ready=False`, `accepted/0/ready=1`, `accepted/1`, `violated/0`, `ill_formed/3`, a `selected` row of `True`, and two selected rows.
  - `select_number()` itself returns the raw report, hypothetical post included, without gating. The README says so and amendment item 2 allows it.
- **Pin.** The uv cache checkout used by the runs is at `391db8dea8f0fd488d1e07fce7fae34d3579bb52`.
- **README command**, run from the example directory:
  - 17 and 2 exit 0 and print the number.
  - 15, 1, 0 and -7 exit 1 with `$.steps[1].preconditions[id=prime_only] …` on stderr and empty stdout.
  - `1.5`, an empty argument, `abc`, no argument and two arguments exit 2 with `input error`.
  - Plain `python3` without GND exits 2 with `GND error: ModuleNotFoundError: No module named 'gnd'`.
  - The command also works from the repository root.
- **Layout A** (the spec's focused command, plus `--junitxml`): pytest exited 0 with 13 passed, and the amendment's XML gate exited 0.
- **Layout B** (pytest-only interpreter, `gnd` on PATH): the inner interpreter could not import `gnd`; pytest exited 0 with 13 passed and the XML gate exited 0. Case IDs: `test_selection[17-True]`, `[15-False]`, `test_binding_failure[missing|raising|invalid]`, `test_renamed_model_fact`, `test_ill_formed_model`, `test_unavailable_dependency`, `test_invalid_input`, `test_vacuous_native_uniqueness`, `test_checker_error[unchecked|internal-error]`, `test_missing_selection`.
- **No GND anywhere:** 13 setup errors carrying the install instruction, pytest exit 1, no skips.
- **Mocked outcomes are real vocabulary.** `indeterminate`/4 and `internal_error`/70 match `gnd/payloads.py:103-110`, and `ruamel-yaml` is a base GND dependency.
- **Mutants the tests kill:** publish on violation, `is_prime` in covers, accept any non-violated report, provider called twice, truthiness instead of bool, hardcoded `is_prime`, module-level GND import, evaluations always true.
- **Other provider shapes** (truthy object, `None`, wrong signature, non-callable, `providers=[]`) exit 2 with a `binding error`; `KeyboardInterrupt` propagates.
- **Large integers** up to 10^40 with a true provider are accepted and printed exactly.
- **Matchers tried under the standing check:**
  - `removeprefix("$")` with `"number"`, literal `17` and block-style unquoted `$number` (the last works).
  - The single-element unpacks at `:29-31` with `require: []` (GND validation refuses, exit 2).
  - Hardcoded `number` and `selected` with the renamed models in F3.
  - A renamed `is_prime` role with a matching provider (works).
  - `int(argv[0])` with `" 17 "`, `1_7` and `١٧` (all accepted, print 17).
  - The test's `.replace("is_prime", "eligible")` (adequate for its fixture).
- **README** describes where binding occurs, the exit table and the hypothetical post, consistent with what ran.

## 3. What I could not check

- **A real `uv tool install` layout.** `gnd` is not on PATH on this machine and installing is not read-only. Layout B was simulated by running the pytest-only `uv run` inside a `uv run --with <pinned GND>` shell, so `shutil.which("gnd")` resolved to that environment's `bin/gnd` with `python` beside it.
- **Network resolution of the pin.** All runs used `--offline` against the uv cache.
- **CI, the full suite, `build_plugins.py --check`, and the capture and reachability gates.** None is in this diff, and no phase record exists yet to compare case IDs against.
- **GND 69abaff**, named in the spec's provenance, and Windows, where `with_name("python")` would not match.
- **Whether the commit of `cb0fe2b3` before this round returned was authorised** under the delegated workflow. I only observed it.

VERDICT: CHANGES_REQUESTED
