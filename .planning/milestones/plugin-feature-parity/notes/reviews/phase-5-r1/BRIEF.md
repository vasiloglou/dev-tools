# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can unexecuted, wrong-unit or stale evidence satisfy an approved acceptance contract? Check realistic pytest selection, intended red, human re-lock boundaries, golden drift and historical completion in both workflows.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. 5A Installed selectors and phase commands exercise meaningful red, lock and green for both native structures.
- C2. 5B Missing cases, collection errors, stale or foreign proof and drifting tests, fixtures or goldens are refused.
- C3. 5C Changing the lock needs an explicit human decision and new evidence for just the affected unit.

## The change under review

The work from `be85f789` to the working tree at `306b3541ad0f`. Its diff is `.planning/milestones/plugin-feature-parity/notes/reviews/phase-5-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/plugin-feature-parity/notes/reviews/phase-5-r1/diff.patch` | `b44c4d8a46476d642a008b39643216f21ecfbac4dd3284b8b26bee32d7acc6d3` |
| `.devtools/components/COMPONENTS.md` | `958c86f9f5cb25cfc7ce1d1cc68c650fc9c735c6f77df3023a27b1fe60d02681` |
| `.devtools/components/decisions/829778efb9644730ae18b7619b5b427a.json` | `9c09dbe9fe8bcf42de8e5e81872af1620b37921ae43d3098262581c32da23628` |
| `.devtools/components/decisions/b615a621660d49228ab7e016232c0bba.json` | `2f6dedeb72e4c9ac7ee7c0df2f4be1080fa771692013d34c83925ef210396d73` |
| `.devtools/components/decisions/fd89e931bf0d4a8a8eace7de935e30ec.json` | `c30e27c694af68b50483d9c8cb58635d3d0287e39b58e5ac27fcbf680d0b4baa` |
| `.devtools/components/modules/skills.md` | `601be4aa401d79e18fe6c9661493715a9080202419f7c6157d020c99961ff89e` |
| `.devtools/components/receipts/0326494250f1447496726381d1545d45.json` | `2ca4d3f54889fe3c3807f5c7e4578adfb39546a22bb8a5e34c78f731347f3fab` |
| `.devtools/components/receipts/32569d2623f44abbb8631705bf49da0e.json` | `2fc0408dd8a6cea126b3f1bc85a003c1fbab4fa4acf426a23644ffb567a48e52` |
| `.devtools/components/receipts/6e0d4d0077de4eff94bd9bf849eed93b.json` | `4356a147c76c6a75f64e1e6f6b5e14c3e69858656fc8b0fa894ed902b49900b3` |
| `.devtools/components/receipts/a1475d817ede4ed7a11ba50abe37f881.json` | `7092fd743f21b905c53ace292639c0f1aeb30aa81bbb620e43fc1667faf0fa80` |
| `.devtools/components/receipts/e46b985de8404041a7714a72f0fe6fbb.json` | `6ece683c9e0f126139876296c02fd8e0c54c118c753c55400d977067a2df4bee` |
| `.devtools/components/receipts/e9c9c6c287d545fc8b5b51b28ebbb475.json` | `c62b173cfd5df5bee1e009ffd328d79266e29591db37812589e6040220d0904b` |
| `.devtools/reach-evidence.json` | `594ae4b83c58bcfd944e9504043bc80a3195597e601944b485862cddd2d9db21` |
| `.planning/milestones/plugin-feature-parity/README.md` | `e6eb632ea3e1d34478d9423e25ae00a08df142eb2363a5f9a97f9b2e0b883af0` |
| `.planning/milestones/plugin-feature-parity/notes/phase-5-ruling.md` | `52b3edad4c8ba8b3cd48b09a87aab6d633b11cf7a5d34b5e42e9087158504bf2` |
| `.planning/milestones/plugin-feature-parity/notes/phase-5-spec.md` | `7bdc1d56ae485ecef833afe95058fa086ca1e84a3159639d7f60ea6fb27192b6` |
| `.planning/milestones/plugin-feature-parity/notes/phase-5/component-review.md` | `57f9762e06154cede52ef961442b33860b670a0c42944e17150b67ed178f256a` |
| `.planning/milestones/plugin-feature-parity/notes/phase-5/initial-tests.md` | `a2e95e7f2650bdc5f13aa23fc546166902bdae38c1caf95f61d823f8430c90dc` |
| `.planning/milestones/plugin-feature-parity/notes/phase-5/reach-start.json` | `64821c236a493adae59275c0cd6be1a0f23fc068bcef79876989c22011c15e1d` |
| `.planning/milestones/plugin-feature-parity/notes/phase-5/readiness-initial.json` | `dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b` |
| `agents/phase-test-writer.md` | `e1719f5df37029382fdf2494a66106d84512757846b20778b49e4e15b5d07a01` |
| `devtools/PLUGIN_VERSION` | `5b57e3b8c153d1d33b0c0f1ee29d3de1bf93232ed95aa78b80fe885e99faa915` |
| `devtools/plugin_inventory.json` | `328f53f2c87614ea44c52ca1f978cbb88aa28335c2d2acdc70eec0d9be62fcc2` |
| `docs/milestone.html` | `fb8b3c79d91c21857e7c546ba1548c647095705c10844ad22e1d300b642efc29` |
| `docs/phase.html` | `0d9145f661afdd62c5d5d86e5a0382da5686ebf302411332dc955e792b80e5ce` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `51fb2adf3ec54612617f943e57debff4d349bcb9c3e12519c526e4c22095512e` |
| `plugins/dvtm/agents/phase-test-writer.md` | `bb82ff1d6682fd5e76edfc53b7deb6b80ae789874452954aba3354dabb5adf88` |
| `plugins/dvtm/skills/commit-checks/references/phase_tool.sha256` | `c1d5d964f3ae210ea4481bcf241ab49ca47b3e91783249f3c1395616f2ba100b` |
| `plugins/dvtm/skills/phase-tests/SKILL.md` | `efa3e38fcec1c912c5fecc74300f89caf2af06f2f57d6c01cd1411961dd004bd` |
| `plugins/dvtm/skills/process-milestone-phase/SKILL.md` | `530adbb8c18ab8db86941beed93091271689a717c69a6e36cda17e506d496159` |
| `plugins/dvtm/skills/process-phase/pytest/phase_selection.py` | `714feb0d38362536da006b836b29c5f3a199e223c57f4915880513d78bb603f7` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_state.py` | `2051c7722d991ae6b62a5afe2d1908797cfecbdccf2346df4cde75de618eb26b` |
| `plugins/dvtm/skills/process-phase/scripts/milestone_tests.py` | `8c59cdfbe13d5b41bed5193dbe4b8c4251c83345b35f6544a7df4fb6ecef321a` |
| `plugins/dvtm/skills/process-phase/scripts/phase_tool.py` | `0b29036796bdae53a013784b512f914afa223472d4e63c0c734932dd701bc7be` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_state.py` | `2051c7722d991ae6b62a5afe2d1908797cfecbdccf2346df4cde75de618eb26b` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/milestone_tests.py` | `8c59cdfbe13d5b41bed5193dbe4b8c4251c83345b35f6544a7df4fb6ecef321a` |
| `plugins/dvtm/skills/process-roadmap-phase/scripts/phase_tool.py` | `0b29036796bdae53a013784b512f914afa223472d4e63c0c734932dd701bc7be` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `484699c14bc235d89917bea6079bb66c6245607999ba99641188656ef6986635` |
| `plugins/dvtp/agents/phase-test-writer.md` | `bb82ff1d6682fd5e76edfc53b7deb6b80ae789874452954aba3354dabb5adf88` |
| `plugins/dvtp/skills/commit-checks/references/phase_tool.sha256` | `c1d5d964f3ae210ea4481bcf241ab49ca47b3e91783249f3c1395616f2ba100b` |
| `plugins/dvtp/skills/phase-tests/SKILL.md` | `8912f511b91360f596c55fc5c30891e34ebf77bfca9106a5f5e57a47dca00981` |
| `plugins/dvtp/skills/process-milestone-phase/SKILL.md` | `5496fa858588bafe0fd961eaa554466e45d028c877f372890fef593ddfad4928` |
| `plugins/dvtp/skills/process-phase/pytest/phase_selection.py` | `714feb0d38362536da006b836b29c5f3a199e223c57f4915880513d78bb603f7` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_state.py` | `2051c7722d991ae6b62a5afe2d1908797cfecbdccf2346df4cde75de618eb26b` |
| `plugins/dvtp/skills/process-phase/scripts/milestone_tests.py` | `8c59cdfbe13d5b41bed5193dbe4b8c4251c83345b35f6544a7df4fb6ecef321a` |
| `plugins/dvtp/skills/process-phase/scripts/phase_tool.py` | `0b29036796bdae53a013784b512f914afa223472d4e63c0c734932dd701bc7be` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_state.py` | `2051c7722d991ae6b62a5afe2d1908797cfecbdccf2346df4cde75de618eb26b` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/milestone_tests.py` | `8c59cdfbe13d5b41bed5193dbe4b8c4251c83345b35f6544a7df4fb6ecef321a` |
| `plugins/dvtp/skills/process-roadmap-phase/scripts/phase_tool.py` | `0b29036796bdae53a013784b512f914afa223472d4e63c0c734932dd701bc7be` |
| `skills/milestone/process-phase/SKILL.md` | `5b301f82cff2fccf4ba37bc85c55cbaa92820d7cc434a75bf194f9979dcde9ce` |
| `skills/phase/phase-tests/SKILL.md` | `a7d2125eea231961f1d8c9e373a70de5fc2fff084dec18d5506dfe7bdcd189ba` |
| `skills/phase/process-phase/scripts/milestone_state.py` | `2051c7722d991ae6b62a5afe2d1908797cfecbdccf2346df4cde75de618eb26b` |
| `skills/phase/process-phase/scripts/milestone_tests.py` | `8c59cdfbe13d5b41bed5193dbe4b8c4251c83345b35f6544a7df4fb6ecef321a` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `0b29036796bdae53a013784b512f914afa223472d4e63c0c734932dd701bc7be` |
| `skills/phase/pytest/phase_selection.py` | `714feb0d38362536da006b836b29c5f3a199e223c57f4915880513d78bb603f7` |
| `tests/test_phase_selection.py` | `16dd366e239897a91f62045d784b5e294eb495ca5047c0fbc33039ad7274a017` |
| `tests/test_plugins.py` | `f718bb1850af8f199aeddd9e2233df1975b5a34d3086a99af26b866c431183c0` |
| `tests/test_toolchain.py` | `a349e189d981f25a210005cc2308a69c5907a11e2dc27bffaf058826613b1f1b` |
| `tests/test_tools.py` | `4c318e9e61ccd8fbe3d20b52b4dc3400cc3ae0502f0ab903cce67ecb9588dbeb` |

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
