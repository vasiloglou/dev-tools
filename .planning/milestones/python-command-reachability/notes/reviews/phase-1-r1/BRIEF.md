# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Does the opt-in console observer measure the named function bodies under the selected revision, arguments, interpreter and policy, with an honest incomplete result when the observations cannot be attributed?

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. The independent launcher agrees on stdout and application outcomes.
- C2. The legacy verifier and the source-only query retain their behavior.
- C3. The target verdicts follow the stated tracing scope and trusted policy.

## The change under review

The work from `3c9b11c5efe0e5e38c953cd925dd52cbef59049e` to the working tree at `cace38a65f3d` with uncommitted changes. Its diff is `.planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/diff.patch`.
- new: .planning/milestones/python-command-reachability/notes/phase-1-reach-report.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/diff.patch` | `58b9c9e6758dbb82608c2e978db061754052ec65fb2666f60beed47b69c5faa5` |
| `.devtools/components/COMPONENTS.md` | `94488fd414e5136100ecdb40a5df371146447940258c9dfa8d745b92f367068c` |
| `.devtools/components/decisions/2a3bd2dac67b498a9978184ebe2d97e8.json` | `144df4dc6f4ccc5eb738aa94488d98f4708e4ad24623c490122323184122ecd1` |
| `.devtools/components/decisions/b16a67c841b744d8a9c6813f9d0ab00b.json` | `30287b5f8dc1eb873c3a134a185df60566ea646a6fe3f1f7b03909bcbd78ade9` |
| `.devtools/components/modules/skills.md` | `c912870d3109e746a7a1274b337c9b04f816caa34644118095a22327a55f6444` |
| `.devtools/components/receipts/4cceacc3739b45deb9449b475c651faf.json` | `51df63882e28a30fe0e586d60aebaaf057fff4d2513b3fb11293d72000aa0c2a` |
| `.devtools/components/receipts/7e5a721d2dcf4bc3945a3b82ce30d666.json` | `54ef438cd17dc4a949c8c946b8494067008a3025da1caab55189fdd80931d3b3` |
| `.devtools/components/receipts/d459c37396d543739a435c3e6530f6ad.json` | `001e5e85993b861a4c3f894e257bdfe13cc951cc1326904697cd28b0afaf0072` |
| `.devtools/components/receipts/e435353d9dd24c4d81b343106abb8f12.json` | `1773e070b5214d7ac8001461242bf842311b7e673c5250775b70002e936bbd46` |
| `.devtools/reach-evidence.json` | `ef048364f607c6906b9b15003626a950ee26585873b41bfdca638ef76f97fc3b` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/README.md` | `41b688ff68bea484b4909c10679bd174d3cd9746721af7733d8b669bf35caba4` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/answers.json` | `1db86d1461d99fec8fcc6930e3139d08feac281decd5c53c6eba69524a2dad1e` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/.devtools/reachability.json` | `3d6b3999c982f44088a38d5b8ecccdf65fb416db0464243ae2bcf3fd7d4c787a` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/inputs/sample.txt` | `2dbb4a503f1515636b6a54e7f5b1a8ccfddcb62f0571c8b57a2879c360d00346` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/pyproject.toml` | `680cd46bf790f7dc4f76a22b00d055989150ce8d81354fdd3cc994a0bbe6df30` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/reference.py` | `e66c83a710cd21a5fb1efe6c0d6ee5c44eef5b8d1b2f6ab7f3cf1e9842449975` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/__init__.py` | `ff19ed0ce25948e37d8b89a56b0e27b9d21f1fecb6b129fa8930a2e25d684328` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/cli.py` | `428f8eb4912178a2abca0e637c1691c442a76aff899230f45d62dde658c04324` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/idle.py` | `ddfdfed82b95254fd9c018339dcffc63b332568de7791ea435ba9aaa7b7ad754` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/render.py` | `8fd751ec13a969629a7f75c41fc0b66b4b14977e335d5ec955b448cc206c5db0` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/src/paper/scan.py` | `9a817cc7c4ca589271270708cc7082032a3aca654bbe1da73a526378ae273584` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/scenarios/refusal.json` | `4106bd2c0f06310887f2c50a3fe051e84354c6dabb7ac464820a5b3f541e09ab` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/scenarios/render.json` | `a7863aeffd1728060c157482fb47f01115def222ffda5e4e13cc033443eda5ba` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/scenarios/scan.json` | `1ee60cfd43d5458783d872d3132213b9b1b4eab2d73d3b19e98eeca0d00bed91` |
| `.planning/milestones/python-command-reachability/notes/phase-1-owner-ruling.md` | `38579e19b48d97570d85ec975e69faad52e587913352cbfd5cfa89dc720230a1` |
| `.planning/milestones/python-command-reachability/notes/phase-1-reach-start.json` | `d16b603f736ac70b1235e80b7226ecfc0bd5e87a176cc0e1ae7645c4521ea4bb` |
| `.planning/milestones/python-command-reachability/notes/phase-1-spec.md` | `c9493e4ffa82a9b375675fb8fd870e5a7ab12c5f1f6e08a72cdab081f44d9ab8` |
| `devtools/PLUGIN_VERSION` | `e5c2bfae8b19582bb8dbd5a250489d6eb66073890622b37b5f1a2c29a61b4404` |
| `docs/adopt.html` | `9b936db9ea63d365a2a332403aeee64c734742660951d21859bd1c5cd19e7fc3` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `d8820b022c6e7fa675de7d457b6a7f2208b094a17229181ef3942fb5c2088ec0` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_evidence.py` | `6d1db41e2a9e709867ccf043cfcfd519add77397022061b1e5a5af838e9c805b` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_probe.py` | `84bfd068ab8e217c6bdd1db80fffbc5b4a3bb218aec1c16c47bfae8e02c0668a` |
| `plugins/dvtm/skills/components/references/reach.md` | `9dfc2e73894ac208af3a1d1d937ef019f4e44e5305a31a718cc49b1544316fb2` |
| `plugins/dvtm/skills/components/scripts/python_reach.py` | `65678dfc4ddaa48d7c718f66e4bc5b42d1ebf98f1df9d0c080d2032b07e2ef1e` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `cbb4ad1c504e0e483b82af3c39971866d03b6ab14232559b9f71476c2fffc8a9` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_evidence.py` | `6d1db41e2a9e709867ccf043cfcfd519add77397022061b1e5a5af838e9c805b` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_probe.py` | `84bfd068ab8e217c6bdd1db80fffbc5b4a3bb218aec1c16c47bfae8e02c0668a` |
| `plugins/dvtp/skills/components/references/reach.md` | `9dfc2e73894ac208af3a1d1d937ef019f4e44e5305a31a718cc49b1544316fb2` |
| `plugins/dvtp/skills/components/scripts/python_reach.py` | `65678dfc4ddaa48d7c718f66e4bc5b42d1ebf98f1df9d0c080d2032b07e2ef1e` |
| `skills/commit-checks/scripts/reach_evidence.py` | `6d1db41e2a9e709867ccf043cfcfd519add77397022061b1e5a5af838e9c805b` |
| `skills/commit-checks/scripts/reach_probe.py` | `84bfd068ab8e217c6bdd1db80fffbc5b4a3bb218aec1c16c47bfae8e02c0668a` |
| `skills/components/references/reach.md` | `2bfdbbbab220fdea77a48a94695e533428779a51d721a4316773d08733d120e7` |
| `skills/components/scripts/python_reach.py` | `65678dfc4ddaa48d7c718f66e4bc5b42d1ebf98f1df9d0c080d2032b07e2ef1e` |
| `tests/test_reach_evidence.py` | `4cc9cf9263de2d517fbfed479275b852743cf75ea68bf95848c8a66ade0ad213` |
| `.planning/milestones/python-command-reachability/notes/phase-1-reach-report.json` | `6a1d838e581ca2fdcdfeb191fb7b02e3c1fde06f48e2ef15dee6ce35b8fa3842` |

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
