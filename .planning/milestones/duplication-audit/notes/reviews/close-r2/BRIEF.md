# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the exact final product deltas from the last phase reviews (close-code-delta.patch), including unaccepted-wave restart, detached recovery and the restricted review brief. Verify generated copies and the close-r1 record repairs. Give a substantive final-tree opinion and state if any blocker besides the still-running final platform matrix remains. Do not run another full suite or background processes. The matrix results and owner-delegated close ruling will be recorded separately.

## The change under review

The files below, as they stand at `1905e2787da5`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/duplication-audit/notes/close-code-delta.patch` | `ba62aa4d43016a821fc3a860c6d69f5a82f9efe80f0076cbe1986466f3ae5bbd` |
| `.planning/milestones/duplication-audit/notes/close-review.md` | `cba17a0b5c9e596ab3b51f8ac472aaf07a68c136bb91e9fc412475394ffc76d7` |
| `.planning/milestones/duplication-audit/notes/question-sweep.md` | `fd6a1cff51bee958d05e23c0a435d8970f2f9e6493f3d51e44434e9b242a7bd6` |
| `.planning/milestones/duplication-audit/notes/delegated-rulings.md` | `f6d58c572157590e6bca0ac42fe954b22fc9075ee5696ebadb7de678c5a338b4` |
| `.planning/milestones/duplication-audit/notes/reviews/close-r1/FINDINGS.md` | `76116dfcdf2930bfa3eb6d3ee13075fa7bf504ceba1ad3d31695d05b59422b44` |
| `.devtools/components/modules/skills.md` | `d47292250177183ba4a8da1dda3d45210b14fe832d897e44c5f90805ae429c46` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `674070ebc9a8b5437520dfc047ebd69d61a4310a0a56a0d4dab749ba9ef299d6` |
| `skills/phase/process-phase/references/implement.md` | `aeb0843371e1b00361e8ef00c34debb5a36a1e0a297b4b02fa32f6826102b1e2` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `a7e572488f4044f641da8d1de61c5a4a92a8192deb8b3b2891948947cee74da0` |
| `plugins/dvt-milestone/skills/process-phase/scripts/review_tool.py` | `674070ebc9a8b5437520dfc047ebd69d61a4310a0a56a0d4dab749ba9ef299d6` |
| `plugins/dvt-phase/skills/process-phase/references/implement.md` | `6aab8c2df62e5cb5aa22e55b8c8dd20b6035a540fd7a25dfdef4df762ae3878a` |
| `plugins/dvt-phase/skills/process-phase/scripts/phase_tool.py` | `a7e572488f4044f641da8d1de61c5a4a92a8192deb8b3b2891948947cee74da0` |
| `plugins/dvt-phase/skills/process-phase/scripts/review_tool.py` | `674070ebc9a8b5437520dfc047ebd69d61a4310a0a56a0d4dab749ba9ef299d6` |
| `tests/test_tools.py` | `fc7e903f691d1e98f919e9b98f656b395b2e034db6bb46f0139ac9f4af2ed7d1` |
| `tests/test_from_gsd.py` | `0891c057d23be7d9fd02d46fd7a1d4eee25f7d97f477c4aa0fc72cd96518cb0f` |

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
