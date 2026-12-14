# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does the phase 2 diff meet the current spec and plan without breaking its consumers? Prioritize reproducible material failures. Inspect the scoped feature, test and documentation paths. Use read-only checks only. No other agents, no live services. Return a concise review.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The explicit preview shows actionable, qualified witnesses on committed inputs only, works in both installations and sync, and leaves admission, authority and defaults intact.

## The change under review

The work from `af722dc801469a092ab199294704f842917c68ca` to the working tree at `5bb5a4e988e6`. Its diff is `.planning/milestones/dependency-exposure/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/dependency-exposure/notes/reviews/phase-2-r1/diff.patch` | `512e9327f9f3b9490370997cb954be001a0d79e6c4cfb8406195e56c3bef9609` |
| `.devtools/components/COMPONENTS.md` | `72a0a0bd08010bb0b3dc78afcc3799af10893dcf2018196cad004b413087ec48` |
| `.devtools/components/modules/_root.md` | `5f84c14640ee5ace17f9edadd62b8e697ff4c41fe11f0c2a43641e5e6edba397` |
| `.devtools/components/modules/skills.md` | `6e59a8334d0682ceb4e22db93f351b4a07f4dada9d39a6a3996810816b81e02e` |
| `README.md` | `4219bdc0affa6d1d6cdd421c6d0af970666dd1058e18472c757613374a82c321` |
| `devtools/PLUGIN_VERSION` | `83d303e6b26d4650921ff1388729c76bb1397419877ffcf30cb403e2a5501421` |
| `devtools/build_plugins.py` | `d5583e8ebea4873c60775147733b596f8e9acf9e8db259b86ddfd235477ee1a9` |
| `devtools/ci_local.sh` | `aa3b57cf97d99e27c9e274511ee2bfab82ee50b63c2f7b7bb49fcaceb54c6f5c` |
| `devtools/plugin_inventory.json` | `1e117deac0808cc1714d371ad3794a11bfd7a52a23f5f3c84dec0604ed7ec893` |
| `devtools/plugin_parity.py` | `c7b209264a9bcda987808fcd6443c2010025e6e3419539a986b6acc6219885a5` |
| `devtools/release_plugins.py` | `e26f40f0bdbf1c4eb9c6c536196dfd4a128cc5a845412560248c1795cd957d02` |
| `docs/adopt.html` | `07dee326df95681959c7ad6d1b0d42d0c1a0cd5d589cd8f1b3095c6c65e3efa5` |
| `docs/dependency-exposure.html` | `2f7be91e49710bd8f122c6d2fe4a29349cb81761a20a7cc21e005284aa3077da` |
| `docs/index.html` | `6eba7b9b5c0146a0ce89a828d38171eed4aa7a12b49c578ad1ebdf5e4adba0a5` |
| `docs/milestone.html` | `8e478c54ab5b714a9cfe750f080a171195993af0279b5b5c4c374b3a3404a5a3` |
| `docs/phase.html` | `ba2c32325b0c187624b7a38c4c820bd836bfc2c0ed4be70a7b28db2b55e382b4` |
| `examples/dependency-exposure/README.md` | `40a05ea84ca1a01a649008cc05238c424a8ea6e0705bc0e8f2794534af6343be` |
| `examples/phase-project.devtools.toml` | `173ff88f566791d061ba096d14d660098b67de2207922d7526385b3c2a7b46f1` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `4e8a37bbc2fd85777e8646e8b0ab8aa37268e5650f72f599c1d468ef9187a3d3` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `4313300e9815c5eb3bd233e13601df25800e1d8c0231245b0e990963976f118e` |
| `plugins/dvtm/skills/dependency-exposure/SKILL.md` | `3ad005a969648447e7748c1c7b6ef842f8a59279751782c8c4efcbe013c9fc41` |
| `plugins/dvtm/skills/dependency-exposure/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `plugins/dvtm/skills/process-phase/references/implement.md` | `9e4127ed6bab393ed2279f573d06a6a6e174f06f868a9081fae75df916489312` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `5cd7fcb0da53d25fd29d787510b5663768d077d865428ea02aea0411f11fb392` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `6be4c614859b238616771b6f240254f9dd6cc357b567e19b201116d4f236e48e` |
| `plugins/dvtm/skills/process-roadmap-phase/SKILL.md` | `0d446cb3c4e5a8b843e94c75a35b6771c13c7fae5919ce5352d2164a6170d340` |
| `plugins/dvtm/skills/process-roadmap-phase/references/implement.md` | `9e4127ed6bab393ed2279f573d06a6a6e174f06f868a9081fae75df916489312` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `5cd7fcb0da53d25fd29d787510b5663768d077d865428ea02aea0411f11fb392` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `6be4c614859b238616771b6f240254f9dd6cc357b567e19b201116d4f236e48e` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `668475d9b7a14394c63b087b0095f1b432d536008f47d68e6933704455549c14` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `4313300e9815c5eb3bd233e13601df25800e1d8c0231245b0e990963976f118e` |
| `plugins/dvtp/skills/dependency-exposure/SKILL.md` | `6c5fd49a89779460c2bb6a023fd6dc93c8e267bcaa380d8b51d5c029dcd000fe` |
| `plugins/dvtp/skills/dependency-exposure/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `plugins/dvtp/skills/process-phase/references/implement.md` | `e356225901da3ab24e0033e9509d3eccfcbb241d54127ee992e0eb4ab07bfcc2` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `5cd7fcb0da53d25fd29d787510b5663768d077d865428ea02aea0411f11fb392` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `6be4c614859b238616771b6f240254f9dd6cc357b567e19b201116d4f236e48e` |
| `plugins/dvtp/skills/process-roadmap-phase/SKILL.md` | `84b4dabb7264907cdfca345b8813ff26117c153e66b6391e35c11e053757f821` |
| `plugins/dvtp/skills/process-roadmap-phase/references/implement.md` | `e356225901da3ab24e0033e9509d3eccfcbb241d54127ee992e0eb4ab07bfcc2` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `5cd7fcb0da53d25fd29d787510b5663768d077d865428ea02aea0411f11fb392` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `6be4c614859b238616771b6f240254f9dd6cc357b567e19b201116d4f236e48e` |
| `skills/dependency-exposure/SKILL.md` | `c2a2c374a17a0f807e9d75c9dd46ee7ca8c7e3ba9c1e7d0e6f9141c006f826db` |
| `skills/dependency-exposure/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `skills/phase/process-phase/SKILL.md` | `9b7163bc36aa4fdd8969c2dfc5f05f2822e8094d6921f8775c92cf56deb2ffd3` |
| `skills/phase/process-phase/references/implement.md` | `400bff5b5bd7dcd1fa79126c226343461b151336fa49550ada45d2848c4080e8` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `5cd7fcb0da53d25fd29d787510b5663768d077d865428ea02aea0411f11fb392` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `6be4c614859b238616771b6f240254f9dd6cc357b567e19b201116d4f236e48e` |
| `tests/fixtures/plugin-parity/cells.json` | `35f9495ae1a96f54b7c7a8abc37c433a3eb4ccb3ca7c759d85d56ad00e4b2c6f` |
| `tests/test_dependency_exposure.py` | `440fcd6962c14642c1fa56779a6459ed1c56522265172fdfb41635e2582aa653` |
| `tests/test_plugin_parity.py` | `81755ec5faf5e609d283e6c5ac5b9fa1363f41818900d0a610e7c12f59eb6bdd` |
| `tests/test_plugins.py` | `727523560cb0a0bc447d88bf0ed0eb835a7420e5affebec393fa830f9513270a` |
| `tests/test_release_plugins.py` | `f9a2192851e99e27995afcd8bdb36645d4f613a24b1e36e64be15712b3cac554` |
| `.planning/milestones/dependency-exposure/notes/phase-2-spec.md` | `0558dce57eb270a437881a24eaff030f5fb436534bb0310d09d5ac904a87cea5` |
| `.planning/milestones/dependency-exposure/notes/dependency-exposure-plan.md` | `c816323acef77976bf0adc5189303a024f1119fb02e6dcf2b6553a78c2cf7773` |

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
