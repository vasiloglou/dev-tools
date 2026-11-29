# Phase 1 spec: the index sees a script that runs another

## 1. Status

Draft, awaiting owner review. Not implementable: the plan is not approved, and D1 to D8
below are open. Amended on 2026-11-28 after review `plan-r1` (its F1 to F6) and again
after `plan-r2` (its F1 to F6); the bytes as amended after `plan-r2` are unreviewed.

## 2. Provenance

- Derives from `notes/held-by-checks-plan.md`, sections 2 ("Phase 1"), 4 ("Phase 1") and
  9, as written on 2026-11-28, and from issue 39 as kept in `notes/issues-2026-11-28.md`.
- Written with `start-milestone` (installed dvt-milestone 0.1.7) against the code at
  `d878631`, which is `origin/main`. Every line number below is of that commit.
- Review `notes/reviews/plan-r1` read this spec at SHA-256 `dff2d824a704bcdd…` and
  returned six findings about it; `notes/reviews/plan-r2` read the amended spec and
  returned six more. Each is answered in its round's `FINDINGS.md`. The bytes as amended
  after the second round carry no review opinion.
- No earlier phase record exists in this milestone.

## 3. Obligations (the step 0 harvest, as far as planning can take it)

`process-phase` harvests again when the phase starts; a row it adds is added here.

| # | Obligation | Source | Discharged in |
|---|---|---|---|
| H1 | Read `importlib.util.spec_from_file_location(...)` and `runpy.run_path(...)` whose path is a literal or built from literals, and a `subprocess` call whose argument names a sibling `.py` file, without running anything | issue 39; plan O39.1, P1.1 | 6.1, 6.2; T1 to T4 |
| H2 | Record each as an edge marked as a run-time load, so `uses`, `used_by` and the flow check can count it and `review` can tell it from an import | issue 39; plan O39.2, P1.3, P1.5 | 6.3 to 6.5; D3, D4; T7 to T10 |
| H3 | A path computed at run time stays invisible, and the docs say so | issue 39; plan O39.3, P1.2 | 6.2 (the lead), 6.7; T5, T6 |
| H4 | Three of the issue's five loads go through a setting (plan X1) | plan section 3, baseline | D1; 6.6; T11 |
| H5 | For a project with no load: the catalog, the graph page and the module pages are byte for byte those of `d878631`, and the facts document differs by the declared types alone (D2) | plan P1.3, P1.4; S0.1 | 6.3, 6.4; T12 |
| H6 | A cache written before this change is not read | plan P1.7 | 6.1; T13 |
| H7 | dev-tools' own index: three edges read from the code, two stated, 0 rows under "Flow steps that no earlier step imports" | plan P1.8, C1, section 9 | 6.8; T14 |
| H8 | Whether `rules_check.py` at 0.1.9 reads a facts document with a fact type it does not know is tested, not assumed | plan section 5 | T15 |
| H9 | The gates of plan section 9, "every" and "1" | plan section 9 | 8, last rows |
| H10 | The seven standing design rules and S0.1 to S0.8 | plan section 0 | 4 |
| H11 | `subsystem.release`, `subsystem.rule_check` and `subsystem.phase_status` state their loads in `notes:`, which nothing checks | issue 39; `.devtools/components/COMPONENTS.md` | 6.8 |

## 4. The standing rules, bound to this phase

