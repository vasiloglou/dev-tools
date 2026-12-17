### Packet Integrity & Scope

- **Last file read:** `.planning/milestones/required-component-index/evidence/phase-1/refactoring-input.patch` (last diffed file inside the patch: `tests/fixtures/plugin-parity/cells.json`, ending at hunk `@@ -1070 +1070,3 @@`). `.planning/milestones/required-component-index/notes/reviews/phase-1-refactoring/diff.patch` is empty by design.
- **Truncation:** None. The packet JSON and the entire compact diff are complete.
- **Execution note:** Only the supplied packet was inspected (no repository checkout or execution tools were available). All counterexamples were traced statically against the supplied code.

---

### Findings

#### 1. [High] Unapproved exclusion bypass via `delivered_source()` (refutes Claim 2)
- **Path & Line:** `skills/components/scripts/components_index.py` lines ~3180–3202 (`sync_sources`, `delivered_source`) and ~3305–3310 (`workflow_scope`).
- **Counterexample:** In any repository—including a **plugin-only** repository (`PLUGIN` set, no sync delivery configured)—add an unindexed source file `vendor/hidden.py` (or `vendor/app.rs`), a working-tree `.devtools.toml`:
  ```toml
  [[sync]]
  source = "anything"
  dest = "vendor"
  ```
  and a working-tree `.devtools-receipt.json`:
  ```json
  {"files": {"vendor/hidden.py": {"origin": "anything/hidden.py", "sha256": "<sha256 of vendor/hidden.py>"}}}
  ```
  `workflow_scope()` calls `sync_sources(root)` unconditionally even when `PLUGIN` is set. For `vendor/hidden.py`, `delivered_source()` checks only self-consistency between `.devtools.toml`, `.devtools-receipt.json`, and the file bytes (`(Path("anything") / "hidden.py").as_posix() == row["origin"]`), returning `True` and skipping `candidates.add(name)`. The same bypass works in a synced repository by adding an arbitrary `[[sync]]` unit with any `source` string (or even `source = "."`, `dest = "."`).
- **Impact:** Arbitrary source files outside `package_dir` can be excluded from `workflow_scope` without `scope.json`, committed rulings, or `devtools.componentScopeApproval` in `.git/config`, completely bypassing `authorized_exclusions()`.
- **Smallest repair:** (1) When `PLUGIN` is set and no client uses `"sync"` delivery in the saved route, do not exempt files via `delivered_source()` (or require byte equality with `PLUGIN / origin`). (2) Even under sync delivery, restrict `row["origin"]` to the known allowlist of shipped devtools script origins (e.g., under `skills/`/`agents/`/`devtools/` or exact deliverable paths) rather than accepting arbitrary `source` strings.

#### 2. [High] Unrecoverable `Update` deadlock in `verify_probes()` when a new component matches an unchanged component's prior negative or positive probe (refutes Claim 1)
- **Path & Line:** `skills/components/scripts/components_index.py` lines ~3368–3379 (`verify_probes`).
- **Counterexample:**
  1. Component `comp.a` (`src/a.py`) is verified in `verification.json` with `positive = "parse config"`, `negative = "rotate bitmap"`, `source_sha256 = H_a`.
  2. A new component `comp.b` (`src/b.py`) is added with `does: Rotate bitmap images.` and `verbs: rotate bitmap`. `src/a.py` is unchanged, so `comp.a`'s `source_sha256` remains `H_a`.
  3. `workflow-check` replays `comp.a`'s prior negative query `"rotate bitmap"`, which now returns `["comp.b"]` → `probe_failed` → returns `stale_proof` (`Update`, exit 3).
  4. During `Update` via `--verify-stdin`:
     - Keeping `comp.a`'s `negative = "rotate bitmap"` fails with `probe_failed` (exit 2, `Blocked`).
     - Updating `comp.a`'s `negative` to `"encrypt socket"` fails line 3370 (`if prior and prior['source_sha256'] == digest and (prior['positive'], prior['negative']) != (positive, negative): raise IndexHold('invalid_probes')`) with `invalid_probes` (exit 2, `Blocked`).
  The same deadlock occurs if a new component outranks an unchanged `comp.a` on `comp.a`'s prior `positive` query, even after editing `COMPONENTS.md` prose, because `digest` hashes only `comp.a`'s Python modules.
