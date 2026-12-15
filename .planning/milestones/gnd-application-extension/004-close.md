---
milestone: gnd-application-extension
station: close
skill: dvtm:process-milestone
scope: close
date: 2026-12-15
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q"
    exit: 1
    output: "4 failed, 5779 passed, 4 skipped in 5378.04s (1:29:38)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_rehearsal.py::test_fresh_native_file_provenance tests/test_tools.py::test_phase_numbers_above_99_work_like_any_other tests/test_tools.py::test_plain_pytest_leaves_out_phases_that_are_not_complete -q --tb=short"
    exit: 0
    output: "17 passed in 7.04s"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 6 --dist load --maxschedchunk 4 --tb=short --junitxml=../extension-suite.xml"
    exit: 1
    output: "1 failed, 5782 passed, 4 skipped in 7182.93s (1:59:42)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py::test_parity_qualified_skill_is_not_an_agent -q --tb=short --junitxml=../extension-eIsolated.xml"
    exit: 0
    output: "1 passed in 64.96s (0:01:04)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 4 --dist load --maxschedchunk 4 --tb=short --junitxml=../extension-clean.xml"
    exit: 1
    output: "1 failed, 5782 passed, 4 skipped in 3982.04s (1:06:22)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_python_safety_workflow.py -q --tb=short --junitxml=../extension-eAnchor.xml"
    exit: 0
    output: "8 passed in 97.22s (0:01:37)"
  - command: "DVT_GND_REPLAY=required uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q"
    exit: 0
    output: "........................................................................ [ 64%]\n.......................................                                  [100%]\n111 passed in 168.62s (0:02:48)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -q"
    exit: 0
    output: "bringing up nodes...\nbringing up nodes...\n\n........................................................................ [  9%]\n........................................................................ [ 19%]\n........................................................................ [ 28%]\n........................................................................ [ 38%]\n........................................................................ [ 47%]\n........................................................................ [ 57%]\n........................................................................ [ 67%]\n........................................................................ [ 76%]\n........................................................................ [ 86%]\n........................................................................ [ 95%]\n...............................                                          [100%]\n751 passed in 1472.54s (0:24:32)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: "(no output)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base \"$(git merge-base origin/main HEAD)\""
    exit: 0
    output: "(no output)"
  - command: "bash devtools/ci_local.sh parity"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=5ce656aad2f13ae78f0f007b0ef9e570e3527a1da1b29d975bb7a12715e29041"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 4 --dist load --maxschedchunk 4 --tb=short --junitxml=../extension-standalone.xml"
    exit: 0
    output: "5783 passed, 4 skipped in 3217.14s (0:53:37)"
  - command: "uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict"
    exit: 0
    output: "WARN `--no-project` was provided, but no project was found"
  - command: "coders_tool.py check --base origin/main"
    exit: 0
    output: "check: 5 commit(s) checked after origin/main, 0 refused"
  - command: "python3 <private>/audit.py .planning/milestones/gnd-application-extension"
    exit: 0
    output: "001-plan.md 268626a9f9fea39e672ffdb2f72f4af28dadffb1 7 digests verified\n002-phase-1.md b12f8aebd9df0e23bce310cc9b26710e90ff6c10 28 digests verified\n003-phase-2.md 2d7493a4dbf0ed0026cc02fdc0e1a10d29e5a698 56 digests verified"
  - command: "review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/close-r1"
    exit: 0
    output: "reviewed: skills/gnd-existing-applications/SKILL.md (.planning/milestones/gnd-application-extension/notes/reviews/close-r1)"
  - command: "review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/plan-r4 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2 .planning/milestones/gnd-application-extension/notes/reviews/close-r1"
    exit: 0
    output: "reviewed: tests/test_sync.py (.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1)"
  - command: "coders_tool.py check --base 2d7493a4dbf0ed0026cc02fdc0e1a10d29e5a698 --pending <private-message>"
    exit: 0
    output: "check: 0 commit(s) checked after 2d7493a4dbf0ed0026cc02fdc0e1a10d29e5a698, 0 refused"
  - command: "ruling: delegated (auto=true) approved .planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md sha256 6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b"
    exit: "n/a -- ruling"
    output: "# Delegated approval (auto=true) · 2026-12-15\n\nThe owner delegated the close of gnd-application-extension in the execution instruction retained in [auto intake](auto-intake.md) on 2026-12-14. I approve the two completed phases and local close for extension after checking the plan, immutable records, executable gates and answers in the [question sweep](close/verification.md).\n\n- Approved plan SHA-256 `6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b`\n- Close verification SHA-256 `dcfd41e310a71e879536f46b4481be5ad4feb2bd1a716585afa7403c2f3126ed`\n- Independent Gemini review SHA-256 `b9464131be4609b35d15d98d428c9194be7bf0dd43eef2a87effef9f1bc3c19d`\n\nThe owner selected Gemini through Antigravity at high effort. The budget was two substantive rounds per artifact. Gemini approved the close evidence in one round with no findings. No open blocker or question remains within the approved scope. The decision covers offline results at the recorded pin. It grants no authority to push, open a pull request, merge to main, tag or publish."
