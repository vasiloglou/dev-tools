### Receipt Confirmation
Confirmed complete receipt of the supplied packet. Exact end marker in `.planning/milestones/gnd-first-mvp-first/notes/phase-5/results.md`:
`End of phase 5 evidence. Coverage marker GND5-19-197-56.`

---

### Findings
No concrete defects found against `.planning/milestones/gnd-first-mvp-first/notes/phase-5-spec.md`.

#### Stated Limits Distinguished from Defects
1. **Fixture-specific rollback inverse (`tests/test_gnd_application_adoption.py:1379-1386`)**: `restore_renewal` hardcodes restoration of `ADAPTER` (`src/renewal.py`) and deletion of `renewal_gnd/`. This matches the explicitly stated limit of the disposable worked example (`# This inverse is specific to the two approved fixture paths.`, spec §6.4 "No general deletion tool", and `results.md` "No claim of ... a general rollback tool") rather than an undisclosed workaround, and it is guarded by full before/after inventory assertions (`applied_inventory`, `original_inventory`) and `allowed_changes`.
2. **Offline sync resolver source and workflow scope (`tests/test_gnd_application_adoption.py:1250-1251, 1319, 1403-1406`)**: In `delivery == "sync"`, `workflows` is limited to `("phase",)` and `workflow-routing/scripts/setup.py` is invoked from the standalone source copy `release` rather than from the synced harness copy in `root`. This is explicitly disclosed in both the code comment and `results.md`, while the delivered `phase_tool.py`, roadmap guidance (`references/plan.md`), and `gnd-existing-applications` skill (`SKILL.md`, `agents/openai.yaml`) are all read from each synced harness directory and verified against `.devtools-receipt.json`.

---

### What Was Verified (Packet Evidence)
- **Route and input binding (`tests/test_gnd_application_adoption.py:217-220, 1126-1134, 1265-1297, 1309-1376, 1425-1466`)**:
  - `renewal_plan` checks `pristine(snapshot(target))`, binds `target` (`library`), committed Git `revision`, frozen file-pair `sha256`, CLI command, retained baseline output (`renewed L7\n`), and a live omission proof (unlinking `src/renewal.py` on a copy produces exit 1 and `No module named 'renewal'`).
  - `renewal_route` validates `check --prerequisites` digest parity, checks `route == dict(RENEWAL_SCOPE, skill="gnd-existing-applications", input=plan["input"])`, and passes `routed_target` into `adoption_trial`.
  - `adoption_trial` copies `target` to `original` and `recover_library` now copies `original` (`shutil.copytree(original, original.parent / "recovery")`) rather than regenerating `host(...)`, ensuring recovery and application actually consume the routed tree.
- **Explicit permission boundary & read-only checks (`tests/test_gnd_application_adoption.py:1300-1306, 1318-1358, 1435-1445`)**:
  - `adoption --preview incremental` starts in Legacy (`mode="legacy"`, `source="default"`, `"route" not in preview`) and proposes creating `.devtools/gnd-adoption.json`.
  - After committing Incremental, plain `adoption` returns `mode="incremental"` with `"route" not in status` (setting Incremental grants no application permission).
  - Omitting `--permit` fails with exit 2 (`USAGE`), wrong action `--permit extend` fails with exit 1 (`BAD_ADOPTION`, `"permission must match"`), and mutating `evidence/renewal.json` fails with exit 1 (`BAD_ADOPTION`, `"changed premise asset"`).
  - Every `resolver` and `phase_tool.py` invocation asserts `extension.snapshot(root) == before` (zero application/repo writes).
