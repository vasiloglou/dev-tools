# Review: phase-4-r1

All 57 SHA-256 values in the brief match the files on disk, and `git diff fd3d3b50..2cfccc7f` hashes to the brief's `diff.patch`. The session was read-only: probes ran the helper in memory or over stdin, and no file was written.

## 1. Findings

**F1. Event identity is four fields where the plan and ruling D2 say three.** `skills/dependency-exposure/scripts/partition_forecast.py:19`, `:137-141`, `:232`, `:291-294`.

Plan §4 gives event credit when two distinct calls "identify the same documented repair by interface, affected role and failure mechanism". Spec D2 binds an "exact triplet match", and the frozen fixture README says "the last three fields match events exactly". The scorer also requires the pair to be equal. This is deliberate: `references/forecast.md:156-157` documents it and `tests/test_partition_forecast.py:298-301` asserts it. It rests on one ambiguous spec sentence ("Include the first roster pair for pair risks where applicable"). Two consequences, both reproduced on the A/B/C roster:

- **Under-credit.** Call 1 states `pair=[A,B], api.py, reader, bad_type`; call 2 states the same three fields with `pair=null`; the event is registered with `[A,B]`. Result: `verified_statements` 1 of 2 and `forecast_events` 0. The plan's rule gives 2 verified and 1 event. This pushes the model arm toward "drop".
- **Double count.** The duplicate-event check uses the four-field key, so one triplet can be registered once with `[A,B]` and once with `null`, given two evidence digests. With calls 1 and 2 each naming both forms: `forecast_events` 2 and `incremental_events` 2. One repair in one wave then meets the "two incremental voted events" cutoff alone, against "count a distinct event once per wave".

Either key on the triplet and refuse two events sharing one, or have the owner rule that the pair is part of identity and still refuse a repeated triplet within a wave. The committed synthetic results are unaffected.

**F2. Repeat detection keys on the operator-typed alias, not the bound identity.** `partition_forecast.py:349-352`.

- **Reproduction.** Take a ten-wave sample and replace wave 10 with wave 1's identical `binding` and `input_id`, under `project="sample-b"` and `attempt="run-1b"`.
- **Returned.** `status: measured`, no `issues`, `incremental_events` 3, `model: consider`.
- **Expected.** `inconclusive` with `repeat`, which is what the same input returns when the alias is unchanged.

A typo or case change in the alias lets a restart count as a new wave, and its voted event is counted twice. The code follows spec §6.1 literally ("project, phase and wave"), but the helper already holds the pinned repository digest, phase, wave and `input_id`, which are identical here. Related, at `:91`: phase `"1"` and `"01"` are both accepted and treated as different waves, although the preview only emits the normalised form.

**F3. The only promoting path has no test (completeness).** `partition_forecast.py:371-372`; `tests/test_partition_forecast.py:365` exercises `source="live"` only as a mismatch refusal. I ran a qualifying ten-wave live sample and it returns `seek_owner_review` correctly. A mutation that made live never promote, or promote on `revise`, would pass every test and the parity probe. Spec E4b asks for both outcomes of each decision rule.

**F4. The packaging control matches a substring, not a link (style-level hardening).** `devtools/build_plugins.py:606-609`.

- **Reproduction.** In memory, replace `[shadow experiment](references/forecast.md)` in the packaged SKILL.md with `shadow experiment <!-- references/forecast.md -->`.
- **Returned.** `union_controls` reports no error for dvtp or dvtm.
- **Expected.** "incomplete forecast helper or instructions".

The reference-side check did catch a renamed script.

**F5. Style: free text refuses line breaks and tabs.** `partition_forecast.py:59-61`. `seal` refuses a `reason` of `"Line one.\nLine two."` with exit 2. This matches the documented grammar ("printable text"), so it is not fitted to fixtures. The cost is that a live reply with a two-line reason cannot be sealed as `ok`, and under "never retry" the wave becomes incomplete, even though `reason` never enters scoring.

**F6. Style: nulls are inconsistent on a failed call.** `partition_forecast.py:326-327`. `incremental_events` and `forecast_events` stay numeric when a call failed (2 and 2 in my probe), while partial rules or repairs give null. The `decision` command is unaffected because it stops on `incomplete`.

## 2. Checked and found true

- **Gates run.**
  - G3 `build_plugins.py --check` exited 0.
  - G4 `components_index.py --check --strict` exited 0.
  - G9 without its one `tmp_path` test: 10 passed, 1 deselected.