- **Impact:** A legitimate `Update` cannot recover through `--verify-stdin` without deleting `verification.json` out-of-band or making a dummy edit to `src/a.py`.
- **Smallest repair:** Keep prior probes immutable for an unchanged component only when replaying that component's prior `(positive, negative)` still passes against the current catalog (or allow updating the specific failing probe when another added/changed component caused the collision).

#### 3. [Medium] Symlinked ancestor directories (e.g. macOS `/tmp` or symlinked plugin roots) cause false `missing_reader` in `ontology_admission.py:start_hold()`
- **Path & Line:** `skills/components/scripts/ontology_admission.py` lines ~429, ~440, ~451 (`start_hold`).
- **Counterexample:** On macOS (where `/tmp` symlinks to `/private/tmp`), invoke a plugin-installed admission script via `/tmp/plugin/skills/components/scripts/ontology_admission.py --root . start --kind milestone --target demo` (or any installation under a symlinked directory such as `~/.claude -> /Volumes/data/.claude`). Python sets `__file__` using `abspath` (unresolved). `reader = Path(__file__).absolute().with_name("components_index.py")` stays `/tmp/plugin/...`, whereas `reader.resolve()` is `/private/tmp/plugin/...`. Line 451 (`reader != reader.resolve()`) triggers `ValueError("restore the components reader")` and returns `missing_reader` (exit 2, `Blocked`). Similarly, line 440 (`sibling.is_relative_to(root)`) falsely evaluates `False` when `root` is resolved and `__file__` is not.
- **Impact:** Legitimate plugin or synced invocations fail with `missing_reader` whenever accessed through a symlinked ancestor path.
- **Smallest repair:** Check that the script and reader entries themselves are not symlinks (e.g., verify `not Path(__file__).is_symlink()` and `not reader.is_symlink()` and check `reader.resolve()` stays inside the resolved `release` or `root`), rather than comparing unresolved `Path(__file__).absolute()` against `.resolve()`.

#### 4. [Medium] Unhandled JSON/key errors and redundant in-process `runpy` branch in `phase_tool.py` (refutes Claim 3)
- **Path & Line:** `skills/phase/process-phase/scripts/phase_tool.py` lines ~1266 (`roadmap_delivery`), ~1286–1291 (`roadmap_hold`), ~1319–1321 (`ontology_call`), and ~1333–1355 (`require_ontology_start`).
- **Counterexamples & Issues:**
  1. **Crash on malformed child output:** If `ontology_admission.py` exits non-zero with non-JSON stdout (e.g., a runtime error or truncated output) or JSON lacking expected keys, line 1320 (`roadmap_hold(json.loads(proc.stdout), proc.returncode)`) raises an unhandled `json.JSONDecodeError`/`KeyError`/`TypeError`, crashing `phase_tool.py` with a traceback instead of a structured `ToolError` envelope.
  2. **Redundant execution branch & isolation asymmetry:** `require_ontology_start` runs `ontology_admission.py` in an isolated `-I -B` subprocess when `ontology_governed(pl.root)` is `True`, but switches to an in-process `runpy.run_path(str(tool))["start_hold"]` when `False`—mutating `sys.path` and `sys.dont_write_bytecode`, bypassing `-I` isolation, leaking `tool.parent` onto `sys.path` when `sys.flags.isolated` is set (via `ontology_admission.py` line 19), and leaving `ontology_snapshot` cached in `sys.modules`.
  3. **Receipt parsing drift:** Line 1266 (`json.loads(receipt.read_bytes())["files"]`) omits the duplicate-key `object_pairs_hook` enforced by `components_index.py:index_json` and `ontology_admission.py:unique_object`.
- **Impact:** Inconsistent isolation and error handling between governed and ungoverned roadmap starts, plus avoidable duplicate execution plumbing.
- **Smallest repair:** Add a read-only entry-check action/flag on `ontology_admission.py` that runs `start_hold` and prints its JSON envelope; invoke it through the same `-I -B` subprocess in `phase_tool.py` for both governed and ungoverned repos, deleting the `runpy.run_path` / `sys.path` / `sys.dont_write_bytecode` branch. Wrap `json.loads` + `roadmap_hold` in `try/except (ValueError, KeyError, TypeError)`, and add a duplicate-key hook in `roadmap_delivery`.

