# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does this diff satisfy phase 1 C1 and T1–T7? Check opt-in behavior, retained goals and trial identity, strict file and case binding, parity probes, upgrade and synced behavior. Inspect shared sources and intended generated copies. Give only reproducible findings, each starting on a new line with F1. or F2. etc., with path, line and observable effect. Say what you verified and could not verify. Finish with APPROVE or CHANGES_REQUESTED.

## The change under review

The work from `78ec64ecf9219ebcd595effda5b2dc994d9d4c26` to the working tree at `d668165fb90b`. Its diff is `.planning/milestones/prove-experiments/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prove-experiments/notes/reviews/phase-1-r1/diff.patch` | `89d5647ac7549db1e65abc895d0425d05a1961fa8d9c6c86a79bcf61f9ee4308` |
| `.devtools/components/COMPONENTS.md` | `9d9f47bd19a15990c99ce819dd6205c5926012a6fdcee495be200028b090cecd` |
| `.devtools/components/modules/_root.md` | `dfde7ca47334370d849ac8a1f3f3ad6ff1caf98f2328ac5661b7f313e9f25025` |
| `.devtools/components/modules/skills.md` | `edd5b6a2984336b2b48c0e886cf41eec692621b9fbae5b23130e593c81d80764` |
| `.planning/milestones/prove-experiments/notes/phase-1-progress.json` | `2b48a4cb80f5eaf78b1b1e87f3c4e180f21fa6452203b2f9684feebd1789f7c9` |
| `devtools/PLUGIN_VERSION` | `13b377964e3a32083a6f53e6c4a9c0e4d81594f31035faed41aba7c4cb340e0f` |
| `devtools/ci_local.sh` | `b03c6681ed0fea292504d8d44540e070f55b7491e3275d284f0cd63ebaa41311` |
| `devtools/plugin_parity.py` | `56b84177031c664a57475291734030288c3857784334248900f876a113b23e27` |
| `devtools/release_plugins.py` | `49f390070fca1919e93136b332ab83889299214903e526a430f74741ed67f4b4` |
| `docs/phase.html` | `05f50f660faf4376254ba87bf6fcc138daafb3a90d1f64548a44dee80eab2b7f` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `41191af5aa20e15ee1d71ef6747b335c72f85d8df19a5a0c060047524dd6a3a3` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `db01fec68ed47cb1764dd4097a97ad57a689111a9a9e8cbe98c530d4ef31186e` |
| `plugins/dvtm/skills/process-phase/references/discuss.md` | `286b1085c0c4fa721b6abee30dc6976869e6ec918accf69c48a9ace5ae1fb0db` |
| `plugins/dvtm/skills/process-phase/references/trials.md` | `c9e0ce9360e6617175b8f0af26f8b7b2f18e76f0e71403efc6052771b5cec215` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `e48c98c4b70064a278144d128a1ecc0ad94fd2f01548247b8f1100bec3e3aa45` |
| `plugins/dvtm/skills/process-phase/templates/PROVE.md` | `ecec6cf3f97a2b7e01a0f83646a6cfe10309f40b04608db12ac5ed3387407f2c` |
| `plugins/dvtm/skills/process-roadmap-phase/references/discuss.md` | `286b1085c0c4fa721b6abee30dc6976869e6ec918accf69c48a9ace5ae1fb0db` |
| `plugins/dvtm/skills/process-roadmap-phase/references/trials.md` | `c9e0ce9360e6617175b8f0af26f8b7b2f18e76f0e71403efc6052771b5cec215` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `e48c98c4b70064a278144d128a1ecc0ad94fd2f01548247b8f1100bec3e3aa45` |
| `plugins/dvtm/skills/process-roadmap-phase/templates/PROVE.md` | `ecec6cf3f97a2b7e01a0f83646a6cfe10309f40b04608db12ac5ed3387407f2c` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `91ff9c5a1e86c4d09078edec4716c31a29a471cce5319d7ae8780a0d255adf33` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `db01fec68ed47cb1764dd4097a97ad57a689111a9a9e8cbe98c530d4ef31186e` |
| `plugins/dvtp/skills/process-phase/references/discuss.md` | `286b1085c0c4fa721b6abee30dc6976869e6ec918accf69c48a9ace5ae1fb0db` |
| `plugins/dvtp/skills/process-phase/references/trials.md` | `c9e0ce9360e6617175b8f0af26f8b7b2f18e76f0e71403efc6052771b5cec215` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `e48c98c4b70064a278144d128a1ecc0ad94fd2f01548247b8f1100bec3e3aa45` |
| `plugins/dvtp/skills/process-phase/templates/PROVE.md` | `ecec6cf3f97a2b7e01a0f83646a6cfe10309f40b04608db12ac5ed3387407f2c` |
| `plugins/dvtp/skills/process-roadmap-phase/references/discuss.md` | `286b1085c0c4fa721b6abee30dc6976869e6ec918accf69c48a9ace5ae1fb0db` |
| `plugins/dvtp/skills/process-roadmap-phase/references/trials.md` | `c9e0ce9360e6617175b8f0af26f8b7b2f18e76f0e71403efc6052771b5cec215` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `e48c98c4b70064a278144d128a1ecc0ad94fd2f01548247b8f1100bec3e3aa45` |
| `plugins/dvtp/skills/process-roadmap-phase/templates/PROVE.md` | `ecec6cf3f97a2b7e01a0f83646a6cfe10309f40b04608db12ac5ed3387407f2c` |
| `skills/phase/process-phase/references/discuss.md` | `960eff6f87ad052fbdf2518c95821ad81d6c6447e3b980cacb9d1a64ea40e0e9` |
| `skills/phase/process-phase/references/trials.md` | `f5f4650054feadcfb277ecf20520b00987b61e12a6bebeed32f66ae42c7c98d7` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `e48c98c4b70064a278144d128a1ecc0ad94fd2f01548247b8f1100bec3e3aa45` |
| `skills/phase/process-phase/templates/PROVE.md` | `ecec6cf3f97a2b7e01a0f83646a6cfe10309f40b04608db12ac5ed3387407f2c` |
| `tests/fixtures/plugin-parity/cells.json` | `f35d202f65bb0f402c33adae0beabfde66cda2450b4d486ee0798b25d2236233` |
| `tests/test_phase_trials.py` | `d69888b254b93862bd1fd2e90ffec26bf24db2348603c0c598b178d946703e24` |
| `tests/test_plugin_parity.py` | `fad024b2e90a0dc5d3bb6ee9966369b2eed73a7da6e8e48574a0d5c1ac8d0d3c` |
| `.planning/milestones/prove-experiments/notes/phase-1-spec.md` | `0ae642001d80d6b3de43e38d34ec1b22d022752481840cf9d142446a9be91173` |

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
