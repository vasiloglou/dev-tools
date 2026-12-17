Last file read: `tests/test_workflow_routing_setup.py` (final hunk `@@ -2025,0 +2031,288 @@`, ending at `assert index_files() == verified`, inside `.planning/milestones/required-component-index/evidence/phase-1/revised-input.patch`; `.planning/milestones/required-component-index/notes/reviews/phase-1-r2/diff.patch` is empty).

## Findings

F1. `tests/test_plugin_parity.py:1087-1088` — `test_required_index_mutation` asserts against a removed line in `components_index.py` and will fail.
- **Evidence**: `test_required_index_mutation` searches `skills/components/scripts/components_index.py` for `old = "if unknown or args.check or args.strict or (explicit and (not workflow or not target)):"` and executes `assert body.count(old) == 1`.
- **Actual vs. expected**: After the argv repair in `skills/components/scripts/components_index.py:3655-3663`, that line was split into `invalid = unknown or args.check or args.strict`, `if explicit and (invalid or not workflow or not target):`, and `if invalid and workflow:`. `body.count(old)` is `0`, so the test fails with `AssertionError` instead of running the mutation check.

F2. `skills/components/scripts/ontology_admission.py:467,478-489` — `start_hold` misclassifies `invalid_request` from `components_index.py` as `missing_reader`.
- **Evidence**: `start_hold` allows `"invalid_request"` under `causes[(2, "Blocked")]` (line 467), then enforces `request["target"] != target` (line 478). In `skills/components/scripts/components_index.py:3647-3651`, `workflow_selectors` normalizes any target not matching `r'[a-zA-Z0-9][a-zA-Z0-9._:/-]{0,199}'` to `None` and returns exit 2 with `{"action":"Blocked","catalog":null,"cause":"invalid_request","recovery":"Supply a valid workflow and target","target":null,"version":1,"workflow":"milestone"}`.
- **Concrete input**: `ontology_admission.py --root . start --kind milestone --target "demo+1"` (or `"my milestone"`, or `"-demo"`).
- **Actual vs. expected**: Because `request["target"]` is `None != target`, line 478 raises `ValueError("invalid components reader reply")` and lines 486-489 return exit 2 with `cause="missing_reader"` and `recovery="Restore skills/components/scripts/components_index.py and retry demo+1"`. It should preserve `cause="invalid_request"` (and its recovery) rather than falsely blaming a missing/corrupted reader; as written, `"invalid_request"` in `start_hold`'s `causes` map is unreachable.

F3. `skills/components/scripts/ontology_admission.py:548-551` — `operate` skips `start_hold` on `action == "resume"`, letting a pending milestone ownership hold bypass catalog and tracked-tree checks when resumed.
- **Evidence**: `skills/milestone/start-milestone/SKILL.md:65` instructs: *"For an ownership hold, report the request ID and recovery action and resume the same request after repair."* In `ontology_admission.py`, `start_hold` is only invoked for `action == "check-entry"` (line 536) and `action == "start"` (line 548), never for `action == "resume"` (corroborated by `tests/test_ontology_admission.py:131-136`, where `resume` succeeds after unlinking and committing the removal of `COMPONENTS.md`).
- **Concrete input**: Start a milestone under `mode="required"` with an ownership gap (catalog verified, tree clean) so `start` records a `pending` request (exit 3). Fix and commit the ownership policy while also deleting `verification.json` / `COMPONENTS.md` or leaving another tracked file dirty, then run `ontology_admission.py --root . resume --kind milestone --target demo`.
- **Actual vs. expected**: `start_hold` is not run. (Absent context: the `resume` branch body itself is outside the zero-context diff, so this relies on `start-milestone/SKILL.md:65` and the absence of any `start_hold` call on `resume`.) While reusing an *already-admitted* milestone may skip first-entry holds, transitioning a *pending* (unadmitted) milestone to `admitted` via `resume` must still enforce `start_hold`.

