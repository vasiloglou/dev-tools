I've finished reading and am writing up the review.

# Phase 3 review, round 1 (`phase-3-r1`)

**Integrity, stated first:** I could not check any SHA-256. This session had no shell, only Read, Grep and Glob, so I couldn't run `shasum`. The working tree has also moved since the brief was written. `skills/components/scripts/components_index.py` on disk is not the file in `diff.patch`. It now has `tree_search_settings` (line 1415) and a new `receipt_set_resolved` fact (line 1516), `search_comparison` has a different signature, and `brief --run` sends its diagnostics to stderr (lines 1645–1675). So that file at least does not match its listed hash.

I reviewed the bytes in `diff.patch`. Where the current working tree already changes a finding, I say so.

## 1. Findings

**F1 (blocking): `brief --check --run` mixes its own output into the coder's transcript.**
- **Where:** `diff.patch:4888` (skip line), `4912` (`judge_search` inherits stdout), `4915` (`brief sha256:` line). All three print to stdout.
- **Consequence:** every documented coder line in `implement.md` (`diff.patch:5273–5322`) pipes stdout to `tee …jsonl` or `….json`. In the codex `--json` file, the first lines would be the rule checker's `search rules: no new findings` and `brief sha256: …`. The `claude --output-format json` file stops being one JSON document. Anything that parses those evidence files breaks.
- **Test that pins it:** `tests/test_search_requirement.py:133` expects the digest to appear twice in the same captured output.
- **Status:** read, not run. The current working tree fixes it (`components_index.py:1645-1675`, `stdout=diagnostics`).

**F2 (hardening): a change supplies the rules it is judged by.**
- **Where:** `diff.patch:4831-4832` takes `rules` from `after`, the judged side. `5166` (`if rules:`) skips judging when the list is empty. `5144` turns a missing starter rule into a notice, not a failure.
- **Consequence:** stage a new module together with `docs/components/search-rules.json` containing `{"rules": []}`. `changed --staged` prints nine `missing search starter rule:` lines and exits 0. Setting the rules to `"level": "should"` does the same and leaves only warnings.
- The spec lets a project edit its rules. But a change that edits the rules is judged by its own edit, so the gate never holds against it.
- **Fix:** take the rules from the base side, or fail when the change itself alters the rules file.
- **Status:** read, not run. Still present at working tree `1581-1582`.

**F3 (blocking against P3.4): the decision-register lookup hardcodes `.planning`.**
- **Where:** `diff.patch:4701, 4781, 4788` read `.planning/DECISIONS.md` and `.planning/STATE.md`. The phase tool makes this folder configurable: `phase_tool.py:72` defaults `planning_dir` to `.planning`, `phase_tool.py:135` reads it.
- **Input:** a project with `planning_dir = "planning"` and a real `planning/DECISIONS.md`.
- **Returned:** an override with no `decision` field is accepted.
- **Should return:** "needs a decision id". P3.4 requires a real DEC row when the project has a register.
- **Style point:** this is also a second DEC matcher (`DEC-\d+`) beside `phase_tool.py:1336 DEC_ROW` (`DEC-\d{3}`).
- **Status:** read, not run. Unchanged in working tree `1440, 1523-1531`.

**F4 (hardening): the plan check can miss that the requirement is on.**
- **Where:** `diff.patch:5344`, `phase_tool.py:935` hardcode `scripts/components_index.settings.json` in the synced layout. The index reads its settings from beside its own script (`components_index.py:152-153`). `index_script` is configurable in `rules_check`, and `judge_search` falls back to `.claude/skills/components/scripts/`.
- **Input:** the index installed at `.claude/skills/components/scripts/` with `require_search: true`, and a plan line `searched: nosuchid`.
- **Returned:** no message.
- **Should return:** `missing search receipt: nosuchid`.
- **Status:** read, not run.

**F5 (hardening): `--file` paths are stored exactly as typed.**
- **Where:** `diff.patch:5006-5007` (`decision`) and `4884` (`brief --write`).
- **Input:** `decision --file ./src/new.py …` or an absolute path.
- **Returned:** exit 0. The staged check then still fails `module_search` for `src/new.py`, because module facts come from `git ls-files` paths.
- **Should return:** a normalized project-relative path, or a refusal. The spec says "paths relative to the project".
- **Tests:** they only use `src/new.py`.
- **Status:** read, not run.

**F6 (hardening): the same bad record gets a different exit code depending on the entry point.**
- **Where:** `components_index.main` turns `ValueError` into exit 1 (working tree `2721-2723`). `rules_check check --staged` turns the same error from `read_facts` into `Problem`, exit 2.
- **Consequence:** a truncated receipt JSON, or an override without a DEC, makes `changed --staged` exit 1. P3.8–9 reserves exit 1 for a new mandatory finding and exit 2 for "judge unable to run". A hook can't tell corruption from a finding. `test_late_search…:103` pins exit 1.
- **Also:** a project `search-rules.json` without a `"rules"` key raises an uncaught `KeyError` (`diff.patch:4832/4911`), a traceback.
- **Status:** read, not run.

