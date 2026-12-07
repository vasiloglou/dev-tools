# Review brief: a phase spec

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Validate these revised Phase 2 corpus labels and the narrow historical controls. As the independent reviewer, supply a replacement sealed holdback in exactly one fenced JSON block with keys sources and answers, as further specified in the question. sources must be four objects id and source, each containing standalone app.py for app:entry. answers must map each id to an object with rule and expected. Include one finding and one clear control per family. Use supported direct imports, aliases/one local helper, lexical handlers, simple cleanup or explicit ownership transfer. Respect the JSON syntax-only and failed-publication rule bounds. Keep all new source, expected answers and case discussion inside that JSON block so the author can see the verdict without reading the holdback. Outside it, give findings on the tuning corpus only, and a verdict line.

## The change under review

The files below, as they stand at `ccfb31defb19`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-safety-contracts/notes/phase-2-spec.md` | `e4680931c01fa1a86608e6a6ed33242341169bea3a29d95c0175a4adcc27aceb` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-corpus/README.md` | `36576609f498985a040bafa7a2a738014f567b625bf9cede6e91840de5831579` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-corpus/tuning.json` | `b728d7daabe6bd21cf813942615c9ce55b860afdd8a0bd5757070c768c5f733c` |
| `.planning/milestones/python-safety-contracts/notes/phase-2-corpus/tuning-answers.json` | `5a50b90e2aa04a59ffffd6a5b4fb8c1c36530e05f75e530d0be11f94828da7a1` |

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
