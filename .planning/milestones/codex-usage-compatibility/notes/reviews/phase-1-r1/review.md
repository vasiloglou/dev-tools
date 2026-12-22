All 73 SHA-256 values in the brief match, and `diff.patch` is byte-identical to `git diff 80cd27ce 630216e7` (71 files). I ran no tests, gates or product code, so every finding is traced by reading unless it says otherwise.

## 1. Findings

**F1. The probe's PATH rule can remove the Node runtime the 0.179.0 launcher needs** — `skills/coders/scripts/usage_controller.py:186-189`
- **What is wrong:** the rule drops every PATH directory with a `.git` ancestor, not only checkout entries. Spec §6.1 asks for a PATH "including Node where required" that drops "relative, empty and checkout entries".
- **Input:** an Apple Silicon host whose only Node is `/opt/homebrew/bin/node` (the Homebrew prefix is a Git checkout), or a git-clone nvm install, with the 0.179.0 `#!/usr/bin/env node` launcher.
- **Consequence:** `env` exits 127 and line 164 returns P6, `[1, "", "Check the Codex executable and its runtime.\n"]`, where the answer key expects P1. `drive` fails the same way at line 1248 before any reservation, although `connect` still gets the unfiltered PATH (line 1249), so the route can never qualify.
- **Evidence:** on this host `/opt/homebrew/.git` exists and `command -v node` gives `/opt/homebrew/bin/node`. My own restatement of the rule drops 4 of 27 PATH directories, that one included. A kept directory also holds a `node`, so this host would silently run a different Node instead of failing.
- **Coverage:** no test reaches this. The fixture CLI uses an absolute shebang, and `unsafe-path` asserts only absolute, non-checkout entries.
- **Guidance:** `skills/coders/SKILL.md:150` says "check the launcher and Node on PATH", which does not fix it.

**F2. Shape checks match the two projections but refuse equivalent legal exports** — `usage_controller.py:408-422, 428-430, 460-461, 307-318, 216-222`

Each input is the 0.179.0 projection with one change applied to every corresponding reference. Expected result is exit 0 in every case.

| Input | Traced result |
|---|---|
| `TurnStatus` written as `oneOf` of four single-value enums, the form `ExperimentalFeatureStage` already has | Lines 420-421 raise `Incompatible`, not `StatusMismatch`; exit 1, "Unsupported Codex turn event format." |
| The same form for `AskForApproval`, `SandboxMode` or `McpServerStatusDetail` | P13 |
| `ExperimentalFeatureStage` as one flat enum, the form `SandboxMode` has | Line 461 compares `"string"` with `"stage"`; P13 |
| Account `email` declared `{"type":"string"}`, the wording of the §6.2 row | Line 429 requires nullable; P13. Same for a non-null `path`, `nextCursor`, `pluginId`, `toolsError` |
| An unused client method whose tag has two enum values or `"deprecated": true` | `ValueError` at 312-316; P9, against "Unconsumed client methods can grow" |
| Any unused document with a property named `$ref`, or `{"$ref":"#"}` | Line 218; P9 (less plausible) |

All of these fail closed. The consequence is that one upstream doc comment or a tightened field refuses a usable release and tells the user to select another CLI.

**F3. `run_probe` can report the wrong reason on macOS** — `usage_controller.py:158-162`
- **What is wrong:** `killpg` runs unconditionally and only `ProcessLookupError` is handled. `connect` at 889-895 already handles `PermissionError`.
- **Evidence:** a standalone snippet on this Darwin arm64 host gives `PermissionError(1)` for a process group whose only member is an unreaped zombie, and `ProcessLookupError` once reaped.
- **Consequence:** the error replaces the pending `Compatibility` and line 179 turns it into "runtime". P9 becomes P6 when an over-budget child has already exited (152). P8 becomes P6 when the deadline lapses at 155 or only an out-of-group descendant holds the pipe.
- **Test risk:** `test_inspect_codex_protocol_limits[excess]` is a race on the required macOS check.

