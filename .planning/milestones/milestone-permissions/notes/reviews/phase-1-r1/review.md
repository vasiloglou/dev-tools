All 39 SHA-256 values in the brief match the files on disk, so I read the bytes it names. C1 and C2 hold; C3's second sentence is false beyond the one mutation the tests use.

## 1. Findings

**F1 (hardening; refutes C3 as worded).** `devtools/plugin_parity.py:945-963`, `tests/fixtures/plugin-parity/cells.json:585-596`, `tests/test_plugin_parity.py:186-193`

The parity probe makes two comparisons, both on `commit`: an exact match and a changed branch. The only mutant T6 tries is "changed branch reports matched", which is the one mutant that probe is shaped to catch. Any other permissive pair of byte-identical installations passes.

I appended each mutant below to the helper source in memory and ran `Probes.milestone_permissions` on it. In every case the probe returned `[["matched", []], ["changed", ["branch"]]]`, equal to the `cells.json` answer:

| Mutant | What the mutated helper returns |
|---|---|
| M1: changed `commit_scope` matches | `("matched", ())` for a changed commit scope |
| M2: every non-commit action matches | `("matched", ())` for a changed reviewer, for C09 and for an exhausted review |
| M3: `blocked` ignored | `("matched", ())` for a blocked commit |
| M4: field-wise union across alternatives | `("matched", ())` for C09's cross-row request |
| M5: validation dropped, row echoed in the error | malformed rows accepted |
| M6: exhaustion dropped | `("matched", ())` for an exhausted exact review |

- **Consequence:** `bash devtools/ci_local.sh parity` would exit 0 for these pairs. It is the only behavioural check of this helper in the pull-request job (`.github/workflows/gates.yml:98`) and in the release preflight (`devtools/release_plugins.py:192-223`).
- **What does catch them:** `tests/test_milestone_permissions.py` kills all six. It runs in a phase's focused selection and in the full suite when a close record reaches `main`, which is after merge, and not at tag time.
- **Reproduction:** append to the source, rebuild and run the gate; expect exit 0:
  ```python
  _o = compare_scope
  def compare_scope(**k):
      return _o(**k) if k["action"] == "commit" else ("matched", ())
  ```
