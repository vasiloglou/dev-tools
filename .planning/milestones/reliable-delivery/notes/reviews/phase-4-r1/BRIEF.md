# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

The diff should: admit a seat to a project panel or single-reviewer exception only through a coding assistant that serves the pinned model and has a recorded version, read-only isolation and capped effort; refuse direct chat API routes before any launch with raw_chat_route; report every seat's outcome with none counted toward the quorum; record who actually answers (seat, harness, model, version, effort, billing) in the round and the synthesis; behave the same in both installed plugins and in Light and Full. Synthetic qualification keeps its own admission. Non-panel single reviews keep their API routes. Is there any pin, coordinator state, purpose, edit order or caller for which a raw chat or incompatible route is launched or counted, a qualified CLI route is wrongly refused, or the recorded route differs from what answered? Do records from rounds sealed before this change still load? Does each test fail when its rule is bypassed? Do the guides and the study report say only what is true? Report wrong behavior with a reproducer first, then missing coverage.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. A project panel with any API pin launches nothing.
- C2. Single reviews through glm, qwen and deepseek are unchanged.
- C3. PANEL_HARNESS_RULE equals the committed model.

## The change under review

The work from `3a207d3c` to the working tree at `defdbc0a5a3e`. Its diff is `.planning/milestones/reliable-delivery/notes/reviews/phase-4-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reliable-delivery/notes/reviews/phase-4-r1/diff.patch` | `651201c99e542c563d8348dc9016656615f35f2246dc2d2643896804c07fbb3e` |
| `.devtools/components/COMPONENTS.md` | `ab03a4b6e0ccadd6cfb8f122d8250a2c2447e145ddcc99821968cf33e06c9d49` |
| `.devtools/components/modules/skills.md` | `c2ef1b30121b660859062d72e487014d219c2c7fe4ce707bd8af101c785e8775` |
| `.devtools/components/verification.json` | `571d958b7bd6f6013ae9d6a60f6829168b1fa2ec5c596dc0d43d66960f1536ee` |
| `.devtools/reach-evidence.json` | `ec3e37544737fb9557becd176b54774f256a5cc4e6fb724d121e31417c841077` |
| `.planning/milestones/reliable-delivery/notes/phase-4-model/model.orm.yaml` | `98f84d5369c6f4e18d8124cc771a70c5ba0c51171447006558bd5a6a3ffb582e` |
| `.planning/milestones/reliable-delivery/notes/reach-start-phase-4.json` | `bca469a4eb32cb4e9ffb02dccfd9a87806288755ba1741d1d31ade4093b59738` |
| `.planning/milestones/reliable-delivery/notes/study-decisions.md` | `3ed01bfcbf34796e7250407cf9505dd5df4f8aca4f92fb5d39221cde183fa4fd` |
| `docs/milestone.html` | `b466bf1b8eb539a4d14b41fa8f94fb9a873ac269d732e432ce269270109f6c94` |
| `plugins/dvtm/skills/process-milestone-phase/references/review-tool.md` | `68668f57fb7791629ce03597c1aeff2cc723b5ea023530a89e086f46714ebafd` |
| `plugins/dvtm/skills/process-milestone-phase/scripts/review_tool.py` | `aa8759bc989083a316040e4809559cda0c5269e58c8ca3a7682def2444ad67d6` |
| `plugins/dvtm/skills/process-phase/references/review-tool.md` | `68668f57fb7791629ce03597c1aeff2cc723b5ea023530a89e086f46714ebafd` |
| `plugins/dvtm/skills/process-phase/scripts/review_tool.py` | `aa8759bc989083a316040e4809559cda0c5269e58c8ca3a7682def2444ad67d6` |
| `plugins/dvtm/skills/review-panel/SKILL.md` | `87d00bcb6d7296b96d4bb88b4435d80cee444686576742f7e1384a23912fdfaa` |
| `plugins/dvtp/skills/process-milestone-phase/references/review-tool.md` | `68668f57fb7791629ce03597c1aeff2cc723b5ea023530a89e086f46714ebafd` |
| `plugins/dvtp/skills/process-milestone-phase/scripts/review_tool.py` | `aa8759bc989083a316040e4809559cda0c5269e58c8ca3a7682def2444ad67d6` |
| `plugins/dvtp/skills/process-phase/references/review-tool.md` | `68668f57fb7791629ce03597c1aeff2cc723b5ea023530a89e086f46714ebafd` |
| `plugins/dvtp/skills/process-phase/scripts/review_tool.py` | `aa8759bc989083a316040e4809559cda0c5269e58c8ca3a7682def2444ad67d6` |
| `plugins/dvtp/skills/review-panel/SKILL.md` | `2e30e9b9bcc6a09617bfe95c1d812a3be7ff7cd33a5469a40d5185c5855110e2` |
| `skills/milestone/process-phase/references/review-tool.md` | `5459c534a7846f6b87a268dc94b22efb581f68f0b15f42c96d97753802ec73db` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `aa8759bc989083a316040e4809559cda0c5269e58c8ca3a7682def2444ad67d6` |
| `skills/phase/process-phase/scripts/review_tool.py` | `aa8759bc989083a316040e4809559cda0c5269e58c8ca3a7682def2444ad67d6` |
| `skills/review-panel/SKILL.md` | `61cb20fbd95015b38967650b1b6e44f167a4b77172ee9833195c51370df25ecb` |
| `tests/fixtures/plugin-parity/documents.json` | `f51026a43054d2a532dcba053e9c66abc3dbed2c5e2c3964f60fc84b01ff1713` |
| `tests/test_review_tool.py` | `395d30156ac27e26df21d55efabd62bdc19689339b06af71fc2ff3c3988bd1ea` |
| `.planning/milestones/reliable-delivery/notes/phase-4-spec.md` | `4274f0914a7f8163d6869cff2ea52bede2fe50d423db8397fa71bc003d687cd5` |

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

Form your initial opinion independently. Compare the diff with its approved baseline.
For each material new or changed decision, check the following evidence.

- GND-first. Name the decision owner and guarded rule for each changed public outcome.
  Trace facts to sources. Unless Legacy applies, compare the diff with the declarations
  even when checks are clean. Challenge a procedural claim. Flag an undeclared policy or
  ignored verdict with an input and consumer. For an external predicate, inspect the unsupported
  capability, input and result contracts, unavailable case, scoped ruling and regression.
- MVP-first. Identify the first real input, public action, expected output and checkpoint.
  Challenge each prerequisite with an omission result or a scoped constraint.
- Structured inputs. Follow the existing reader from source bytes to typed values
  and check each consumer for a second parse of rendered output.
- General repairs. State the failed invariant. Reproduce the original case, then vary
  a legal input with the model fixed. For a modeled decision, try a changed model
  with the original input fixed. Show which public result changes in each challenge.
- Reuse first. Name the existing component, the search or implementation evidence,
  and what the change reuses, adapts or adds.
- Executable evidence. Record independent expected and observed public outcomes for
  the allowed case, refusal and bypass control. Report missing proof, a second decision
  owner or a reproduced failure against the affected change in the existing ledger.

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
