# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to advance the wrong milestone or an unapproved or stale unit. Check the history, approval and branch bindings, recovery, legitimate completion and prior workflow compatibility.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. 4A Both packages preserve roadmap operations and support native milestone setup, eligibility, branch checks, start, pause, amendment, resume and verification of completion.
- C2. 4B Identically numbered phases in separate milestones remain independent.
- C3. 4C Missing or stale approvals, changed files, interrupted or replayed progress, foreign branch and wrong-unit evidence cannot advance or replace history.

## The change under review

The work from `9eae0ed7` to the working tree at `e48ea3a9c9c8`. Its diff is `.planning/milestones/plugin-feature-parity/notes/reviews/phase-4-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/plugin-feature-parity/notes/reviews/phase-4-r1/diff.patch` | `2b5b7951d88279409810d8799312e956591e59f1c0251f336359e686332e06d5` |
| `.devtools/components/COMPONENTS.md` | `85ec9d5f94d0d94d73389f2615eb4cd0e589e7c12bd64ea9f6d617b1350ebda9` |
| `.devtools/components/decisions/a3540ce63175436485d2f5de014a41a2.json` | `e2fda908866282aab9bf2fb818858a6ceba66e4e322cf2ab3019d9ae7eed4dde` |
| `.devtools/components/decisions/dd20f6608fa8456f8b1296f12b5b8246.json` | `a3b899a8335f4784ebe6b86d33c99a84a05b6efb2f9db335067c320bd868633f` |
| `.devtools/components/decisions/e3c844d27bf24e628910320b1fe6c2b1.json` | `23b6e2ed88fdada8de32c35ec59b01397e652bd942a594788220a8e941515863` |
| `.devtools/components/graph.md` | `ffc2874960d241b9372b54edd7da1ca73f6a96da59c43ef574a281b11771ab27` |
| `.devtools/components/modules/skills.md` | `ff24f91911de235fd9417610c4fc9d397ce36ea09321200a322541cdea4b15b6` |
| `.devtools/components/receipts/11d6d875f66941b79020bc0742636d9e.json` | `d671891bd40c7ae45bf45a20fb64ffde7b55d5dcd34e271674b9aa5970aae33c` |
| `.devtools/components/receipts/45f76376cea04850acd390ecd8d027c8.json` | `a3f5d2fb1e509bef97541fdf38aab0b9cb81b94f5c5af04ac01591c53ae8f4c7` |
| `.devtools/components/receipts/65d07a6ceb464889919afbcac1ff3288.json` | `ff4345570079b3031d2308afeca7781f8171f7e9d72666b34a6d985dcbc8676c` |
| `.devtools/components/receipts/8f61e1a2365f46ce8f0013be1b4bb6fd.json` | `b75b97650cb42d97ab064da2fa7897722a8bc1cb17a76c492cda1ab4f631a8fb` |
| `.devtools/components/receipts/9ae077ab80ba4345a728430cdab68cd0.json` | `70181284f4f1c97ce8d385ef513ab49efe7ce766dddf17d82a8131d0554fe350` |
| `.devtools/components/receipts/b86f8d6aeeda468da0bb3b10f10d4323.json` | `dcd322f5146ac2b6f70208273d98650975f9346f279275684b07e5a6aec92a28` |
| `.devtools/reach-evidence.json` | `3cd14aed7b752bc261cd2f082181675aac89f502267f7c2cd8f944da9b460206` |
| `.planning/milestones/plugin-feature-parity/README.md` | `e47bb3d92ec4adf9d8f58c6841a5d39e2bc249e316984baf84b471485255b8af` |
| `.planning/milestones/plugin-feature-parity/notes/phase-4-ruling.md` | `6018d07ae8eb800523098d8433e6414af6167f19dcbbb70ae972833b1f9e7426` |
| `.planning/milestones/plugin-feature-parity/notes/phase-4-spec.md` | `ec81c331866ff7719d917f869708889c257193e2e03ee3d9dd8572e2da927f6b` |
| `.planning/milestones/plugin-feature-parity/notes/phase-4/component-review.md` | `ac59c8226bbdd90eadd4ee563491633c5ee0b501dcf232a190f8be571ac8757c` |
| `.planning/milestones/plugin-feature-parity/notes/phase-4/initial-tests.md` | `d65a8991d4bf9af6b7ff8ee2f6f8bd9af9669a53864e2b37869fbfd397fc633e` |
| `.planning/milestones/plugin-feature-parity/notes/phase-4/reach-start.json` | `06eb98f051cd475b7f6b7059db1baa7a3986a15107bb27cd465ff45fe37d0929` |
| `.planning/milestones/plugin-feature-parity/notes/phase-4/readiness-initial.json` | `dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b` |
| `devtools/PLUGIN_VERSION` | `e959f750e92dbb7614ae28ac96f0a37272caed81d8bbb758791af7bfbb6106a0` |
| `devtools/plugin_inventory.json` | `2c8af26cca7d2d6000e9d58af41c986a6d2a56bb6abb67605dd93563fd6f501b` |
| `docs/milestone.html` | `3ff602a0a4f09d9b9b4276ab893a59918d386f027641181d07666d5e6ca6d4e2` |
| `docs/phase.html` | `01b9cd016d6431323b35824e4aeeb1571a82b36e8e4a2b9d2bbecb92dcc75c66` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `4b6f32f6d17e074d3a7da4ed1b57901aefa4546baec8779dec1af1c0f5735676` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `4e1fddc98b14ad49fbe98fb40883d90d0b15bbdd01957503164faee57e33a6cc` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `ddcdaf14e8092d62007deee665818ba41a46b38d3bee87c573b9df786e4edc7d` |
| `plugins/dvtm/skills/process-milestone/SKILL.md` | `23af9da12ee891d37d6c681b3af12e3e5ddd3b3ebc74cca4f64fef9606ab08e6` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `e083107dd4f303a34433caf7049d3e2529a54f6705b1f86171c9110ec70beaa4` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `e40c5cf70dd078c8307b8a33bac00276020cc4330248039c838d53572933de23` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `e083107dd4f303a34433caf7049d3e2529a54f6705b1f86171c9110ec70beaa4` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `e40c5cf70dd078c8307b8a33bac00276020cc4330248039c838d53572933de23` |
| `plugins/dvtm/skills/start-milestone/SKILL.md` | `e35d45cd02929ce9395a63c14a0ef2782ffe564bfc3d70ce8f686c1f25bf4d66` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `07f20b99e1910b327a4a228daf4054f4d0640c94fd574af0a128067f89bd9904` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `4e1fddc98b14ad49fbe98fb40883d90d0b15bbdd01957503164faee57e33a6cc` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `d4fe36876e3f6092a3f94f5d059847a1115fe4de41edfda82dfaccf2bdf5914d` |
| `plugins/dvtp/skills/process-milestone/SKILL.md` | `6a43b4bd51303ba75853c4c754214cc86f0f0fde8f85df840d0a8996f7bf428a` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `e083107dd4f303a34433caf7049d3e2529a54f6705b1f86171c9110ec70beaa4` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `e40c5cf70dd078c8307b8a33bac00276020cc4330248039c838d53572933de23` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `e083107dd4f303a34433caf7049d3e2529a54f6705b1f86171c9110ec70beaa4` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `e40c5cf70dd078c8307b8a33bac00276020cc4330248039c838d53572933de23` |
| `plugins/dvtp/skills/start-milestone/SKILL.md` | `07219caa75d9a48364f0f74b73ffef01a5ef30d2bd02965cb943121c544c0d84` |
| `skills/milestone/process-milestone/SKILL.md` | `0540929d6f4a9fc651b9daa1c25fc1d4d03cffb76f4cdf2a6459f620879f4c6a` |
| `skills/milestone/process-phase/SKILL.md` | `406fecce4e89e0d78d9b2d99faa6bc3ff5c3e18dc09499620059dff33e7a1ab9` |
| `skills/milestone/start-milestone/SKILL.md` | `cd512db2c8cd7949b6ec348fb2ec3ba65f7aa1d0a16eafec9051739a78b061df` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `e083107dd4f303a34433caf7049d3e2529a54f6705b1f86171c9110ec70beaa4` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `e40c5cf70dd078c8307b8a33bac00276020cc4330248039c838d53572933de23` |
| `tests/test_own_index.py` | `594ac73a48aff68246caf3cfc2d7b58feb178cb4f6545f4a02ffc759a97727e6` |
| `tests/test_plugins.py` | `bb70b4cd4e62992c19f1f3f861927a33555487a7dac0818b3f41759c030d52d5` |
| `tests/test_toolchain.py` | `b6d7dcf8b4dd8b4be8cc1dad6250b12af9e151de6c9df45038d40e6b8e71accf` |
| `tests/test_tools.py` | `9c739b205013ec8c23ef09b494f515503456fb5d09b2e56cdbcb1d11849390cd` |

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
