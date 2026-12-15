### Packet completeness

- `diff.patch` is complete from `.devtools/components/COMPONENTS.md` through `tests/test_sync.py` (32 files). As noted in the request, the four large JSON capture files (`dvtp.json`, `dvtm.json`, `extension/dvtp.json`, `extension/dvtm.json`) are excluded from `diff.patch` and hashed in `.planning/milestones/gnd-application-adoption/notes/phase-2/trials.md`.
- The packet truncated after `.devtools/components/COMPONENTS.md` (`<truncated 5593211 bytes>`), so the approved plan (`gnd-application-adoption-plan.md`), untouched code outside diff hunks, `.claude-plugin/marketplace.json`, and `skills/gnd-existing-applications/agents/openai.yaml` were not included.

---

### Findings

**F1. `tests/fixtures/gnd-existing-applications/library/policy/src/renewal.py` (lines 41–53) and `tests/test_gnd_application_adoption.py` (lines 385–399, 698–701): weak transition-report validation (`exit_code` type coercion, ignored non-`"fail"` verdicts, unchecked `computed_post` on violation) and missing decision-ownership / tampered-report tests for the evolved adapter.**

- **Non-integer `exit_code` accepted (`policy/src/renewal.py`, lines 42–43, 49):**
  `outcome = report["outcome"], report["exit_code"]` is compared with `("violated", 1)` and `("accepted", 0)` without checking `type(report["exit_code"]) is int`.
  - *Concrete reproduction:* Call `decide({"id": "L7", "overdue": False, "reserved": False})` with a transition report that has `outcome="accepted"`, `exit_code=False` (or `0.0`), `acceptance_ready=True`, `verdicts=[]`, and `computed_post={"facts": {"renewed": [{"loan": "L7"}]}}`. Because `("accepted", False) == ("accepted", 0)` is `True` in Python, `decide` returns `(0, "renewed L7")` instead of raising `ValueError("inconsistent renewal evidence")`. Likewise, `outcome="violated"`, `exit_code=True` (or `1.0`), `acceptance_ready=False` returns `(1, "denied ...")` instead of raising. This contradicts the strict integer exit-band contract enforced elsewhere (`test_gnd_application.py::test_exit_band_requires_integer[false|0.0|true|1.0]`).
- **Non-`"fail"` verdicts silently ignored (`policy/src/renewal.py`, lines 41, 46–49):**
  Line 41 filters `failures = [v for v in step["verdicts"] if v["verdict"] == "fail"]` and never checks `len(failures) == len(step["verdicts"])` (unlike `transition_ok` at `tests/test_gnd_application_adoption.py:399`).
  - *Concrete reproduction (accepted path):* Call `decide({"id": "L7", "overdue": False, "reserved": True})` with `outcome="accepted"`, `exit_code=0`, `acceptance_ready=True`, `step["verdicts"]=[{"kind": "precondition", "obligation": "requires_unreserved", "fact_type": "unreserved", "verdict": "unchecked"}]`, and `computed_post={"facts": {"renewed": [{"loan": "L7"}]}}`. `failures` is `[]`, so `decide` returns `(0, "renewed L7")` instead of raising `ValueError("inconsistent renewal evidence")`.
  - *Concrete reproduction (violated path):* With `outcome="violated"`, `exit_code=1`, `acceptance_ready=False`, and `step["verdicts"]=[{"kind": "precondition", "obligation": "requires_unreserved", "fact_type": "unreserved", "verdict": "fail"}, {"kind": "precondition", "obligation": "requires_current", "fact_type": "current", "verdict": "error"}]`, `failures` drops the `"error"` entry and returns `(1, "denied reserved")` instead of raising.
- **Violated transition does not verify absence of hypothetical effects (`policy/src/renewal.py`, lines 43–48; `tests/test_gnd_application_adoption.py`, line 388):**
  On `outcome == ("violated", 1)`, `policy/src/renewal.py` never inspects `walk.get("computed_post")`, and `transition_ok` sets `post = walk["computed_post"] if accepted else pre` without checking that `walk["computed_post"]` withheld effects on failure (cf. `SKILL.md`: "Withhold hypothetical effects on every failure").
