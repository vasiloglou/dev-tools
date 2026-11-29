# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Which agent configurations, stamp states or executable outputs cause the periodic question to report the wrong role, date or version? Test the boundaries with disposable fixtures when possible.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Fresh checks are silent. Stale and missing stamps are due. Worktrees use the intended answer.
- C2. Role rows retain absent configured coders, label the reviewer default, and omit account credentials.
- C3. Only version probes run and no CLI is installed or updated.

## The change under review

The work from `43a691d` to the working tree at `feb30836dccd`. Its diff is `.planning/milestones/agent-quality/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agent-quality/notes/reviews/phase-3-r1/diff.patch` | `ad8d072df98cbe765d94ba9525169c57f6d6c724a784ee32ef117d7aaccbe47c` |
| `.devtools/components/COMPONENTS.md` | `db8bfe3a1384568048ed31cdecfd5a8349fd629ceff488f1e722dfe3f3c8e322` |
| `.devtools/components/modules/skills.md` | `6ac57013c6116bea55817048828eb32a5828b85d2c7745afb258c72b73be0fda` |
| `.gitignore` | `92067b1b59d30669a43da649ec7e6b147aa702951df18556eee355788e49ef66` |
| `.planning/milestones/agent-quality/notes/phase-3-gate.md` | `4af61184b343fe6f8e31cd9abdb8c57c728a000b28f2f89d225233bfe3293860` |
| `.planning/milestones/agent-quality/notes/phase-3-spec.md` | `5be6ef9089e564c8a924c43d2d4eed24ce07a84b1c08c8caf808f36e66d53060` |
| `README.md` | `34a5359d314a3fa1b1c35d9458447f0d662ba8950a2043ac0f2046fa255928b0` |
| `devtools/PLUGIN_VERSION` | `0a6c8dc4148eed841498d2c2be544947a62f8f50c381b2e64bcd7ce40461cf34` |
| `docs/coders.html` | `8ac2c01bdae74fd0cd97dc385862d8dc953aa1e5b316a1cc5ed3c608c8f6890c` |
| `examples/milestone-project.devtools.toml` | `fd19fc664b923c2138b5f9f76a0a9d09d1836af5084e535c675412ea43654145` |
| `examples/phase-project.devtools.toml` | `23b4b2321c1098a94cb7576492770f5965a8e016dfa7ea65e991f5d4b65f0524` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `aa1f6bff76841382b5a07d04225beae43661add14b5a0c1db3a9a0f81200dd74` |
| `plugins/dvt-milestone/skills/coders/SKILL.md` | `e040b9eff0433c1a85d1ab42aa7e1947699863e669dd524b75aa468061811043` |
| `plugins/dvt-milestone/skills/coders/scripts/coders_tool.py` | `3368206849296ee00476aeeed2970d0d6f56e616c989493c93571c49f50bf58d` |
| `plugins/dvt-milestone/skills/process-milestone/SKILL.md` | `a18f9669a55c03172d06ab0517d1c63bc290ed0b87abd9dde42dca623f2fdb10` |
| `plugins/dvt-milestone/skills/process-phase/SKILL.md` | `f1f2eeac0a64b8d1536ec46bdb02c1cd8eafa6d1976f1e584d7095b5f6a3931d` |
| `plugins/dvt-milestone/skills/process-phase/scripts/review_tool.py` | `3255c7be40312a1f536c17dec93fcf58ea54cdebac5f4f0caa1066aa6104dda6` |
| `plugins/dvt-milestone/skills/start-milestone/SKILL.md` | `881b9c014c454396325184ac156e94f6e20ddecfe8d904907996a2352a70e2f7` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `1221d6c216fe0f18410acf8919f1c4be2ec3b3de790ea151dbcd32176f85dae5` |
| `plugins/dvt-phase/skills/coders/SKILL.md` | `81aefc4f79d70311e6ac66e3d5dfa9c4ab258dda52bcaca997ce7a2b189df781` |
| `plugins/dvt-phase/skills/coders/scripts/coders_tool.py` | `3368206849296ee00476aeeed2970d0d6f56e616c989493c93571c49f50bf58d` |
| `plugins/dvt-phase/skills/process-phase/SKILL.md` | `fa5e7f66e624b268c0157feacdc0966dc8661e89537c3c04abca9ca5694b7ef0` |
| `plugins/dvt-phase/skills/process-phase/scripts/coder_pool.py` | `4003b9af7b718130d5cd9e49ee3d8c81b4538a96d378af29b711243aa2f88b9c` |
| `skills/coders/SKILL.md` | `8bdd2d7d88638bc0ec78df8213843fee112e2ec10898e114acdde1a9c4e7f3ed` |
| `skills/coders/scripts/coders_tool.py` | `3368206849296ee00476aeeed2970d0d6f56e616c989493c93571c49f50bf58d` |
| `skills/milestone/process-milestone/SKILL.md` | `81391143a9b498fa4d0753792f3f377bcabe2f1edb4756018efba3abc7563fbe` |
| `skills/milestone/process-phase/SKILL.md` | `890d650e0c404a56cba2414bba0665b9cd76ef57715bf908f0e60ce3df096251` |
| `skills/milestone/process-phase/scripts/review_tool.py` | `3255c7be40312a1f536c17dec93fcf58ea54cdebac5f4f0caa1066aa6104dda6` |
| `skills/milestone/start-milestone/SKILL.md` | `35f064eb8afa4e2e08a294e9afe96cbe68f0518e4bd187c690f41279740dac0a` |
| `skills/phase/process-phase/SKILL.md` | `d35e0dce9717b4c72780652c41dbf5ae7b63b61f99569749a2c2bc64b0d862ae` |
| `skills/phase/process-phase/scripts/coder_pool.py` | `4003b9af7b718130d5cd9e49ee3d8c81b4538a96d378af29b711243aa2f88b9c` |
| `tests/coders_corpus/versions.json` | `e8dafb2e0834b768ec5b8f8d4d81c383a66ef52af96cf6218ce6742e1a1d68ea` |
| `tests/test_coders.py` | `a0422e68097b3322d260b8d3770750d0b68ae83f178c3d11e87882b534e561f3` |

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