- **Limit of my evidence:** I reproduced this at the probe, not through a rebuilt disposable repository. By reading, nothing else in `check()` looks at this helper's behaviour: `catalog()` and `package_errors` check inventory, modes and dvtp-against-dvtm bytes only.
- **Present versus future:** nothing calls `compare_scope` today except the runner and the tests, so no permission can be widened now. The gap becomes R6 ("false confidence from packaging") in the phase that gives a comparison authority.
- **Fix:** either widen the probe (a changed non-branch field, a blocked request, C09's cross-row pair, an exhausted match, one malformed row), or narrow the claim in the phase record and carry the bound to phase 5 by name.

**F2 (open question for the owner; the code follows the spec).** `skills/milestone/process-phase/scripts/milestone_permissions.py:76-82`, `tests/test_milestone_permissions.py:180-181`

Exhaustion is applied after the nearest alternative is chosen, so the result can name two fields where a one-field amendment exists.

- **Input:** `review`, request (a, b, d), alternatives ((a, b, e), (c, b, d)), `exhausted=True`.
- **Result:** `("changed", ("reviewer", "budget"))`. Against the first alternative, only `budget` would need attention.
- **Why it is a question, not a defect:** this is spec §6 steps 3–4, and the direction is safe (it over-asks). But the expected answer is pinned by a test and is not among C01–C16, so the owner has not ruled on it.

**F3 (style).** `tests/test_plugin_parity.py:200-203`

The `"divergent probe"` and `"unexpected milestone observation"` arms cannot be reached for this helper. The probe checks its own answers against literals in the runner (`plugin_parity.py:963`) and fails inside the worker first. All six cases pass through the `observed`/`changed`/`matched` substring arm, which would also accept the opposite failure (an exact match reported as changed). The gate still exits 1, so nothing wrong is observable.

**F4 (style).** `milestone_permissions.py:33-40`

A missing or unknown keyword raises `TypeError`, not the safe `ValueError`. For example, `owner="/private/path"` gives `got an unexpected keyword argument 'owner'`. The message names the keyword and never the value, and the spec limits the single-exception rule to "invalid argument values".

## 2. What I checked and found true

- **C1, validation and labels.**
  - The helper has no imports, and its only calls are `type`, `len`, `any`, `enumerate`, `min`, `tuple`, `ValueError` and `row.items`.
  - Every invalid input I tried raised exactly `ValueError("invalid scope comparison")` with no cause or context: unhashable, bytes and tuple actions; a generator and a million-item list as alternatives; a `MappingProxyType` row; `str` subclasses with a lying `__eq__` as key and as value; an integer key; integer flags.
  - Validation runs before `omitted`, `blocked` and `unselected`.
- **C2, nearest alternative, ties and order.**
  - The helper agreed with an oracle I wrote from spec §6 on 200,000 random cases across the five actions, with up to 24 permutations of the alternatives each.
  - Cross-row combinations never matched, and `budget` appeared exactly once.
- **C3, first sentence.**
  - The source and the four installed copies are byte-identical, mode 0644, and not symlinks.
  - The probe is registered for both entry paths, and the gate runs it in each provider.
- **Tests.**
  - I ran eight of the nine functions in `tests/test_milestone_permissions.py` in memory, through a stand-in for `pytest.raises`, against all five scripts: no failures.
  - Against ten mutants of the comparator, every mutant was killed by at least one behavioural test: M1–M6, an input-order tie-break, exhaustion applied before choosing nearest, a bound of 129, and uppercase hex accepted.
- **Test independence.**
  - `tests/test_milestone_permissions.py` is unchanged since the red commit `ede50ca1`.
  - Its rows, field order and answers do not come from the helper or the catalog.
- **Approved bytes.**
  - The spec at `4719d205` hashes to the ruling's `46866b85…`; the later change only appends nine lines.
  - The corpus and answer key match the ruling's digests.
- **Pins.**
  - `CASE_SHA256` equals the `cells.json` digest, and both callers pin the current runner and catalog.
  - No `176 paths`, `42 executable` or old digest remains outside `.planning`.
  - `UNION` and the 168-path floor are unchanged.
- **Gates I ran.**
  - `devtools/build_plugins.py --check` exited 0.
  - `devtools/plugin_parity.py` exited 0 with `8 solo, 12 dual, 178 paths, 44 executable pairs, 0 skipped`.
  - `components_index.py --check --strict --no-cache` exited 0.
- **Standing check, matchers and the inputs I tried.**
  - The hex-digest test at `milestone_permissions.py:27-28` states the whole grammar of a flat token. I tried uppercase, a trailing newline, 63 and 65 characters, `g`, full-width and Arabic-Indic digits, NUL, spaces and lone surrogates; all were rejected.
  - The summary-line regexes in `ci_local.sh:49` and `release_plugins.py:220` match output the project renders itself. They predate this change, which edits two integers; I have no breaking input, so this is style.
  - `__file__.endswith(targets)` at `test_plugin_parity.py:186` is a test mutant's own switch. It fires because the installed path contains `/<provider>/skills/…`.
- **Docs.** The two paragraphs added to `docs/milestone.html` are true of the code: a branch-only change reports `branch`, rows are never combined, and a match grants nothing.

## 3. What I could not check, and why

- **pytest gates G2, G3 and G6, and `tests/test_own_index.py`.** The interpreter on `PATH` has no pytest, and I did not fetch one in a read-only review.
- **`test_private_inputs_stay_local`.** It needs pytest fixtures. I substituted the static check above, which is the stronger fact.
- **The six T6 mutation tests and the full gate on a rebuilt mutant.** They need a disposable repository; F1 is therefore shown at the probe plus reading.
- **Other gates not run.** The merge-base build check (`--parity-base`), the release status diagnostic, the reach gate, the commit checks and the coder checks.
- **Side effects of my own runs.** Nothing in the repository changed. The parity gate used self-deleting temporary folders. My first strict index run omitted `--no-cache` and may have refreshed that tool's cache under `~/.cache/components-index`.
- **An unrelated untracked folder.** `.planning/milestones/milestone-permissions/evidence/` appeared at 21:04:15, before my gate runs, with two reach files. It did not come from my commands, is not in the diff, and I did not read it.

VERDICT: CHANGES_REQUESTED
