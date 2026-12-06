# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can the workflow integration ship? Verify cumulative and phase-local Git attribution, trusted base execution, behavior at stage and phase-completion boundaries, and first-enablement vs required evidence. Separate reproducible blockers from hardening.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Independent installed project fixtures run the normal phase and PR commands and refuse missing evidence. Dev-tools adoption runs build --check on both actual snapshots.

## The change under review

The work from `d61c575` to the working tree at `d61c575d3991` with uncommitted changes. Its diff is `.planning/milestones/reachability-evidence/notes/reviews/phase-3-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/reachability-evidence/notes/reviews/phase-3-r1/diff.patch` | `510c350483f092cee8b4176d6d0ea3723fa735586074d625fc28054f0bcb4bcc` |
| `.devtools/components/COMPONENTS.md` | `9a87dd3daffdd1499a73be8eb4ed771cba6d53cfe5b2525759e51b70b909a4bb` |
| `.devtools/components/decisions/1de9ea68b07b4b949476abc95c6416df.json` | `be1d9e19e2b2fd532747d0eabd0d0dee6ddcddf282bae28822546eff894985bb` |
| `.devtools/components/modules/skills.md` | `8ef1b4954b8e5006d942fc3daf37129f6a86fb7ce2926df2a7daac28ede194ad` |
| `.devtools/components/receipts/f5d1a45c9bc04e3b8b69167c245f2c25.json` | `801f470c8883ed40eed200b393748eac1c43631452c3d608bc499e8ff26a7609` |
| `.devtools/reach-evidence.json` | `11f276269eb2df1fe0c16c7dc308494aa0f0955afb95699155734ec576693da9` |
| `.devtools/reachability.json` | `2c032bf79f4a682a1bec8a06c733a82412640121a52d34b260e853dbb35f97b6` |
| `.github/workflows/gates.yml` | `bd60a4f3dfbd939a6520a37998a71c79b52eb87efbaa947b8015545c39313672` |
| `.planning/milestones/reachability-evidence/notes/phase-3-approval.sha256` | `c40724ce8dd6f4c58271bdad32fb57f11f682ba4f363311a16786d4b84102d77` |
| `.planning/milestones/reachability-evidence/notes/phase-3-spec.md` | `77942b5831cd9c2b8698af05cc01dcef451a472fced898c29d9ef955d0f36d57` |
| `devtools/PLUGIN_VERSION` | `e27ac3672d30adb34fd07260d4336f616a5535cd69b97691abdeaf9c3e4d63e4` |
| `docs/adopt.html` | `e305a1cd500d6a729c407b32812ec72c6e095be20a052f7928b11fd546154192` |
| `docs/milestone.html` | `ba4a48b906f6beb87d84f4939ea43d9c61f5dd19254cf60d4110e45d76a39d70` |
| `docs/phase.html` | `c26df47838ab6d28fe24d869e77dde804749a030d4fa9e3c8a86037b88b42e51` |
| `examples/components-check.yml` | `d0ede0c38babb4852329351d3487fc6617f33992bd709e0063dec6f0d13a17cf` |
| `plugins/dvt-milestone/.claude-plugin/plugin.json` | `5dab28712bfe1e52868ae3dad872d39e0864f8e0afed1ba26cdb750cfbb5259a` |
| `plugins/dvt-milestone/skills/commit-checks/SKILL.md` | `57add30469ce19a86d4542e013c25ac68ed3aa14b708cc1a14bb88244570a0dc` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/check.py` | `870703f38119086515c068cbefef4d810ddbd1ed9c10c648d94f293320476f74` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/install.py` | `8a3a2f73d8794b3c7aa2e7369bb72447c727685f715c378890bdb000532e6ca9` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/reach_evidence.py` | `02d86bfeb2535b737a74371ddd9a97373b9471aaa1cefd7c4ea2d085eafaf975` |
| `plugins/dvt-milestone/skills/commit-checks/scripts/reach_gate.py` | `f38114a1754ac7f45beaf1e6da5ff0f69ef86523a4840aa28c8906668c2f2b58` |
| `plugins/dvt-milestone/skills/process-phase/SKILL.md` | `a7ab5aac5077fb37585185a08671f46834d7341ab105c82f946a87138881fabd` |
| `plugins/dvt-phase/.claude-plugin/plugin.json` | `2e98e30c18d829ff1e1d3d529bd27b36260050c91fa2bc74d5313e233645351a` |
| `plugins/dvt-phase/skills/commit-checks/SKILL.md` | `2b4356f4ff1ede567dc914af5d8f44380b7cc647cdc2d00cfb2dcd1ad438cff5` |
| `plugins/dvt-phase/skills/commit-checks/scripts/check.py` | `870703f38119086515c068cbefef4d810ddbd1ed9c10c648d94f293320476f74` |
| `plugins/dvt-phase/skills/commit-checks/scripts/install.py` | `8a3a2f73d8794b3c7aa2e7369bb72447c727685f715c378890bdb000532e6ca9` |
| `plugins/dvt-phase/skills/commit-checks/scripts/reach_evidence.py` | `02d86bfeb2535b737a74371ddd9a97373b9471aaa1cefd7c4ea2d085eafaf975` |
| `plugins/dvt-phase/skills/commit-checks/scripts/reach_gate.py` | `f38114a1754ac7f45beaf1e6da5ff0f69ef86523a4840aa28c8906668c2f2b58` |
| `plugins/dvt-phase/skills/process-phase/SKILL.md` | `6f7c48a33a971416799445b24d1f98c597b449bde5c08245f1eccb3f44952a57` |
| `plugins/dvt-phase/skills/process-phase/scripts/phase_tool.py` | `c6dbaa23482ada15cb1359318dfe0ead4efede9b9f55766ccc817700d47479fa` |
| `skills/commit-checks/SKILL.md` | `0c93dc8abf92fd5e81d027d0b21f94d5e8bcaf124373a62b129109dd2d7e5be6` |
| `skills/commit-checks/scripts/check.py` | `870703f38119086515c068cbefef4d810ddbd1ed9c10c648d94f293320476f74` |
| `skills/commit-checks/scripts/install.py` | `8a3a2f73d8794b3c7aa2e7369bb72447c727685f715c378890bdb000532e6ca9` |
| `skills/commit-checks/scripts/reach_evidence.py` | `02d86bfeb2535b737a74371ddd9a97373b9471aaa1cefd7c4ea2d085eafaf975` |
| `skills/commit-checks/scripts/reach_gate.py` | `f38114a1754ac7f45beaf1e6da5ff0f69ef86523a4840aa28c8906668c2f2b58` |
| `skills/milestone/process-phase/SKILL.md` | `2d9badc4a47743839e75bb73701bb7ad46944158c0b1f003f085905189c08619` |
| `skills/phase/process-phase/SKILL.md` | `0c2d1a86d5752fa4fedf77b1efa232af80ffbc153ad121b94eff35794285c339` |
| `skills/phase/process-phase/scripts/phase_tool.py` | `c6dbaa23482ada15cb1359318dfe0ead4efede9b9f55766ccc817700d47479fa` |
| `tests/test_reach_evidence.py` | `84e163949561c748575b4beed099bc2b4477cd7dcd8aac3578eca3b59b819153` |
| `tests/test_reach_gate.py` | `a251a5d7916c4b4ed2da3c5d2fc2b35fc6b314fae13bb9c67af4911b4b6728fc` |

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