| Rule | Bound to |
|---|---|
| A script change comes with a test | `components_index.py`: the new `run_loads`, `resolve_loads`, and the changed `file_facts`, `cache_stamp`, `module_inventory` and the `review` loop that unpack its row (lines 502 and 1595: a seventh element breaks both as they are), `module_graph`, `component_graph`, `relations`, `rewrite`, `graph_text`, `facts`, `review`, `show`, `changed`, `validate`. Each has a case in section 8 that fails at `d878631` |
| The plugins are rebuilt, and released under a new version | `skills/components/` changes: `release_plugins.py bump` (to 0.1.10 from a released 0.1.9), and the `build_plugins.py --check` gate |
| A wording change says what prompted it | Each sentence changed in `skills/components/SKILL.md` and its references names issue 39 and the baseline row of plan section 3 in the record |
| Shared skills stay general | The sentences describe two generated lines, one field, one fact type and one group of `review`, for any project whose scripts load one another. Nothing names dev-tools' own scripts |
| Both agents read the same file | `skills/components/SKILL.md` and three references change. They name commands and catalog fields, with the paths they have today. Checked for each tool: no new path, no `${CLAUDE_PLUGIN_ROOT}` use, no change to how the skill is invoked |
| Captures on the site are real output | `docs/components.html`: the capture of an entry and of `review`, if either shows a changed line, is retaken from a run in the scratch project the page's captures come from, or the record says which run |
| The page that describes it is updated too | `docs/components.html` (the generated lines, the field, the group), `docs/rules.html` (the fact type) |
| S0.1 | T12; and the existing tests of the index, unedited, except the ones D4 names. One named exception: the facts document of every project declares the new fact types (D2) |
| S0.2 | The phase adds no import and no load to any script. It reads loads; it makes none |
| S0.3 | Each of T1 to T23 is run at `d878631` first and its failure pasted into the record, except two that pass there by construction and are shown red by a named change to the new script instead: T12a, against a copy that prints `- runs: (none)` for an entry with no load; T17, against a copy with the guards on the argument's shape removed, where it must show a traceback. T12b fails at `d878631` as the others do |
| S0.4 | The record lists issue 39 as fixed by the phase's commits. Nothing is posted |
| S0.5 | Does not apply: the phase adds no rule a project is held to. `validate` refusing a false statement (6.6) is at an enforcement point that exists, `--check`, which the pull-request job and dev-tools' gates already run |
| S0.6 | The catalog (new reader, old file: no `runs:` lines, written on the next `write`; old reader, new file: the script at `plugins-v0.1.9` keeps `runs:`, `run_by:` and `also_runs:` as authored fields and `--check` says stale, which T16 shows). The facts document (T15). The cache (T13) |
| S0.8 | Does not apply: the phase adds no judgement. It adds two fact types a rule can read (`component_runs`, `module_runs`), gathered by the index script from the source (plan S0.8, added 2026-11-29) |
| S0.7 | The loads a file holds are kept in the cache as JSON rows and read back as rows. No generated line is parsed to recover an edge: `rewrite` strips the generated lines and writes them again from the graph |

## 5. Goal

`components_index.py write` in a project where a module loads or runs another module of
the index, by a path built from `__file__` and literals, exits 0 and writes the edge into
the catalog and the graph page; `facts` holds it as its own fact type; `review` exits 0
and lists neither the loaded component as imported by nothing nor a flow step it explains.
In a project with no such load, every generated file is byte for byte that of `d878631`,
and the facts document differs by the declaration of the new types alone (D2). `--check` exits 1 for an entry that states a load the code gives
no place for.

## 6. Design

### Reuse

| Capability | Searches | Found | Decision |
|---|---|---|---|
| Read what a module loads from its source | `search import graph edges uses used_by`; `search run another script subprocess runpy`; `git grep -n -E "spec_from_file_location\|runpy"` | `components_index.py`: `import_nodes` (693), `raw_imports` (705), `resolve_imports` (718). Nothing reads a call | `adapt`: a reader beside `raw_imports`, of the same shape (rows a cache can hold), and a resolver beside `resolve_imports` |
| Keep what was read from a file | the same | `file_facts` (525), `cache_stamp` (569), stamp 7 | `adapt`: one more element in the row, stamp 8 |
| Edges between components | the same | `module_graph` (744), `component_graph` (768), `relations` (788), `direct_edges` (803) | `adapt`: the same functions carry a second map |
| Print them | the same | `rewrite` (850), `graph_text` (872), `show` (1720) | `adapt` |
| Give them to a rule checker | the same | `FACT_TYPES` (1384), `MODULE_FACTS` (1399), `facts` (1406) | `adapt` |
| Leads | the same | `review` (1535) | `adapt` |

