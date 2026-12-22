All 33 SHA-256 values in the brief match and `HEAD` is `bebde99779a1`. The six close-r1 repairs hold by reading, but the F4 repair turned one refusal into an admission, so I am requesting changes on that one item. I ran no tests, gates, probes or project code; every finding below is traced by reading only.

## 1. Findings

**F1. An untagged alternative in a consumed tagged `oneOf` is dropped, so a schema that refuses the sent payload is reported as checked.** (O1, O3)
- **Criterion:** spec §6.2, "Reject dangling, ambiguous or unsupported constraints on consumed paths" and "Check outbound shapes admit the actual payload" (`phase-1-spec.md:162-163`, `:173`). This is the same criterion as close-r1 F1 and F2.
- **Location:** `skills/coders/scripts/usage_controller.py:465`. The tag filter keeps only alternatives whose `properties.type` lists the tag, and `:484` then checks only the survivor. The dropped alternatives are never examined for overlap.
- **Reproduction:** in the `controls.md` harness, append an alternative to `definitions.UserInput.oneOf` in both `ClientRequest.json` and `v2/TurnStartParams.json`:
  - (a) `{"type":"object","properties":{"text":{"type":"string"}},"required":["text"]}`
  - (b) `{"type":"object","properties":{"type":{"type":"string"},"text":{"type":"string"}}}`
  
  Expected exit 1. Predicted exit 0, "protocol checked", in both plugins and through `drive`. The item sent at `:1139`, `{"type":"text","text":…}`, then matches two alternatives, which Draft 7 `oneOf` refuses.
- **Extent:** the same holds for `DynamicToolSpec` (sent at `:1078`) and `DynamicToolCallOutputContentItem` (tool result at `:1128`).
- **Effect:** `inspect` exits 0 and `drive` reserves and launches. For the tool result the mismatch would surface only after `replace_file` has written the approved file (`:1127`), which is the consequence close-r1 F2 described.
- **Caused by a repair:** partly.
  - (a) Yes. At acd57873 the lookup `v["properties"]["type"]` raised `KeyError`, giving "Invalid Codex schema export." and exit 1. The F4 repair replaced it with `properties(v).get("type", {})`, which admits.
  - (b) No. It is admitted at both revisions.
- **Coverage:** none of the 18 `test_inspect_codex_protocol_close` cases (`tests/test_usage_controller.py:1497-1535`) or the r2 controls varies an alternative. The string branch (`:476-482`) and the dispatch root (`methods`, `:341-355`) already refuse untagged alternatives; only this branch does not.

**F2. Guidance still says the runtime PATH must be "outside the checkout".** Hardening, caused by the F5 repair.
- **Location:** `skills/coders/SKILL.md:144`, unchanged in 4e982f8d, against `usage_controller.py:198-211`.
- **Effect:** the controller now also drops entries under any registered worktree and `node` links into one. A user whose Node lives in a sibling worktree gets "Check the Codex executable and its runtime." with no guidance naming the cause.

**F3. The `codex_protocol` model challenge has no admitted baseline.** Completeness, not caused by a repair.
- **Location:** `evidence/close/r2/observations.json`, `model_challenges[0]`; the same in `evidence/phase-1/challenges.json`.
- **Effect:** baseline and negative are both `test_inspect_codex_protocol[P10-dvtp]`, while the other two challenges pair a positive case with a refusal. This weakens the evidence only; behaviour is unaffected.

## 2. Checked and found true

- **F1 repair:** `check_envelope` (`:532-541`) restricts the dispatch root to a fixed key set and refuses root constraints on `id`, `method` or `params`. It runs for every consumed method and for `initialized`. Root `maxProperties` and `required` are refused before any ledger.
- **F2 repair:** any union with a non-true `additionalProperties` sibling is refused (`:432-436`), covering the tool result and `InitializeParams.capabilities`.
- **F3 repair:** r2 `verification.json` carries the four earlier mismatches and eight current rows, each with exit equal to expected. The committed test covers both plugins and `drive`.
- **F4 repair:** missing `properties` raises `Incompatible`, giving P10 or P13; malformed JSON still gives P9.
- **F5 repair:** registered worktrees and `node` links into them are excluded; temporary-home cleanup survives the new Git failure path.
- **F6 repair:** `PLUGIN_VERSION` and both `plugin.json` are 0.2.112 against 0.2.111 on b5a90938. The merge differs from both parents only in 13 generated or pin files.
- **Pins:**
  - `ci_local.sh`, `plugin_parity.py` and `release_plugins.py` pins equal the file hashes.
  - `scope.json` binds the ruling hash.
  - The `cells.json` skill hashes equal both plugin copies.
  - I recomputed the canonical content hashes of both fixtures; they equal the test pins, and the `tree_sha256` values equal the recorded export digests.
- **Evidence binding:**
  - 4e982f8d to bebde997 changes only four `.planning` files.
  - Test totals agree with the parametrization (243 + 20 = 263, 52 + 18 = 70, 21 repair cases), and 20 commits were in range at 4e982f8d.
  - The ledger artifact digests equal the 2419a866 bytes.
  - Records 001 and 002 have one commit each.
  - The four real inspections ran against controller `e2c8de1a…` with the same executable digests as r1.
- **Qualification, drift and usage:**
  - The probe precedes the ledger.
  - The route fingerprint gates implementation.
  - The native header is verified before events, at each write and at completion.
  - Drift is order-independent, bounded and distinct from `Compatibility` in `advance`.
  - `usage_capture.py` and `usage_accounting.py` are unchanged from the base.

## 3. Not checked

- No test, gate or CLI was run, so every recorded exit is unverified by me, and F1 is not executed.
- I did not inspect beast-3, the full exports, the real binaries or the uncommitted `r2extra` scripts.
- I cannot verify the owner rulings (repairs, scope `fad2bb63…`, capture exception) beyond the quoted notes.
- I used no network, so I do not know whether 0.2.111 is tagged (there is no local `plugins-v0.2.111`) or the state of the macOS PR checks.
- I did not reread the docs HTML or the GND model artifacts.

**Remaining risks, not findings:**
- There is no live turn on 0.179.0, and the development capture exception stands.
- Executable identity covers the resolved launcher file only. By inference from the plan's Node note, the 0.179.0 native payload and Node are bound only through version agreement.
- An unregistered clone on PATH is indistinguishable from a Git-managed package prefix.
- `git` itself is resolved from the unfiltered PATH, as it was before the repairs.

VERDICT: CHANGES_REQUESTED
