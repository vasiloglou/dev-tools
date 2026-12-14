---
name: phase-tests
description: Test-first guide for roadmap phases and explicitly selected milestone acceptance. Turns ROADMAP acceptance bullets, exit criteria and LOCKED CONTEXT decisions into acceptance tests under tests/acceptance/pNN_slug/. The tests run red for the right reason (an ImportError of the missing module or a failing assertion, never a collection error), their files are locked in NN-TESTLOCK.json, and traceability is recorded in NN-TESTS.md. Covers naming, helpers, fixtures, fake and replay providers, deterministic seeds, the pytest --phase plugin and the rules for changing a locked test. Use in process-phase Step 2 (Specify), when asked to write or review acceptance tests for a phase, or when a locked test seems wrong. Not for unit tests written during implementation.
---

> **Installed from the `dvtp` plugin.** This copy is shared by every project, so the project's own files live in the project: its rules for these skills in `.devtools/project.md`, and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced copy keeps beside the script; a missing file means the defaults). The scripts are under `${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. The planning folder is `.planning`.

# phase-tests

Phases are test-driven ("tests are the phase contract"):
1. each phase starts by committing **acceptance** tests that encode its ROADMAP block;
2. they run **red** for the right reason;
3. they are locked in `NN-TESTLOCK.json`;
4. the code is then written until they pass, without editing them.

This skill is how you write those tests. `/process-phase` Step 2 calls it, and the `dvtp:phase-test-writer` agent follows it.

## Optional milestone acceptance in either plugin

A roadmap number alone cannot identify a milestone phase. Use the installed
native milestone protocol when its approved spec has a `dvt-acceptance`
line and the matching receipt. Otherwise leave the milestone on its existing
gates. The roadmap instructions below remain mandatory for roadmap phases.

- Carry Rules 1–5 over to the approved requirements and exact pytest node
  IDs. Write tests in `tests/acceptance/milestones/NAME/phase-N/` under the
  configured acceptance root. Approve the exact first line of each intended
  call failure. Check the missing behavior and every passing guard. A failing
  assertion (including unittest), an import of the missing feature inside the
  test, or a new CLI's usage error can establish red. For a CLI, assert its
  result with an explicit message or match a call-time `SystemExit(2)` or
  `CalledProcessError` with return code 2. A pytest usage error never counts.
- Use the same root selector as Rule 6. Match `phase_planning_dir` and
  `phase_acceptance_dir` in pytest to the project settings. Run
  `pytest --milestone reader/phase-1` to select that unit. Even after completion
  select these regressions explicitly. Plain pytest omits only the canonical
  `milestones/NAME/phase-N/` subtrees from ordinary discovery under
  `milestones/`. A named path cannot widen a milestone selection.
- Use the native `phase_tool.py milestone ACTION --name NAME --phase phase-N --harness HARNESS --format json`
  command from the installed launcher. Use a trusted project interpreter with
  pytest via `DVT_PYTHON`. Append `--expect TOKEN` from fresh `status` to every
  write. Commit each returned path on its original head before proceeding.
  Never use a saved gate command as an instruction to execute it.
- Commit the tests first. With separate permission to execute project code,
  use `red --run-pytest` before implementation. The outer command exits 0 for an exact expected
  red with pytest exit 1. Check selected IDs and calls. Collection, skips,
  fixture failures, unrelated assertions and partial execution are invalid.
  Run the same selector directly for diagnostic output when authorized.
- The gate copies the committed tree from raw Git blobs into a temporary
  directory. Use regular files only. Symlinks, submodules and tests requiring
  a live Git checkout are unsupported. Use a trusted interpreter with pytest
  and its dependencies installed. The single-process runner uses a temporary
  home, the system command path and project-local pytest import paths. It
  excludes user site packages, editable install hooks, inherited Python and
  pytest options, and plugin autoload. Keep xdist and reruns out of this gate.
  Tests run with your privileges, even in the temporary tree.
- Apply Rule 7 to this unit. After reviewing the actual failure reasons,
  traceability and checklist, record the authorized ruling in
  `notes/phase-N-tests.md`. End it with this line, replacing the example
  values. Only an explicit delegation covering the first lock and a delegated
  spec allow `delegated (auto=true) approved` in place of `owner approved`.
  The note records the decision. Verify authority separately.

```text
dvt-decision {"project":"root Git commit","planning_dir":".planning","milestone":"reader","phase":"phase-1","scope":"testlock","decision":"owner approved","approval_sha256":"approval SHA","red_sha256":"red SHA","previous":null,"dec":null}
```

- Commit the ruling, run `lock`, commit the lock and run `check-lock`.
  Implement and commit the change. With execution permission use
  `green --run-pytest`, commit the result and run `verify`. Record the actual
  attempts, exits and evidence as required by the native phase protocol.
- Each proof records the Git tree, interpreter and pytest versions, selected
  cases, imported project modules, stage outcomes and durations, and call
  exceptions. Inspect the red proof before approval. Ordinary `verify` and
  `complete` check this evidence without running tests. With explicit permission
  to run **both** trusted revisions, use `verify --run-pytest` while active or
  `complete --run-pytest` after recording. This repeats the selected unit's
  latest red and green from their original commits. It never runs saved
  commands. Digests detect drift. They cannot authenticate deliberate
  fabrication of all evidence and history.