F4. `skills/components/scripts/components_index.py:3317,3374-3375` — Wrong-file-type repair misses regular files at `docs_dir`, `modules`, and `external`.
- **Evidence**: `workflow_scope` checks `(source.exists() and not source.is_dir())` for source roots (line 3321), but calls `docs = safe_index_path(root, SETTINGS['docs_dir'])` (line 3317) with `file=False`, which permits regular files. `index_inventory` likewise calls `safe_index_path(root, BASE + folder)` for `folder in ('modules', 'external')` (line 3374) with `file=False`.
- **Concrete inputs**:
  1. Create a regular file at `docs/components` (`touch docs/components`) and run `workflow-check --workflow milestone --target demo`. Because `safe_index_path` permits the regular file and Python's `Path.exists()`/`is_file()` swallow `ENOTDIR` on `docs/components/COMPONENTS.md` and `docs/components/scope.json`, `workflow-check` returns exit 3 (`action="Build"`, `cause="missing_catalog"`, authorizing automatic repair) instead of exit 2 (`Blocked`, `unsafe_path` or `ambiguous_scope`).
  2. In an empty project (0 counted sources), create a regular file at `docs/components/modules` or `docs/components/external` and submit empty-project verification probes. `directory.rglob('*.md')` yields empty on a regular file, and `workflow-check --verify-stdin` returns exit 0 (`Ready`, `verified`) instead of exit 2 (`Blocked`, `unsafe_path`).

F5. `skills/components/scripts/components_index.py:3780-3786` — Argv error recovery parses `--root` even when supplied illegally after the subcommand.
- **Evidence**: On `WorkflowArgumentError`, `context` registers `--root` globally and runs `context.parse_known_args(argv)` over the full `argv`, even though `--root` is only a top-level option before `search`/`workflow-check`.
- **Concrete input**: From a workflow-bound repository, run `components_index.py search --root /path/to/standalone-repo` (or `components_index.py --root /path/to/workflow-repo search --root /path/to/standalone-repo`) with no query.
- **Actual vs. expected**: Missing `query` raises `WorkflowArgumentError`, `context` parses the post-subcommand `--root`, and `workflow_entry` routes against `/path/to/standalone-repo` instead of the actual checkout—returning plain argparse `usage:` rather than the workflow-bound repository's JSON `invalid_request` on stderr (and the reverse if CWD is standalone and the bogus `--root` points to a workflow-bound repo).

F6. `skills/phase/process-phase/scripts/phase_tool.py:1287-1292` — `roadmap_hold` accepts partially malformed child envelopes instead of falling back to `ONTOLOGY_PENDING`.
- **Evidence**: `roadmap_hold` only indexes `index["cause"]`, `index["recovery"]`, and `outcome["next"]`.
- **Concrete inputs**: A child `ontology_admission.py` exiting non-zero with `{"index":{"cause":null,"recovery":null}}`, `{"index":{"cause":"x","recovery":"y"}}` (missing `version`, `action`, `workflow`, `target`, `catalog`), or `{"reason":"tracked_changes","next":"fix"}` (missing `paths`).
- **Actual vs. expected**: `roadmap_hold` raises `INDEX_REQUIRED` or `CLEAN_REQUIRED` with a schema-invalid payload instead of falling through to `ONTOLOGY_PENDING` (contrast `ontology_admission.py:475-483`, which validates the full schema). Defense-in-depth, since `roadmap_delivery` verifies the script before running it.

---

## Claim Assessment

- **Claim 1** (*Both workflows require admission and complete coverage; reuse/retry respect ownership and tracked holds; isolated roadmap admission replaces in-process import*): **Partially refuted** by F3 (`resume` on a pending milestone ownership hold skips `start_hold`). Isolated subprocess admission (`-I -B`) in `phase_tool.py` and full-coverage enforcement (even with `allow_baseline=True`) are otherwise sound in the diff.
- **Claim 2** (*Only verified delivery files and exact approved exclusions are exempt; current probes replay uncached; D2 collision rule*): **Substantially supported**, with F4 showing a wrong-file-type gap at `docs_dir`/`modules`/`external`. `verify_probes` replays uncached (`cache=False`) and enforces D2 per-term against `changed` (new or source-changed components only).
- **Claim 3** (*Prior nine findings received scoped repairs; check repairs, diagnostics and complexity*): **Partially refuted** by F1 (unupdated mutation test after argv refactor), F2 (`invalid_request` misreported as `missing_reader`), F4 (remaining wrong-file-type gap), F5 (`--root` recovery after subcommand), and F6 (incomplete validation in `roadmap_hold`).