**F4. A route refusal can consume the drift retry** — `usage_controller.py:1281-1290, 1302-1310, 1611-1612`
- **Input:** a drift refusal is recorded and the next `advance` launches requalification. The symlink is retargeted during the authorize callback (as in the `retarget` fault), then restored.
- **Consequence:** the row is persisted `refused` with `requalifies`. The following `advance` meets drift again and stops with "Repeated configuration drift" or "Insufficient startups", with no requalification turn ever dispatched. §6.4 says a route change cannot consume the retry.
- **Scope:** refused requalification rows consumed the retry before this change. This diff adds identity and deadline refusals to that set.
- **Related:** `time_left` at 1304 reports "Codex protocol check timed out." for a lapsed controller or budget deadline, and that text escapes `advance` at 1703-1704.

**F5. Fixture and test evidence gaps (completeness)**
- **Self-asserted pin:** `test_codex_protocol_exports` compares the fixture's own `tree_sha256` field with a literal. Nothing binds `documents` to that export.
- **Unpinned fixture:** `0.177.4.json` is absent from the reviewed pins (`devtools/ci_local.sh:36-38`, `devtools/release_plugins.py:196-198`), so an edit to it passes them.
- **Projection size:** the projections hold 6 client methods, 2 notifications and 1 client notification. `methods()` over the full unions has no committed test; the four runs in `real-inspection.json` are the only evidence.
- **Mutation loop:** it changes only the standalone document, so for Params and Notification shapes the equality at line 479 satisfies each assertion regardless of the field check. The casebook asks for changes to every corresponding reference.
- **P8:** it is excluded from the installed-copy test (`if i != 8`) and covered only in-process on the source copy.

**F6. Style: decision ownership.** No runtime consequence.
- "Qualify the changed Codex route." has two owners: `unchanged()` consults the model (133), while `runway` raises it from a host comparison (1554-1555).
- The request set, status set and contract table (273-279, 323-350) are host constants. The model gates only the host's summary reading, so no model reversal changes which request, status or field is admitted.
- Literal branches at 391, 405 and 440, the `minimum_observations` name test at 83, and the fixed `/tmp` at 172 are style.

## 2. Checked and found true

- **C1, static inspection only:** plain `inspect` returns before any executable lookup (1724-1726), and `drive` probes again on every launch (1248).
- **C1, usage and identity:** I found no path to `qualified` or `completed` without all of these:
  - a matching thread version (1001);
  - a verified header before any message is processed (1083-1086), again at each write (1087-1089) and at completion (1120);
  - a matched completed terminal with no error (1108-1115);
  - `check_phase` evidence passing the proof decision (1127-1131).
- **C1, retry:** only `ConfigurationDrift` is caught at 1604; `Compatibility` passes through to 1703.
- **Refusal order and effects:** P12, then P10/P11, then P13 follows `facts` order (517). Refusals before reservation leave no row; the post-reservation refusal is recorded.
- **Exports and release inputs:** the three controller copies are identical, and both plugin `SKILL.md` files carry the same changed lines. `DECISIONS` equals `codex-protocol/bindings.txt`. The three pins agree with the file hashes, and both plugins are at 0.2.111.
- **Structured inputs:** each schema file is parsed once and nothing reparses rendered output.
- **Matchers tried:**
  - banner regex at 193: `codex-cli 0.179.0` with and without LF, CRLF, two spaces, `0.180.0-alpha.1`;
  - JSON Pointer split at 299-303: `~01`, `~1`, a percent-encoded name;
  - `$ref` prefix check at 218;
  - method tag at 312, with `const` and `enum`.

## 3. Not checked

- No test, gate, parity run, GND command or real CLI was run, so every "exited 0" in the notes is unverified by me.
- I did not inspect beast-3, the full exports (only projections are committed) or the macOS PR checks.
- Driver capture is under the owner's exception.
- I did not read the generated component pages or the three upstream merges line by line.

VERDICT: CHANGES_REQUESTED