**F7 (completeness): with the requirement off, `changed --staged` and `--range` do nothing and say nothing.**
- **Where:** `diff.patch:5041-5043`.
- **Consequence:** with `require_search` off, both views skip the existing `changed` checks and the search judgment, print nothing, and exit 0. `brief` prints a skip line in the same state; `changed` does not. A hook built on `changed --staged` passes silently.
- **Status:** read, not run.

**F8 (completeness / open question; S0.8): part of the judgment lives in Python, not rule data.**
- **Where:** `diff.patch:4779`. `prior_search` is computed in Python and needs *every* cited receipt to be eligible and to omit the path.
- **Consequence:** a decision citing one search from before the addition plus a later confirming search fails `prior_search_for_addition`. Meanwhile `module_search` is satisfied by any one eligible receipt.
- This ruling is not in rule data, so a project can't edit it. That conflicts with S0.8 ("keeps judgments in rule data"). The working tree's new `receipt_set_resolved` (line 1515) moves more judgment into Python the same way.
- **Status:** read, not run.

**F9 (completeness; fitted matcher): the search view counts modules with its own filter.**
- **Where:** `diff.patch:4705-4707`, `wanted()`. It filters with `name.startswith(d + '/')`, reimplementing `sources()` (`components_index.py:309-314`), which uses pathlib.
  - `PACKAGE_DIR` is only stripped of `/` (line 159).
  - `EXTRA_DIRS` is not normalized at all (line 162).
- **Inputs:** `extra_source_dirs: ["scripts/"]` or `["./scripts"]`, or `package_dir: "."`.
- **Returned:** the legacy count still includes those modules, but `wanted()` matches none of them (`scripts//…`, `./…`). No `module`, `added` or `grown` facts, so the requirement is silently empty for those folders.
- **Should return:** the same set as `counted_modules`.
- **Status:** read, not run. Unchanged in working tree `1435-1446`.

## 2. What I checked and found true
- **Receipts:** `search --record` writes one versioned file under a `uuid4` id. It uses an exclusive-create temp file, then a replace, so concurrent searches get independent ids. It records query, UTC time, the full HEAD, sorted counted modules and only the displayed hits (`diff.patch:5022-5032`, `4922-4947`).
- **Three Git views:**
  - Staged compares `write-tree` with HEAD and reads only index blobs, so unstaged records can't satisfy it.
  - `--base` uses the working tree including untracked files (`ls-files --cached --others --exclude-standard`).
  - `--range` judges each commit against its first parent, and the root commit against the empty tree.
  - None of them switches the working tree.
- **Growth:** comes from `numstat -z --no-renames`; a threshold of 0 is allowed and negatives are refused.
- **Baseline:** both sides carry full `module` sets; `added` and `grown` exist only on the head side, so they are always new. A violation present on both sides is marked standing through `row_novelty`.
- **Receipt eligibility:** an ancestry test via `merge-base` with the receipt's head; a receipt made on its own revision counts. The test for a search on an unrelated branch matches the code.
- **Assignments:** overrides excuse `module_search`, `growth_search` and `prior_search`, but not `added_assignment` or `grown_assignment`. P3.2's "cannot grant a missing assignment" holds.
- **Brief check:** exactly one data line; the judgment uses only the cited decisions. The file is read once; on success the SHA-256 of exactly those bytes is printed and the same bytes go to the coder, on stdin or as `{brief}`.
- **Plan lookup:** `check_plan_reuse` validates the receipt id grammar and refuses symlinks.
- **Matchers I tried by reading:**
  - Range regex on `main..HEAD`, `HEAD~3..HEAD`, `v1.2..v1.3`, `@{u}..HEAD`: all accepted correctly. `main..` and `..HEAD` are refused; they are legal Git but outside the spec's `BASE..TIP` (style).
  - Receipt head regex: a flat hex token, the right tool.
  - Brief line: path values containing `-->` still slice correctly; CRLF prose is kept.
  - DEC regex: see F3.
  - `wanted()`: see F9.
  - numstat split: safe with `-z`.

## 3. What I could not check
- **No shell in this session:**
  - SHA-256 of every listed file.
  - The test suite, `build_plugins.py --check`, the corpus `check.py`, and GND runs or exit codes.
  - The timing target in P3.7.
  - Byte-identity of the plugin copies against `skills/`, beyond their matching hashes in the brief.
- **Not reviewed in full:** the 278 KB patch; I read the source hunks, the rules JSON and the tests, but not the docs/site captures or the `COMPONENTS.md` and `graph.md` edits.
- **Format:** this session had no write tool and no plan-exit tool, so I'm giving the review here rather than in a plan file. Nothing was edited.

VERDICT: CHANGES_REQUESTED
