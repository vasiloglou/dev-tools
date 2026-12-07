# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Verify the round 1 findings against the staged bytes and updated fixtures. Run ./check-packet using synthetic data only. Do scope reconciliation, dated estimates, and replay coverage hold? Stay within this packet and report reproducible blocking defects and exact supporting evidence.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. C4: exact replay, disjoint tokens, scoped rollups, dated pricing, visible unpriced evidence
- C2. C5: one documented entry point in each generated plugin

## The change under review

The work from `6d4653b62eb8b42646f1c3b493b0fde774d057d0` to the working tree at `56587711844e`. Its diff is `.planning/milestones/development-token-accounting/notes/reviews/phase-4-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/development-token-accounting/notes/reviews/phase-4-r2/diff.patch` | `9a28435c5fe50a92f2f33977186b9575e617e32bc1bb469d9759294a57abd977` |
| `.devtools/components/COMPONENTS.md` | `b6924ea2751d3ef0d27e274f1012a4ccaa82917b8710eb1e6186990e11174c91` |
| `.devtools/components/modules/skills.md` | `a3a615982ef99a13f895c77f1a6c3ee1c0e61747302481b47da538807b9b69bf` |
| `.planning/milestones/development-token-accounting/notes/phase-4-amendment.md` | `eabfd88399c0b8d106cd6fa0d70fea1f19b59f69788bbce120db508bc7acd329` |
| `.planning/milestones/development-token-accounting/notes/phase-4-gate.md` | `8f869eaf39e964f2ddf94a1424e813c84178dadda74140ad04d51e8702ec2dec` |
| `.planning/milestones/development-token-accounting/notes/phase-4-report-evidence.json` | `68cdc6d3cb416ab0049167b76a050adf75f20490265868c7a8dcad3b58c58b53` |
| `.planning/milestones/development-token-accounting/notes/phase-4-spec.md` | `45e0493986b634d85eba77b6360304171f98fdbfde81e6cd40f657cc72918cb6` |
| `.planning/milestones/development-token-accounting/notes/reviews/phase-4-r1/FINDINGS.md` | `573021db9222a982863b5cff1e8adb404378430b794b8cb616e7a7946bbdf60f` |
| `.planning/milestones/development-token-accounting/notes/reviews/phase-4-r1/review.md` | `e455beb17fe5adc73bdfc9b083c4f1c2fc0b05d8f21882d15e25645fa7b665d1` |
| `devtools/PLUGIN_VERSION` | `ccb09fa5c8658c6e6fdfef90e7baea1ca7a38c53d0e83c1da4666c4ad51a06ea` |
| `docs/coders.html` | `f6f223e159c28be7d59551e080e9ef256c19549da51ed7f930cc6275a9a1a6a8` |
| `examples/token-accounting-api-rates.json` | `b5e54528a9d25eb9bddce50b06cd582c9354845bbad4c522866f7d24d38dba01` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `531af99937496d55d495767f80cb376b843d91c9189584abc1dc5915cbcee70d` |
| `plugins/dvtm/skills/coders/SKILL.md` | `d6ec92b7b4c3d280693b37954c140b320df42ba57d9ec84adadacbc2c7b5419c` |
| `plugins/dvtm/skills/coders/scripts/usage_accounting.py` | `71e25e146d93d2008d496b0eb244594178c4641cb14782f0db7afe237e4a4f09` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `861e3caf850f1040eb2c649e787480ae663d33a118194157582ada9a9d88d4ce` |
| `plugins/dvtp/skills/coders/SKILL.md` | `8bebd18675712f4af1d9720c1d6a3c91a1301eeae5cdb7fd930817e6c939ade4` |
| `plugins/dvtp/skills/coders/scripts/usage_accounting.py` | `71e25e146d93d2008d496b0eb244594178c4641cb14782f0db7afe237e4a4f09` |
| `skills/coders/SKILL.md` | `fcfc8952e26a092fee05cc0af258855cf7d2fb66c7aa08a96543d7ac8bb93ac7` |
| `skills/coders/scripts/usage_accounting.py` | `71e25e146d93d2008d496b0eb244594178c4641cb14782f0db7afe237e4a4f09` |
| `skills/coders/scripts/usage_capture.py` | `7693257ae59fd164e7464329f88a9bf3bd714b6046a6fe07b28fe078eed27d5a` |
| `tests/test_usage_capture.py` | `39e6f4b01a83ad36a196a0b9fe213e7ea13fd818d1931b66dc3e87faffa74003` |
| `tests/test_usage_reporting.py` | `5e8064b7a4a5270b4ce21d43cc061f562f7bdbf0f2110d61ec383eec25be06ab` |
| `.planning/milestones/development-token-accounting/notes/phase-2-historical-holdout.json` | `e49621b38765a73bc25c454b017fb14499986371de94b58ef439d9a76dfed4fe` |
| `.planning/milestones/development-token-accounting/notes/phase-3-live-evidence.json` | `31a81bb30b7c7049b603d4c16323b30414d0d3214b2c21255d062db743ec4dcf` |
| `.planning/milestones/development-token-accounting/notes/development-token-accounting-plan.md` | `3dfc79deb1c90992dcfe1b6c230fdc47bfe62ab19d1e98984c7b45f6d934b4fc` |
| `check-packet` | `8d08b2363e108d0b065fbe3a9e0a8aeac9c7da7807786cf450d2585052dc0a00` |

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