No new module. `components.index` is `canonical` and is extended in place.

### 6.1 Reading the loads: `components_index.py`, about 90 lines

```python
def run_loads(tree: ast.AST) -> list:
    """The scripts a module loads or runs by path: [line, how, steps], steps None when unread."""
```

- `how` is `'loads'` for `importlib.util.spec_from_file_location`, `'runs'` for
  `runpy.run_path` and for `subprocess.run`, `Popen`, `call`, `check_call` and
  `check_output`. The call is recognised by its dotted name as written, and by a name
  bound by `from importlib import util`, `from importlib.util import
  spec_from_file_location`, `from runpy import run_path`, `from subprocess import run`
  and the like, read from the module's own imports.
- The path argument: `spec_from_file_location`'s second positional or `location=`;
  `run_path`'s first or `path_name=`; for `subprocess`, one element of a list or tuple
  written out in the call as the first positional or `args=`: the first element, when it
  is itself a path in the grammar (the script is the program), or, when the first
  element is `sys.executable` or a string literal whose last part is `python`, `python3`
  or `python3.N`, the element after the interpreter's own options. The options skipped
  are a fixed list of string literals: `-u`, `-B`, `-E`, `-I`, `-O`, `-OO`, `-s`, `-S`,
  `-q`, and `-X` or `-W` with the element after it. A literal `--` ends the options: the
  element after it is the script (`python3 -B -- script.py` runs the script; review
  `plan-r3`, F16). Where what follows is `-c`, `-m` or any other literal starting with
  `-`, Python is not running a file: no edge and no lead. A path handed to any other program (`["cat", path]`, `python-config`) is data:
  no edge and no lead.
- **A wrapper in the same file (D8).** A call to a function defined at module level in
  the same file, which passes one of its own parameters unchanged as the first
  positional of a recognised `subprocess` call, is read as that call, with the caller's
  argument in the parameter's place. One level; a wrapper of a wrapper is not followed.
- **The grammar of a path that is read.** Nothing outside it is read.

  | Production | Meaning |
  |---|---|
  | `__file__` | the module itself |
  | `Path(p)`, `pathlib.Path(p)`, `PurePath(p)`, `str(p)`, `os.fspath(p)` | `p` |
  | `p.resolve()`, `p.absolute()`, `os.path.abspath(p)`, `os.path.realpath(p)` | `p` |
  | `p.parent`, `os.path.dirname(p)` | one folder up |
  | `p.parents[n]`, `n` an integer literal | `n + 1` folders up |
  | `p.with_name("x")`, `"x"` a string literal | the sibling `x` |
  | `p / "a"`, `p.joinpath("a", ...)`, `os.path.join(p, "a", ...)`, each a string literal | into `a`; a literal may hold `/` |
  | `NAME` | the one assignment to `NAME` in the function the call is in, when there is exactly one there and its value is in this grammar. A `NAME` that is a parameter of that function, or is assigned there more than once, is unread, whatever the module binds. Only a `NAME` the function neither takes nor assigns is looked up at module level, on the same terms |

  A path is read only when it reduces to `__file__` followed by steps. `steps` is a list
  of `['up', n]` and `['down', 'a/b.py']`, which does not depend on where the file is, so
  the cache, which finds a file's facts by its content, can hold it.
- A recognised call whose path is not in the grammar gives a row with `steps` None: the
  lead of 6.5. For `subprocess`, the rule above first picks the script element, after a
  wrapper's parameter is replaced by the caller's argument; where the program is Python
  and that element is any expression outside the grammar (a setting, a parameter), the
  row is unread. That is what `rules_check.py` 416 and 692 are: `[sys.executable,
  str(script), ...]` with `script` from `SETTINGS`. Where the program is not Python and
  not a path in the grammar, there is no row, unless the first element is a string
  literal ending in `.py` with no `__file__` behind it, which is the lead of 6.2.
  `subprocess.run(["git", ...])` gives no row.
