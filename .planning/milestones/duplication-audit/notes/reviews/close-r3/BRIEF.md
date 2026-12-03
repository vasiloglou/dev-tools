# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently decide whether the close-r2 repair addresses interrupted installation, phase movement, recovery, tests, and phase sync configuration. Compare the final source and delivery copies. Check ledger dispositions. The final matrix is being run externally and will be recorded before the delegated ruling. Avoid launching background jobs or a duplicate suite. Report substantiated remaining blockers and verdict.

## The change under review

The files below, as they stand at `1b40284f315b`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/duplication-audit/notes/close-repair.patch` | `401d86bb4cb3476c4fda3e0bcea4d56489212da37d50b3d1bb1b0b634a366c43` |
| `.planning/milestones/duplication-audit/notes/reviews/close-r2/review.md` | `fc65e30815b0c33a5ecaf3feeb28f5f32651d43c2c2bc631c6a27232b9f7b623` |
| `.planning/milestones/duplication-audit/notes/reviews/close-r2/FINDINGS.md` | `8e9fc2c30065e0fe552b6eae10033e61fd93fe39ea7f7d1533bb6efb03e788ae` |
| `.planning/milestones/duplication-audit/notes/reviews/close-r1/FINDINGS.md` | `be340a8cbbed51ac632692915b62dfa89fb39ca07b18d7468af8f6a748915a74` |
| `.planning/milestones/duplication-audit/notes/close-review.md` | `eb8c0b0176da1a9b7744b2ffc1c127fdb3f973fdec4596e73d154497287b149d` |
| `.planning/milestones/duplication-audit/notes/question-sweep.md` | `324281faa43e58cbbe48cbcc4bc85743cea3cbbf37fa55992c8ca930aa017da0` |
| `.planning/milestones/duplication-audit/006-verification.md` | `01a9913609dbd4174a3039f75626178793984934dd2732b43ca845ed850aef8f` |
| `.planning/milestones/duplication-audit/evidence/close-repair-tests.txt` | `fd0f13c827ad04d74820cdb9facc9cde8c8564e041a6088ca278afe005863c4c` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `6c198ee0111eb371b8cce4eda30ae447ab7794565762f63f5e62540b8aae534e` |
| `plugins/dvt-phase/skills/process-phase/scripts/phase_tool.py` | `6c198ee0111eb371b8cce4eda30ae447ab7794565762f63f5e62540b8aae534e` |
| `skills/phase/process-phase/references/implement.md` | `b4d9a710487745ced4ea70aa77cb51881bc23de855f5fbd927ed5b8ed037471e` |
| `plugins/dvt-phase/skills/process-phase/references/implement.md` | `37377f2e448b011ae9c042ea99c8a70fd5a6ba0945421529d65a497cce2ab05c` |
| `examples/phase-project.devtools.toml` | `2644c2a094dab34f27b4c5bd6a63343260b606bc3fe1a8498d2796f7e3b4afce` |
| `tests/test_tools.py` | `584077463f02f3bb634e5183dd43ab09b0e518f099f399696c8d11fd80ab36fc` |
| `.devtools/components/COMPONENTS.md` | `d210689ac2baeab9de032c0fa8953015399cf09e07bf9e49342402f9a22c05f1` |
| `.devtools/components/modules/skills.md` | `43d080b5652ce9b1a23bb430b137ecfe301bc93ee30c62c7ae226a52b82413bb` |

You may read anything else in the repository that helps you answer.

## Rules

- Read only. Do not edit, create, stage, commit, push or post anything.
- Do not open `.env` files, keys, tokens, `auth.json` or any other credential file, and do
  not print environment variables. If you need one, name it and go on without it.
- A finding names its file and line and the consequence someone would observe. Run what
  you can to show it; where you only read, say so.

## What to return

1. Findings, each with an id (F1, F2, ...), file and line, what is wrong, the observable
   consequence, and how to reproduce it. A finding with no observable consequence is
   style: label it so.
2. What you checked and found true.
3. What you could not check, and why.
4. A last line: `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.
