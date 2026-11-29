---
milestone: held-by-checks
station: "phase-1"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-1
date: 2026-11-29
gates:
  - command: "uv run --no-project --with pytest python -m pytest tests/test_tools.py tests/test_index_cache.py tests/test_own_index.py -q -p no:cacheprovider"
    exit: 0
    output: "246 passed, 3 skipped in 280.77s (0:04:40)"
  - command: "python3 devtools/build_plugins.py --check"
    exit: 0
    output: "(no output)"
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "(no output)"
  - command: "python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base d878631 --strict"
    exit: 0
    output: "changed against d878631 (d878631): 55 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
slow_gate:
  command: "uv run --no-project --with pytest python -m pytest tests -q -p no:cacheprovider"
  exit: 0
  output: "630 passed, 3 skipped in 344.51s (0:05:44)"
evidence:
  - path: .planning/milestones/held-by-checks/notes/phase-1-spec.md
    sha256: 51ebb66c666e3b6a524a01cf92575809a2da4dc203b228aa3de004eaaae0dc3f
  - path: .planning/milestones/held-by-checks/notes/phase-1-red.txt
    sha256: 03df9d8acb1db3b5502c459b7cf65de34f9846392ba8633facc6cd8ddb16b845
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-1-r1/BRIEF.md
    sha256: ba9e034d86f33aa392a8f39562facb0e128c96beeda7f2391b92e15c3eb879a4
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-1-r1/brief.json
    sha256: 0e99ca5abd21a03aa8292615dc6eb770b20f4701498ea0e584eef305e57bb23d
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-1-r1/diff.patch
    sha256: ed0c28ec7c4da59607521d841b349e1a0c0ec113bc751432c2467bd46334fbc6
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-1-r1/review.md
    sha256: 2820fcdfa7582b572b039ae31eaa107d9b7b92a393b53bad77c6ce6e37061daf
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-1-r1/run.json
    sha256: a44b6f88b302d58b021b57f3ccd378c67a873bbb2b8a6e51a46a6070e6035290
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-1-r1/red.txt
    sha256: 5211a39be0fdbb7547c1e7d4d6a2c48be0bd102e746be25599099329a0d3b3fa
  - path: .planning/milestones/held-by-checks/notes/reviews/phase-1-r1/FINDINGS.md
    sha256: 8dd73da0fd2a19ad8910c952dec60a669261cc4f06d8a77c5fcd60d0fccc4dca
  - path: skills/components/scripts/components_index.py
    sha256: 6a84bb07e361862078e3860dd8d02482a760deff66b6336e2db0254a33daadbe
  - path: tests/test_tools.py
    sha256: 17dfa99e28f2fd7fb722cbb5e50ca515d808531ec1321b7f4988ede71fe92005
  - path: tests/test_index_cache.py
    sha256: 39f5235f9c2c902c64ba8932d467c2cb82e3f2a150646423076e52c1ed162276
  - path: tests/test_own_index.py
    sha256: 387301414384f6e5b21cb619bca778ab1d64ebb33735ff2a32f67fab974a00bb
  - path: skills/components/SKILL.md
    sha256: 0e939cadbe5184d3404823924231acd001b85834e3fdd78f847f9249a43ca188
  - path: skills/components/references/build.md
    sha256: 633901fb2ec35dc9dc26c4d7df19cc82ceb8a2b9d6e65044015740520b1a8216
  - path: skills/components/references/review.md
    sha256: fd8056656cc0a6f04ebc385ea41c3b4e2732c3a9a3eea8569d461110719d7741
  - path: skills/components/references/rules.md
    sha256: 6afec016d1cb39ae7fe61f3a236c917787dbfe1dcae4c3237ae2742bf77e58d3
  - path: docs/components.html
    sha256: db8d8649845893f0289c65fb90b807539fa50e6ded79ae319b7dead7a9d10056
  - path: docs/rules.html
    sha256: 8097859bd09af1fd67eb894eff15641b46823c412c0b2cb4b4dc4b0ebb43c0e3
  - path: .devtools/components/COMPONENTS.md
    sha256: 94e54003d07fd8b760923e98e11ae11edb0fd2bba8d7f207bb31c503047d273f
  - path: .devtools/components/graph.md
    sha256: 01caa7800bec1d98dab5d9784855b7309596481253b274988ea40ef7e0fb7b70
  - path: .devtools/components/modules/skills.md
    sha256: 37d02bfc4e98abd6bc6df59894a04c5698df0f3e34518cd8fb8076839a82c4a6
  - path: devtools/PLUGIN_VERSION
    sha256: fecf23c4b3c2c29381d4c14cacb998939eb53f5791b99ab7e4e0bc7972c44524
  - path: plugins/dvt-milestone/skills/components/scripts/components_index.py
    sha256: 6a84bb07e361862078e3860dd8d02482a760deff66b6336e2db0254a33daadbe
  - path: plugins/dvt-phase/skills/components/scripts/components_index.py
    sha256: 6a84bb07e361862078e3860dd8d02482a760deff66b6336e2db0254a33daadbe