- **Installed and offline delivery (`tests/test_gnd_application_adoption.py:1227-1262, 1309-1376, 1403-1454`)**:
  - Parametrized over both plugins (`dvtp`, `dvtm`) and `sync`.
  - Both plugin copies test `phase` and `milestone` across `claude` and `codex`, asserting plugin-specific `SKILL.md` markers and verifying `disable-model-invocation: true`, `allow_implicit_invocation: false`, and required permission/equivalence/rollback guidance.
  - Offline `sync` applies real `devtools/sync.py apply --as-is`, consumes `phase_tool.py`, `references/plan.md`, and `gnd-existing-applications` from `.claude/skills` and `.agents/skills`, verifies byte-identical `SKILL.md` across both harnesses, and checks `.devtools-receipt.json` origins and SHA-256 digests.
  - Negative control removes `ROLLBACK_INSTRUCTION` from the delivered `SKILL.md` copy, asserts `renewal_instructions` fails, and restores the file (`delivered_inventory` unchanged at end).
- **Order of recovery, evolution, and model ownership (`tests/test_gnd_application_adoption.py:1132-1155, 1459-1466`; `tests/fixtures/gnd-existing-applications/library/README.md:29-52`)**:
  - `adoption_trial` runs `baseline(original)` and `recover_library` before evolution, asserts only `current-reserved` changes after policy evolution, and checks single-write `adopt`, `extension applies` on `repeat`, and zero writes on `collision` and `regression`.
  - Fixture README binds the replay command to both `gnd_first_adoption` and the existing `test_policy_model_owns_decision` controls (changed precondition, missing model, checker failure).
- **Separate rollback and drift/residue controls (`tests/test_gnd_application_adoption.py:1379-1386, 1468-1492`)**:
  - Prospective setting rollback deletes and commits removal of `.devtools/gnd-adoption.json`, confirms `adoption` returns `mode="legacy", source="default"` with no route, and confirms the applied library still matches `applied_inventory`.
  - Application rollback rejects drift from an empty hidden directory (`renewal_gnd/.local`) without mutating the tree, rejects an incomplete inverse (patched `shutil.rmtree` leaving `renewal_gnd/`), restores cleanly to `original_inventory`, and replays `baseline(target) == trial["recovery"]["baseline"]`.
- **Scope, guidance, pins, and evidence (`authored.patch`, `generated.sha256`, `project-evidence.patch`)**:
  - `skills/gnd-existing-applications/SKILL.md:101-112` adds general rollback guidance with no library-specific paths or terms.
  - `docs/gnd-application.html:79-85` and `tests/fixtures/gnd-existing-applications/library/README.md:29-54` document the full flow and rollback while preserving historical captures separately and adding no simulated captures.
  - `devtools/PLUGIN_VERSION:1` bumps `0.2.49` -> `0.2.50`; digests across `devtools/ci_local.sh:43-44`, `devtools/plugin_parity.py:94`, `devtools/release_plugins.py:196-197`, `tests/fixtures/plugin-parity/cells.json:451-452`, and `generated.sha256` are mutually consistent.
  - `project-evidence.patch` updates three `COMPONENTS.md` reread notes and adds 31 branch-cumulative `reach-evidence.json` dispositions that explicitly note build replay does not prove execution of those arms.

---

### Coverage and Limits (What Could Not Be Checked)
- **No commands were run**: All runtime outcomes (`3 passed`, prior 6+10 controls, parity, build, release status, and replay) are taken solely from `.planning/milestones/gnd-first-mvp-first/notes/phase-5/results.md` as reported evidence.
- **Unchanged code outside the diff**: Could not inspect the omitted body of `adoption_trial` (lines 1135-1150, 1156-1216), `recovery()`, `baseline()`, `allowed_changes()`, `pristine()`, `test_policy_model_owns_decision`, `extension.snapshot()` (to directly verify mode/type/symlink handling beyond the empty hidden directory test), or product scripts (`phase_tool.py`, `setup.py`, `sync.py`).
- **Digest recomputation & rendered plugin files**: Could not independently recompute SHA-256 hashes of `devtools/plugin_parity.py`, `tests/fixtures/plugin-parity/cells.json`, or the four rendered plugin files listed in `generated.sha256` because full file bodies are not in the packet.
- **Referenced planning documents**: Could not inspect external referenced files such as `phase-5/corpus.md`, `phase-5/entry.md`, or `phase-5-gate.md`.

VERDICT: APPROVE