- A path that reduces to `__file__` with no steps, or resolves to the file itself, is a
  module starting itself: no edge and no lead.
- `file_facts` returns a seventh element, the rows; `cache_stamp` starts with 8. Every
  caller that unpacks the row is changed with it (`module_inventory`, `review`).
  `text_loads(text, name)` reads a file as it was at another commit, as `text_imports`
  does.

```python
def resolve_loads(rows: list, path: str, available: set[str]) -> tuple[dict[str, list[int]], list]:
    """(each module of `available` the rows reach from `path`, with the lines of the calls
    that reach it, and the rows that are unread)."""
```

Applied to the file's own path with `PurePosixPath`. More `up` than the path has folders,
or a result not in `available`, gives no edge and no lead. The first element of the
result is a map from each target to the lines of the calls that reach it, so the graph
keeps where an edge comes from: `evidence` for an edge is its lowest line, and two calls
to one sibling are one edge.

### 6.2 What is not an edge

A literal with no `__file__` behind it (`"scripts/build.py"`) is relative to the working
directory of a run, which the source does not say (D5). It is a lead, not an edge.

### 6.3 The graph

`module_graph` returns a third map, `loads`, path to sorted targets, and a fourth, the
unread rows by path. `component_graph` takes `kind='imports' | 'loads'`. `relations` adds
`runs` and `run_by` to each component and `members_runs` to a subsystem only if D3 rules
the lines in. Import edges, `direct_edges` and `cycle_groups` are untouched: a loop is a
loop of imports (D4).

### 6.4 The generated lines and pages (D3)

As proposed, in an entry, after `used_by`, and only when not empty:

```
- runs: plugins.build
- run_by: plugins.release
```

`GENERATED` gains `runs` and `run_by`. An entry with neither gets neither line, so a
project with no load sees no change (H5). `graph.md` gains, under a component that runs
another, `#### a => b (runs)` with up to three `` `source => target` `` lines; nothing is
added under a component that does not. `show` adds `runs:` and `run by:` to each module.

### 6.5 `facts`, `review`, `changed`

- `facts` (D2, as proposed): `FACT_TYPES['component_runs'] = ('{Component} runs
  {Component}', (('caller', 'component'), ('callee', 'component')))`, and
  `MODULE_FACTS['module_runs'] = ('{Path} runs {Path}', (('runner', 'path'), ('run',
  'path')))`. `component_runs` is declared in `types` for every project and
  `module_runs` under `--modules` only, as the module types are today; each declared
  type has its key in `facts`, with an empty list where there is no load (the existing
  test at `tests/test_tools.py:821` holds the two key sets equal). A rule a project wrote about `component_runs` keeps a
  vocabulary to be tested against after its last offending load is removed
  (`rules_check.py` refuses an example that names a type the project's `types` lacks,
  line 884). The declaration is the one change a project with no load sees (H5, S0.1's
  named exception). `evidence` gains `component_runs` when there is a row.
- `review` (D4, as proposed):
  - "Components nothing in the package imports (an entry point, or unused?)" becomes
    "Components nothing in the package imports or runs (an entry point, or unused?)", and
    leaves out a component with a `run_by`;
  - "Flow steps that no earlier step imports (wrong order, or reached another way?)"
    becomes "Flow steps that no earlier step imports or runs (…)", and counts a load.
    `review` prints a heading for an empty group too (lines 1707 to 1713), so every
    project sees the two renamed headings and the two new ones: the named exception to
    S0.1 that D4 rules;
  - "Retired components that are still called" counts a load, and the group "nothing
    calls (ready to remove?)" leaves out a retired component that something runs, so one
    component is never in both;
  - a new group, last but one: "Run-time loads the script cannot read (a setting, a
    computed path)", one row per unread row: `path:line (component): how`.