evidence:
  - path: .planning/milestones/gnd-application-extension/001-plan.md
    sha256: a40d9f6999fd04be887f21394b6c59c225e973e61c9e730bb5dc3449bd4622ef
  - path: .planning/milestones/gnd-application-extension/002-phase-1.md
    sha256: d670d78f4f621cf66af0172f890e858d5a9fc5c228681a25cbb408236dae67e9
  - path: .planning/milestones/gnd-application-extension/003-phase-2.md
    sha256: 25f25656df9b458fec10f2ceb8c0c18e077e17e19062be2f677c6a059a4fcbec
  - path: .planning/milestones/gnd-application-extension/README.md
    sha256: 33d2aec1472b065e4ad7ccf840e23505f73abc602141317874ebfc0bfae49f1e
  - path: .planning/milestones/gnd-application-extension/notes/auto-intake.md
    sha256: 7514e8d0f1868c86c6490dbebb270a978785dd1281ce4a3ee96af15630465b5a
  - path: .planning/milestones/gnd-application-extension/notes/close/verification.md
    sha256: dcfd41e310a71e879536f46b4481be5ad4feb2bd1a716585afa7403c2f3126ed
  - path: .planning/milestones/gnd-application-extension/notes/close-ruling.md
    sha256: f6aca53d8bdd68a8515c115d520bfcb740239d73522d475d958eb3b747748f26
  - path: .planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md
    sha256: 6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b
  - path: .planning/milestones/gnd-application-extension/notes/reviews/close-r1/BRIEF.md
    sha256: 6ab84c9ff08247be85b5cd974fe62e1a1cc988553d93d8443ee7529172349bd1
  - path: .planning/milestones/gnd-application-extension/notes/reviews/close-r1/FINDINGS.md
    sha256: b3be9b0d07e6a87f176373f1d1eeed62259d700444cc477de64628e44bc6b1c9
  - path: .planning/milestones/gnd-application-extension/notes/reviews/close-r1/brief.json
    sha256: 61194ac293f4eaf2b38a8ecffa2e81bc46990f7fb0e277a79ed5a345f83be22d
  - path: .planning/milestones/gnd-application-extension/notes/reviews/close-r1/review.md
    sha256: b9464131be4609b35d15d98d428c9194be7bf0dd43eef2a87effef9f1bc3c19d
  - path: .planning/milestones/gnd-application-extension/notes/reviews/close-r1/run.json
    sha256: 3f6ef52e7b28435910b1f4cd19581915c4a98e8a1a2d2220a94e9dc8f85d86bf
---

# Claim

Both phases of gnd-application-extension are complete locally. The [plan gate](001-plan.md) records the owner's approval. [Phase 1](002-phase-1.md) and [phase 2](003-phase-2.md) retain the observations, independent reviews and verified repairs. The application, delivery and full-suite runs used the phase 2 record revision `2d7493a4dbf0ed0026cc02fdc0e1a10d29e5a698`. See [verification](notes/close/verification.md) for execution settings, trial digests, case counts and any suite skips. All earlier numbered records are unchanged.

## Close review

Gemini reviewed the plan, records, question sweep, installed procedure and trial summary. Gemini approved the close evidence in one round with no findings. See the [findings ledger](notes/reviews/close-r1/FINDINGS.md). The [delegated ruling](notes/close-ruling.md) is distinct from that review and the command gates.

## Refactoring review

Both phase records describe the refactoring decisions. Close introduced no product code. None needed at close.

## Question sweep and refuted premises

