All 21 SHA-256 values in the brief match, `HEAD` is `2419a8667fde`, and the only untracked paths are `evidence/close/` and `notes/reviews/close-r1/`. I ran no tests, gates, probes or project code; I used only `git`, `shasum`, `jq` and file reads. Every finding is traced by reading unless it cites a recorded result.

## 1. Findings

**F1. The request union root is never checked, so a schema that refuses every request is reported as checked.** Blocking (O1, O3).
- **Criterion:** spec §6.2, "Check outbound shapes admit the actual payload" and "Reject ... unsupported constraints on consumed paths". Record 002 says of this class, "The new controls require refusal before launch."
- **Location:** `skills/coders/scripts/usage_controller.py:335-349` and `:540-544`. `methods()` reads only `doc["oneOf"]`; `check_envelope` (`:514-516`) runs per member. Nothing reads the root keys of `ClientRequest.json`.
- **Reproducer:** `controls.md` variation `request-limit` (`ClientRequest.json` root `maxProperties: 1`). Recorded in `evidence/close/controls.json:11-16` and `:43-48`: expected 1, exit 0, "protocol checked", in both dvtp and dvtm. `Peer.call` (`:916`) always sends three members. By reading, a root `required: ["jsonrpc"]` is admitted the same way.
- **Impact:** `inspect` exits 0, and `drive` passes its probe, persists a reservation and starts a server before `initialize` is refused. That leaves a charged refused row (`:1383-1389`) where the spec promises no reservation.
- **Coverage:** the 7d36e95f test constrains a member, not the union (`tests/test_usage_controller.py:1485-1486`).

**F2. `additionalProperties` beside a union is admitted without being evaluated, so the tool result can be unsendable.** Blocking (O3).
- **Criterion:** same as F1; contract row `item/tool/call`, "Response admits success Boolean and contentItems".
- **Location:** `usage_controller.py:415-417` allows the key; the `anyOf` branch (`:419-441`) and `oneOf` branch (`:442-443`) exclude only `enum, const, type, properties, required, items` as siblings.
- **Reproducer:** `controls.md` variation `tool-result` (root `additionalProperties: false` on `DynamicToolCallResponse.json`). Recorded in `controls.json:19-24` and `:51-56`: expected 1, exit 0, both installations. The independent validator in `controls.md:75-78` refuses the payload built at `:1102`.
- **Impact:** qualification sends no tool result, so the route would qualify. The mismatch would surface only after `replace_file` has written the approved file (`:1101`) and the result is refused: an edit lands on a turn that cannot complete, with a charge.
- **Extent:** by reading, the same sibling is ignored at `UserInput` (turn input), `DynamicToolSpec` (dynamic tools) and `InitializeParams.capabilities`.
- **Coverage:** the 7d36e95f `selector` test constrains a `oneOf` member only (`tests/test_usage_controller.py:1490`).

**F3. The close evidence holds two failed controls with no disposition.** Completeness (O5, close).
- **Location:** `evidence/close/verification.json:4-90`. It lists ten gates at exit 0 and a sweep; neither it nor `observations.json` mentions `controls.json`, where 4 of 8 rows have `exit != expected`.
- **Impact:** a reader of the verification file alone would conclude O1 and O3 are met. No committed test would fail on F1 or F2, and no owner ruling accepts them as residuals.

**F4. A missing structure on a consumed path is reported as an invalid export instead of its real category.** Hardening (O1, "identifies the cause").
- **Location:** `usage_controller.py:491`, `:448`, `:426` raise `KeyError`, which `:297` maps to "Invalid Codex schema export."
- **Reproducer (read only):** delete `properties` from `TurnCompletedNotification` in both documents. The expected message is "Unsupported Codex turn event format."
- **Impact:** still exit 1 and fail-closed, but the user is pointed at a broken export rather than an unsupported event format.

**F5. The F1 repair exposes `node` from any Git-managed PATH prefix outside the current checkout.** Hardening.
- **Location:** `usage_controller.py:196-213`. Only the current directory's checkout is excluded; a linked worktree of the same repository on PATH has a `.git` ancestor, so its `node` is linked into the probe's runtime and executed.
- **Impact:** before f74aa1af such entries were dropped. PATH is caller-trusted under the spec, so this matters only if a model-writable worktree is on PATH. Read only, not reproduced.