#### 5. [Medium] Standing-check defect: `re.search(r'\bTODO\b', ..., re.I)` rejects legitimate `"todo"` prose
- **Path & Line:** `skills/components/scripts/components_index.py` line ~3425 (`workflow_index`).
- **Counterexample:** A valid component in `COMPONENTS.md`:
  ```markdown
  ### app.todos
  - does: Manage todo items and track completion status.
  - verbs: create todo, list todos
  - status: canonical
  - modules: src/app/todos.py
  ```
- **Observed vs. expected (traced):** `re.search(r'\bTODO\b', ..., re.I)` matches lowercase `"todo"`, returning `entry_gap` (exit 3 `Update`) on `workflow-check` and `invalid_entry` (exit 2 `Blocked`) on `--verify-stdin`. It should accept this entry and return `verified` (exit 0) when probes pass.
- **Impact:** Any project with a todo/task capability or TODO-comment scanner cannot pass catalog verification.
- **Smallest repair:** Reuse the canonical stub check from `build_index` / `draft` (or match the exact generated stub marker rather than case-insensitive `\bTODO\b`).

#### 6. [Medium] Standing-check defect: `workflow_index()` greps rendered English messages from `build_index()` in the same file
- **Path & Line:** `skills/components/scripts/components_index.py` line ~3433 (`workflow_index`).
- **Counterexample:** A repository with no `external.toml` containing a legal POSIX filename `src/distribution not installed.py` (or any entry error whose rendered message includes `'distribution not installed'`).
- **Observed vs. expected (traced):** `any('distribution not installed' in message ...)` matches the error string and raises `IndexHold('missing_dependency', f'{BASE}external.toml')` (exit 2, `Blocked`, blaming a nonexistent `external.toml`) instead of `entry_gap` (exit 3, `Update`).
- **Impact:** Misclassifies recoverable catalog/source errors as blocked external-dependency errors and couples internal control flow to prose wording.
- **Smallest repair:** Return structured error kinds/categories from `build_index()` (or a shared helper) and check the structured kind rather than substring-matching rendered strings.

#### 7. [Low] Embedded Git repositories and submodules silently escape `workflow_scope()`
- **Path & Line:** `skills/components/scripts/components_index.py` lines ~3297–3310 (`workflow_scope`).
- **Counterexample:** An untracked embedded git repo `vendor/subrepo/` (containing `.git` and `vendor/subrepo/app.py`) or a tracked git submodule `vendor/submod` (mode `160000` containing `app.py`). `git ls-files -z --cached --others --exclude-standard` does not descend into embedded repos (emitting `b"vendor/subrepo/"`) or submodules (emitting `b"vendor/submod"`). Both have `path.suffix == ""` and are skipped.
- **Impact:** Unindexed source trees inside embedded repos or submodules pass `workflow_scope` without being flagged as `ambiguous_scope` or requiring an approved exclusion.
- **Smallest repair:** Reject any `ls-files` entry ending with `/` or any path where `(root / name / '.git').exists()` with `IndexHold('ambiguous_scope', name)`.

#### 8. [Low] Standing-check defects in Git config approval parsing and CLI error-path argv scanning
- **Path & Line:** `skills/components/scripts/components_index.py` lines ~3250 (`authorized_exclusions`) and ~3499, ~3716–3724 (`IndexArgumentParser.error`, `main`).
- **Counterexamples (traced):**
  1. **Multi-line JSON approval (line 3250):** A single local `devtools.componentScopeApproval` value formatted as multi-line JSON has `len(value.splitlines()) > 1` and is falsely rejected as `ambiguous_scope`. *Repair:* use `git config --null` (`-z`) and split on `b'\0'`.
  2. **Manual argv scan `supplied()` (lines 3716–3724):**
     - `components_index.py workflow-check --verify-stdin=1 -- --target demo` scans past `--` and extracts `target="demo"` from positional text.
     - `components_index.py search --workflow milestone --workflow phase` (missing `words`) returns the first value (`milestone`) instead of argparse's last-wins (`phase`).
     - Standalone `components_index.py search` (missing `words`, no workflow flags or binding) emits workflow JSON `"Supply a valid workflow and target"` instead of a normal argparse error.
     - *Repair:* stop scanning at `--`, keep the last occurrence, and emit workflow JSON only for `workflow-check` or when `--workflow`/`--target` is supplied (or a route is bound).