- For Rule 8 obtain human approval before modifying locked inputs. Preserve
  prior commits. Reproduce the new red and renew the ruling with
  `owner approved`, the previous lock SHA and a fresh DEC ID. In the planning
  folder's `DECISIONS.md`, commit exactly one row of the following form.
  Include the test ID, defect and replacement assertion in the reason.

```text
| DEC-002 | YYYY-MM-DD | relock reader/phase-1 PREVIOUS_LOCK_SHA RED_SHA | test_total missed the offset, check the adjusted total | owner approved |
```

Run `relock --dec DEC-002`, commit that lock and repeat the focused green and
verification. The old green cannot establish completion for the new lock.

## Inputs

0. `NN-EVIDENCE/prove.md` §5, the smallest outcome contract and its method record: one test per row asserting its metric on the real-shaped asset or the pinned prove fixture, failing when a previously passing item is lost.
1. The phase block: `${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py roadmap get NN`. Use its **Acceptance tests (written first)** bullets and **Exit criteria**.
2. The `LOCKED` CX rows in `.planning/phases/NN-<slug>/NN-CONTEXT.md`.
3. The normative doc for the phase's topic in `.planning/docs/`.
4. Current code, so that tests pin the target API and do not accidentally depend on internals.

## Rule 1 — One criterion, at least one test

