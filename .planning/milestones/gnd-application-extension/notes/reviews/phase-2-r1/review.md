### Packet and Diff Completeness

- `.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1/diff.patch` is complete in the packet across all 40 changed files, from `.devtools/components/COMPONENTS.md` through `tests/test_sync.py`.
- The subsequent whole-file copies in the packet are truncated inside `.devtools/components/COMPONENTS.md` (`<truncated 5760749 bytes>`), so the approved plan (`gnd-application-extension-plan.md`), `.claude-plugin/marketplace.json`, and the full unedited portions of `devtools/build_plugins.py`, `devtools/plugin_parity.py`, and `tests/test_gnd_existing_applications.py` (lines 1–517 outside the diff hunks) are missing from the packet.

---

### Findings

**F1.** `tests/fixtures/gnd-existing-applications/extension/checkout.py:20-41` and `tests/test_gnd_existing_applications.py:624-651, 673` — **E4 check-out caller conflates unavailable/invalid inputs with `denied` (exit `1`), re-parses the population with list-sensitive equality, and omits unavailable-input coverage.**
- **Contract violated:** `checkout_contract()` (`tests/test_gnd_existing_applications.py:673`) declares `exits: [{code: 0, meaning: accepted}, {code: 1, meaning: denied}, {code: 2, meaning: unavailable}]`. `skills/gnd-existing-applications/SKILL.md:35, 52-57` requires distinguishing false/denied from unavailable or invalid inputs, exercising acceptance, each denial, and unavailable inputs on new public calls, and withholding effects on every failure.
- **Concrete reproductions:**
  1. Run `python -m service.checkout --native nonexistent.json --person Ada`. `checkout.py:21` (`args.native.read_bytes()`) has no exception handling and raises `FileNotFoundError`, causing Python to exit with code **`1`** (`denied`) and a traceback on stderr instead of exit code **`2`** (`unavailable`).
  2. Run `python -m service.checkout --native corrupt.json --person Ada` (e.g., content `{`). `checkout.py:22` (`load_population_bytes(...)`) raises an unhandled exception and exits **`1`** (`denied`) instead of **`2`** (`unavailable`). The same happens if `load_model(MODEL)` (`checkout.py:20`) or `api.transition(...)` (`checkout.py:27`) raises.
  3. Even on the post-condition guardrail (`checkout.py:37-41`), if `api.transition` returned an erroneous `accepted` report when `row` was absent from `expected["entry"]` (the exact class of bug lines 37–41 aim to reject with exit `2`), `expected["entry"].remove(row)` (`checkout.py:38`) raises `ValueError` and exits **`1`** (`denied`) instead of **`2`** (`unavailable`).
  4. **Standing check (code fitted to fixtures):** `checkout.py:22` already parses the population via `load_population_bytes`, yet `checkout.py:37-40` re-parses raw bytes with `json.loads(source)["facts"]`, removes a single list element with `expected["entry"].remove(row)`, and uses Python list equality (`actual != expected`). That matches the pre-sorted JSON fixture in `checkout_cases()`, but fails with exit `2` (or exit `1` on `JSONDecodeError`) on legal population inputs whose fact order differs from `computed_post["facts"]`, contains duplicate rows deduplicated by GND, omits an empty fact type key emitted by GND, or uses non-JSON population syntax accepted by `load_population_bytes` (runtime confirmation of GND's serializer behavior could not be executed read-only).
  5. `checkout_cases()` (`tests/test_gnd_existing_applications.py:624-651`) only exercises `present` (0) and `absent` (1), so the missing unavailable-input handling was never caught.

**F2.** `tests/test_gnd_existing_applications.py:705-710` — **`model_change()` hardcodes mode `0o644` for `checkout.py` after `shutil.copy2`, breaking on `umask 0002` checkouts.**
- **Concrete reproduction:** Check out the repository under `umask 0002` (standard on many Linux environments), where regular Git-tracked files are created with mode `0o664`. In `model_change()`, `outputs` and `CONTRACT` preserve `baseline[key][0]` (`0o100664`), while line 706 runs `shutil.copy2(caller, candidate / CALLER)` (copying `0o100664`), line 708 hardcodes `changes[CALLER] = (stat.S_IFREG | 0o644, digest(caller))` (`0o100644`), and line 710 asserts `snapshot(candidate) == expected`.
- **Actual vs expected:** Fails `assert snapshot(candidate) == expected` (`0o100664 != 0o100644`) even in ordinary non-replay `pytest` runs. Normalize the copied file mode explicitly (e.g., `chmod(0o644)`) or derive the expected mode consistently with `baseline`.

**F3.** `.planning/milestones/gnd-application-extension/notes/phase-2/trials.md:5` — **Phase evidence record misclassifies an authored extension file as a generated file.**
- Line 5 states: `Check-out changed the model, caller and four generated files.`
- In `tests/test_gnd_existing_applications.py:656-660, 691-692, 700-708`, `model_change()` actually changes: 1 model (`app/model.orm.yaml`), **3** generated/manifest files (`app/service/.gnd-codegen.json`, `app/service/artifacts/model.verbalization.txt`, `app/service/artifacts/model.artifacts.json`), and **2** authored files (`app/service/checkout.py` and `app/service/architecture.contract.yaml`, where line 692 explicitly asserts `architecture.contract.yaml` has `ownership == "extension"`).
- Because preserving ownership boundaries between generated (`derived`) and authored (`extension`) files is a core requirement of this milestone, the phase record should accurately report the 3 generated files and 2 authored extension files (`checkout.py` and `architecture.contract.yaml`).

---

### Standing Check: Matchers and Structured-Text Operations Checked

1. `tests/fixtures/gnd-existing-applications/extension/checkout.py:37-40` (`json.loads(source)["facts"]`, `.remove(row)`, `actual != expected`) — **Reported in F1.** Re-parses structured input already loaded by `load_population_bytes` on line 22; breaks on missing entry (`ValueError` -> exit `1`) and is fitted to pre-sorted, deduplicated JSON fixtures.
2. `tests/test_gnd_existing_applications.py:741` (`"disable-model-invocation: true" in instructions.split("---")[1]`) — **Style / redundant guard (mitigated by SHA-256 pin).** Tested mentally with a legal frontmatter containing `# disable-model-invocation: true` or `description: "note: disable-model-invocation: true"` (without setting the key): the check passes when it should fail; a `---` inside a quoted frontmatter value also splits prematurely. Mitigated here because line 738 pins the exact file SHA-256 against `cells.json` and `devtools/build_plugins.py:union_controls` validates the same file with `skill_parts()`.
3. `tests/test_gnd_existing_applications.py:742` (`"allow_implicit_invocation: false" in (skill / "agents/openai.yaml").read_text()`) — **Style / redundant guard (mitigated by SHA-256 pin).** Tested mentally with `# allow_implicit_invocation: false\npolicy:\n  allow_implicit_invocation: true\n`: the substring check passes when it should fail. Mitigated by line 738's SHA-256 pin and `devtools/build_plugins.py:implicit_invocation()`.
4. `tests/test_gnd_existing_applications.py:530` (`(TRIAL / "app" / MODEL).read_text() + "  - " + json.dumps(operation) + "\n"`) — **Style / fixture-scoped.** Tested mentally with a legal YAML model where `operations:` is not the final top-level key or uses 4-space indentation: produces broken YAML. Scoped to a single SHA-256-pinned baseline fixture (`BEFORE`).
5. `tests/test_gnd_existing_applications.py:664-674` (`old.replace("modules:\n", ...).replace("entry_points:\n", ...)`) — **Style / fixture-scoped.** Tested mentally with `modules: # comment\n` or a nested `modules:` key: misfires. Scoped to the pinned `TRIAL / CONTRACT` fixture.
6. `tests/test_gnd_existing_applications.py:597-598` (`json.JSONDecoder().raw_decode(applied["stdout"])`) — **Style.** Uses the real JSON decoder (not string splitting); would fail only if `applied["stdout"]` had leading whitespace before the first JSON object.
7. `devtools/build_plugins.py:610-623` (`union_controls`) — **Verified sound.** Uses `skill_parts()` and `implicit_invocation()` rather than ad-hoc regex/splits, and triggers on any path under `skills/{entry}/`. (Whether `description: "   "` is rejected depends on `skill_parts()`, which was truncated.)
8. `devtools/ci_local.sh:50`, `devtools/release_plugins.py:220`, `tests/test_plugin_parity.py:35` (`196 paths, 56 executable pairs, 0 skipped, sha256=[0-9a-f]{64}`) — **Verified sound.** Matches a fixed flat summary contract with a 64-hex digest.
9. `tests/test_gnd_existing_applications.py:269` (`list(root.rglob("*.orm.yaml")) != [root / "app" / MODEL]`) — **Verified.** Catches missing and conflicting `.orm.yaml` models while `snapshot(root)` catches in-place modifications and links.

---

### What Was Verified

- **E4 preview, apply, and positive/denial effect (`tests/test_gnd_existing_applications.py:523-651, 687-722`, `check_out.json`, `preview-ruling.md`):**
  - `check_out.json` defines `check_out` with parameter `person`, precondition `requires_entry` requiring `entry(person=$person)`, and effect retracting only `entry(person=$person)`.
  - `review_checkout()` verifies the `BEFORE` digest, exact proposal, `AFTER` digest, `affected_references == ["operations[check_out]"]`, `validation`, `policy == "additive"`, `not breaking`, `not policy_issues`, exact 4-entry `blast_radius`, and full `PREVIEW` SHA-256 binding.
  - `BEFORE`, `AFTER`, and `PREVIEW` digests match `preview-ruling.md`.
  - `stale_checkout()` tests drift in `model.orm.yaml`, `proposal.json`, and `preview.json` with zero `gnd evolve apply` calls and unchanged workspace.
  - `checkout_cases()` verifies `present` (Ada removed, Eve preserved, exit `0`, exact stdout JSON) and `absent` (empty stdout, exit `1`, failed `requires_entry` and `retract-target` verdicts), while `check_application()` re-runs `gnd validate`, conformance (`declared.entry_points == 2`, `checkout.py` scanned), and all existing badge cases.
- **Preservation and refusals:**
  - `stage_candidate()` adds missing/conflicting model refusal (`ValueError("model")`), and `installed_trial()` exercises `ownership`, `link`, `missing`, `conflicting`, and `stale` refusals with zero writer calls and preserved tree snapshots, plus `arrays` regression and `U1` incomplete controls.
  - `gnd-application/SKILL.md` is unmodified in `diff.patch`, and `new_app_guard()` verifies the hidden-file guard prose and `.keep` refusal.
- **Delivery of both explicit-only policies:**
  - `skills/gnd-existing-applications/SKILL.md` sets `disable-model-invocation: true` with no `allowed-tools` grant and stays general (no badge/loan fixture terms).
  - `skills/gnd-existing-applications/agents/openai.yaml` sets `policy:\n  allow_implicit_invocation: false`.
  - Both files are mirrored into `plugins/dvtm` and `plugins/dvtp` (with only the expected plugin banner differing in `SKILL.md`), registered in `devtools/build_plugins.py` (`SKILLS`, `shipped`, `union_controls`), `devtools/plugin_inventory.json`, and both sync examples (`examples/milestone-project.devtools.toml`, `examples/phase-project.devtools.toml`), and checked by `tests/test_plugins.py:test_paired_explicit_permissions` and `tests/test_sync.py`.
- **Independent case coverage, pins, and docs:**
  - `tests/fixtures/plugin-parity/cells.json` adds feature `existing-applications` (`mode: "both"`) covering both `SKILL.md` and `agents/openai.yaml` with `dvtp`/`dvtm` document digests.
  - `devtools/plugin_parity.py`, `devtools/ci_local.sh`, and `devtools/release_plugins.py` agree on the updated `cells.json` SHA-256 (`bd7f72e6...`), `plugin_parity.py` SHA-256 (`234f0155...`), and `196 paths, 56 executable pairs`.
  - `tests/test_plugin_parity.py` updates counts (`196` paths, `23` features, `139` documents) and adds negative tampering cases for both new files.
  - `docs/adopt.html`, `docs/gnd-application.html`, and `docs/index.html` consistently update the skill count (`19` -> `20`) and document explicit invocation for both clients.
  - `test_installed_extension()` verifies missing-file and 7 evidence-tampering mutations against `verify_evidence()`.

---

### What Could Not Be Checked

- **Approved plan (`gnd-application-extension-plan.md`)**: truncated from the packet; review was checked against `phase-2-spec.md` and `diff.patch` rather than §§0–10 of the plan directly.
- **Truncated existing source files**: full bodies of `devtools/build_plugins.py` (including `skill_parts()` and `implicit_invocation()`), `devtools/plugin_parity.py`, `tests/test_gnd_existing_applications.py` (lines 1–517, including `observe()`, `snapshot()`, and `stage_candidate()` context), and `.claude-plugin/marketplace.json`.
- **Runtime execution & external artifacts**: read-only review (no tests or GND commands executed); retained external captures `dvtp.json` and `dvtm.json` and the broader delivery test suite were not in the packet and could not be independently recomputed or executed.

VERDICT: CHANGES_REQUESTED
