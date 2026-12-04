# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does disk_cleanup.py scan give each worktree, scratch entry, history place and cache the tier that the spec's tables (6.4 to 6.7) give it, on inputs the tests do not build as well as on those they do; does it change anything on the machine it scans; and does the delivered skill text say what the script does and does not do?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. P1.1. Every row of the worktree table, W1 to W10, has a fixture worktree that gets the tier the table gives, and the main checkout is no row.
- C2. P1.2. Every row of the scratch table, S1 to S9, has a fixture entry that gets the tier the table gives; entries under min_mb are one row that lists its members.
- C3. P1.3. A history row counts the sessions and the older sessions of a fixture home for each of the three agents, and counts nothing else in those folders.
- C4. P1.4. Cache rows X1 to X3 are tested with stub tools on a PATH of the test's own that holds no folder of the host.
- C5. P1.5. The real liveness probe reports the working directory of a process the test starts; with no probe, or one that could not read one of the user's processes, no row that needs liveness is safe.
- C6. P1.6. The scan changes nothing on the machine, and reads nothing outside the machine it was given.
- C7. P1.7. --json holds the rows the report prints, with the fields of the spec; ids are unique in a report, and a row lists the identity of each path it would remove.
- C8. P1.8. A settings file with an unknown key or a wrong type exits 2.
- C9. P1.9. Both plugins and both examples deliver the skill, and it meets the skill rules.
- C10. A row is safe only if it is a package cache, an old unused entry in an agent's own scratch folder, or a worktree that is clean, on a remote-tracking ref, not live, not recent and holds no ignored file; nothing safe holds the only copy of work.

## The change under review

The work from `2832b2e` to the working tree at `c2aa3cc96abc`. Its diff is `.planning/milestones/disk-cleanup/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/disk-cleanup/notes/reviews/phase-1-r1/diff.patch` | `dac4a694e7f7de981ff65ac87c7bb7aff9654516724992b9b307fc890965a21d` |
| `.claude-plugin/marketplace.json` | `f2bf93e3848c02f149b04afa63c3cf85d5a9c2bb5213205241a5db0fb806707b` |
| `.devtools/components/COMPONENTS.md` | `97973a96b3f9dae2eebcc7b31c0091517cc7d84e8a60af10c0b38bb8309bbc5d` |
| `.devtools/components/decisions/7a5cca3a1dad46b4bd9efb479b77d099.json` | `3c244f0310c4e48d89a91a51e73b565acc8bb60516e6c9007d4cbae484f7ad07` |
| `.devtools/components/graph.md` | `e5c5a954d9c4b40017bcbcf9a7ad7c4d2b29a26530e18130b8d5e90d4c87f239` |
| `.devtools/components/modules/_root.md` | `79d234f29b998296a2402825c9c19b1173df1ab86a6e2db26fc99ecb3d803d8f` |
| `.devtools/components/modules/skills.md` | `c1ece844aac25837d16a461dab51ab9ddc2f92b8799cbfc41b5281981485466a` |
| `.planning/milestones/disk-cleanup/notes/phase-1-spec.md` | `375a411d8b2901e7ded0eb3cbe3e4dee69629fad62dd7eba0692f9e3bc2934d2` |
| `README.md` | `976b893a85a878d3c1d1a8e18d8320b2649560005c1634d0740ac0d4ed563954` |
| `devtools/PLUGIN_VERSION` | `691087f859ce8399cb11902c2fb32ed9095a22d055f0bd7d8ff97274f5d6e650` |
| `devtools/build_plugins.py` | `ad55186d14696462bbf7828def1f4051e92abdb328c9c0a14eeaf71c093d2278` |
| `docs/adopt.html` | `a3954ce7dfeef7a879110e9cdea4c6541e021e7c30baf080f65ea645a69662dd` |
| `docs/contribute.html` | `3d9c158e1fe59636428a96e6ddbefa7a167a6e6c9bead4506eaa5f0c35b75c50` |
| `examples/milestone-project.devtools.toml` | `620014a582eb562897025d0e43869a32b34f701d53c820950f383533a552b33a` |
| `examples/phase-project.devtools.toml` | `1a80efdcc60952c069229dc3a09a46f8c86948515f145ca5fda5e33b8f9bc833` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `59125317f8e2bb78d074ba1c0764b858aa9db987934a5d1465828a455bb6dea1` |
| `plugins/dvt-milestone/skills/disk-cleanup/SKILL.md` | `b3f3907de666466ca3f54654f85f6f3a650499c48cd1f956027dcc061cec9c6d` |
| `plugins/dvt-milestone/skills/disk-cleanup/scripts/disk_cleanup.py` | `ca130a9a23be4f2755cf0ef09a0236162f7ade669fe0ef1031b7f42a99916f44` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `a6add14a71b4816926abfec0ad8f2f4a3d6a21d31e019004bdcc43558eee4c51` |
| `plugins/dvt-phase/skills/disk-cleanup/SKILL.md` | `1ef0e2265d14bf8956084e06c21e27e20b600d1d3a8f52a30d5f71b30562bf5d` |
| `plugins/dvt-phase/skills/disk-cleanup/scripts/disk_cleanup.py` | `ca130a9a23be4f2755cf0ef09a0236162f7ade669fe0ef1031b7f42a99916f44` |
| `skills/disk-cleanup/SKILL.md` | `17b0b485b4fe90a00424e6c296bed58f525339f249386acd9adc707511ae8e74` |
| `skills/disk-cleanup/agents/openai.yaml` | `1713731fb0d0eb2cc4e04df360221df0c21a9b9675e1f47804e9abcda8669e8e` |
| `skills/disk-cleanup/scripts/disk_cleanup.py` | `ca130a9a23be4f2755cf0ef09a0236162f7ade669fe0ef1031b7f42a99916f44` |
| `tests/test_disk_cleanup.py` | `9350ec0c369a0f7cc20471f3fc3712f7795e672e6e9c78eae1828a3521c0c3ad` |
| `tests/test_sync.py` | `053856b4a18820fec0d87f1b809ebdde8f08ff731a6a4325830993e7c0196b16` |
| `.planning/milestones/disk-cleanup/notes/disk-cleanup-plan.md` | `dbc3360e1a7f431065efd2e89bbeaf1da2ac2cfd2678cc59ecbdfa5940876e29` |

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
