The approved claims fail for valid Python: in three cases the tool suggests, accepts and retains a handler that the lookup never calls. Every file matched its SHA-256 in the brief before I read it, and the repository is unchanged: my probe projects and scripts are only in `/tmp/p5r1`.

## 1. Findings

**F1: Writes through an alias, another module or `dict.update` do not stop a stage-table suggestion.** Blocking, breaks C1. The code is at `skills/components/scripts/python_reach.py:1017-1030` (`other_table_writes`) and `:1040` (the plugin copies are identical).

`other_table_writes` only notices writes where the table's own name appears in that module: `STAGES[...] = ...`, `STAGES.update(...)` or `STAGES |= ...`. It misses these three:
- an alias in the same module: `table = STAGES; table["trim"] = uppercase`;
- a write from another module: `stage_table.STAGES["trim"] = stage_table.uppercase` in `plugin.py`;
- an unbound-method call: `dict.update(STAGES, trim=uppercase)`.

In all three, `--suggest-context` still offers `register stage_table:trim`.

Reproduce with `/tmp/p5r1/lit/stage_table.py`: the example with `override()` doing `table = STAGES; table["trim"] = uppercase`, and `dispatch` reading `STAGES["trim"](value)`. Feed the suggested context back with `--context` and the result is `stage_table:trim conditionally-retained` with spans `[7:18-7:22, 14:11-14:32]`. Running the module shows `STAGES['trim']` is `uppercase`, so `trim` is never called through that lookup.

The consequence: `reach.md` says "Duplicate keys and unmodeled writes leave the lookup unresolved", and these inputs contradict it. A dead handler gets a declared, validated retention. The test file has no case with an unmodeled write.

**F2: Calling the decorator factory anywhere other than a recognised module-level decoration does not count as a second registration.** Blocking, breaks C1 and spec D5 ("an ambiguous binding receives no declarative suggestion"). The code is at `python_reach.py:1043-1060`.

`module_registrations` counts only `@factory("key")` on a module-level function with one decorator. Two valid inputs re-register the key and still get a suggestion for `double`:
- `register("double")(increment)` at module level;
- `class Plugins:` with `@register("double") def triple(...)`.

With the context applied, the first returns `decorator_registry:double conditionally-retained`. At runtime `HANDLERS["double"]` is `increment` in the first case and `Plugins.triple` in the second. The test `test_dispatch_suggestions_withhold_ambiguous_registration` only covers two module-level decorations with the same key.

**F3 (style, no wrong result): malformed declarations now give a less useful error.** At `python_reach.py:1200`, `row["callable"]` is read before field validation. A declaration without `callable` now fails as incomplete with the reason `'callable'` instead of `invalid fields for read declaration`. A non-object declaration fails with `string indices must be integers`. The exit is still status `incomplete`, code 2.

**F4 (style):** `dispatch_gap_groups` gets its group by matching the start of a reason string it built itself (`reason.startswith("external call ")`). No input I tried breaks it.

## 2. What I checked and found true

- **README numbers:** both examples reproduce them. Without context there is no result; with context the target is `conditionally-retained`. Distinct gaps are 4 for the stage table and 6 for the decorator registry. Unsupported dispatch (the `dynamic getattr` and `unresolved call` rows) stays in the gaps with context applied, and the snapshot is the same before and after.
- **Suggestion spans:** the register spans point at the table value `trim` (7:18-7:22) and at the decorator call (9:1-9:19). The read spans point at the full lookup call. Each committed `.context.json` matches what the tool suggests.
- **C2 counts:** `unique_gaps` equals the number of distinct (root, owner, site, reason) rows by construction. Two reasons at one span both stay as rows; the examples show this at 10:11 with "implicit Subscript" and "unresolved call".
- **C2 inspector:** `inspect_dispatch` keeps one selectable candidate whose command matches exactly. It builds a `Snapshot` from the committed `HEAD` tree. It passes a single `entry` or `script`, with `console=[]` and no context, so the worker adds no `pyproject.toml` consoles or profiles. GND runs only when `--dispatch-root` is given. `test_dispatch_inspection_queries_only_the_selected_committed_root` passes, along with 7 focused `-k dispatch` tests.
- **Matchers tried against inputs the fixtures lack:**
  - `other_table_writes`: alias, cross-module write and `dict.update` (broken, F1); global rebind inside a function (no suggestion).
  - `table_reads` scope: a lambda parameter and a comprehension variable named `STAGES` (no suggestion).
  - `assigned_tables` and `bindings`: a handler name rebound under a module-level `if` (no suggestion).
  - `module_registrations` decorator counting: an extra factory call and a class-body decoration (broken, F2).
  - `getattr` detection: the examples only.
- **Earlier context files:** a `<module>` callable never passed the old `declarations()` check (`Index.functions` has no `<module>` entries), so the new branch cannot change how an earlier valid context validates.
- **Plugin copies:** `build_plugins.py --check` exited 0. The plugin copies of the scripts are byte-identical to `skills/`.

## 3. What I could not check

- I did not review the 430-line regenerated `.devtools/reach-evidence.json` against the new reasons. More rows per span and the new `dynamic getattr` reason may change gap counts seen by existing reach-gate baselines.
- I did not run the full suite: the project keeps it for the milestone close.
- I did not open `review.md` or `review.log` in the round folder, to keep this review independent.

VERDICT: CHANGES_REQUESTED
