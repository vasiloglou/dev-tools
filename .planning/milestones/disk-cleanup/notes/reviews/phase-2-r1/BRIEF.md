# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does disk_cleanup.py remove delete only the rows the user named whose fresh look matches the scan, by the tool that owns each, and nothing else on the machine -- on inputs the tests do not build as well as on those they do; do the repairs of review round phase-1-r1 (ebe8623) hold; and does the delivered skill text and docs/cleanup.html say what the script does and does not do?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. P2.1. Without --yes nothing is removed and the command says what would be.
- C2. P2.2. A safe row is removed when named. A review row is removed only when it is also in --reviewed. A keep row, or a row whose evidence says blocked, is refused whatever is passed.
- C3. P2.3. A row whose tier or facts changed since the scan is refused whole: a process moved in, a file was modified, a commit was made, an ignored file appeared or was replaced, the entry or a listed member or session was replaced at the same path, or a file under a member was replaced by one of the same size. A uv or pip row is held to its folder's identity and its tier only. A plan with an unknown version, or one id on two rows, exits 2 before anything is touched.
- C4. P2.4. A worktree is removed by git worktree remove <path> with no --force; git worktree prune is never run; no branch is deleted; a worktree holding another stays blocked.
- C5. P2.5. A uv or pip cache is cleaned by its tool with a time limit; anything else is unlinked only inside a folder the machine and the settings give (never one the plan names), through no link, also between the last look and the unlink, and only when the user owns it; a history row removes only the sessions it listed that are still the same files and still older than the cut.
- C6. P2.6. The command prints the free space before and after, and exits 1 when any named row was refused.
- C7. The captures in docs/cleanup.html are what the command prints on the fixture machine T82 builds.

## The change under review