**Does the extension preserve every unaffected case and file?** Yes within the approved badge trial. [Phase 1](002-phase-1.md) froze the original CLI, provider, native model and authored and generated inventory. B1–B5 stayed intact and R1–R2 distinguish the additional roster format from invalid or unavailable observations. The provider trial changes only the roster adapter. A bound Boolean membership query cannot supply U1 enumeration, so it stays explicitly incomplete. U1 is an expected limit of the example. The regression control must also be incomplete. These observations close E1–E3.

[Phase 2](003-phase-2.md) resolves the installed trials requested at phase 1. Both plugins preserved the entry command. The additive check-out caller removes only matching entries. It preserves unrelated entries and separates denial from unavailable input. The model trial changed only the model, two authored files, two derived artifacts and manifest. The original skill still stopped on a hidden file. The two clients require explicit selection. Packaging, sync, parity and the three discovery pages changed together. The application IDs and trial inputs under [phase 2](notes/phase-2/trials.md) discharge E4.

**Which model changes remain unsupported at the tested GND revision?** The plan's pinned policy permits the reviewed operation addition with compatible references. Changing an existing operation in place is outside that policy. No destructive migration or arbitrary schema edit is claimed. This milestone exercised only the approved addition and refused changed model, proposal and preview inputs. General migration stays out of scope.

**Review and prior questions.** The plan review requests for required evidence, conflicting or missing models and path escape are covered by the installed and focused controls. The phase 1 assumption that all array regressions would be classified independently of scope and the phase 2 assumptions about JSON-only populations, unavailable input, file modes and generated ownership were corrected without changing the plan. Both first reviews identified three issues. Gemini approved both repaired phases. The recorded controls include the failures before each repair. No unanswered plan or phase question, open blocker, plan amendment or follow-up assigned to this milestone remains.

**Limits.** The operator exercised packaged instructions on isolated copies with pinned GND. Live installations, an external provider service, destructive edits and first adoption are outside this close. The adoption branch independently consumed the verified phase 2 revision. No publication or merge to main is part of this ruling.

**Full-suite environment correction.** The first close attempt on this revision used pytest-xdist in PYTEST_ADDOPTS. The full command exited 1 after 5,779 successes, four skips and four failures. Two workflow routing subprocesses could not find rg. Two pytest-selection cases inherited parallel settings and lost the expected deselection summary. I put ripgrep 16.0.0 on the temporary environment's PATH and supplied parallel options directly to the outer pytest invocation. No application, test or skill was changed. I repeated the four failing cases with the entire provenance parameter set, then repeated the full gate on the same Git tree. The four skips are outside the focused application and delivery matrix.

**Parity timeout.** On the six-worker retry all four earlier failures cleared. One parity subprocess reached its 240-second limit in test_parity_qualified_skill_is_not_an_agent. The same case had succeeded in the first full run. It then exited 0 on its own in 64.96 seconds with separate temporary storage. The timing is consistent with contention on beast-3. The retry used four workers and separate temporary storage at the same revision. No timeout, test or expected result changed.

**Temporary Git directory.** The four-worker run cleared the parity timeout. Its one failure came from test_verified_native_public_anchor. In tests/test_tools.py, progress_files walks the entire project with rglob before filtering out Git metadata. A loose-object directory disappeared during that walk, before the refusal check ran. The disposable repository then reported 135 packed objects and zero loose objects. This is consistent with concurrent packing, though the deleting process was not observed. Both earlier full runs executed that case successfully. The serial rerun of tests/test_python_safety_workflow.py executed all eight cases and exited 0. Both test files are unchanged from origin/main.

I ran the full gate again without the adoption suite competing for resources. The pytest process inherited GIT_CONFIG_COUNT=2 with maintenance.autoDetach=false and gc.autoDetach=false so automatic maintenance could finish in the foreground. These settings did not persist. No assertion, application file or Git hook changed.