**F6. Main already carries 0.2.111.** Release integration, not a defect at the frozen base.
- **Location:** `devtools/PLUGIN_VERSION`; `observations.json:35` and `:42-46`.
- **Evidence:** in this worktree `origin/main` is `b5a90938` (#259), fetched at 17:55:50, before `HEAD` was committed at 18:09 and before the close evidence was written. It bumps 0.2.110 to 0.2.111 and changes 13 files this branch also changes, including the same pin lines in `ci_local.sh`, `plugin_parity.py` and `release_plugins.py`, plus `cells.json`, the component index and `.devtools/reach-evidence.json`.
- **Impact:** "0.2.111 is ready: after the merge, run `release_plugins.py tag` on main" holds only against `80cd27c`. Before a pull request can merge, the branch needs integration, a new bump, recomputed pins, regenerated plugins and index, and the parity, build, index and reach gates rerun. The `origin/main` in the recorded gate commands resolved to `80cd27c` on beast-3 and would not here.

## 2. Checked and found true

- **Delivery:** the three controller copies are identical; both plugin `SKILL.md` bodies match the source except the known settings-path line; both plugins are at 0.2.111; the pins in `ci_local.sh`, `plugin_parity.py` and `release_plugins.py` equal the file hashes.
- **Gates recorded:** all ten `dvt-close` requirement commands appear with exit 0, and parity with exit 0. The case counts agree with the parametrization (32 + 20 = 52, 9, 29, 7, 2).
- **Real inspections:** four results, exit 0, right versions, wording equal to answer-key P1 and P4, two commands each and no server. Export digests equal the fixtures' `tree_sha256`, and the controller digest equals the reviewed bytes.
- **Pagination control:** refused in both installations, consistent with `:474-476` requiring null for outbound optional fields.
- **7d36e95f:** the config, member envelope, id union and selector checks are present and fail-closed. They are incomplete only as F1 and F2 describe.
- **f74aa1af, retry boundary:**
  - A pre-connect refusal moves `requalifies` to `pending_retry` and takes a startup charge (`:1370-1377`).
  - `last_attempt` (`:1286-1289`) skips only those rows, and repeated drift still stops (`:1678-1679`).
  - Retries stay bounded by `len(rows) + 2 <= max_startups` (`:1351`).
  - Pre-reservation refusals leave no row.
  - Only `ConfigurationDrift` triggers a retry; `Compatibility` leaves `advance` as fixed text (`:1770-1771`).
- **f74aa1af, other repairs:** `PermissionError` on the group signal no longer masks the refusal (`:167-170`). External string references are still refused, and no reference opens a path.
- **Authority:** plain `inspect` returns before any executable lookup (`:1791-1793`). The probe gets only `HOME` and `PATH`, closed stdin and a private working directory. `drive` validates and authorizes before the probe (`:1295-1311`), reauthorizes before the reservation (`:1357`) and rechecks identity before connect (`:1366`).
- **Usage:** I found no path to `qualified` or `completed` without all of these:
  - a matching thread version (`:1058`);
  - a verified header before events, at each write and at completion (`:1140`, `:1146`, `:1158`, `:1177`);
  - a matched completed terminal (`:1165-1172`);
  - the proof decision (`:1184-1188`).
  
  `usage_capture.py` and `usage_accounting.py` are unchanged from the base.
- **Sweep:** the 603 and 543 line counts match `git diff --numstat 80cd27ce..2419a866`, and the cited pilot file exists. The capture exception is recorded with the owner's words, and no measured driver claim is made.

## 3. Not checked

- I ran no test, gate, parity run or CLI, so every recorded exit is unverified by me. F1 and F2 rest on the recorded controls plus my reading.
- I did not inspect beast-3, the full exports (only projections are committed) or the real binaries behind the recorded digests.
- The owner rulings are quoted in notes; I cannot verify the conversation.
- The fetch was `--no-tags` and I used no network, so I do not know whether #259's 0.2.111 is tagged. I also did not check the macOS PR checks.
- I did not read the GND model and recovery artifacts or the generated component pages beyond the two changed descriptions. For `.devtools/reach-evidence.json` I checked only its digest and row key.
- F4's reproducer and F5 are untested.

VERDICT: CHANGES_REQUESTED
