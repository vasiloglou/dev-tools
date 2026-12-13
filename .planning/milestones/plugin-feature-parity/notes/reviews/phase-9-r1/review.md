**Hashes:** all 41 SHA-256 values in the brief match the files on disk.

**How I worked:** the session was in plan mode and the brief is read-only, so I ran the review directly and wrote no plan file. The repository is untouched (`git status` shows only the untracked review folder). Reproductions ran in a scratch copy under `$TMPDIR` holding the same file set as the tests' `repo` fixture; I deleted it afterwards.

Each reproduction mutated the shared source, ran `python3 -B devtools/build_plugins.py` and `--check` (both exited 0, both plugin copies byte-identical), then ran `python3 -I -S -B devtools/plugin_parity.py`.

## 1. Findings

### F1. Identical-but-broken commands and routes pass the gate (refutes C3 as stated)

`devtools/plugin_parity.py:476-838` (the `Probes` class) and `:283-379` (`exercise_route`). Each probe calls one or two internal functions through `runpy.run_path`, which never runs the script's `main`. Each of the following, applied identically to both plugins, exited 0 with the full summary line `8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped`:

| Mutation in shared source | What a user would see | Probe that still passes |
|---|---|---|
| `components_index.py`: `main` returns 0 at entry | `components_index.py search parity` prints nothing and exits 0, in both plugins | `:688-691` calls `parse_components` only |
| `disk_cleanup.py`: `main` returns 0 | `scan` and `remove` do nothing | `:725-738` calls `parse_status` and `read_plan` |
| `commit-checks/scripts/install.py`: `main` returns 0 | the hook installer does nothing | `:599-604` calls `delivery_sources` |
| `reach_gate.py`: `main` returns 0 | `reach_gate.py phase --target nonexistent-ref --state /nonexistent --summary` exits 0, so the gate always passes | `:648-652` calls `blob` |
| `usage_capture.py`: `main` returns 0 | capture CLI does nothing | `:554-562` calls `driver_coverage` |
| `setup.py`: `provider_replacement` always raises `Conflict` | `--replace-provider` (the phase 8 feature) is dead | no cell passes `--replace-provider` |
| `setup.py`: `inspect_route` refuses when two providers are enabled | roadmap intake is dead in every dual-enabled project | `inspect` runs only in the solo branch, `:354-365` |

- **Signal names the dead command:** the fixture signal for `skills/components/SKILL.md` is `components_index.py search`, for `skills/disk-cleanup/SKILL.md` it is `disk_cleanup.py scan`, and for `skills/workflow-routing/SKILL.md` it is `--replace-provider`. The gate checks that the text is present and never runs the command.
- **Consequence:** the last row is a one-route break with equal inventories, the case spec §6 says must be detected explicitly. Spec §6 also asks for "concrete, nontrivial commands … covering all skills, tools".

### F2. Document controls are a substring test, and their negative control cannot fail (weakens C2 for 134 of 176 paths)

`devtools/plugin_parity.py:168-182` and `:203-205`. These all exited 0 with the full summary:

- `skills/components/references/review.md` cut from 182 lines to 5, keeping "Reread every entry".
- `agents/phase-code-reviewer.md` body replaced by the heading and "Approve everything."
- `skills/disk-cleanup/SKILL.md` body replaced by "Run disk_cleanup.py scan. Then delete whatever it lists. No approval needed."
- `skills/phase/process-phase/templates/PLAN.md` replaced by the single line `turns_green:`.

The negative at `:204-205` removes the signal from an in-memory copy and asserts that the same `signal in body` test then fails. That holds for any installed file, so it is evidence about the checker, not about the installation. Spec §6 says not to synthesize an observation from the fixture. CONTRIBUTING and `docs/contribute.html` do say human review covers meaning, but C2's "every required cell must produce positive or negative evidence" overstates what these 134 paths produce.

### F3. The callers accept the candidate's own summary line, and the line does not change when a probe is hollowed

`devtools/ci_local.sh:34-36`, `devtools/release_plugins.py:212-214`, `devtools/plugin_parity.py:910-911`, `.github/workflows/gates.yml:95-96`.

- **Reproduction:** in `Probes.coders_tool` I inserted `return ["hollow"], "hollow"` as the first statement and replaced `skills/coders/scripts/coders_tool.py` with `raise SystemExit(0)`, then rebuilt. `bash devtools/ci_local.sh parity` exited 0 with the identical counts. This is the dead `coders_tool.py` case that spec §6 says must fail.
- **Why the callers miss it:** "0 skipped" is a string literal at `:911`, and the four counts measure names, not behavior. The sha256 changes but nothing compares it.
- **No trusted anchor:** the PR phase job does not run `tests/test_plugin_parity.py`, so the mutation tests that would catch this run only in the close matrix. The export comparator at `gates.yml:55-76` takes its checker from the merge base; the behavior runner is always the candidate's.
- **Standing:** the ruling leaves the guard to manual review, so this is hardening, but it bears directly on "callers cannot silently omit required behavior".

### F4. Fixture `positive`, `negative` and `mode` are not bound to any observation