## Gate output (verbatim)

    uv run --no-project --python 3.11 --with pytest python -m pytest tests -q
    4 failed, 5779 passed, 4 skipped in 5378.04s (1:29:38)
    exit 1

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_rehearsal.py::test_fresh_native_file_provenance tests/test_tools.py::test_phase_numbers_above_99_work_like_any_other tests/test_tools.py::test_plain_pytest_leaves_out_phases_that_are_not_complete -q --tb=short
    17 passed in 7.04s
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 6 --dist load --maxschedchunk 4 --tb=short --junitxml=../extension-suite.xml
    1 failed, 5782 passed, 4 skipped in 7182.93s (1:59:42)
    exit 1

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py::test_parity_qualified_skill_is_not_an_agent -q --tb=short --junitxml=../extension-eIsolated.xml
    1 passed in 64.96s (0:01:04)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 4 --dist load --maxschedchunk 4 --tb=short --junitxml=../extension-clean.xml
    1 failed, 5782 passed, 4 skipped in 3982.04s (1:06:22)
    exit 1

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_python_safety_workflow.py -q --tb=short --junitxml=../extension-eAnchor.xml
    8 passed in 97.22s (0:01:37)
    exit 0

    DVT_GND_REPLAY=required uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
    ........................................................................ [ 64%]
    .......................................                                  [100%]
    111 passed in 168.62s (0:02:48)
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -q
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 28%]
    ........................................................................ [ 38%]
    ........................................................................ [ 47%]
    ........................................................................ [ 57%]
    ........................................................................ [ 67%]
    ........................................................................ [ 76%]
    ........................................................................ [ 86%]
    ........................................................................ [ 95%]
    ...............................                                          [100%]
    751 passed in 1472.54s (0:24:32)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    (no output)
    exit 0

    uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    (no output)
    exit 0

    bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=5ce656aad2f13ae78f0f007b0ef9e570e3527a1da1b29d975bb7a12715e29041
    exit 0

    uv run --no-project --python 3.11 --with pytest python -m pytest tests -q -n 4 --dist load --maxschedchunk 4 --tb=short --junitxml=../extension-standalone.xml
    5783 passed, 4 skipped in 3217.14s (0:53:37)
    exit 0

    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    coders_tool.py check --base origin/main
    check: 5 commit(s) checked after origin/main, 0 refused
    exit 0

    python3 <private>/audit.py .planning/milestones/gnd-application-extension
    001-plan.md 268626a9f9fea39e672ffdb2f72f4af28dadffb1 7 digests verified
    002-phase-1.md b12f8aebd9df0e23bce310cc9b26710e90ff6c10 28 digests verified
    003-phase-2.md 2d7493a4dbf0ed0026cc02fdc0e1a10d29e5a698 56 digests verified
    exit 0

    review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/close-r1
    reviewed: skills/gnd-existing-applications/SKILL.md (.planning/milestones/gnd-application-extension/notes/reviews/close-r1)
    exit 0

    review_tool.py status .planning/milestones/gnd-application-extension/notes/reviews/plan-r4 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-1-r2 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1 .planning/milestones/gnd-application-extension/notes/reviews/phase-2-r2 .planning/milestones/gnd-application-extension/notes/reviews/close-r1
    reviewed: tests/test_sync.py (.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1)
    exit 0

    coders_tool.py check --base 2d7493a4dbf0ed0026cc02fdc0e1a10d29e5a698 --pending <private-message>
    check: 0 commit(s) checked after 2d7493a4dbf0ed0026cc02fdc0e1a10d29e5a698, 0 refused
    exit 0

    ruling: delegated (auto=true) approved .planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md sha256 6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b
    # Delegated approval (auto=true) · 2026-12-15

    The owner delegated the close of gnd-application-extension in the execution instruction retained in [auto intake](auto-intake.md) on 2026-12-14. I approve the two completed phases and local close for extension after checking the plan, immutable records, executable gates and answers in the [question sweep](close/verification.md).

    - Approved plan SHA-256 `6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b`
    - Close verification SHA-256 `dcfd41e310a71e879536f46b4481be5ad4feb2bd1a716585afa7403c2f3126ed`
    - Independent Gemini review SHA-256 `b9464131be4609b35d15d98d428c9194be7bf0dd43eef2a87effef9f1bc3c19d`

    The owner selected Gemini through Antigravity at high effort. The budget was two substantive rounds per artifact. Gemini approved the close evidence in one round with no findings. No open blocker or question remains within the approved scope. The decision covers offline results at the recorded pin. It grants no authority to push, open a pull request, merge to main, tag or publish.
    exit n/a -- ruling

## Boundary -- what this result did NOT establish

One reviewer is one reviewer. Gemini reviewed evidence read-only. The supervisor ran the offline gates on beast-3. The private capture checks cover the designated implementation and repair turns. The full suite covers Python 3.11 on that machine. No hosted matrix, live agent session, production data change, external publication or merge to main was performed.

## Residuals

No outstanding acceptance item in the approved offline scope. The release and hosted checks remain subject to the owner's separate GitHub workflow.

## Open questions

None.
