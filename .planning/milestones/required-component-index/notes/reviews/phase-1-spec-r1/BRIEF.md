# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the phase 1 spec and fixture corpus be implemented and independently tested as written under the approved plan for #177? Check the interfaces, ordering, refusal and retry cases, coverage, authority and verification boundaries. Report only concrete defects with a file, line, observable consequence and reproducer. Distinguish phase 1 from phase 2 and identify any assumptions you cannot check from the supplied files. Start each finding on its own line using a unique literal label F1: then F2: and so on, with no numeric list prefixes. Use exactly one terminal verdict.

## The change under review

The files below, as they stand at `a53409147369`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/required-component-index/notes/phase-1-spec.md` | `8107c48bcfdd6019837bd0402d83c8f6a113c1f132e3ec5678f6f24cc4c30581` |
| `.planning/milestones/required-component-index/notes/required-component-index-plan.md` | `ae9863832b3676b08cebd774c93133f428551b1c4c2e2283f71472e6bd3659a8` |
| `.planning/milestones/required-component-index/evidence/phase-1/greeting-baseline.txt` | `2ee7b5f401ebc393619a2b8400722bef4f5a912b5bb2e35d5229381716cbda24` |
| `.planning/milestones/required-component-index/notes/phase-1-corpus/README.md` | `7f2b760196f89b45676909855371f475762e184d83d77b68d16e8db690e25967` |
| `.planning/milestones/required-component-index/notes/phase-1-corpus/answers/README.md` | `38a4c7807b4d0738de62b14941706318638f5dfae97d49ea2508861b87a6983b` |
| `.planning/milestones/required-component-index/notes/phase-1-corpus/answers/baseline.md` | `de8e58e7b225dfd4bdbf6d2646d7005556d29c9d03fa0c4e6e7f77cdc4840bcd` |
| `.planning/milestones/required-component-index/notes/phase-1-corpus/answers/build.json` | `c6522295440bfeb5d26fa0f90c4643528ba0b68843c20d45aae2b117be9fe884` |
| `.planning/milestones/required-component-index/notes/phase-1-corpus/inputs/.devtools/components_index.settings.json` | `0a6045bc70933e8865b5a28143b22b50bbd886a204bacd2f78229d08f8a03e6f` |
| `.planning/milestones/required-component-index/notes/phase-1-corpus/inputs/.devtools/ontology-policy.json` | `1d61851b52e5a998894c5da7be4de92b9a0b29562964048fe4bfeb1dc92e5cb3` |
| `.planning/milestones/required-component-index/notes/phase-1-corpus/inputs/.devtools/project.md` | `9ba17d969d9e6c3d4446d4a11e56e1c8581f6f5e740749297f18d8cb0cad8f24` |
| `.planning/milestones/required-component-index/notes/phase-1-corpus/inputs/entry.md` | `72c65a858a3db9c1d8398fabb42c4f8c3edbc1c840a5e1fc4f92c3fef0e0cec9` |
| `.planning/milestones/required-component-index/notes/phase-1-corpus/inputs/host/__init__.py` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/required-component-index/notes/phase-1-corpus/inputs/host/greet.py` | `a55c14346b5c0e11da873793db175efd28d4840a330a5edba18d03d7d7310626` |
| `.planning/milestones/required-component-index/notes/phase-1-corpus/inputs/queries.json` | `a6cb58ecb6e2b8c86d0a93f5a999f0a8da2568ad54a310d60cab1bf2ee01cd5a` |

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