- **Missing ownership and negative transition-report controls for `policy/src/renewal.py` (`tests/test_gnd_application_adoption.py`, lines 698–701):**
  `test_adoption_model_owns_decision[contrary|missing|checker]` exercises only Phase 1's `candidate` (`adoption/src/renewal.py`). For Phase 2's new `policy/src/renewal.py`, `test_policy_change` only runs `current-free` against the pre-evolution model. No test verifies `policy/src/renewal.py` against a contrary evolved model (e.g., dropping `requires_unreserved` to prove `current-reserved` renews with no host fallback), a missing evolved model, or tampered transition reports (wrong `operation`, stale `model_digest`, non-integer `exit_code`, non-`"fail"` verdict, or unexpected `computed_post` on denial).

**F2. `tests/test_gnd_application_adoption.py` (`first_adoption`, lines 902–923; `policy_problem`, lines 887–899): first-adoption routing and repeat refusal are fitted to a single exact `reviewed` snapshot, misclassifying other complete connected applications as `"partial integration"` and skipping target/reversed-order verification.**

- **Complete connected application misclassified as `"partial integration"` (lines 904–908):**
  `first_adoption` checks `if files == reviewed: return policy_problem(checks, files) or "extension applies"` and then immediately `if MODEL in files or files.get(ADAPTER) == reviewed[ADAPTER]: return "partial integration"`.
  - *Concrete reproduction 1:* Pass `target = equivalent` (the complete, verified, connected phase-1 GND application constructed in `adoption_trial` at line 930, with valid `renewal_gnd/model.orm.yaml`, generated project, and `src/renewal.py` calling `renew_loan`) to `first_adoption(equivalent, policy, frozen, reviewed, tested, POLICY_PLAN, writer)`. Because `files != reviewed` and `MODEL in files` is `True`, `first_adoption` returns `"partial integration"` instead of `"extension applies"`.
  - *Concrete reproduction 2:* Take an already-adopted `target` (`files == reviewed`) after a legitimate subsequent extension or benign file addition. `files == reviewed` becomes `False` and `MODEL in files` is `True`, again returning `"partial integration"` instead of verifying the connected integration and reporting `"extension applies"`.
  - *Concrete reproduction 3:* Construct a partial integration by copying the phase-1 GND adapter (`LIBRARY / "adoption" / ADAPTER`) into `target/src/renewal.py` without `renewal_gnd/`. Because `MODEL in files` is `False` and `files.get(ADAPTER) == reviewed[ADAPTER]` is `False`, it falls through to `files != before` and reports `"stale target"` instead of `"partial integration"`.
- **Repeat refusal does not verify `target` itself and `policy_problem` omits the reversed-order check (lines 887–899, 905–906):**
  When `files == reviewed`, `first_adoption` relies solely on the caller-passed `checks` dict rather than inspecting `target`'s model, conformance, and public operation (`SKILL.md` lines 34–37). In addition, `policy_problem` checks `cases[name].get("transition")` for all renewals but never checks `cases["overdue-reserved"].get("reversed")`, so a missing or altered reversed-order trial in `checks` still passes `policy_problem`.

---

### Standing check: code fitted to its examples

