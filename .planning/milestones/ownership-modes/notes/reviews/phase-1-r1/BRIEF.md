# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this authored diff for #126 implement the spec? Focus on mode validation, advisory versus infrastructure failures, compatibility, durable state, warning selection and regressions. Inspect the actual diff and tests, give concise reproducible findings and verdict under 600 words. The packet omits generated copies, generated index pages and replay evidence checked separately. No tools available. Evaluate statically and give concrete inputs for findings.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. No silent ownership approval is produced when proceeding without complete evidence.
- C2. Existing valid admission and grace policies and ordinary gates retain their behavior.

## The change under review

The work from `8ee16eb9216c290fd4abf1bb992bcc505b17d6cc` to the working tree at `8ee16eb9216c` with uncommitted changes. Its diff is `.planning/milestones/ownership-modes/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/ownership-modes/notes/reviews/phase-1-r1/diff.patch` | `281de40a5e0c3dda58dcba908c25201ebcb5e94b534693f1a2a46431c41cf18a` |
| `.devtools/components/COMPONENTS.md` | `3c21d758b74e635307667acf9f18c1507eed215ed2c42e089c5b7812dd1568cd` |
| `.devtools/ontology/mappings.json` | `5a267019742ab42b6840d8897d567b13b3c2773fa6a32960c68641647be7632e` |
| `.devtools/ontology/reviews/components.ontology.json` | `c029c06e0a6fe17b9653594a936e1cf50ab4402f3d6b7f2dd13a242ab6152bda` |
| `.devtools/ontology/reviews/phase.state.json` | `493b99a87ea21105e58c35554a5466ebab55fad94e1e71a8201948de8b4deb61` |
| `CONTRIBUTING.md` | `53fb534b8f42ed9c017a914f809fbd8c14cf331a52081517a1d0373d9baa5ac6` |
| `README.md` | `22ce66719224dcf50d338183ec632d6404483f14f35f3f6024de7992d9044755` |
| `devtools/PLUGIN_VERSION` | `462383ac1c1174e713ad78130cb5538502299bda38a07f05089a4e3a08b4f0e5` |
| `docs/adopt.html` | `fb229acdd212b93bf5eacba0e84cdcb4048b7be2405f146773c63ad8abb9162e` |
| `docs/ontology.html` | `41a4745db6b081e9bbaf43c151e935ff48dfaa66474ea8975df9cf847039319b` |
| `skills/components/SKILL.md` | `55e670618766313a0122fff59afde80bfc3ac6916da6216d9a14d5b90534b20a` |
| `skills/components/scripts/ontology_admission.py` | `32c583df83f97026d317f96fb3e282dd38d177c4235ed990dcc1ba94503cfa90` |
| `skills/milestone/process-milestone/SKILL.md` | `a7dc8c8f74b9b910a149b112038db7bec84c1f61863c770dd2ef3df3228634d4` |
| `skills/milestone/process-phase/SKILL.md` | `f5ad56629caf462eb5b1a2bf0d027b393d35b20a69a7f4674e3836496362df32` |
| `skills/milestone/start-milestone/SKILL.md` | `faef25e66e6e6b7d9b2ffac6b804fc19dae467f587c7598246f767dc8598e398` |
| `skills/phase/process-phase/SKILL.md` | `5776962558618e536e593144cf8932006119ca330f8bbd65954fef0d755665c9` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `ae76710de234ac81a631ca4efe8113cf6ed1f8032dc36ddc57938c52ebba6e2a` |
| `tests/test_ontology_admission.py` | `36e8970ae5af02942e9acfbb2adfdfc4250584eaa4bb44eb87807b2e142e370d` |
| `.planning/milestones/ownership-modes/notes/phase-1-spec.md` | `70855978697a21f9d81978325359908962a8527ae6464077c008e7f806af831b` |
| `.planning/milestones/ownership-modes/notes/phase-1-gate.md` | `4509ef6c6233d676660a65c7ca7b3a68b6a32ad0a9917e0d163e22351588f64c` |

You may read anything else in the repository that helps you answer.

## A standing check: code fitted to its examples

Whatever the question above, also look in the code this change adds or changes for a
solution that handles the examples in its tests and fixtures, and not the whole class of
input it is given:

- a regular expression, string split, slice or index over structured text (JSON, YAML,
  TOML, source code, paths, command lines) that a parser or an existing reader in this
  repository already reads;
- a pattern over output this project renders itself (a report, a table, a log line), where
  the code could have been handed the data instead;
- a pattern fitted to the fixtures: it matches every committed example and fails on a
  legal input with other whitespace, quoting, casing, nesting, Unicode or a line break;
- a branch on one literal name, file or message, added to make one case pass;
- a second matcher for something an existing helper already does.

A regular expression is not a finding in itself: one that states the whole grammar of a
flat token (an identifier, a version number, a hex digest) is the right tool. For each
suspect, build a legal input that the tests and fixtures lack and run the code on it.
Report a finding only with that input: what the code returned and what it should have
returned. A suspicion with no breaking input is style: label it so. In your list of what
you checked, name each matcher you tried and the input you tried it with.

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
