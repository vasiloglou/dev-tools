All 53 SHA-256 values in the brief match the files on disk. The diff does not fully meet claim C1: I reproduced false witnesses, a silent miss and refusals of legal plans, all in the committed-plan reader.

I reproduced each finding in memory. I imported `skills/phase/process-phase/scripts/phase_tool.py` (the four generated copies are byte-identical) and called `_exposure_plans` and `_exposure_evidence` on `examples/dependency-exposure/before` read from `HEAD`, with one edit per case. Nothing was written.

## 1. Findings

**F1. The symbol witness matches plan syntax and template boilerplate.** `phase_tool.py:3114`
- **Wrong:** the regular expression searches the other plan's whole markdown, including frontmatter keys, `- **field:**` labels and template text. `parse_plan` already separates these.
- **Consequence:** a false A→B pair to every plan in the wave, reported with `coverage: "complete"` and `shared: false`.
- **Reproduce:**
  - In 01-01 set `adds` to `[{"target":"src/books/stops/book.py","symbol":"title"}]`. The control plan 01-03 gets a 01-01→01-03 symbol witness at line 4, its `title:` key. It should get none.
  - `symbol: "auto"` matches `- **type:** auto` at line 20 of 01-02 and 01-03.
  - `symbol: "verify"` matches a `- **verify:**` label.
  - With two plans filled from the shipped `templates/PLAN.md`, where 01-01 adds `run`, 01-02 is paired at line 70: "one final full regression run in Verify".

**F2. A read that names a directory without a trailing slash is silently dropped.** `phase_tool.py:3073`, `3093`
- **Wrong:** `overlap("src/books/stops", "src/books/stops/")` is false, although the tree records that path as a directory (mode `040000`).
- **Consequence:** the read is listed under `unowned`, there are no pairs, and coverage is still `complete`.
- **Reproduce:** in 01-02 set `read_first` to `` `src/books/stops` `` and make `translate.py` import-free. Expected a 01-01→01-02 read witness with scope `src/books/stops/`.

**F3. Plans that `wave-start` accepts make the whole preview refuse, with one undifferentiated message.** `phase_tool.py:2988`, `2992`, `2994`, `3002`, `3128`, `3177`
- **Wrong:** the checks apply to every plan in the phase, not just the selected wave, and the specific reason is discarded at line 3177.
- **Consequence:** every case returns "Cannot bind the requested wave to safe committed inputs" and names neither the plan nor the rule.
- **Reproduce** (each refuses wave 1):
  - A wave-2 task `- **type:** checkpoint:human-verify` with no `files`. `references/plan.md` documents this type; existing readers accept an empty list.
  - `adds` with `"symbol":"Ledger.close"`.
  - `plan: "01-03"   # covers`. The template itself uses trailing comments on other keys.
  - A wave-2 plan with `phase: 1`.
  - Prose that mentions `<tasks>`.
  - An unrelated symlink at `src/data/latest`. The spec says "links on required paths".

**F4. `complete` is unreachable for ordinary Python.** `phase_tool.py:3055`, `3063`
- **Wrong:** every plain `import x`, and every `from` import that does not resolve under the source root, adds a limitation. A standard `from pkg import submodule` with an `__init__.py` is reported as ambiguous.
- **Consequence:** coverage is `partial` on almost any real project, and the limitations list grows by one line per import statement.
- **Reproduce:**
  - Prepend `from __future__ import annotations`, `import json` and `from dataclasses import dataclass` to `translate.py`. Result: `partial` with three limitation lines.
  - Add `src/books/stops/__init__.py` and use `from books.stops import policy`. Result: two targets, `shared: true`, `partial`.
  - Six files under `devtools/` at `HEAD` produce 68 limitation lines and no witnesses.
- The diff's own test asserts `from absent import …` is partial, so this is partly intended. I report it for the consequence.

**F5. A flat layout cannot be previewed, and the skill's instruction fails for it.** `phase_tool.py:3161`, `2958`; `skills/dependency-exposure/SKILL.md:20`
- **Wrong:** the skill says to set `--source-root` to the directory holding the top-level packages. For root-level packages that is `.`, which is refused, as are `./` and the empty string.
- **Consequence:** such projects get no import witnesses at all.
- **Reproduce:** `_exposure_path(".")` raises `invalid repository path`.

**F6. Git is looked up only on `os.defpath`.** `phase_tool.py:2909` (read only, plus a lookup)
- **Wrong:** the subprocess environment sets `PATH` to `/bin:/usr/bin`.
- **Consequence:** on this machine the preview would run `/usr/bin/git` while the shell uses `/opt/homebrew/bin/git`. Where Git is installed elsewhere, the first call raises `FileNotFoundError`, which is reported as `WORKFLOW` ("requires a roadmap project").
- **Reproduce:** `shutil.which("git", path=os.defpath)` returns `/usr/bin/git`; `shutil.which("git")` returns `/opt/homebrew/bin/git`.

**F7 (style).** A coding cookie on line 2 after a code line is treated as an encoding declaration, which Python ignores there. The result is a conservative `partial`.

## 2. Checked and found true

- **Example output:** the unchanged example yields one pair, 01-01→01-02, with an import witness at `translate.py:1` and a read witness. This matches the `data-capture="preview"` text in `docs/dependency-exposure.html`.
- **Frozen inputs:** the phase 2 fixtures and `examples/dependency-exposure/{before,first,repair}` are unchanged in the diff.
- **Refusals on this milestone project:** dvtm's copy returns `WORKFLOW`, exit 1, with the milestone hint, in both output formats. The source copy refuses too. Usage errors exit 2 with a generic message. `git status` was unchanged afterwards.
- **Existing behaviour:** `parse_plan` and `dedup_declarations` behave as before when `unique` is not passed. `route()` is unchanged for non-preview callers.
- **Pins:** the digests in `ci_local.sh`, `release_plugins.py`, `CASE_SHA256` and `phase_tool.sha256` equal the brief's digests. The path count moved from 176 to 178 consistently.
- **Invocation controls:** the skill has `disable-model-invocation: true`, the policy file has `allow_implicit_invocation: false`, and the skill has no tool grant.
- **Matchers tried:**
  - Symbol `\b…\b`: rejects `reserve_slots`, `rereserve_slot`, `reserve_slot2` and `RESERVE_SLOT`; accepts `obj.reserve_slot()` and `src/reserve_slot.py`.
  - Coding cookie: `utf-8`, `UTF_8` and a BOM are accepted; `latin-1` gives a limitation.
  - Imports: multi-line, CRLF, nested and `importlib.import_module` forms all behave.
  - `_exposure_path`: refuses `:`, `\`, tab, `..`, absolute paths, `.GIT` and globs in file position; accepts spaces and `é`.
  - `overlap`: correct for file in directory, parent directory, and pattern against file or directory.

## 3. Not checked

- **Gates G1–G8 and M1:** not run. This session is in plan mode, and they create temporary projects and caches.
- **Success path through the command line:** not run for either plugin or relocated sync, because it needs a disposable repository. I read `_exposure_tree`, `_exposure_sync_router`, `_exposure_clients` and the routing companion only.
- **Dirty-checkout and tripwire behaviour:** read only.
- **Component index diffs and `cells.json` content:** not reviewed line by line.

VERDICT: CHANGES_REQUESTED