- `first_adoption` (`tests/test_gnd_application_adoption.py:902–923`): **Defect (F2 above).** Branches on exact equality with the single `reviewed` snapshot (`files == reviewed` and `files.get(ADAPTER) == reviewed[ADAPTER]`). Tested against `equivalent` (complete phase-1 connected app), an extended post-adoption tree, and a phase-1 adapter-only partial tree — each returns the wrong route classification.
- `policy/src/renewal.py` (`decide`, lines 41–53): **Defect (F1 above).** Verdict filter (`v["verdict"] == "fail"`) and `outcome == ("accepted", 0)` / `("violated", 1)` match the real GND happy-path/denial outputs in the fixtures, but fail on legal/adversarial JSON-typed reports with boolean/float `exit_code` (`False`, `0.0`, `True`, `1.0`) or non-`"fail"` verdicts (`"unchecked"`, `"error"`).
- `renewal_proposal` / `review_renewal` (`tests/test_gnd_application_adoption.py:727–728, 777–778`): **Style / acceptable for pinned fixture.** Uses `.replace("operations:\n", ...)` and `.removesuffix(...)` on YAML text rather than a YAML serializer/parser. Tested mentally with reordered YAML keys or extra trailing whitespace: it would fail, but the function explicitly pins the input bytes to `BEFORE` (`f46d2612...`) and output bytes to `AFTER` (`6947f804...`) for one fixed test model, so this is not a production defect.
- `test_sync.py:677`: **Style.** Uses `instructions.split("---")[1].splitlines()` to inspect YAML frontmatter instead of a frontmatter parser. Tested mentally with a `SKILL.md` lacking leading `---` or containing `---` in a frontmatter string value: it would misparse, though this test runs only on the repo's own `SKILL.md` whose exact bytes were asserted on line 673.
- `gnd()` (`tests/test_gnd_application_adoption.py:183–189`): **Style (pre-existing).** Uses `command.split()` (safe for the fixed literals passed, though fragile for paths with spaces) and `replace(str(root.resolve()), ".")` (would not normalize un-resolved symlinked `root` paths if GND printed `str(root)`).

---

### What I verified

- Read `diff.patch` in full across all 32 files.
- Verified version bump consistency (`0.2.33`) across `devtools/PLUGIN_VERSION`, `plugins/dvtm/.claude-plugin/plugin.json`, and `plugins/dvtp/.claude-plugin/plugin.json`.
- Verified SHA-256 pin agreement across `devtools/plugin_parity.py`, `devtools/ci_local.sh`, `devtools/release_plugins.py`, `tests/fixtures/plugin-parity/cells.json`, `preview-ruling.md`, `trials.md`, `tests/fixtures/gnd-existing-applications/library/README.md`, and `tests/test_gnd_application_adoption.py`.
- Verified `skills/gnd-existing-applications/SKILL.md` matches both `plugins/dvtp/` and `plugins/dvtm/` copies (differing only in the plugin banner), retains `disable-model-invocation: true`, remains general (no badge/loan fixture names), and documents baseline freeze, route selection, recovery before policy change, additive operation evolution, repeat refusal, and rechecks before writes.
- Verified prior-equivalence preservation and legacy-caller replay (`compare_recovery`, `legacy` replay in `adoption_trial` lines 937–941, and sole-changed-case assertion for `current-reserved` at lines 945–946).
- Verified `overdue-reserved` reversed-verdict-order test wiring in `OBSERVE` and `check_policy` (lines 323–324, 859–864) and stale-preview refusal in `test_evolution_preview` (lines 810–821).
- Verified documentation updates across `docs/adopt.html`, `docs/gnd-application.html`, and `docs/index.html` and component-index reread entries in `.devtools/components/COMPONENTS.md`.
- Verified `tests/test_gnd_existing_applications.py` redirects `NOTES` to `.planning/milestones/gnd-application-adoption/notes/phase-2/extension` so historical extension recordings stay intact while replaying updated plugin skills, and `executed.txt` lists 189 executed tests (184 prior + 5 new).

### What I could not check

- The approved plan (`gnd-application-adoption-plan.md`, including exact wording of A3/A4) and all full-file copies after `.devtools/components/COMPONENTS.md`, due to packet truncation.
- Untouched code outside the diff hunks (`tests/test_gnd_application_adoption.py` phase-1 helpers, `tests/test_gnd_existing_applications.py`, `tests/test_gnd_application.py`, `tests/test_plugins.py`, `devtools/build_plugins.py`, `.claude-plugin/marketplace.json`, `skills/gnd-existing-applications/agents/openai.yaml`).
- Actual GND runtime execution, the four retained JSON capture files (`dvtp.json`, `dvtm.json`, `extension/dvtp.json`, `extension/dvtm.json`), SHA-256 recomputation against full file bytes, and the broader delivery pytest suite (all read-only / out of scope for this packet).

VERDICT: CHANGES_REQUESTED