- `changed`: a load added by the change to a retired component warns as a new import
  does.

### 6.6 A load the code does not show (D1)

As proposed, an authored field on a component entry:

```
- also_runs: components.index, phase.state
```

`validate` refuses it, and `--check` exits 1, when an id is not a component of the
catalog, when it is the entry itself, or when no module of the entry has an unread row.
The last is what ties the statement to the code: a statement needs a place in the source
that could make it true. An id in `also_runs` joins the entry's `runs` and the target's
`run_by`, and `review` lists it under a new group, "Run-time loads an entry states and
the code does not show", so a reader always sees which edges nothing read. In `facts` it
is a `component_runs` row; `evidence` marks it `stated`.

`also_runs` joins `CHECKED`; it is not in `DATING` (stating a load is not a reread).

### 6.7 Normative text and its one home

What the script reads, and what it cannot, is stated once, in
`skills/components/references/build.md` (where `uses` and `used_by` are explained). The
SKILL, `review.md`, `rules.md` and `docs/components.html` cite it.

### 6.8 dev-tools' own index

- Read from the code after `write`: `plugins.release` runs `plugins.build`;
  `migrate.from_gsd` runs `sync.copies`; `phase.state` runs `phase.coder_pool`.
- Stated: `components.rules` gets `- also_runs: components.index, phase.state`.
- The three subsystems' `notes:` lose "which the import graph cannot see" and keep what
  the load is for. Each gets a `reread:` line dated by this phase.
- Expected, not yet observed: `review` lists 7 components under the renamed first group
  (the five that are run are gone), 0 flow steps, 4 unread loads (`rules_check.py` three
  times, two of them through its wrapper `run()` if D8 is ruled as proposed, and
  `phase_tool.py:1299` once), 2 stated loads. `review_tool.py:560` starts itself and is
  in no group.

## 7. Decisions

Every row is open.

