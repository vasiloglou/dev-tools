I reviewed Phase 4 per the brief and found one false green: a phase can be marked complete over a known regression. My verdict is CHANGES_REQUESTED.

All 34 brief-named SHA-256 hashes matched, both at the start and again at the end. My reproductions ran in disposable repos under `/tmp/p4r1/` (scripts there; nothing was written to the repository). They reuse the `project` fixture from `tests/test_python_contracts.py`.

Two untracked files appeared in the worktree while I worked: `notes/phase-4-reach-report.json` and `notes/phase-5-spec.md`, timestamped 00:35. Neither is in the brief's list, no test refers to either, and my runs did not create them, so another session is probably active in this worktree.

## 1. Findings

**F1 (blocking) — the phase tool runs whatever runner is in the working tree, so a candidate can complete a phase over a known regression.**
- **Where:** `skills/phase/process-phase/scripts/phase_tool.py:3513-3521`, and its plugin copy.
- **What's wrong:** `phase_safety_contracts` picks `pl.root/.devtools/commit-checks/scripts/python_contracts.py` (or `pl.root/skills/commit-checks/...`) ahead of the plugin's own copy. It then runs that file with `--trusted`. Handing off to the protected base runner happens inside that same file (`python_contracts.py:353-358`), so a rewritten runner never hands off.
- **Contrast:** the reachability path right below it (`phase_reach_evidence`, about lines 3545-3565) copies the base's coordinator out of Git itself when the base enables the policy.
- **Reproduce** (`test_repro.py::test_candidate_runner_in_worktree`):
  1. Install commit-checks, `begin`, then commit the regression `VALUE = 4`.
  2. Overwrite the working-tree `.devtools/commit-checks/scripts/python_contracts.py` with `import sys; print('{}'); sys.exit(0)`, without staging or committing it.
  3. Run `phase_tool.py complete --phase 01`.
- **Observed:** exit 0, `phase_status: complete`. The unmodified runner refuses the same tree with `PYTHON_SAFETY` (locked test `test_installed_range_and_phase_tool_use_the_same_protected_case`).
- **Spec:** this breaks design item 2, "a trusted re-run judges the current bytes before completion".
- **Not affected:** the CI range route. The workflow picks `check.py` from the merge-base worktree, and its sibling runner is the protected one.
- **Also affected:** takeover's `next_command` (`phase_compare`, line ~309) points at the same working-tree runner.
- **Fix direction:** in `phase_tool`, copy the protected unit out of Git when the base or target has the policy, the way the reach path does. Call the working-tree file only for the trial.

**F2 (completeness) — when the checkpoint file is missing, the plain-text takeover view says "enforced" rather than "unverified".**
- **Where:** `skills/dev-handoff/scripts/handoff.py:1575`, together with `phase_compare` / `compare` status.
- **Reproduce** (`test_repro.py::test_takeover_text_view`): a regression is committed, and `--safety-checkpoint` names a file that does not exist.
- **Observed:** the text line is `Python safety: enforced`. In the JSON, `status: "enforced"`, `checkpoint: "missing"`, and the case result is `unverified`. The inspection's exit code 2 is thrown away (`inspect_python_safety` never reads `done.returncode`).
- **Spec:** design item 4 says "A missing result file despite a report ref is unverified during inspection". A new session reading the text view gets a green-sounding word.
- **Severity:** this is a misleading view, not a gate bypass, because inspection cannot complete a phase.

**F3 (hardening) — an abbreviated `--trusted` makes the runner call itself without end.**
- **Where:** `skills/commit-checks/scripts/python_contracts.py:331, 357`.
- **What's wrong:** argparse accepts `--trust` (and `--tru`) as `--trusted`. The re-exec filter only drops the literal string `--trusted`, so each child sees the flag again and starts another child.
- **Reproduce** (`test_abbr.py`): `python_contracts.py compare --repo R --target base --inspect --trust` on an installed fixture.
- **Observed:** after 6 seconds the process chain was 12 levels deep and still growing. `--trusted` returned 0 immediately. Each level has a 180 s timeout, so the outermost call eventually returns 2.
- **Severity:** this hangs or fails (a false red), not a false green.
- **Fix direction:** either set `allow_abbrev=False`, or mark the child with an environment variable or a re-exec flag.

