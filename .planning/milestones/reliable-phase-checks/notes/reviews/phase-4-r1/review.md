# Review phase-4-r1: capability leads and ledger ownership

**Answer to the question:** one ownership case fails (F1), and the capability-lead outcomes fail for ordinary docstrings (F2). Neither one makes a valid commit exit non-zero.

All 23 SHA-256 values in BRIEF.md match the files on disk, so this review reads the bytes the brief names.

## 1. Findings

**F1 — A write from an unassigned module gets through the ownership rule** (completeness)
- **Where:** `skills/components/scripts/components_index.py:2459`. `attribute_stores` is only called with `imports`, and `module_graph` (`if not owners[path]: continue`) leaves out every file no component owns. The docs say otherwise: `skills/components/references/rules.md` ("Reserve an allocation counter") says the statement "adds a `module_stores_attribute` fact for its source module".
- **What goes wrong:** a module that already exists but isn't assigned to any component can add `ledger.allocation_counter += 1`. No fact is produced, so the GND rule never fires. The spec says the rule "requires a writer's module to belong to the designated ledger component", and this writer doesn't.
- **What I saw:**
  - `rules_check.py check --base <base>` exited 0 with `rows=[]`.
  - The staged commit gate's component-index step also exited 0: `changed … 0 to fix`. Its "no component" failure only applies to new files.
- **Reproduce:** run `/tmp/p4_probe_gnd.py` (scenario "existing unassigned module writes") and `/tmp/p4_probe_unassigned.py`, both with `uv run --no-project --with pytest python -I`.
- **Scope:** C2 as worded ("from another component") still holds. This case sits just outside it.

**F2 — The 3-term threshold is fitted to the test's tiny docstrings** (completeness)
- **Where:** `components_index.py:2159` (`CAPABILITY_MIN_TERMS = 3`) together with `tokens()`. The stopword list has only 17 words (`a an the to of for and or in on from with into by is it its end`), so words like "as", "return", "when", "that", "not", "one" and "s" all count as shared terms.
- **Unrelated functions get a lead.** `render_page` ("Render the page rows as HTML when the caller asks; return the text.") gets a lead to `load_settings` on `as, return, when`. On this repo's own diff, all 6 changed public functions get a lead. For example, `attribute_stores` → `tree_search_settings` on `as, module, same, view`.
- **The wrong counterpart can be reported.** A changed `marshal_pending` whose docstring keeps "Serialize journal allocation entries" but adds ordinary prose is matched to an unrelated function in another component (`app.page:render_page`, 10 shared words). The true counterpart in the same component, `serialize_entries` (4 shared words), is outranked, and only one lead is printed.
- **Consequence:** spec C2 ("an unrelated changed method stays below threshold") and C1's "names that predecessor" fail on ordinary docstrings. The tests pass only because their unrelated method's docstring is three words: "Select the foreground color." The exit code is not affected, so this is noise rather than a block.
- **Reproduce:** `python3 -I /tmp/p4_probe_noise.py` and `python3 -I /tmp/p4_probe_rank.py`.

**S1 — Duplicated code** (style, no observable consequence)
- `capability_functions` copies `name_words`' regex inline. On `HTTPServerError`, `getHTTP2Response`, `parse_json_v2`, `XMLHttpRequest`, `__call__` and `ÉcrireLedger` the results were identical to `name_words`.
- `prior_capabilities` repeats the `ls-tree -rz` blob parse already written inline in `search_inputs` (around line 1469).

## 2. What I checked and found true

**C1, "no blocking verdict":**
- The `capability:` lines don't change the exit status of `changed`.
- `--staged` and `--range` skip `changed()`, so leads are never printed twice.
- No other script parses the output of `changed`.
- Staged and committed views give the same leads (the test passes).
- Unchanged functions are skipped: their `ast.dump` shape ignores line numbers.
- A function is never reported as its own counterpart (same id at the same path is excluded).

**C2, ownership rule (GND 0.7.1):**

| Writer | Result |
|---|---|
| Owner module | exit 0 |
| Other component's module | exit 1, binding `{'$writer': 'src/app/adapter.py'}` |
| New file in another component | exit 1 |
| Tuple-target store (other component) | exit 1 |
| Annotated `self.allocation_counter: int = 0` (other component) | exit 1 |
| Read only | exit 0 |

- The base view can't hide a new violation in an added file: added files are dropped from the base graph (their override is `None`).

**Other checks:**
- `pytest tests/test_commit_checks.py -k "capability or ledger"`: 3 passed.
- Deep-expression crash: `ast.dump` raises `RecursionError` above about 988 chained `+` terms. The existing `import_nodes` already fails at 991, so this is essentially pre-existing, not new.
- The diff edits the red-first test's assertions (`results` → `rows`, `writer` → `$writer`). That matches the existing `rules_check` JSON output, but the phase record should note the edit.

**Standing-check matchers tried:**
- Camel-case regex: the six names listed in S1.
- `ls-tree` parse: read against git's documented `-z` format.
- `ast.Store` attribute detection: the tuple, annotated, augmented and read inputs in the C2 table.

## 3. What I could not check

- **The full commit gate with `project_rules` on.** It needs GND's install metadata in the fixture. I ran `rules_check` directly and the index step through `check.py --staged` instead.
- **How slow `prior_capabilities` is on a large repository.** It reads and dumps every indexed module at the base on each qualifying commit. I didn't measure hook latency.

I left the probe scripts in `/tmp` (`p4_probe_*.py`, `ci_before_p4.py`) and didn't change anything in the repository. A copy of this review is in the plan file.

VERDICT: CHANGES_REQUESTED
