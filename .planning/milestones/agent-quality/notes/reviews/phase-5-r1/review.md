# Review phase-5-r1: the diff from a30a23d to 32f610d, plus `phase-5-prove.md`

The code meets P5.2, P5.4 and P5.5. P5.1 holds with no configuration, but two configured inputs now behave differently (F4). The changes I'm asking for are mainly in the prove record (F1, F2, F5), plus two decisions (F3, F4). I'm requesting changes because the brief's question includes "document the proven command lines and their limits", and the record doesn't yet do that.

All 23 SHA-256 values in the brief match the files I read.

## 1. Findings

**F1 (completeness): the Gemini prove run didn't use the Gemini command that `implement.md` ships.**
- **Where:** `phase-5-prove.md:21`, against `skills/phase/process-phase/references/implement.md:106`.
- **What's wrong:** the supervisor script (`/private/tmp/agent-quality-phase5-prove.py`) ran `gemini --skip-trust --approval-mode auto_edit --output-format stream-json -p <brief>`, with no `-m`. The documented line is `gemini -m <model> --approval-mode yolo -p ...`. The record says "the pre-existing command remains documented; this run does not establish normal completion of the auto-edit invocation". It never says these are two different command lines.
- **Consequence:** a reader takes the exit-124 row as evidence about the shipped Gemini line. In fact the shipped line was neither proved nor disproved.
- **Possible cause (not verified):** the brief asks the coder to run `python3 -m unittest`, and with `auto_edit` the shell call may have waited for an approval that never came. That would explain hitting the 300 s limit.
- **To reproduce:** compare the `else:` branch of the prove script with `implement.md:105-108`.

**F2 (completeness): the record keeps exits and digests but not the commands that produced them.**
- **Where:** `phase-5-prove.md:9-19`.
- **What's wrong:**
  - The commands that ran exist only in an untracked script under `/private/tmp`.
  - I checked the Qwen and Kimi lines in `implement.md:117-137` against that script, and they match it exactly.
  - The Qwen run also set `QWEN_HOME=<run dir>/qwen-config`, which isn't in `implement.md`. The record mentions it only as "an isolated Qwen configuration".
  - `--max-wall-time 240s` makes Qwen exit 55 when the budget runs out. Neither the record nor `implement.md` says so.
- **Consequence:** once `/private/tmp` is cleaned up, the committed record can't show that the shipped lines came from a run that worked, which is what P5.3 requires.

**F3 (hardening): `implement.md` ships an untested Kimi variant.**
- **Where:** `implement.md:137`, "Kimi accepts `-m "$model"` before `-p`; the prove run covered the default."
- **What's wrong:** the pool accepts `kimi/<model>` entries, and the test suite itself configures `kimi/vendor/model`. An explicit Kimi model therefore sends work through a command line no prove run exercised. P5.3 says such a line "does not ship". I confirmed only that `kimi --help` lists `-m`.
- **Fix:** either prove `-m` with one run, or say that explicit Kimi models are unproven and leave them out until they are.

**F4 (hardening, S0.9): two configured inputs give different output and exits than on main.**
- **Where:** `coder_pool.py:411` and `coder_pool.py:418`.
- **What changed:** I ran the old and new `resolve()` and `render()` in memory under the same fake installs.
  - `roles.coders = ["codex","codex"]`:
    - Old: two `codex/default` lines and capacity 8. With `max_sessions_per_account = 1` and `max_tracks = 4`, `effective_tracks` was 2.
    - New: one line and capacity 4, and `effective_tracks` becomes 1 with the same limits.
    - A missing tool listed twice now gets one "not on PATH" warning instead of two.
  - `["codex/"]` and `["codex/gpt 5"]`:
    - Old: a "not one of" warning and exit 0.
    - New: `SystemExit`, exit 1.
- **Consequence:** the deduplication is arguably a fix, but the spec doesn't name it. The spec allows only the changed warning text.
- **Fix:** name both changes in the record, or keep the old behaviour.
- With an empty configuration, old and new output was identical across all 8 install combinations, so P5.1 holds.

**F5 (completeness): the gate's test pin no longer matches.**
- **Where:** `phase-5-gate.md:6` pins `tests/test_coders.py` at `95e2b8e8…`, which is its content at f209808.
- **What changed:** 32f610d appended `test_explicit_pool_model_is_stampable` (file is now `d50ba551…`). It also changed the expected warning text in `tests/test_tools.py:1915`.
- **Scope:** the gated tests' own bytes are unchanged; the commit only adds lines.
- **Fix:** the record should note both post-gate test changes.

**Style (no observable consequence)**
- **S1:** `kimi` has no `PACKAGE_NAMES` entry (`coders_tool.py:526`), so `versions` shows no update command for it.
- **S2:** in the prove table, "Seconds" also counts the time of the scope gate and the test run, because the timer stops after both.

## 2. What I checked and found true

**C1, model selection and capacity**
- Two Qwen models on one account resolve to two entries, and capacity counts each tool/account pair once.
- I reproduced the `docs/phase.html` capture byte for byte: capacity 1, effective tracks 1.
- Across two accounts and two models, capacity is 2 × the per-account limit.
- Other edge cases behave correctly:
  - Bare `qwen` with no model next to `qwen/x` gives two entries. Stamping then needs `--pool-model ""` or `x`, and the error says so.
  - `qwen` plus `qwen/a`, where `a` is the configured model, collapses to one entry.
  - Explicit models inherit the tool's effort, risk and `stuck_model`.

**Stamping**
- `--pool-model` filters on the exact model.
- Without it, an account with two models is ambiguous and refused (exit 2).
- `--model` overrides the trailer's model.
- `--pool-model` without `--from-pool` is refused before `--task` or `--human` are considered.
- Trailers contain only the tool, model and CLI version, never the account or env (P5.4, P5.5, S0.5).

**C1, prove evidence**
- All five transcript digests, the Kimi refusal transcript (44 bytes, `a5af776e…`), the brief digest, every CLI, scope and test exit, the added-line counts and the seconds match the local `result.json` files.
- In each run the commit and the test file were unchanged afterwards.
- Each Qwen stream's `model` field names the requested model; Gemini's says `auto`.
- The CLI exit is recorded separately from the scope and test exits, as claimed.

**Command lines**
- The Qwen and Kimi lines in `implement.md` match the argv that ran.
- Every Qwen flag exists in qwen 0.24.4's `--help`.
- Neither line puts a key or an account on the command line (P5.4).

**Matchers I tried with inputs the tests lack**
- **Model regex in `coder_pool.py`:** it is the same grammar as `coders_tool.MODEL`. Duplicating it across the two scripts is style only. `vendor/model` is accepted; `gpt 5`, `@x` and an empty model are refused.
- **First-slash split:** `kimi/vendor/model` gives tool `kimi` and model `vendor/model`.
- **`--from-pool` split:** `qwen/a/b` gives tool `qwen` and account `a/b`.

**Other checks**
- `build_plugins.py --check` exited 0.
- The plugin copies differ from the source copies only in their path substitutions.

## 3. What I couldn't check

- **Test suite:** I didn't run pytest. This session was read-only, and pytest writes caches and temporary directories. I tested the behaviour by calling `resolve()` and `render()` in memory instead.
- **Transcript contents:** I hashed the transcripts and pulled only their `model` fields. I didn't open them further or read any credential file.
- **Gemini timeout cause:** whether the timeout came from waiting on a shell approval is unverified.

VERDICT: CHANGES_REQUESTED
