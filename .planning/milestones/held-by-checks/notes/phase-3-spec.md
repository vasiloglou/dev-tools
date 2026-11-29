# Phase 3 · Record component searches and check the change

## Scope and owner gate

Base `7ade622`, the merge of PR 58. The owner requested phase 3 of
`held-by-checks` with `auto=true` and authorized local commits starting with
the failing checks. Plan record 001 settles D6–D8, D13, D19, D20 and D22.
Phase 2 record 003 supplies the installed GND judge and its diagnosed
report reader. D26 selects the latest public GND tag at this gate:
`v0.6.0`. A fresh install reported `gnd 0.6.0` and judged the three shipped
hand-off rules on six examples, exit 0. Additional paid API budget is zero.

## Obligations, interfaces and acceptance stories

| Source | Operation and expected result |
|---|---|
| P3.1, O54.2, D7 | Ordinary search emits its current hits only. Explicit `search --record WORDS` creates one versioned JSON file in `<docs_dir>/receipts/<id>.json`, prints its id, and records the query, UTC time, actual displayed hits, full Git head and sorted counted module paths of this checkout. Concurrent identical searches have independent ids. |
| P3.2–3, P3.10, D19 | `changed --staged` checks exactly the index against HEAD. `changed --base REF` retains the working tree including untracked files. `changed --range BASE..TIP` judges each selected commit against its first parent. A violation already present on both sides is standing. A bad first commit stays visible when a later commit fixes it. A valid receipt names a commit ancestral to the judged revision, including itself. For a new module it must omit the path at search time. |
| P3.2, O54.3 | With `require_search: true`, counted new modules and modules grown by more than `growth_lines` added lines (default 50) need decisions. Count added lines, allowing zero as a threshold. New/grown modules also need an assignment. Existing working-tree index checks continue. A decision or override cannot grant a missing assignment. |
| P3.4, D8/D20 | Read versioned `<docs_dir>/decisions/<id>.json` with files, action (reuse/adapt/new), reason and receipt ids. Overrides in `overrides/<id>.json` name files and reason, plus a real DEC row when the project has a phase decision register. An override excuses only its files and is printed. No command-line exemption. |
| P3.5, O54.1/A, D6/D13 | `brief --write FILE --decision ID --file PATH` writes a JSON metadata line in a prose brief. `brief --check FILE` checks exactly one line, referenced decisions, receipts and intersection with allowed files; success prints SHA-256 of exact input. Opt-out prints one skip line, even with no brief. First and resumed coder invocations consume the same checked bytes. Phase plans' searched: entries resolve receipt ids when enabled. Milestone reuse tables describe those ids. |
| P3.6, O54.4 | Compare added public names to other components' definitions and normalized verb words in the staged view. Matching leads print independently of exit status. |
| P3.7 | Measure warm `changed --staged` against this repository with the requirement enabled, including the real GND process. Target under two seconds. |
| P3.8–9, P3.11–12, D22 | Ship editable GND guarded rules over changes and briefs, including override disjunction. Required judgments distinguish exit 1 (new mandatory finding) and exit 2 (judge unable to run). A project can change a remedy or level; a missing starter ID produces one diagnostic per run. Each rule has a nonvacuous positive and a negative example. Disabled projects have no GND dependency. |
| Plan sections 5, 6, 9 | Test phase-plan receipt lookup, both coder command lines, index cache and plugin settings, changed-rule reporting, strict index and generated plugin copies. Verify actual CLI outputs and regenerate affected web captures. |
| D4, O54.5 | Phase 6 owns installation of hooks and issue closure. Phase 3 delivers the checks. |

## Design and reuse

Component index searches on the merged tree: `search receipt module inventory`,
`git staged range changed facts`, `guarded rules baseline findings` and
`coder brief reuse plan`. Reuse `search`, `counted_modules`, the Git path and
blob readers, `public_names` and `name_words`; reuse the model, population,
baseline comparison, example and findings helpers in `rules_check.py`.
Extend `phase_tool.py check_plan_reuse`. The index owns observation and
recording, GND owns the judgment and the caller propagates its exit code.

Views read the receipts, assignments, decisions, overrides and module bytes
belonging to that view. Unstaged records cannot satisfy a staged change.
Historical views use Git data and installed tools. The working tree is never
switched to inspect a commit. Each comparison supplies full module sets on
both sides for GND's novelty calculation and change-local growth facts.
Use flat opaque record ids, paths relative to the project and explicit schema
versions. A project may store the rule overrides with its index. Its rules
are data and its project-specific text is retained in reports.

## Verification, compatibility and boundaries

The first executable acceptance check is `notes/phase-3-corpus/check.py`.
On the merged writer it exits 1 at the public search command, which rejects
`--record`. The table above fixes the remaining positive and negative cases.
The phase gates are that corpus, focused tests (including `tests/test_tools.py`),
a staged scratch repository demonstrating missing/late/prior search and no
GND, rule examples with GND, the timed warm check, rebuilt plugin comparison,
strict/changed index and the full suite. The local CI matrix precedes a push.

S0.1 preserves opt-out behavior. S0.2 keeps scripts portable and uses the
existing GND integration. S0.3 requires failing controls. S0.4 reserves issue
closure to the phase 6 merge. S0.5 uses the recorded D8 override. S0.6
preserves older projects and settings. S0.7 keeps scripts on structured
facts; S0.8 keeps judgments in rule data. The seven project rules select
focused tests with the scripts, one plugin bump and rebuild, wording grounded
in issue 54, portable shared skills, common commands for both assistants,
real site captures and corresponding site edits. A search establishes what
its checkout contained at that instant. It cannot establish reading,
unstaged files removed before searching, or activity in another checkout.
There is no temporal claim for a grown module.

## Implementation findings

The original approval digest refers to the spec in `820d0a9`. The installed
search requirement uses nine guarded rules and eighteen judged examples. On
the merged base, the first public check failed because argparse rejected
`search --record`. The implemented writer passed the same check. In a scratch
staged repository, the missing, late and prior search cases exited 1, 1 and 0.
The missing-GND control exited 2 with an installation hint.

The index reads selected blobs from the index tree or commit, and Git numstat
supplies growth for each comparison. Working-tree facts include untracked
files. `rules_check.py check --working-tree BASE`, `--staged` and
`--range BASE..TIP` use the same observations as the index command. A warm
staged check on a clone of dev-tools, with the real GND invocation, took
0.455 seconds in an initial measurement.

The shipped coder commands share a check-and-deliver invocation. It reads the
prompt once, judges the metadata and passes those bytes to the coder on stdin
or as the tool's prompt argument. Regression tests run the five documented
commands with stand-ins and compare the digests. One earlier whole-suite run
caught the additional computed checker path in the repository's own index
test. The catalog declares the edge and the test accounts for that exact call.

The timed clone also ran against the entire staged implementation diff, with
the requirement explicitly enabled. It reported the two grown modules without
matching decisions and exited 1 in 0.836 seconds cold and 0.821 seconds warm.

Review round 1 resulted in seven repairs and two rejected findings. The
rule data now permits an eligible search taken before the addition together
with a later confirming search. All cited receipts must resolve. The two
check entry points report exit 1 for a mandatory override finding and exit
2 when the evidence cannot be read. The selected Git view supplies the
settings, register and matching paths. Validation can accept a staged repair
to a broken parent record while keeping the parent's other evidence.
When a brief is delivered to a coder, only that coder writes to stdout.
Record 004 gives the final timing and verification results.