## Status of the Nine Prior Findings

1. **Delivery identity**: Repaired via `SYNC_SCRIPTS` + `.devtools.toml`/`.devtools-receipt.json`/plugin byte matching in `delivered_source`, `verified_routing_companion`, `workflow_route`, `setup.py:index_warning`, `phase_tool.py:roadmap_delivery`, and `ontology_admission.py:start_hold`. *(Mixed-delivery interaction in `verified_routing_companion:3242` could not be fully checked without `setup.py`'s `plugin_owner`/`saved_route`.)*
2. **Immutable probe collision**: Repaired in `components_index.py:3430-3436` (per-term uncached replay of old probe; change allowed iff a component in `changed` wins `positive` or hits `negative`).
3. **Installed path aliases**: Repaired in `ontology_admission.py:428-437` (`abspath` -> `release.resolve() / origin` + `Path(__file__).resolve()` check); tested with symlink alias and `plugin/skills/..`. *(Whether `PLUGIN`/`release` in `components_index.py`, `phase_tool.py`, and `setup.py` are pre-resolved is absent context.)*
4. **Roadmap isolation and malformed replies**: Isolation repaired (`-I -B` subprocess in `phase_tool.py:1312-1317`, `sys.path.append` under `sys.flags.isolated` in `ontology_admission.py:17-18`). Malformed reply fallback catches `ValueError`/`KeyError`/`TypeError`, with minor schema-validation gap in F6.
5. **Legitimate todo prose**: Repaired (todo prose rejection removed; `"personalized todo greeting"` verified in `tests/test_tools.py:224-227`).
6. **Dependency diagnostics**: Repaired via `DependencyDiagnostic(str)` + `FileNotFoundError` in `components_index.py:693-743,3481-3482` (no longer matches substrings of arbitrary error messages).
7. **Embedded repositories**: Repaired in `components_index.py:3325-3342` (both untracked `vendor/` entries from `ls-files --others` and tracked `160000` gitlinks from `ls-files --stage` raise `ambiguous_scope` when in counted paths or enclosing source roots).
8. **Multiline approval and argv**: Multiline approval repaired via `git config --local --no-includes --null --get-all` + `split(b'\0')` (`components_index.py:3278-3282`). Argv repaired with `IndexArgumentParser`, except F1 (broken mutation test) and F5 (`--root` parsed after subcommand on error).
9. **Wrong file types and line breaks**: Line breaks repaired via `json.dumps(warning, ensure_ascii=True)[1:-1]` (`setup.py:1295`). Wrong file types mostly repaired (`file=True` in `index_inventory`, non-regular rejection in `safe_index_path` and `destination()`), except F4 (`docs_dir`, `modules`, `external` as regular files).

## What Was Verified (Including Standing Check Matchers)

- Audited every hunk in `.planning/milestones/required-component-index/evidence/phase-1/revised-input.patch` across build tooling, scripts, docs/skills, and tests.
- **Matchers checked (standing check)**:
  - `components_index.py:3388,3393` (`re.fullmatch('[0-9a-f]{64}', ...)`): tested uppercase `'A'*64`, 63-char hex, trailing `'\n'` — properly rejects non-canonical hex and newlines.
  - `components_index.py:3476` (`re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', name)`): tested `'.'`, `'..'`, `'a/b'`, `'pkg\n'`, `'my_pkg-1.0'` — properly bounds flat distribution token.
  - `components_index.py:3649` (`re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9._:/-]{0,199}', target)`): tested `'demo+1'`, `'my milestone'`, `'-demo'`, `'a'*201`, `'demo\n'` — rejected cleanly in `components_index.py`, exposing F2 in `ontology_admission.py`.
  - `components_index.py:3159` (`re.search(r'^## Phase \d+(?:\.\d+)*: .+', ..., re.M)`): tested `'## Phase 01: Setup\r\n'`, `'## Phase 1.2: Sub'`, `'## Phase 1:  '` (whitespace-only title matches — style).
  - `components_index.py:3223-3225` (`origin.replace('skills/phase/', 'skills/').replace('skills/milestone/', 'skills/')` + literal `'skills/phase/pytest/phase_selection.py'`): tested all entries in `SYNC_SCRIPTS` — maps consistently to the stable plugin layout (`style`: duplicates layout rules from `build_plugins.py`).
  - `components_index.py:3356` (`name == '.devtools/workflow-routing/prompt.py'`): literal path duplicating `hooks['COMPANION']` (`style`).
  - `components_index.py:3280` (`value.split(b'\0')`): tested multiline JSON with `\n` and duplicate config entries — works cleanly.
  - `components_index.py:3328` (`row.split(b'\t', 1)`): tested tracked filenames containing `\t` and `\n` — preserves filenames safely.
  - `components_index.py:3553` (`self.prog.rsplit(' ', 1)[-1]`): tested normal invocation (`components_index.py search` / `workflow-check`); only fragile if invoked through a script basename ending in `' search'` (`style`).
  - `components_index.py:3428` (`hit['id'].split(' ', 1)[0]`): cannot verify `search()`'s `hit['id']` schema from zero-context diff (absent context).
  - `ontology_admission.py:530` (`re.fullmatch(r"(?:[0-9]{2}|[1-9][0-9]{2,})(?:\.(?:0|[1-9][0-9]*)){0,3}", target)`): tested `'01'`, `'100'`, `'01.0'`, `'01.2.3.4'`, `'1'`, `'01.01'`, `'01\n'`, `'01.2.3.4.5'` — rejects unpadded/leading-zero/newline; exact depth cap of `norm_phase` is absent context.
  - `ontology_admission.py:508-514` (`raw.split(b"\0")[:-1]`, `field[3:]`, `b"R" in field[:2] or b"C" in field[:2]`): tested normal edits, renames, copies, and filenames with newlines/spaces — handles porcelain v1 `-z` correctly.
  - `setup.py:1295` (`json.dumps(warning, ensure_ascii=True)[1:-1]`): tested `'two\nlines.py'`, `'a\rb'`, `'café'`, `'a"b\\c'` — keeps stderr single-line ASCII; backslash-escapes quotes/backslashes/non-ASCII (`style`).

## What Could Not Be Checked (Absent Context / Environment Limits)

- **No execution**: Packet-only review; could not run pytest, `plugin_parity.py`, or `build_plugins.py`.
- **Omitted artifacts**: Generated plugin mirrors, generated `skills/phase/process-phase/scripts/review_tool.py`, project records, catalog, and full-file SHA-256 digests pinned in `devtools/ci_local.sh`, `devtools/release_plugins.py`, and `devtools/plugin_parity.py`.
- **Unchanged code outside zero-context hunks**:
  - `PLUGIN` / `release` resolution (whether pre-resolved for path aliases) in `components_index.py`, `phase_tool.py`, and `setup.py`.
  - `operate()`'s `resume` and `confirm` branch bodies in `ontology_admission.py` (only the added lines around `start_hold` and `roadmap_entry` are present).
  - `build_index`, `search`, `subsystem`, `counted_source`, `working_settings`, `checkout_root`, `external_skips`, and `name_words` in `components_index.py`.
  - `saved_route`, `plugin_owner`, `DISCOVERY`, and `inside` in `setup.py` (needed to fully verify mixed plugin+sync delivery in `verified_routing_companion:3242`).
  - `sync.py` (needed to know whether trailing slashes on `[[sync]].source` are legal, affecting `workflow_route:3154`), `norm_phase` in `phase_tool.py`, and completeness of `SYNC_SCRIPTS` against the full `skills/` tree.
- **Live observations**: T6 live observations remain incomplete as noted in the prompt.

VERDICT: CHANGES_REQUESTED