#### 9. [Low] Minor edge-case & cross-file drift items
- **`skills/workflow-routing/scripts/setup.py` line ~1265 & ~1292:** `if row or ...` treats an empty receipt dict `{}` as absent (unlike `row is not None` in `components_index.py` line 3174 and `ontology_admission.py` line 444). Also, line 1292 prints `request["recovery"]` unescaped to stderr; a legal POSIX filename containing `\n` passes `safe_index_path` and injects extra lines into `setup.py`'s single-line stderr diagnostics.
- **`skills/components/scripts/components_index.py` lines ~3322, ~3413, ~3480:**
  - If `COMPONENTS.md` is a directory (line 3413) or `modules/`/`external/` contains a directory named `*.md` (line 3322), `safe_index_path` permits directories and the subsequent `read_bytes()` raises `IsADirectoryError` → `invalid_settings` instead of `unsafe_path`.
  - `tempfile.mkstemp` (line 3480) creates `verification.json` with mode `0o600` regardless of umask.
  - Line 3154 (`workflow_origins`) omits `skills/workflow-routing` and `skills/milestone/start-milestone`; if `.devtools-receipt.json` is deleted before `.planning/` exists and `.devtools.toml` syncs only those, a flagless `search` falls back to standalone mode.

---

### Structure Removal / Refactoring Assessment

- **Remove / simplify:**
  - Remove the in-process `runpy.run_path` + `sys.path` + `sys.dont_write_bytecode` branch in `skills/phase/process-phase/scripts/phase_tool.py` (`require_ontology_start`) by adding a read-only entry-check mode to `ontology_admission.py` so governed and ungoverned roadmap starts use the same `-I -B` subprocess path.
  - Replace the ad-hoc `build_index` error-string grep and `TODO` regex in `components_index.py:workflow_index` with structured data from `build_index`.
- **Keep:**
  - Keep `devtools/build_plugins.py`'s `REVIEW_SOURCE`/`REVIEW_COPY` generation and `check_reviewer_paths()`—it is compact, handles symlinks/hardlinks/modes cleanly, and avoids duplicate plugin destinations.
  - Keep lightweight per-script JSON/env helpers (`wire`, `unique_object`, `GIT_*` filtering) in `components_index.py`, `ontology_admission.py`, and `setup.py`, because these scripts can be synced independently; introducing a new shared Python package across skills would break single-file sync.

---

### Standing-Check Matchers Audited

| Matcher | Location | Legal Input Tested (Statically Traced) | Result |
|---|---|---|---|
| `re.search(r'\bTODO\b', ..., re.I)` | `components_index.py` ~3425 | `does: Manage todo items...` / `verbs: create todo` | **Defect (Finding 5)** |
| `'distribution not installed' in message` / `'external module source missing' in message` | `components_index.py` ~3433 | File `src/distribution not installed.py` triggering a `build_index` error with no `external.toml` | **Defect (Finding 6)** |
| `len(value.splitlines()) != 1` | `components_index.py` ~3250 | Single pretty-printed multi-line JSON value in `.git/config` | **Defect (Finding 8)** |
| `self.prog.rsplit(' ', 1)[-1]` & `supplied(option)` | `components_index.py` ~3499, ~3716 | `workflow-check --verify-stdin=1 -- --target demo`; `search --workflow milestone --workflow phase`; bare `search` | **Defect (Finding 8)** |
| `re.search(r'^## Phase \d+(?:\.\d+)*: .+', ...)` | `components_index.py` ~3158 | `## Phase 01: Setup`, `### Phase 1: Setup`, `## Phase 1 — Setup` | **Style / Omitted context** (canonical roadmap parser not in packet) |
| `re.fullmatch(r'(?:[0-9]{2}\|[1-9][0-9]{2,})(?:\.(?:0\|[1-9][0-9]*)){0,3}', target)` | `ontology_admission.py` ~525 | `"01"`, `"100"`, `"00"`, `"01.1.1.1.1"`, `"01.01"` | **Style / Omitted context** (`norm_phase` not in packet) |
| `h['id'].split(' ', 1)[0]` | `components_index.py` ~3378 | Component ID containing annotation or space | **Style / Omitted context** (`search()` / `read_components()` not in packet) |
| `re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._:/-]{0,199}', target)` | `components_index.py` ~3504, `ontology_admission.py` ~519 | `"demo"`, `"m1/phase-01"`, `""`, `"-x"`, `"../x"` | **OK** (appropriate flat token grammar) |
| `re.fullmatch('[0-9a-f]{64}', ...)` & `re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', name)` | `components_index.py` ~3337, ~3343, ~3428 | 64-char lowercase/uppercase hex; `"../evil"`, `"my_pkg.v1-rc"` | **OK** (appropriate flat token grammars) |
| `field[3:]` & `b"R" in field[:2] or b"C" in field[:2]` | `ontology_admission.py` ~499 | NUL-delimited `porcelain=v1 -z` with spaces, newlines, `RM new\0old\0`, `C  new\0old\0` | **OK** |
| Literal `name == '.devtools/workflow-routing/prompt.py'` | `components_index.py` ~3307 | Default companion path | **Style** (duplicates `routing['routing_hooks']()['COMPANION']`, no breaking input) |