- **Public example.** `forecast.py` exited 0 and its output is byte-identical to the `data-capture="forecast"` block in `docs/dependency-exposure.html`.
- **Preview compatibility.** The helper's digest equals `dedup_bytes` in `phase_tool.py:1188`. The binding fields equal what `cmd_wave_exposure` emits at `:3541-3544`. Every `wave-start` integration branch name (`dedup/NN/wave-W-<hex>-<hex>[-r<hex>]`) passes the attempt rule.
- **Robustness.** 16,340 type mutations across all four commands, raw and re-pinned: 15,185 refused, 1,155 accepted, 0 uncaught exceptions. The 1,155 acceptances were counted, not reviewed case by case. Empty stdin, an array, NaN, duplicate keys, 100,000-deep nesting, a 5,000-digit integer and invalid UTF-8 all exit 2 with a fixed diagnostic and empty stdout.
- **No side effects or leaks.** An in-process audit hook saw no file, socket, process or `os.` event in any command. Score output carries no reason, partition or interface text.
- **Scoring behaviour, by probe.**
  - Missing roles add no pair.
  - A solo wave gives possible 0 with null precision and recall, and can still earn a voted event.
  - A half-null witness and `unknown` rules coverage are refused.
  - A track tip equal to the base is refused.
  - A failed slot gives null pairs and an incomplete attempt.
  - Unmatched statements under partial repairs are `unknown`.
  - A synthetic qualifying sample stays `unproven`.
  - Eleven waves give `sample_size`.
  - A breach gives `stop`.
- **Cutoffs, by reading the tests.** They sit exactly on the boundaries: 30 of 60 flagged, 2 incremental events, 4 of 12 verified.
- **Distribution, by reading.**
  - The three copies of the helper and of `forecast.md` are identical.
  - Counts agree across `ci_local.sh`, `release_plugins.py`, `plugin_parity.py`, `cells.json` and the tests (180 paths, 43 probes, 179 shared, 136 documents, 34 observations).
  - The `plugin_parity.py` and `cells.json` pins equal the files' hashes.
  - The version went from 0.2.16 to 0.2.17.
  - The `forecast.md` anchor into SKILL.md exists.
- **Matchers tried (standing check).**

| Matcher | Inputs tried | Result |
|---|---|---|
| `path()` | spaces, `ü`, `**/*.py`, `[id]`, `C++`, `Q&A`, `..b`, `.gitignore`, `.github` | accepted |
| `path()` | `//`, `./`, `.GIT`, `:`, tab, trailing space | refused |
| `path()` | `~/.ssh/id_rsa`, `.env`, `key.pem` | accepted as names; the documented allowlist limit |
| `identifier` | `01-01`, `02.1-03`, `12.5.5.1`, `plan_a` | accepted |
| `identifier` | space, newline | refused |
| attempt | real `dedup/...` names | accepted |
| attempt | `@`, `+`, `#`, `é`, `..`, `-x` | refused; same grammar as the phase 3 manifest |
| `hex_id` | 40 and 64 lowercase | accepted |
| `hex_id` | uppercase, 39 plus newline, 41, full-width digits | refused |
| `text()` | smart quotes, CJK, 5,000 characters | accepted |
| `text()` | newline, tab, trailing space | refused (F5) |
| `union_controls` substrings | link moved into a comment; script renamed in the reference | first missed (F4), second caught |

No matcher fitted to its fixtures was found.

## 3. Not checked

- **G1, G2, G5, G6, G7, G8 and `test_forecast_packet_and_seal_offline`** were not run: they build temporary directories, disposable repositories or installed plugin trees, which this read-only session excluded. I read `test_forecast_projection`, `test_preview_delivery` and the parity probe but did not execute them; the standalone-copy part of the deselected test was covered only by the in-process audit from the source path.
- **M1** (Chrome keyboard and layout at 375 and 1280 px) was not done.
- **Live-sample edges.** A live sample that qualifies on the model rule but not the rules rule was read, not run.
- **Non-UTF-8 locale.** Digest stability when raw non-ASCII JSON is piped under such a locale was not tested; it would fail closed.
- **Manual controls.** Custody of pins, blinding, the truth of the `first_attempt`, `source` and track labels, and consent are outside what the helper can verify, as `forecast.md:46-49` states.

VERDICT: CHANGES_REQUESTED