The work from `c2aa3cc` to the working tree at `04f692b96001`. Its diff is `.planning/milestones/disk-cleanup/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/disk-cleanup/notes/reviews/phase-2-r1/diff.patch` | `15640c2e19ab9e7ce4575493975b403c9ee4cd5bcee9f718a4ab9330ae9443c6` |
| `.claude-plugin/marketplace.json` | `0f5776a6814413c2e53138a324bd1f23a0f725279fa9c414bddeb09583adab94` |
| `.devtools/components/COMPONENTS.md` | `132c696fb210d0e842d8fb0302dbeaef1639edb6a54177a5aadc136a6d229fc5` |
| `.devtools/components/decisions/65c8ceb56b1448cc977800fd03517c5b.json` | `b3f5d5cea4d7849e8cd92cef91bd9b93465b6880b93998346399dec635760a06` |
| `.devtools/components/decisions/f61b63f4505e47d49fa569240d5007b5.json` | `2e5060d2ccc870a96c1b4df21137535ea710eb690f926222928f18cb3c211803` |
| `.devtools/components/modules/skills.md` | `f6f4e02cbf46030608f9e693d51d037f45881bd01d1783004cae905366045b13` |
| `.devtools/components/receipts/556ca32f8a4348389c236ef6cd86331d.json` | `33611eb95852430ac7e3ffeefdcafadf803c9f8b266695cdf7e7d4b428221a89` |
| `.devtools/components/receipts/5a41dfc3fd1546559341f03a5bcbb689.json` | `01afa2af8711be8c9c11362d028fb9eccacdc3ae684681d45bb0daf1d30ebe4e` |
| `.devtools/components/receipts/7633258a1a3b45fa9a634239df45145a.json` | `ea6b355bb4813a43d79e5f7b4397656e1d572afee2641897aa08a23b15470389` |
| `.devtools/components/receipts/83d17cf024424aee9379d5ad7b752637.json` | `fd800d991b685087f9a9f14c6c397d89e986d2b2460213976ae43aee9dae2cab` |
| `.devtools/components/receipts/9442cedcf7a34e4aa562368c3699b7f0.json` | `7096c361e83fbaf27be2eac57f7d0b0ae91543d0c6a3307bb5c020829e4161be` |
| `.devtools/components/receipts/e95df308e4304aaf890235bc39c52c6e.json` | `5031dc1c78f30ac388e6800f81bfb506634a0bfa85e900ba18a7978d6e5ee44f` |
| `.planning/milestones/disk-cleanup/002-phase-1.md` | `a0aea823372d5ea1fd77690f51b319ab6f6d71fe64bdb781381acc35afa2ed06` |
| `.planning/milestones/disk-cleanup/README.md` | `f2a77c20f6d2aa036bd696c9281519121d8bb6a9df5348677374373989e14644` |
| `.planning/milestones/disk-cleanup/notes/phase-1-spec.md` | `d11e4b145be99e4592b14a30d5382845dba757aa7ebfb7b77d88b408cbabfe8e` |
| `.planning/milestones/disk-cleanup/notes/phase-2-spec.md` | `f1e7460023b8fb8f6385145f99b5e972218faf7da09827ada9fc7f9a53a3bf4d` |
| `.planning/milestones/disk-cleanup/notes/reviews/phase-1-r1/BRIEF.md` | `5914700bdef790e7fa39d27a84e8baadc4a698170d37ada3fc71fd82a19098c2` |
| `.planning/milestones/disk-cleanup/notes/reviews/phase-1-r1/FINDINGS.md` | `5832b9d4524bdd7c574716e709c9db0fdafd4677e2ad29623b255388fe3e0475` |
| `.planning/milestones/disk-cleanup/notes/reviews/phase-1-r1/brief.json` | `ccc4827ac2672e62878d32f47a0f61dba9fe4372972cbc9273b07aaa70faf0a8` |
| `.planning/milestones/disk-cleanup/notes/reviews/phase-1-r1/diff.patch` | `dac4a694e7f7de981ff65ac87c7bb7aff9654516724992b9b307fc890965a21d` |
| `.planning/milestones/disk-cleanup/notes/reviews/phase-1-r1/review.md` | `1e5d14475733faad372c84d6550aef882cf16533d0cad7bde4db60bebe2d5411` |
| `.planning/milestones/disk-cleanup/notes/reviews/phase-1-r1/run.json` | `6bdced37904afcbbf89748310abd34226a6feea27c18071cde03ebf24a89c21a` |
| `README.md` | `a0011dab8a0ad11e57b3512a128cae355023d634942691a58f629a6c1058b15f` |
| `devtools/build_plugins.py` | `bbb635e56f78771e3b033d280b90c62fb7450aaa60d7278c9a876afa23af02ca` |
| `docs/adopt.html` | `2df6676e7457c1264949dabe7dfd9d2f15762f6fb8625d318d3ae093a40ecae4` |
| `docs/cleanup.html` | `9cad1da966228ec0eac6bc8ddcab59cf12687d27bf748d6a68bc4e6f26a73719` |
| `docs/coders.html` | `93c6094081ba55f28473a9bc140c1cf3ac1109b96bb2ae66b26e5356ddabae30` |
| `docs/components.html` | `e0d3cd19ee590bdcd53c9b7d41ce26993577ff7c4d7a4aefbee99c116e5da7d3` |
| `docs/contribute.html` | `d0c93e4322f8f837364971487ddd5954bb1b1e68f554dab87b35b90713b20991` |
| `docs/handoff.html` | `c36e6708f8bcd1cc252ccc180e319f412492122f126d852428d681c4de312755` |
| `docs/index.html` | `0a449bf578b13b7a959eea0f1fe721a10045fbf44a37830d3b3bbf17be353e5d` |
| `docs/milestone.html` | `b1e4112a1b78d4a8aa57ca569e8289f5338a9f24366e32639d8af54bcf0c1f6f` |
| `docs/phase.html` | `29ae45db50747e4b1cceea45401d1606c6c3038e505f16e111430806fa834980` |
| `docs/rules.html` | `07d563ccbf68427494d43ce5318055248118584bfcd3bdb30ce99c05a5de56ca` |
| `docs/why.html` | `e8ab38127b40fede28cb312fefd0c70de9afcfe3679cad89cfa7fc28e4b98892` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `cd5ad65dfe5553d7e4906ec686ddba38b9ef5620791795bd299e612789ec7b8e` |
| `plugins/dvt-milestone/skills/disk-cleanup/SKILL.md` | `61a17b5e1615e9b9e6c1364a7361eb24c02767529b04b01a413d5b35d0db8412` |
| `plugins/dvt-milestone/skills/disk-cleanup/scripts/disk_cleanup.py` | `5cb2917400b2e1bbbfbb32b0a826e401a1c4736bc1536686451c9f333927761d` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `673aa658b53a5e69f9fed2f0581d29783d3f8a3d4e5c7dab2621c6ba2ba5b586` |
| `plugins/dvt-phase/skills/disk-cleanup/SKILL.md` | `66ba0f4fe38757637f58f6dc28475d371df1d6d00021ea8f780ae2aeb751bb64` |
| `plugins/dvt-phase/skills/disk-cleanup/scripts/disk_cleanup.py` | `5cb2917400b2e1bbbfbb32b0a826e401a1c4736bc1536686451c9f333927761d` |
| `skills/disk-cleanup/SKILL.md` | `ba8a8539c70c839e524ccb498b8bbfdb52e0f3e934dd78ac8694bbc4b6c8aeb1` |
| `skills/disk-cleanup/agents/openai.yaml` | `c60f74c3ee2ec5d9fad6897ac3ae4792f974ea5a522b7bbf2e2e4dac31f73a48` |
| `skills/disk-cleanup/scripts/disk_cleanup.py` | `5cb2917400b2e1bbbfbb32b0a826e401a1c4736bc1536686451c9f333927761d` |
| `tests/test_disk_cleanup.py` | `4ebf0a0ba8299d8b2497d85af15fbc01c004f1b3a7666a7d2beb750dc0815e5e` |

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