---

### What Was Verified

- Cross-checked all exit-code / action / cause mappings between `components_index.py:index_result` and `ontology_admission.py:start_hold` (`causes` dict): all non-`--verify-stdin` causes match.
- Verified `devtools/build_plugins.py` `check_reviewer_paths`, `shipped`, `source_errors`, `render`, and `write` against symlinks, hardlinks, missing copies, and mode preservation.
- Verified `components_index.py:base_snapshot` fix using `tree_files(root, anchor)` handles replacing a tracked Python symlink with a regular file without corrupting reread checks.
- Verified `authorized_exclusions` ascending lexicographical check (`row['root'] <= roots[-1]` + `is_relative_to(root / earlier)`) prevents both duplicate and nested exclusion roots because `'/'` (ASCII 47) sorts after `'-'`/`'.'` and any parent prefix sorts strictly before its descendants.
- Verified `mkstemp(prefix='.verification-')` uses an alphabet without `.`, so the temporary file never has a `.py`/unsupported suffix that would trip `recheck()`'s `workflow_scope()`.
- Verified `verify_probes` `sorted(cases)` never mixes `None` and `str` keys.
- Verified `workflow_index` preserves `verification.json` inode/mtime when `fresh == prior[0]` and rejects tampered/stale proofs on replay.

---

### What Could Not Be Checked (Omitted Context vs. Product Defects)

- **No code execution:** No tests, parity probes, or live clients could be executed in this packet-only review.
- **Omitted context in `components_index.py`:** `build_index`, `read_components`, `search`, `counted_source`, `coverage`, `stale_files`, `working_settings`, `configure_index`, `SETTINGS_FILE` initialization, `BASE`, and `name_words`. In particular, whether `tests`/`duplicates` entries in `COMPONENTS.md` can legally contain non-path tokens (e.g. pytest node IDs or component IDs) that line 3419 (`safe_index_path`) would reject, or whether `SETTINGS['package_dir'] = "."` / trailing slashes are normalized before `workflow_scope`, could not be confirmed and are **omitted context**, not reported as defects.
- **Omitted context in `ontology_admission.py`:** `operate()` lines 440–447 (branching for already-admitted `start` vs `confirm`), `main()` root resolution, `git_environment`, `relative_path`, and `unique_object`. Test evidence (`test_verified_start_is_durable_and_refuses_unreviewed_source`, `test_required_index_relocated`) indicates `main()` resolves `--root` and re-running `start` on an admitted roadmap entry succeeds.
- **Omitted context in `phase_tool.py` and `setup.py`:** `norm_phase`, whether any callers other than `cmd_setup`/`cmd_init`/`confirm` use `ontology_call` (which would determine if the `delivery is None` branch is dead code), `setup.py`'s `inside`/`read_object`/whether `release` is pre-resolved.
- **Excluded files & digests:** Generated plugin outputs, project adoption records, the byte-identical `skills/phase/process-phase/scripts/review_tool.py` copy, and the full-file SHA-256 hashes updated in `devtools/ci_local.sh`, `devtools/plugin_parity.py`, `devtools/release_plugins.py`, `tests/test_plugins.py`, and `tests/fixtures/plugin-parity/cells.json`.

VERDICT: CHANGES_REQUESTED