- Every acceptance bullet, exit criterion and testable LOCKED CX gets at least one test.
- Write the mapping first, as a table in `NN-TESTS.md` (template: the process-phase skill's TESTS template), then write the tests.
- A criterion that cannot be automated (for example "the user finds the report readable") goes under "Not testable automatically" with its verification route, such as UAT.
- A Killed goal, or a ROADMAP bullet deferred by `prove.md` §6, gets no locked test: NN-TESTS.md lists it as deferred, with the reason (process-phase `specify.md` §3).

## Rule 2 — Layout and names

| Item | Convention |
|---|---|
| Directory | `tests/acceptance/pNN_<slug_with_underscores>/` (phase 2 with slug `reports` gives `p02_reports`) |
| Test files | `test_<capability>.py`, e.g. `test_report_totals.py` |
| Unique basenames | `tests/` has no `__init__.py`, so pytest's default import mode needs every test module basename to be unique across `tests/`. Check with `find tests -name test_<capability>.py` before naming |
| Helpers | `pNN_helpers.py` in the phase directory (never `helpers.py` or `utils.py`, which would clash between phases) |
| Fixtures | Define them in `pNN_helpers.py`, re-export from a 1–3 line `conftest.py` (`from p02_helpers import sample_orders  # noqa: F401`) |
| Test data | `tests/fixtures/` (for example folders named `data/`, `golds/` and `replay/` inside it) |
| Test names | Behaviour sentences: `test_removing_one_order_changes_the_total` |

## Rule 3 — Test the public contract

- **Reach behaviour through the project's public contract:** the CLI, via `subprocess`, or a documented package entry point. The project names its contract in `.devtools/project.md`.
- **Assert on** documented outputs, error codes and exit codes.
- **Do not assert on** private helpers or module internals that the plan is free to reshape.
- **Guard tests** that pin existing behaviour which must not regress may import existing modules directly. They are green at red by design; label them `guard` in NN-TESTS.md.

For a roadmap with `mvp_version: 1`, assert the first public result on the
frozen input. Put its exact pytest node in a `contract` row of the Traceability
table and keep guards separate. Check the output even when the command exits 0.
The first plan claims this case in a task and names it in `mvp_case`.

## Rule 4 — Determinism

- **Seeds.** Use explicit seeds in every sampling call, and assert set-level properties (a count of distinct results), not exact samples, unless the test is a golden.
- **No live calls.** Nothing reaches a live LLM, network or external service.
  - Use a `fake` provider, or replay cassettes recorded once with approval.
  - A test of a spike-dependent capability passes under every verdict the phase allows, branching on the verdict recorded in the LOCKED CX/DEC, never on the tool's own output.
  - External data a test needs is vendored before the lock, or recorded as a blocker.
- **No clock.** No wall-clock dependence: pass the time in, or inject a clock.
- **Temporary state.** Use `tmp_path` for anything a test writes. Never write under the repo, and never write a fixture file.
- **Timing.** Keep each test under ~30 s on the fixtures, and mark slower ones `@pytest.mark.slow`.

## Rule 5 — Red for the right reason

Run the phase:

```bash
.venv/bin/pytest --phase NN -q -rA -p no:cacheprovider 2>&1 | tee .planning/phases/NN-<slug>/NN-EVIDENCE/red.txt
```

| Red outcome | Verdict |
|---|---|
| `ModuleNotFoundError` / `ImportError` of the module the phase creates (`myapp.reports`) | right |
| `AssertionError` naming the missing behaviour | right |
| The CLI reports a usage error (exit 2) for a command the phase adds | right |
| `SyntaxError`, `ERROR collecting`, `fixture ... not found`, `NameError` in test code | **wrong**: fix the test |
| Passes already | wrong, unless it is a labelled `guard` test |

Import not-yet-existing modules **inside** test functions or fixtures, not at module top level. A top-level import turns a clean red into a collection error that hides every other test in the file.

## Rule 6 — How `pytest --phase` selects tests

`--phase` comes from the phase-selection plugin shipped beside the phase skill (`${CLAUDE_PLUGIN_ROOT}/skills/process-phase/pytest/phase_selection.py` in the shared source), used as the project's root `conftest.py` or loaded from it. A project with its own selection mechanism names the command in `.devtools/project.md`. The plugin reads `completed_phases` in `.planning/STATE.md`:

| Invocation | Selected |
|---|---|
| `pytest` (plain) | ordinary tests plus `tests/acceptance/pNN_*` for NN in `completed_phases`. Select milestone units explicitly. |
| `pytest --phase NN` (for example `1`, `6.1`, `12.5.5`, or `11.9.5.1`) | only packages with that exact numeric ID, such as `p12_5_5_trace` for `12.5.5` |
| `pytest --phase NN` after phase NN completes | still runs that phase's package |

A named roadmap path runs regardless of status, even with a different
numeric `--phase`. A milestone selection stays within its own directory.

For the prototype, match `phase_planning_dir` and `phase_acceptance_dir` in
pytest to the project's planning and acceptance roots. The authorized wave
check uses `--phase NN` and the exact node together in the committed tree.

This is why the plain suite stays green while a phase's tests are red, and why a phase's tests become regression tests after `phase_tool.py complete --phase NN`.

## Rule 7 — The TESTLOCK

Check each required fact in CONTEXT's `dvt-premises` against a matching
authorized observation in `prove.md`. See the roadmap Discuss reference.
Keep predictions about the new behavior in the tests. A lock with
`premises_sha256` retains the selected claims and observations through
re-locks. A missing measurement holds only the dependent decision.

For the first lock, check the red result, traceability table and checklist. If
the calling roadmap phase has a verified `auto=true` grant for this exact phase,
record the delegated Specify ruling and continue without asking the owner to
lock the tests. Otherwise obtain the owner's approval. Then write and check
the lock. Rule 8 still applies to every subsequent change.

```bash
${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py testlock --phase NN --write --fixture <each fixture path the tests read>
${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py check --testlock NN
```

- `NN-TESTLOCK.json` has the shape `{"phase": "NN", "created": "YYYY-MM-DD", "files": {…}, "fixtures": {…}}`. It covers every file in the phase's acceptance directory (tests, `pNN_helpers.py`, `conftest.py`, data files) and every declared fixture (data, golds, replay cassettes, goldens), so a fixture cannot be edited to turn a test green.
- A lock is written once; a second `--write` fails with `LOCK_EXISTS`.
- `check --testlock NN` is gate PG3. File edits produce a `testlock` issue.
  Changed required evidence produces a `premise` issue.
  New locks with fixtures set `fixture_inventory` to `exact`. The check verifies
  the phase ID and re-enumerates those directories to detect additions. Use
  ordinary project files without redirected paths. Older locks check the
  listed hashes even when they contain `fixture_sources`. Only an approved
  re-lock upgrades the inventory.

## Rule 8 — Changing a locked test

A locked test changes only if **all** of the following hold:
1. there is a DEC entry in `.planning/DECISIONS.md` with the test id, what is wrong, and the replacement assertion;
2. the user approves it at a human gate;
3. `testlock --phase NN --write --relock --dec DEC-NNN` is run (the DEC row must exist);
4. it is committed as `test(NN): re-lock acceptance tests (DEC-NNN)`.

Valid reasons:
- the test contradicts a LOCKED decision;
- it pins a private detail;
- it is nondeterministic;
- the ROADMAP criterion itself was amended;
- it passes vacuously: a trivial implementation turns it green (see the vacuity check in `references/checklist.md`).

"The implementation is hard" is not a valid reason, and neither is weakening a threshold.

## Examples

`references/examples.md` has complete examples on a placeholder project, with the red reason for each:
- a CLI command's output, exit codes and unchanged input;
- totals checked against gold cases built by construction, and a one-element removal that a constant answer cannot pass;
- an external provider on replay cassettes that passes under a Go and a Kill verdict;
- a seeded sampler producing at least 20 distinct valid results on two fixtures;
- anti-examples.

`references/checklist.md` is the review checklist to run before recording the Specify ruling.

## Output of this skill

- `tests/acceptance/pNN_<slug>/`: tests, `pNN_helpers.py`, `conftest.py`.
- `.planning/phases/NN-<slug>/NN-TESTS.md`: traceability.
- `.planning/phases/NN-<slug>/NN-EVIDENCE/red.txt`: the red run.
- `.planning/phases/NN-<slug>/NN-TESTLOCK.json`: after approval.
- One commit, made by process-phase: `test(NN): acceptance tests (red)`.
