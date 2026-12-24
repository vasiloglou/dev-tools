# Review brief: a read-only verification

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

phase-1-source.patch is the complete source change of this phase; everything else that changed is generated from it. tests/test_wave_index_proof.py is new. Does the change let a wave land anything other than a valid proof and generated index pages that match the sources, or break replay of waves accepted by the earlier script? Try to refute both, and report any other defect in the change. Concentrate on index_outputs, project_checks, inspect and packet in milestone_execution.py, on regenerating pages in a track's own check, and on INDEX_FILES in phase_tool.py. Say whether each new test can fail for its stated reason, and look for code fitted to its examples.

## The change under review

The files below, as they stand at `1e6bb2ef831d` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/wave-index-proof/notes/phase-1-spec.md` | `58ca3d366c64f55f9f318e92c94580afbda4dd1e17fd7f8517bd63bf4a010c93` |
| `.planning/milestones/wave-index-proof/notes/phase-1-source.patch` | `b101e3e5b470658ca7af0b69fed2487a3b1efa4bb6121bc1df4c025c3e99cf8d` |
| `skills/phase/process-phase/scripts/milestone_execution.py` | `6d2d3b313f509bd6d5869115704120e34fa80c96aedf3e2bda6b16033c54e459` |
| `skills/components/scripts/components_index.py` | `4247785d2b92a90b13895509dd82ad4f26acbb02cbe54a54d68471b25d6efe25` |
| `skills/phase/process-phase/scripts/codex_gate.py` | `c8ce9143b320c8530bd3cd192ab40db5492eca016d9757e6de7d6b8747e27446` |
| `tests/test_wave_index_proof.py` | `dce0546d124cf243b54f05b0f878cbf88268635dbddcb3a388aa0602b5eb4966` |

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