| # | Question | Readings and their cost | Proposed |
|---|---|---|---|
| D1 | A load whose path comes from a setting (plan X1) | **Stated in the entry (`also_runs`), refused where no module has an unread load, listed by `review`:** dev-tools' own `subsystem.rule_check` flow is checked; one authored field more; a stated edge is not proof the load reaches that target. **Invisible, with the lead only**, as the issue's last paragraph says: nothing authored; 2 flow steps and `components.index` and `phase.state` stay listed as reached by nothing, for good. The readings differ on the exit of `--check` only for an entry that carries the field | Stated |
| D2 | The facts | **A type of its own, `component_runs`, declared in every project and empty where there is no load; `component_uses` and the cycle facts stay imports:** a rule a project wrote judges what it judged; a rule about layers does not see a run; every project's facts document gains the declaration, which is the exception to S0.1 this row names. **The type only where there is an edge:** no document changes for a project with no load; a project loses the means to test its rule when the last load is fixed (`plan-r1`, F6). **Loads join `component_uses`:** one type; a project's `area_must_not_use` rule can exit 1 after an update for a load that was always there | Its own type |
| D3 | Where the edges are printed | **Two lines of their own, `runs` and `run_by`, only when not empty:** `uses` keeps its meaning and its bytes. **Marked inside `uses`** (`plugins.build (runs)`): one line; every reader of a `uses` value meets a new token | Two lines |
| D4 | Which groups of `review` count a load | **The first group and the flow group, with their titles changed to say "imports or runs"; retired-and-still-called; not the loops:** each title stays true; two printed lines change for every project, which S0.1 allows only by this row. **Count them and keep the titles:** no line changes, and a title says "imports" over rows decided by runs | Count, and change the two titles |
| D5 | A literal path with no `__file__` behind it | **A lead, never an edge:** a wrong edge is not written; a project that starts `scripts/x.py` from its root states it with `also_runs`. **An edge when the file exists at that path from the root:** more is seen unaided; wrong where the working directory is not the root | A lead |
| D6 | On for every project, or behind a setting | **On:** the index was wrong without it; a project with a load sees `--check` exit 1 until `write`, once. **A setting, off by default:** no project's check changes; dev-tools turns it on and most projects never learn of it | On |
| D7 | Loads made from test files (`outside_importers`, `show`'s "imported from tests and scripts", the group "Test files that import one component only") | **Left out:** the issue asks for the package's own edges; the phase stays one reader and one graph. **Read too:** `show` says which tests run a script, and the test group gains rows in every project whose tests start scripts | Left out |

| D8 | A `subprocess` call made through the file's own wrapper (`plan-r1`, F2: `rules_check.py` 416 and 692 call its `run()`) | **One level is followed, where the wrapper passes its parameter straight through:** wrappers of `subprocess.run` are common, and without this the reader sees neither of those two calls, as an edge or as a lead; about 20 lines more and one more way to be wrong. **Not followed, and the docs say so:** the reader stays a reader of calls by name; `components.rules` keeps one unread load (line 818), which is enough for its `also_runs` to be accepted | One level |

## 8. Tests

In `tests/test_tools.py` with its `project` fixture unless another file is named. Each
runs the script as a subprocess and names the exit.

| # | Case | Expected |
|---|---|---|
| T1 | `a.py` holds `importlib.util.spec_from_file_location("b", Path(__file__).resolve().with_name("b.py"))`; `write` | exit 0; `- runs:` under `a`'s entry names `b`'s component, `- run_by:` under `b`'s names `a`'s |
| T2 | `runpy.run_path(str(ROOT / "pkg" / "b.py"))` with `ROOT = Path(__file__).resolve().parents[1]` | exit 0; the edge |
| T3 | `subprocess.run([sys.executable, str(HERE / "b.py"), "show"])`, and once each for `Popen`, `call`, `check_call`, `check_output`, a tuple, `args=`; once with `"-u"` before the path; once with `"-B", "--"` before the path; once with the path first; once as `phase_tool.py` writes it, `script = HERE / "b.py"` inside a function and `str(script)` in the call | exit 0; the edge, eleven times |
| T4 | One case per production of the grammar of 6.1, per way of naming each call (dotted, `from … import`), and per way of passing the path (`location=`, `path_name=`, `args=`, positional) | exit 0; the edge each time |
| T5 | The path is `SETTINGS["x"]`; a function argument; an f-string with a name; a name assigned twice at module level; a name assigned twice inside the function; a name that is a parameter and also assigned once at module level; a bare literal `"scripts/build.py"` with no `__file__` behind it (D5) | exit 0; no edge; `review` names `path:line` under the unread group, seven times |
| T6 | A readable path to a file that is no module of the index; to a file that does not exist; `parents[99]`; `["cat", str(HERE / "b.py")]`; `[sys.executable, str(Path(__file__).resolve()), "_watch"]`; `[sys.executable, "-c", "-1", str(HERE / "b.py")]`; `[sys.executable, "-m", "x", str(HERE / "b.py")]`; `["python-config", str(HERE / "b.py")]` | exit 0; no edge, no lead |
| T7 | `facts` and `facts --modules` in T1's project | exit 0; one `component_runs` row, one `module_runs` row; `component_uses` empty; `evidence` holds the row's source line; with a second call to `b` on a later line, still one row, with the first line |
| T8 | `review` in T1's project | exit 0; `b`'s component is not under the first group; the title says "imports or runs" |
| T9 | A subsystem whose `flow: x.a -> x.b` is explained by T1's load; `review` | exit 0; 0 rows under the flow group |
| T10 | `b`'s component is `deprecated`; `review`, and `changed --base` over a change that adds the load | exit 0 each; the "still called" group names it and the "nothing calls" group does not; `changed` warns as for a new import |
| T11 | `also_runs:` naming an unknown id; naming the entry itself; on an entry with no unread load; on an entry with one | `--check` exit 1, 1, 1, 0; in the last, `review` lists it as stated, `facts` holds the row and its `evidence` says `stated` |
| T12 | The fixture project, which has imports and no load: `write`, `facts`, `facts --modules` | T12a: every generated file equals the bytes the script at `d878631` writes (read from git into a scratch folder and run there), apart from the headings of `review`, which is not a generated file. T12b: `facts` equals that script's document with `component_runs` declared and its empty list added, and `facts --modules` with `module_runs` as well; nothing else differs |
| T13 | `tests/test_index_cache.py`: a cache file with stamp 7 and six-element rows, then `write` in T1's project | exit 0; the edge is written; the cache now has stamp 8 |
| T14 | `tests/test_own_index.py`: dev-tools' own catalog | the three read edges and the two stated ones are in `COMPONENTS.md`; `review` has 0 flow rows |
| T15 | `rules_check.py` as it is at `plugins-v0.1.9`, read from git, loaded as a module, and its `read_facts` and `vocabulary` called in T1's project against this phase's `components_index.py`: no GND is needed, so the case never skips. Where GND is installed, `check` is run as well | both return, with `component_runs` in the vocabulary; `check` exits 0 |
| T16 | `components_index.py` as it is at `plugins-v0.1.9` run with `--check` over a catalog this phase wrote with `runs:` lines | exit 1 and the stale message; no traceback |
| T17 | Hostile calls: no argument; `**kwargs`; a starred list; a nested list; a bytes literal; `parents[-1]`; `parents["a"]`; a name that is assigned to itself | exit 0; no edge; no traceback |
| T18 | `changed --base` and `facts --base` over a change that adds a load: the base's graph has no edge, today's has it | exit 0; `facts --base` has 0 `component_runs` rows and `facts` has 1 |
| T19 | `search` for a word of `b`'s entry in T1's project, twice (a cold cache, then the cache with seven-element rows) | exit 0 both times; the hit |
| T20 | `show` of `a`'s component in T1's project | exit 0; `runs:` names `b`'s module; `show` of `b`'s has `run by:` |
| T21 | `graph.md` after `write` in T1's project | holds `#### a => b (runs)` and the source line under it |
| T22 | A project with no load and a rule whose failing example is a `component_runs` row: `rules_check.py`'s `vocabulary`, and `test` where GND is installed | the type is in the vocabulary; `test` does not report an unknown fact type |
| T23 | A wrapper: `def run(command, what): return subprocess.run(command)` and `run([sys.executable, str(HERE / "b.py")], "x")`; the same with the path from `SETTINGS`; a wrapper that changes its parameter first; a wrapper of a wrapper | exit 0; the edge; an unread lead at the caller's line; nothing; nothing |

Branch table against cases: each production (T4), each call kind (T1 to T4), a name
bound in a function (T3, T5), read and unread (T5), resolves and does not, data and a
self-start (T6), every place an edge is printed (T1 catalog, T7 facts and evidence, T20
`show`, T21 graph), the two retired groups (T10), stated and refused (T11), no load at
all (T12, T22), old cache and its readers (T13, T19), a wrapper (T23), a file at the
base (T18). The gates of plan section 9 for "every" and
"1" are run after the tests and their exits recorded.

## 9. Out of scope for this phase

- Loads made from test files (D7), and from files the index does not count.
- Any language but Python; a load by module name (`importlib.import_module`,
  `python -m`), which is an import by another spelling and a separate question.
- Following a path through a function call, a dictionary or a setting.
- Loops of run-time loads in the cycle facts.
- The other five phases' work on the same script.
- A review of dev-tools' index beyond the entries this phase edits.

## 10. Size

Estimate at write time, after `plan-r1`: about 230 source lines in `components_index.py` (the reader 130,
the graph and printing 50, `facts`, `review`, `changed` and `validate` 50), about 420 test
lines, about 40 lines of skill text and 30 of the site. Measured at record time.

## 11. Approval instrument

This prose. No fixture corpus is authored first.