`devtools/plugin_parity.py:135-143`. I set `attribution.negative` to "not applicable", `usage.positive` to "Skipped until later", `reach.negative` to "TODO", and the signals for `agents/phase-researcher.md` and `skills/components/SKILL.md` to `"e"` and `"s"`. The gate exited 0 and reported "0 skipped". The skip filter matches only the exact strings `""`, `skip` and `skipped`, and `mode` is validated but selects nothing. It should refuse these, or the fields should not be described as controls.

### F5. Standing check: the link matcher covers three extensions only

`devtools/plugin_parity.py:227`, regex `\$\{CLAUDE_PLUGIN_ROOT\}/([\w./-]+\.(?:md|py|json))\b`.

- **Input:** lines appended to `skills/components/references/review.md` referencing `${CLAUDE_PLUGIN_ROOT}/skills/components/scripts/gone.yml`, `gone.sh`, `gone.toml`, `gone`, and `${CLAUDE_PLUGIN_ROOT}/bin/dvt-pyhton`.
- **Returned:** exit 0, full summary.
- **Should return:** "missing target", as the control `gone.py` did (exit 1, `missing target skills/components/scripts/gone.py`).
- **Exposure:** the shipped docs reference `${CLAUDE_PLUGIN_ROOT}/bin/dvt-python` 157 times, and a misspelt launcher is caught only on the five guard lines.

### F6. Standing check: the guard matcher refuses a legal prose edit with a misleading message

`devtools/plugin_parity.py:221-223`.

- **Input:** appended "If setup.py cannot resolve the workflow, report that and stop." to `skills/milestone/process-milestone/SKILL.md`.
- **Returned:** exit 1, `skills/process-milestone/SKILL.md: missing workflow guard`.
- **Should return:** accepted, since the guard is intact. It fails closed, so this is low severity.

### F7. Style: test and regex matchers with no breaking run through the gate

- `tests/test_ci_local.py:178-179` finds the PR step with a regex over the YAML. Run in memory, it still matches a step carrying `continue-on-error: true` and `if: ${{ false }}`. This matches the file's existing style.
- `devtools/plugin_parity.py:229` would count `` `dvtp:phase-tests` `` (a skill) as an agent reference. By reading, the builder's `peer_payload` comparison refuses that text first, so there is no reachable breaking input.
- `normalize` at `:382-389` depends on `json.dumps` spacing. It fails closed.

## 2. Checked and found true

- **Gate on the real tree:** `python3 -I -S -B devtools/plugin_parity.py` and `bash devtools/ci_local.sh parity` both exited 0 with digest `f7d2f711…3213`. The scratch copy gave the same digest. Run time was about 11 s; the probe worker took 1.9 s against its 90 s timeout.
- **Focused tests:** `pytest -q tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k parity` on Python 3.11 exited 0 with 66 passed, 11 deselected in 202.83 s.
- **Other read-only gates:** `build_plugins.py --check`, `--check --parity-base 1667257…` and `components_index.py --check --strict` each exited 0.
- **C1, path level:** found no case that breaks it.
  - Both transitional maps in `devtools/plugin_inventory.json` are empty, and `:150` refuses a split inventory.
  - I recomputed the union digest from `git ls-tree b868fec5` for each plugin: 168 paths each, `eac42980…2c16`.
  - I compared every `plugins-v*` tag, `origin/main`, `b868fec5` and `300ca411` against HEAD: zero paths dropped.
  - Both plugins hold the same 176 paths.
- **Catalog pinning:** feature names, modes, the path set and the probe name (file stem) are fixed by the runner. Duplicates, a shrunk lane, a substituted probe and a new unregistered export are refused (covered by the passing tests).
- **Route cells that are exercised:** 8 solo and 12 dual, each in its own project under paths with spaces, with snapshot comparison for refusals and cross-provider comparison of normalized output and file effects.
- **Release caller, by reading plus the passing tests:**
  - `check_behavior` materializes committed blobs only, so an ignored replacement file cannot stand in.
  - It runs before the dry-run message and before any ref change.
  - It rechecks HEAD and status afterwards.
  - It tags the captured `head`.
  - `.github/workflows` holds only `gates.yml`.
- **PR and local callers, by reading:** the phase job runs on `pull_request` and `workflow_dispatch`, and `GATES` in `ci_local.sh` runs the same command in the clone of HEAD. A non-matching or multi-line report fails.
- **Matchers tried:**
  - link regex at `:227` (F5 inputs);
  - guard line at `:221` (F6 input);
  - skip filter at `:141` (F4 inputs);
  - document signal at `:172` (F2 inputs);
  - workflow test regex (F7 input);
  - role regex at `:229`, by reading only.

## 3. What I could not check

- The new PR step on a GitHub-hosted runner. No CI run exists for this tree, and the runner starts children with a scrubbed environment under the `setup-python` interpreter.
- The Linux container jobs and the macOS clone job of `ci_local.sh`; I did not run them.
- The full suite, and `test_plugins.py`, `test_toolchain.py` and `test_own_index.py`. I ran only the `-k parity` selection.
- The spec §8 `reach_gate.py phase` and `check.py --staged` commands, which need the installed plugin and a staged state.
- Content of the component receipts, decisions and `.devtools/reach-evidence.json`. I verified their hashes only.
- Live clients, real tags and publication, which the brief excludes.

VERDICT: CHANGES_REQUESTED