---

# Claim

Phase 1 of `held-by-checks` is implemented on `claude/open-issues-bf5deb`, at `dc057f7` on
top of `dce37e4`: the component index reads one Python
script loading or starting another by its file path (issue 39), and the four gates above
and the whole suite exited 0 over the bytes this record binds. This record and the findings
ledger are in the commit after that one. Nothing is posted; issue 39 is not commented on
or closed.

The spec, `notes/phase-1-spec.md`, was approved by the owner on 2026-11-29 ("Approve as
proposed": D1 to D8 as proposed, the instrument its prose, no review of the spec) at
SHA-256 `f0dbf977…f690f53`. It has since gained its section 12, the findings met while
implementing (I1 to I21); the digest above is of the file with them.

## What shipped

- **The reader** (`skills/components/scripts/components_index.py`, 1,908 lines at the
  base, 2,423 now). `run_loads` walks a module's tree once and returns `[line, how,
  steps]` for each call of `importlib.util.spec_from_file_location`, `runpy.run_path`
  and the five `subprocess` calls whose command is a list or tuple that runs a script.
  The path is followed through `__file__`, string literals and the path calls of 6.1,
  and through a name bound once in the call's own function or in the module. A name is
  looked up the way Python finds it, scope by scope (`bind_names`); anything else is an
  unread row, never an edge. `resolve_loads` turns the steps into a module of the index.
- **The graph and the lines.** `module_graph` returns the loads and the unread rows
  beside the imports; `run_graph` gives the component pairs. `write` adds `- runs:` and
  `- run_by:` after `used_by`, only where there is one; `graph.md` gets a `=> (runs)`
  section per pair. An entry may state a load the source does not spell with
  `- also_runs:`, which `validate` accepts only for an entry that has an unread load.
- **Facts, review, changed, show.** `component_runs` is declared in every project and
  `module_runs` under `--modules`; `evidence` carries the file pairs, lines and whether
  the entry states the load. `review` counts a load in four groups and adds two. `changed`
  warns of a new load of a retired component, read or stated. `show` prints `runs:` and
  `run by:` where there is one. The cache stamp is 8.
- **dev-tools' own index.** Three loads are read from the code (`plugins.release` runs
  `plugins.build`, `migrate.from_gsd` runs `sync.copies`, `phase.state` runs
  `phase.coder_pool`); `components.rules` states two (`components.index`, `phase.state`),
  which go through a setting. `review` lists 4 unread call sites and 2 stated loads.
- **Text.** The one normative statement of what is read is in
  `skills/components/references/build.md`; the SKILL, `review.md`, `rules.md`,
  `docs/rules.html` and `docs/components.html` point to it. Plugins rebuilt at 0.1.10.
- **Tests.** 609 lines in three files: the thirteen functions of the spec's T1 to T23
  and twelve from the review round.

## Gate output (verbatim)

    $ uv run --no-project --with pytest python -m pytest tests/test_tools.py tests/test_index_cache.py tests/test_own_index.py -q -p no:cacheprovider
    ................s.ss.................................................... [ 86%]
    .................................                                        [100%]
    246 passed, 3 skipped in 280.77s (0:04:40)
    focused exit 0
    $ uv run --no-project --with pytest python -m pytest tests -q -p no:cacheprovider
    .....................................................s.ss............... [ 90%]
    .........................................................                [100%]
    630 passed, 3 skipped in 724.34s (0:12:04)
    full exit 0
    $ python3 devtools/build_plugins.py --check
    exit 0
    $ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict
    exit 0
    $ python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base d878631 --strict
    changed against d878631 (d878631): 55 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
    exit 0

The two pytest runs were one job; `components_index.py` (`6a84bb07…daadbe`) and
`tests/test_tools.py` (`17dfa99e…e92005`) had the same SHA-256 before and after it, the
digests bound above. After the owner's ruling on F8 one sentence was added to the field
table of `skills/components/SKILL.md` and the plugins were rebuilt; the three index
gates were run again (as printed above) and so was the whole suite, over the bytes this
record binds:

    $ uv run --no-project --with pytest python -m pytest tests -q -p no:cacheprovider
    630 passed, 3 skipped in 344.51s (0:05:44)
    full exit 0

The focused gate was not run a third time: no file it reads but that sentence's
changed, and the whole suite holds its three files. Python 3.14.4, macOS. The base of `changed` is `d878631`, the
merge the branch began from, so it also counts the planning files of `771928b` and
`dce37e4`. The project has no lint command and no rules file of its own, so
`rules_check.py check` is not a gate here.

The whole suite ran because the phase changes a script every project takes, and because
I chose to; no opt-in gate ran. `devtools/ci_local.sh` did not run: it is due before a
push.

**Red first.** The thirteen spec tests fail against the base code
(`notes/phase-1-red.txt`); they were written after the first code and then run against
`dce37e4` in a separate worktree, since removed (I1). The twelve review tests fail
against the bytes the round read (`notes/reviews/phase-1-r1/red.txt`).

## Measured

- A check with no cache over this repository, 8 runs each, alternating, medians:
  0.282 s with the released script (`plugins-v0.1.9`, which stops at "stale"), 0.416 s
  with this one: 1.48 times. The reader alone takes 0.096 s over the 12 Python files.
  No threshold was set by the spec; the review brief claimed "about twice" and the round
  measured 2.35 times before the repair.
- Size: 515 net lines in the script against the spec's estimate of about 230 (I14, I21).

## Adversarial review of the diff

One round, `notes/reviews/phase-1-r1`: Codex, read-only, effort high, through
`review_tool.py`, over the diff from `dce37e4` to the working tree. Verdict: changes
requested, 17 findings. One reviewer is one reviewer.

- All 17 were reproduced before any repair. Classed here, not by the reviewer: 7
  blocking, 8 hardening, 2 completeness. 14 fixed in code or text, each with a test seen
  to fail first (F15 by a changed writer, F16 by its assertion); F8 ruled by the owner
  and announced (below); F3 deferred (two readable paths stay
  unread, never wrong); F12 rejected (a test file an entry holds is a module of the
  index, as it was for imports; D7 leaves out test files no entry holds).
- The blocking ones were wrong edges: a name read through another scope's import or
  another function's `global`, `executable=` and `shell=`, a wrapper that changes its
  command, a parent taken after `..`; two tracebacks on legal source; and `changed
  --strict` exiting 0 for a newly stated load of a retired component.
- What the reviewer checked and found true: the 33 positive forms of T2 to T4; the cases
  that give nothing or a lead; the repository's three read and two stated edges and the
  four unread call sites, traced to their lines; `validate`'s refusals; a stamp-7 cache
  contributing no rows; byte-identical generated files for a project with no load.
- What it could not do: run the tests that create projects, write catalogs or use GND,
  under a read-only sandbox; retake the site capture.
- The repairs replaced the reader's lookup of names. Those bytes are unreviewed: no
  second round ran, and none was asked for. Every fixed row names `dc057f7`, the one commit
  that holds the phase with its repairs; no commit holds the bytes the round read.
- `review.md` was passed through `review_tool.py sanitize` (1 absolute path replaced);
  `review.log` is kept out of history by `.gitignore`.

My own audit against the spec's branch table, beyond the review: every row of 6.1's
grammar has a positive case (T4) and every "not read" row a lead or a nothing case (T5,
T6, the round's tests). Not held by any test: the 40-name limit's exact number, and
`async` functions as wrappers.

## Refactoring review

**Executed**, behind the same gates:

- The reader's three walks of a file (the imports table, each scope's bindings, the
  calls) became one, and `binding_table` and `own_nodes` gave way to `bind_names`. Same
  rows for every test; a third of the time.
- Decoding a file of another commit moved into `source_text`, which reads the declared
  encoding; `base_snapshot` no longer decodes on its own.

**Seen and deferred**, to the close sweep of this milestone:

- `show` reads the graph twice (`package_imports`, then `module_graph`) and keeps an
  owners table of the package alone, which is how F11 arose. One read would do. Left,
  because `show`'s lines for imports are held byte for byte by S0.1 and the change wants
  its own tests.
- `text_imports` and `text_loads` each parse the same text of a base file. Small (only
  files a change touched), so left.

## Boundary -- what this phase does NOT establish

- **Soundness has limits, stated in `build.md`.** The source is read as written. A
  command changed by a function it is handed to, options passed with `**`, a module
  attribute replaced at run time, and a name rebound through `globals()` or `exec` are
  beyond it. Within one file, a name used before its one assignment is read as that
  assignment.
- **Completeness is not claimed.** A comprehension target that shadows a name, a default
  argument, a name of an enclosing function, an alias of a call (`run = subprocess.run`),
  `os.exec*`, `python -m`, a shell string and any language but Python give no edge; most
  give a lead in `review`.
- **F8 / I12, ruled by the owner on 2026-11-29.** A catalog that already holds a line
  someone wrote under `runs` or `run_by` loses it at the next `write`: the two keys were
  free fields and are generated now. Asked "Keep `write` as is for an authored `runs` /
  `run_by` line and announce it in the release notes?", the owner answered "Yes,
  announce it". `write` is unchanged and nothing warns at run time. The SKILL's field
  table says so. The release's notes are made from commit subjects
  (`release_plugins.py`); the subject of `dc057f7` says the two keys are now generated,
  and its body carries the upgrade note.
- **I13, the owner's to rule.** The capture of `review` on `docs/components.html` shows
  the old heading, with a caption saying so; its project is not in the repository.
- **The repairs after the review are unreviewed**, and one reviewer is one reviewer.
- **GND.** The tests that use GND ran with `gnd 0.5.1`, the one on this machine's path,
  not the `v0.5.2` D26 names. Phase 1 adds a fact type and no rule; three tests are
  skipped by their own conditions.
- **CI.** Linux and the three jobs of `gates.yml` did not run. The script refuses a
  Python older than 3.11, as before this phase, so the `case` nodes it reads exist
  wherever it runs (checked: under 3.9 it prints that refusal).
- **Other projects.** No adopting project was indexed with this script. The claim "a
  project with no load sees the same files" rests on one fixture project (T12).
- **Issue 39** is answered in the tree and not on GitHub.
- The plan sentence that phase 1 is "about 230 lines" was wrong by a factor of two.

## Open questions

| # | Question | Target |
|---|---|---|
| P1.1 | F8 / I12, ruled and announced in `dc057f7`: the release's notes print subjects only, so the upgrade note in the body needs adding by hand at the tag | the release of 0.1.10 |
| P1.2 | I13: retake or keep the site capture | the owner |
| P1.3 | F3: read a name past a comprehension target and in a default argument | close sweep |
| P1.4 | `show` reads the graph twice (refactoring review) | close sweep |
| P1.5 | I10: the flow group's row text still says "imports" | close sweep |

## Refuted premises

- "The reader of the first implementation never names a file the script does not run"
  (my claim C1 and C2 in the review brief). Refuted by the round's F1, F2, F4, F5 and
  F6, each reproduced (`notes/reviews/phase-1-r1/red.txt`).
- "A cold check costs no more than about twice what it did" (claim C7). The round
  measured 2.35 times; after the repair, 1.48.
- "The tests would each fail if the behaviour were removed" (claim C5). F15 and F16
  showed two that would not.