**F4 (completeness) — the phase tool cannot use the project's test interpreter.**
- **Where:** `phase_tool.py:3520`.
- **What's wrong:** `phase_safety_contracts` never passes `--python`, so replay uses the phase tool's own interpreter. This contradicts design item 3 ("Use the project's explicitly selected test Python") and the SKILL text ("Use the project test interpreter through `--python`").
- **Reproduce** (`test_interp.py`): run `phase_tool.py complete` under a CPython 3.14 that has no pytest, on a valid change.
- **Observed:** exit 1, `PYTHON_SAFETY`, `"unverified": 1`. Correct code is refused (a false red).
- **Related:** `check.py --safety-python` defaults to `sys.executable`, and neither workflow YAML passes it. The example job's comment ("Install any dependencies…") partly covers this.

**F5 (completeness) — a phase that adopts the policy cannot complete through the phase tool, while the PR route passes.**
- **Where:** `phase_tool.py:3506-3528` together with `python_contracts.phase_compare` (line 296).
- **What's wrong:** at phase entry there is no policy, so `begin` is skipped. At completion the policy exists, so the tool runs `phase`, and `checked_anchor` raises "restore the original begin ref … from the originating checkout".
- **Contrast:** `reach_gate.run` has an explicit exemption for this case ("policy introduced during phase; no prior baseline").
- **Reproduce** (`test_adopt.py`): base has no policy; the phase adds a passing policy.
- **Observed:** `phase_tool complete` fails with `PYTHON_SAFETY`, and the message's restore advice is wrong. `check.py --range base..HEAD` exits 0 (trial). This is the asymmetry between the two routes that the brief asked about.

## 2. What I checked and found true

- **Forged checkpoint:** a prior report only sets the `evidence` label (`matching hint` or `stale`). The result always comes from replay, and `--inspect` always makes it `unverified` (exit 2). An edited "satisfied" report did not satisfy anything; replay still found the violation (locked test plus my reading of `compare` lines 234-243).
- **Missing phase history:** if the begin ref or the anchor file is absent, or the bytes differ, `checked_anchor` refuses with exit 2. `begin` refuses to start again once the anchor file is committed. Renaming the branch doesn't matter, because the ref is keyed by the anchor's path.
- **Expired waiver:** an expired waiver leaves the violation counted (exit 1). Waivers are read only from the base policy, so a waiver the candidate adds in the PR is ignored: `waiver_status` was None and the exit was 1. An active waiver in the base policy suppresses only a `violation`, never an `unverified` result.
- **Phase-local versus cumulative:** a phase-local reversion is selected and judged against the base policy and base-pinned controls. The standalone PR computes only the cumulative comparison, as the spec says.
- **CI route:** `gates.yml` and both copies of `components-check.yml` pick the merge-base runner when the merge base has `python-safety.json`. If only `BASE_SHA` has it, they use the `BASE_SHA` runner, and `compare` then refuses with "target contract policy changed".
- **Gates:**
  - `python3 devtools/build_plugins.py --check` exited 0.
  - `tests/test_python_safety_workflow.py` plus `tests/test_python_contracts.py`: 23 passed.
  - Product, `dvtm` and `dvtp` copies of `check.py`, `python_contracts.py` and `handoff.py` are byte-identical (same hashes).
- **Matchers tried (standing check):**
  - `date.fromisoformat` on waiver `expires`: a parser, not a pattern; not a finding.
  - The `--trusted` argv filter, with input `--trust`: broken (F3).
  - `os.sep in python` for interpreter resolution, with absolute and bare names: correct, because joining an absolute path keeps it absolute.
  - `git ls-tree ref -- .devtools/python-safety.json` in `check.py`: a Git query, not a pattern.
  - `git cat-file -e` in the workflows: same.
  - I found nothing else fitted to the fixtures.

## 3. What I could not check

- **Candidate and anchor refs:** a candidate with shell access can rewrite both the anchor file and its local ref (`refs/devtools/reach-start/*`). That shrinks only the phase-local selection, not the cumulative one. I treated it as inside the same trust boundary as F1 and did not build a separate reproduction.
- **Relative `--repo` with `--trusted` run from another directory:** my fixture failed earlier for an unrelated reason (no runner installed at the base), so I have no result on it.
- **Real GitHub Actions:** I read the YAML but did not run the actual workflows.

VERDICT: CHANGES_REQUESTED
