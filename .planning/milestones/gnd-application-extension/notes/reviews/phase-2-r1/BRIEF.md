# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independently review gnd-application-extension phase-2 against the approved plan, in particular Try to refute E4, preservation and refusal, exact preview and effect, delivery of both explicit-only policies, independent case coverage. Read the FIRST diff.patch in full from the phase start through the last test. It contains the complete implementation, spec, tests and delivery changes. Later whole-file copies can truncate. Report any missing portion of the change diff. The operator ran actual GND and compares the two installed captures separately against fresh executions. The large JSON captures are hashed and retained separately from this code review. The broader delivery suite is a separate mandatory gate before recording completion. The owner selected auto=true and Gemini through close. Inspect the scoped artifacts read-only. Do not edit or run tests. Seek counterexamples and distinguish genuine defects from preferences. Give concrete reproductions and line references for material findings, each starting F1. or F2. etc. If none say No findings. End with a single verdict APPROVE or REQUEST CHANGES.

## The change under review

The work from `b12f8aebd9df0e23bce310cc9b26710e90ff6c10` to the working tree at `024e4855aade`. Its diff is `.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/gnd-application-extension/notes/reviews/phase-2-r1/diff.patch` | `b76c527143de67758746e80ce8035cd95d043aa1fa16ba14195ad3c03602b616` |
| `.devtools/components/COMPONENTS.md` | `9460ac7b1f696bba71a8e0b2a04a708260f51a2a5849ffe183cfd5ab0eb2fdb8` |
| `.devtools/components/modules/_root.md` | `d9e854f4c0a11ab9e2014aba6e5013919249b9f7cc06478aba10ce3469f66297` |
| `.devtools/reach-evidence.json` | `6bf506b71bb8157de3c69ea0a06387f2eb3056cb7c1ccf6dafc4897241933d87` |
| `.planning/milestones/gnd-application-extension/notes/auto-intake.md` | `7514e8d0f1868c86c6490dbebb270a978785dd1281ce4a3ee96af15630465b5a` |
| `.planning/milestones/gnd-application-extension/notes/phase-2-spec.md` | `6241ab65ac42f6b82f3ad335b5c12ddc819bfc8e7aa50a8528124520371e5b02` |
| `.planning/milestones/gnd-application-extension/notes/phase-2/admission.json` | `edbd557e3d4a9c54d622e678dc0d1215956c6eeda3157939001887618cdde8cf` |
| `.planning/milestones/gnd-application-extension/notes/phase-2/executed.txt` | `2144e14f11923c769dc988d0ea55c46e0810fb79b9c0503e2cd541ec4873c943` |
| `.planning/milestones/gnd-application-extension/notes/phase-2/hook.json` | `0f93c58f7997347aa38b3e5cc782127edbd3a5ae31bbd7fd156c349fc6fd4b0f` |
| `.planning/milestones/gnd-application-extension/notes/phase-2/preview-ruling.md` | `87735152d114afe2f35d75bbfc2468d8678a56868007dff20f56de5055f40fd3` |
| `.planning/milestones/gnd-application-extension/notes/phase-2/reach-start.json` | `2fd5ce23166b766a1efb1e7470e3aeb19ef70aba61f04e1c92f698dfc911ade9` |
| `.planning/milestones/gnd-application-extension/notes/phase-2/trials.md` | `60419f31b118ef2593feaf91037034e6bc3eaa582f56f2d3200e3e83e048553d` |
| `.planning/milestones/gnd-application-extension/notes/phase-2/verification.md` | `9f001c65a79655238f4744793af3967daf451feaa4e1a0b8281a919def4b3fe6` |
| `devtools/PLUGIN_VERSION` | `da7ef2c650bd6d201778dd5b825d7e98dac63ed5b00c00bf127b03a1372e99e6` |
| `devtools/build_plugins.py` | `d57cf1dcf42ff0a49865aaa9106178148eeacaaecd816491323b5fe7071fa4c1` |
| `devtools/ci_local.sh` | `a330bafc06e964af8622ef5c6553b5108c6494c152f86fcd55820dbe481e8541` |
| `devtools/plugin_inventory.json` | `3980557d1f8eaa61ac8be0654f56af43794a2ffa3a60bcaa9987c49416541ccb` |
| `devtools/plugin_parity.py` | `234f0155f2c3fc0a55922eb4c0cdbfae138ed094dfe880210567e69d031dd55e` |
| `devtools/release_plugins.py` | `fe3265677ab7c91e340b8f990e42dda3c472384067207915b8827a3bbb9eed2e` |
| `docs/adopt.html` | `ef26bd98b4498ae762fd26730d0d14c1d39085588d0f5b8640409810da7aa714` |
| `docs/gnd-application.html` | `03b1899c050abb134aa8675286c935b52789465e1396d32a10960a5b2f644bad` |
| `docs/index.html` | `7af5b483727abce1babe3a2c9d686780ba0552ee02d0b5d10d4d1e1744caf673` |
| `examples/milestone-project.devtools.toml` | `2b4f20f9cb0067e267358517303dd8e05ac46b407c72f9377795e80cb3e6787a` |
| `examples/phase-project.devtools.toml` | `07f2221a613123364c141c129d14ab4e91a7dc8bd7c959e75fb02c40d1bbabc2` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `b1a50865f25c6d7c852deac771d3f7d06c43563279baa75f39a54f2fc62de818` |
| `plugins/dvtm/skills/gnd-existing-applications/SKILL.md` | `f7d0fc018b41f070c91d78c0502453ab2c486839ef505014aafe9cafb17fdd85` |
| `plugins/dvtm/skills/gnd-existing-applications/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `49af45f3081076c0b34d38fa64face2763c831b68b798cbd25aef6823d3e028a` |
| `plugins/dvtp/skills/gnd-existing-applications/SKILL.md` | `c82583c565e2f99f81e2bed23e65bc9d32a7cc516db15dac8ba44341e71a1302` |
| `plugins/dvtp/skills/gnd-existing-applications/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `skills/gnd-existing-applications/SKILL.md` | `807cf164a18b64e647e038f7e47aefc944e8dd18534e6e58a43db87cf7c650c9` |
| `skills/gnd-existing-applications/agents/openai.yaml` | `a1499d95abd8447558c535fe5554adcc3c9b988a0a39264a6283d430effe1e94` |
| `tests/fixtures/gnd-existing-applications/extension/README.md` | `562726b9d40de309fcdf0612000d8f1fbee94f7359feffad8d99ad47c0fa9c24` |
| `tests/fixtures/gnd-existing-applications/extension/check_out.json` | `b0125fe495740140bf436035c4afcbbf31611294719d0c0e3ed01d3b8b7a1c95` |
| `tests/fixtures/gnd-existing-applications/extension/checkout.py` | `79581f14bdc07881ef67683dacb1612edf5cd8485f00f5424bf36d40d35226c4` |
| `tests/fixtures/plugin-parity/cells.json` | `bd7f72e60ede824e42103948e7cc0a59047b06dc793fa4ea2ef235fe11728ee5` |
| `tests/test_gnd_existing_applications.py` | `637b036880070c417bad5afa732076f1834fe5ad244d012bf5d371230de11d84` |
| `tests/test_plugin_parity.py` | `6863f9eb7f543b379ce7168bfebf892f4bb0dcbaf377e8e86adf0b5c7193dbfd` |
| `tests/test_plugins.py` | `02fc071fea62ddb4c9588d83f720ead79a5198da199c5a3d38ae9dce095d4593` |
| `tests/test_release_plugins.py` | `cd470ffb70269c6132cc70b00dd1df7b0c51ee80b2f2b70177653e1ebe27111e` |
| `tests/test_sync.py` | `c956f82845bc36cb4a5dc6ee6db683f9638dfc7f5f8275595368b1f38be7dfbc` |
| `.planning/milestones/gnd-application-extension/notes/gnd-application-extension-plan.md` | `6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b` |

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
