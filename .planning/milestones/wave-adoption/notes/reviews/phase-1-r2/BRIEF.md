# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Focused follow-up: does the repair retain the exact adoption receipt through Verify and Complete, reject stale DEC and reviewer authority, and keep the ordinary wave path working? Read the diff and relevant fixture only. Keep the answer brief.

## The change under review

The work from `2c579482` to the working tree at `9fc70fb4f0f3`. Its diff is `.planning/milestones/wave-adoption/notes/reviews/phase-1-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/wave-adoption/notes/reviews/phase-1-r2/diff.patch` | `19783a4a431609f6affd150fa40c852f6c750467f81ffe1021c6b740799be4fe` |
| `.devtools/components/COMPONENTS.md` | `027346ce18315bdfd9f1ff368a42b3c8ed13a1456a5b0315531063907a90d1c0` |
| `.devtools/components/modules/skills.md` | `a5f007b954b86d340d0b7b7a5c0b30497742b9cb12466733cac68cbca564efff` |
| `.devtools/ontology/REVIEW.md` | `1ecf11d55075e1029c67f574f07c610990f7836209904a385ab02d49ba039f6d` |
| `.devtools/ontology/mappings.json` | `783a4059042741121a090d04b9af9c1757c080fa38d4da090f7cb168a85f7271` |
| `.devtools/ontology/reviews/components.ontology.json` | `602c424fd7cba622e8bdc42f3a1cdafd44e4375be85cf7f47c90d0085c62cc25` |
| `.devtools/ontology/reviews/phase.state.json` | `1fd5a11e63a97a6d111279429419461559c701a4d71142942c11d4cec0e6c504` |
| `.devtools/reach-evidence.json` | `085f0d0cb10b648d04616514fb028012164c7455c35f6b41d868f146a04c3951` |
| `.planning/milestones/wave-adoption/notes/phase-1-spec.md` | `621fd7fec8666f9f9511c931f43e23adc51b476f35cce50a215a30f2fa849968` |
| `.planning/milestones/wave-adoption/notes/wave-adoption-plan.md` | `dfd6d62bc196dd88510ea139d94f93002f575ee022020601dc7f8e7d5e1ced03` |
| `docs/ontology.html` | `5564a5db96f13aaeb103f538c3fb00e818b8632084b1bc35c2d44f00e17980d3` |
| `docs/phase.html` | `7a9435619adda57250e06b8b6d2de814223dfc9b27c9feb93b3876a8b66f0b4a` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `972b548a99015b9adfb1f810df430cae3dcdbf2226df215b34557d77f8547c43` |
| `plugins/dvtm/skills/components/scripts/ontology_admission.py` | `50896035a5f70d8fde525818a6853599ba9ff995259f9e918088a65196dc54bc` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `972b548a99015b9adfb1f810df430cae3dcdbf2226df215b34557d77f8547c43` |
| `plugins/dvtp/skills/components/scripts/ontology_admission.py` | `50896035a5f70d8fde525818a6853599ba9ff995259f9e918088a65196dc54bc` |
| `plugins/dvtp/skills/process-phase/references/implement.md` | `5a552ccf309b6543c4d485d1bdd29561090fb4b1dec1671f32c6d569841754b2` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `6944787306d93908657cd5d353a604545ee3bbc45820353c08d4c75f0197daa5` |
| `skills/components/scripts/ontology_admission.py` | `50896035a5f70d8fde525818a6853599ba9ff995259f9e918088a65196dc54bc` |
| `skills/phase/process-phase/references/implement.md` | `362c80be72f8f72e03efe1506ba1551630396e88487a7e7a80ac01e75f00f02a` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `6944787306d93908657cd5d353a604545ee3bbc45820353c08d4c75f0197daa5` |
| `tests/test_ontology_admission.py` | `b131387b073d23dc85892b35e82de4a05decf6d7d8a7c971913901a393d20a3c` |
| `tests/test_tools.py` | `752f374146256c99372a0ed3c1348b100b74e0e4637c87fc79d300b0f595df49` |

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
