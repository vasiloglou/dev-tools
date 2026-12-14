# Review brief: the milestone plan

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the owner approve this six-phase plan for issue #142 without leaving a required consumer case, authority boundary or verification result undefined? Treat phase 1 as a draft, especially where it exposes a dependency the plan must resolve. Review only local material. Do not run project code, private probes or paid tools. Start each finding on its own line with F1., F2. and so on.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The plan covers all five feature groups and all seven issue proposals. Each phase has a measurable outcome and its inputs can exist when needed. The audit reconciles checkout and repository totals without assuming visibility of private consumers.
- C2. An authorized passive inspection can reach every proposed exit in both plugins and a relocated sync. It cannot mistake installed files for verified operation, execute consumer code, leak private information or change legacy behavior.
- C3. A decision can explain optional omissions without excusing protected policy, capture or proof. The plan covers staged, range, handwritten and native completion, and leaves earlier records readable.
- C4. The proposed event timing, migration path, token recovery claims, paired trial metrics and close evidence are falsifiable. Review them against the source and existing project gates, including dual delivery and release pins.

## The change under review

The files below, as they stand at `412b7b04ec1b`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/consumer-readiness/notes/consumer-readiness-plan.md` | `ec87d6435aea572c5c0b2f717498fb9bce5f32b6cfe379e8d3929377bce15c94` |
| `.planning/milestones/consumer-readiness/notes/phase-1-spec.md` | `bcd28c371a69b007fac3c192544ed7799e46ba67a5b9f569fb29165025c4e18d` |
| `.planning/milestones/consumer-readiness/notes/component-search.json` | `561b7257eea9822fbcf33b2d4594263ac2636955958652e45fae133137f5cf6d` |
| `.planning/milestones/consumer-readiness/notes/phase-1-corpus/README.md` | `5b4955c347dc83b544ed10979b0fdc7681c522500fa822b2e42056277fa0c291` |
| `.planning/milestones/consumer-readiness/notes/phase-1-answers.json` | `123202a62d7084cb6db0ec9c76cfb0bf387ba87a6b72e2d1c7f2aa79b4f86532` |
| `.devtools/project.md` | `3e95c740006fba2940bc7ee5daa4744d3cee355565032ea95a0148b36ed2f241` |
| `CONTRIBUTING.md` | `ed36ce2d8b278dee23233be6599ba48bbaa330ae114363cca3db120de51404f2` |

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
