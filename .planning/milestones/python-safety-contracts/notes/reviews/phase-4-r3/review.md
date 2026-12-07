I reviewed the two Phase 4 follow-ups. The handoff fix holds, but phase completion's own refusal still points the owner at the modified candidate launcher, so I'm requesting changes.

The two files the brief names (`skills/dev-handoff/scripts/handoff.py` and `tests/test_python_safety_workflow_review.py`) match the brief's SHA-256 values. I changed nothing in the repository; my reproduction ran in a temporary folder outside it.

## 1. Findings

**F1 (blocking): a refused phase completion still points the owner at the staged candidate launcher.** `skills/commit-checks/scripts/python_contracts.py:313-318`
- **What is wrong:** `phase_compare` builds `next_command` from `repo / unit / "scripts/python_contracts.py"`, which is the candidate copy in the working tree. `handoff.py` replaces this command during takeover. But when `phase_tool.py complete` refuses, it prints the runner's whole report in its error, and that report includes the unreplaced `next_command`. The report is also written to `01-SAFETY-REPORT.json`.
- **What you would see:** I ran the setup of `test_modified_candidate_wrapper_cannot_complete_phase`: the installed runner replaced by `print('{}')`, then `complete`. It exits 1, as it should. But its output, and the report it writes, say the next step is `.../project/.devtools/commit-checks/scripts/python_contracts.py phase ... --trusted`. That is the modified file, and I read it rather than ran it: it prints `{}` and exits 0. An owner who follows the recovery command gets a clean result without any case being replayed.
- **How to reproduce:** run the body of that test and search the refusal text for `next_command`. I did this against the `project` fixture in a temporary folder.
- **Scope:** this file is outside the two the brief names. It is the same repair, though, on the completion path instead of the takeover path. No test checks the recovery command on this path; the existing test only checks for `"violations": 1`.

**F2 (hardening): takeover's next command drops the project's test interpreter.** `skills/dev-handoff/scripts/handoff.py:1511-1512, 1525`
- **What is wrong:** the takeover inspection command, and the `next_command` built from it, never pass `--python`, and `takeover` has no `--safety-python` option. The runner then falls back to its default, the interpreter that ran `handoff.py`.
- **What you would see:** a project whose tests need a different interpreter gets a takeover replay in the wrong environment. That can mark a case unverified, or check it in the wrong environment, even though phase completion now uses the right interpreter.
- **How to reproduce:** I only read this. The test `test_takeover_next_command_uses_released_runner` cannot catch it, because its interpreter is the default one.

**F3 (style, no observable consequence): the interpreter test cannot tell recording from running.** `tests/test_python_safety_workflow_review.py:106`
- The wrapper only calls `exec` on the same interpreter, so the test proves the wrapper was recorded, not that it ran. The code does run it: `replay` records exactly the `args` list it passes to `subprocess.run` (`python_contracts.py:156-159`). The test would be stronger if the wrapper left a marker file.

## 2. What I checked and found true
- `uv run --no-project --with pytest python -m pytest tests/test_python_safety_workflow_review.py -q` exited 0, with 6 passed.
- `python3 devtools/build_plugins.py --check` exited 0, so the `dvtp` copies the tests use match `skills/`.
- **Takeover does not direct the owner to the candidate.** In `handoff.py` the released runner, the one next to `handoff.py`, comes first in the candidate list. If the chosen runner lies inside the project, `next_command` is removed and only a plain-text next step is shown. Otherwise the command is rebuilt from the chosen runner plus `--trusted`, which loads the runner from the protected base (`trustworthy_runner`), so the checkpoint's suggested path is never used. The test resolves `next_command[2]` to the released `SCRIPT` and shows that it reports a violation.
- **The alternate interpreter reaches the actual replay.** `phase_tool.py complete --safety-python` passes `--python <wrapper>` to the runner copied from the protected base (`protected_safety_tool`). From there it goes through `phase_compare` and `compare` to `replay`, which runs `[python, "-I", "-B", "-m", "pytest", ...]` and records that same list. The `advance` command gets the same option.

## 3. What I could not check
- F2 with a real non-default interpreter. I only read the code; I did not build such a project.
- Whether `handoff.py` is ever installed without `commit-checks` beside it. If it were, the takeover inspection would run the candidate runner in the project and report its output. In both plugins as built, `commit-checks` sits next to `dev-handoff`, so I found no way to trigger this.

VERDICT: CHANGES_REQUESTED
