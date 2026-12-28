# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Static review only. No executing project code, interpreter calls, tests, probes, network or writes, even if generic instructions suggest them. Use Read, Grep and Glob. Leave all reproductions to the driver on beast-3. Keep the response concise. Give each actual finding a unique F1. or F2. on its own line with impact and reproduction, and end with one explicit verdict. Assess phase 2 per its approved spec and plan sections 4 and 9. Verify from the diff that the 0.3.10 fallback will skip automatic markers and preserve manual activity and valid observations. Audit GND wiring and the installed matrix, legacy null handling and review setup. Expected unsafe negative control is isolated. Manual restoration and full explicit review binding belong to phase 3. Do not assume actual client delivery. Report concrete violations only. Driver verifies hashes on beast-3.

## The change under review

The work from `8270ae6783deb7db72b48670960f0c4a2db15900` to the working tree at `67813397cb38`. Its diff is `.planning/milestones/automatic-token-attribution/notes/reviews/phase-2-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/automatic-token-attribution/notes/reviews/phase-2-r1/diff.patch` | `d40b1749c0e0ea611fa06f7af6864b344ba7d9144afc759e62add903595a3da8` |
| `.devtools/automatic-usage/model.orm.yaml` | `32e74a119376a7232fcf49a2e4d7059628c288b23618f3352e9dfc608b018715` |
| `.devtools/components/COMPONENTS.md` | `c05063567c2dfbd4dce612d6c1b02f4825b9e87c4e3e48c63def8974da36df21` |
| `.devtools/components/modules/skills.md` | `da2f5e113f9b3f15a0a9b2e3c2444ceffc761ae8718f44282a2547d01d59b86f` |
| `.devtools/components/verification.json` | `56ddcd509edb867248df56b8b2234f19e8b2d31cdf522f64d2910718b01e6e6e` |
| `.devtools/reach-evidence.json` | `d9820b23a7433ded4adb1c61faaf3bcda0b3fb00e3a6b46b73dfc31744ae939d` |
| `.planning/milestones/automatic-token-attribution/notes/phase-2-REACH-START.json` | `0b79b0a71404eb94da1e70a365ab0f8f6be1a6131bebde808daca8efc5090af9` |
| `.planning/milestones/automatic-token-attribution/notes/phase-2-progress.json` | `0c889bf686fe2166f08d4ee9c5718404dcd93bd4f5a95949e428a392d39c9c5c` |
| `devtools/PLUGIN_VERSION` | `9c9a2728fbc8f59e74b3ae5a1223a13f641f61d677aa5f892d1b0d7ab5e9cf6e` |
| `docs/coders.html` | `50a02c1f6ea56ed026d168c18f5bf631cb3a626f5ff4b7d3309a003cf9bd8201` |
| `docs/token-accounting.html` | `a733c9bd24ef7304b5a54d7609c6d5457490a0d0bb46c9ae89be161b6998d850` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `74aa7633c124a10c66ea99ccfa363676cccd41f093e10d09dea60b63b2cdd651` |
| `plugins/dvtm/skills/coders/SKILL.md` | `753ec827900959e6dce3c17928dac04ee52cf13bf7066f63ce172a47a3fb7b60` |
| `plugins/dvtm/skills/coders/scripts/usage_capture.py` | `10e18979947713a0831b63c5138c56b61542e7bd09ba7607d42a6e1db49e664f` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `5636d27babb0c05829491b2fe137a0c0bf8520eeadf50a9cab51bac2c32bcd0c` |
| `plugins/dvtp/skills/coders/SKILL.md` | `4c70e0d0707dc56a6d53f33d185d7c96c4bab65f51e0d0a91f7314892fd0fe1b` |
| `plugins/dvtp/skills/coders/scripts/usage_capture.py` | `10e18979947713a0831b63c5138c56b61542e7bd09ba7607d42a6e1db49e664f` |
| `skills/coders/SKILL.md` | `c4add218b128020c0c229922914b55bd01a45d95191a44008a18773ec6875afa` |
| `skills/coders/scripts/usage_capture.py` | `10e18979947713a0831b63c5138c56b61542e7bd09ba7607d42a6e1db49e664f` |
| `tests/fixtures/plugin-parity/documents.json` | `5c754900e731cf00a627e1042e9f5e4eb91e5f2f02f1682d873d0e51f865f00c` |
| `tests/test_plugins.py` | `538ab215f79b71b4fc75006c9935f9c0039ba52ba4d1351816419b17266adfd3` |
| `tests/test_usage_capture.py` | `1d7edd43b052d689441911cfb25372ddf5172b4491dccf07157154e8c1789215` |
| `.planning/milestones/automatic-token-attribution/notes/phase-2-spec.md` | `1b6d56218ca7551030d01973bd741b4e03eafad38adf8402e2b10b43748c26ba` |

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
