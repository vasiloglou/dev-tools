# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Do the six reproduced controls close the Phase 1 findings, and are there blockers in adjacent shutdown, origin or output behavior? The driver has already run the 186-test compatibility selection on the repaired candidate. Focus independent execution on the finding controls and a fresh neighboring counterexample.

## The change under review

The work from `3c9b11c5efe0e5e38c953cd925dd52cbef59049e` to the working tree at `757c5026222d`. Its diff is `.planning/milestones/python-command-reachability/notes/reviews/phase-1-r2/diff.patch`.
- new: .planning/milestones/python-command-reachability/notes/phase-1-reach-report.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/BRIEF.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/FINDINGS.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/brief.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/diff.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/review.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/run.json (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/python-command-reachability/notes/reviews/phase-1-r2/diff.patch` | `50350e1c4dfecfd61060a2427a56adb89ba95fdd7edfb65b002f0af0880fcc6e` |
| `.devtools/components/COMPONENTS.md` | `94488fd414e5136100ecdb40a5df371146447940258c9dfa8d745b92f367068c` |
| `.devtools/components/decisions/2a3bd2dac67b498a9978184ebe2d97e8.json` | `144df4dc6f4ccc5eb738aa94488d98f4708e4ad24623c490122323184122ecd1` |
| `.devtools/components/decisions/b16a67c841b744d8a9c6813f9d0ab00b.json` | `30287b5f8dc1eb873c3a134a185df60566ea646a6fe3f1f7b03909bcbd78ade9` |
| `.devtools/components/modules/skills.md` | `ec0d373a4cc6d2d8c965556f8f25d7489af37cfa40804e1cda26c26bd214fd22` |
| `.devtools/components/receipts/4cceacc3739b45deb9449b475c651faf.json` | `51df63882e28a30fe0e586d60aebaaf057fff4d2513b3fb11293d72000aa0c2a` |
| `.devtools/components/receipts/7e5a721d2dcf4bc3945a3b82ce30d666.json` | `54ef438cd17dc4a949c8c946b8494067008a3025da1caab55189fdd80931d3b3` |
| `.devtools/components/receipts/d459c37396d543739a435c3e6530f6ad.json` | `001e5e85993b861a4c3f894e257bdfe13cc951cc1326904697cd28b0afaf0072` |
| `.devtools/components/receipts/e435353d9dd24c4d81b343106abb8f12.json` | `1773e070b5214d7ac8001461242bf842311b7e673c5250775b70002e936bbd46` |
| `.devtools/reach-evidence.json` | `c7a52a275e5b5277b8c13f179e83bcc3f9d3c4812312d55fe2e23d91b9e7576c` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/README.md` | `41b688ff68bea484b4909c10679bd174d3cd9746721af7733d8b669bf35caba4` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/answers.json` | `1db86d1461d99fec8fcc6930e3139d08feac281decd5c53c6eba69524a2dad1e` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/.devtools/reachability.json` | `3d6b3999c982f44088a38d5b8ecccdf65fb416db0464243ae2bcf3fd7d4c787a` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/inputs/sample.txt` | `2dbb4a503f1515636b6a54e7f5b1a8ccfddcb62f0571c8b57a2879c360d00346` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/pyproject.toml` | `680cd46bf790f7dc4f76a22b00d055989150ce8d81354fdd3cc994a0bbe6df30` |
| `.planning/milestones/python-command-reachability/notes/command-corpus/project/reference.py` | `a760f2f3bf627c280ff6c62a955877e9e751afe9d4384da83b547cca9457cde0` |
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
| `.planning/milestones/python-command-reachability/notes/phase-1-spec.md` | `b2aa824eeb750604f118374d17b1872aab705107494d362bef7279e854fd70d7` |
| `devtools/PLUGIN_VERSION` | `e5c2bfae8b19582bb8dbd5a250489d6eb66073890622b37b5f1a2c29a61b4404` |
| `docs/adopt.html` | `9b936db9ea63d365a2a332403aeee64c734742660951d21859bd1c5cd19e7fc3` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `d8820b022c6e7fa675de7d457b6a7f2208b094a17229181ef3942fb5c2088ec0` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_evidence.py` | `75e165e690b439e9dd744c2b938cddc13e8cca371993995bee02ba0620f59b9d` |
| `plugins/dvtm/skills/commit-checks/scripts/reach_probe.py` | `891dba99388419dd6670796715392ef29ecf20a59440e920312cbf072fb0e16a` |
| `plugins/dvtm/skills/components/references/reach.md` | `6092916dd955d671b04e66eb3164acd081353bb9dd568edace934ba2fa586e3e` |
| `plugins/dvtm/skills/components/scripts/python_reach.py` | `65678dfc4ddaa48d7c718f66e4bc5b42d1ebf98f1df9d0c080d2032b07e2ef1e` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `cbb4ad1c504e0e483b82af3c39971866d03b6ab14232559b9f71476c2fffc8a9` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_evidence.py` | `75e165e690b439e9dd744c2b938cddc13e8cca371993995bee02ba0620f59b9d` |
| `plugins/dvtp/skills/commit-checks/scripts/reach_probe.py` | `891dba99388419dd6670796715392ef29ecf20a59440e920312cbf072fb0e16a` |
| `plugins/dvtp/skills/components/references/reach.md` | `6092916dd955d671b04e66eb3164acd081353bb9dd568edace934ba2fa586e3e` |
| `plugins/dvtp/skills/components/scripts/python_reach.py` | `65678dfc4ddaa48d7c718f66e4bc5b42d1ebf98f1df9d0c080d2032b07e2ef1e` |
| `skills/commit-checks/scripts/reach_evidence.py` | `75e165e690b439e9dd744c2b938cddc13e8cca371993995bee02ba0620f59b9d` |
| `skills/commit-checks/scripts/reach_probe.py` | `891dba99388419dd6670796715392ef29ecf20a59440e920312cbf072fb0e16a` |
| `skills/components/references/reach.md` | `1d3c11f64b35b99bc1f3dd8800d808bc87840a9e40aab9adf0e7d060f0c27081` |
| `skills/components/scripts/python_reach.py` | `65678dfc4ddaa48d7c718f66e4bc5b42d1ebf98f1df9d0c080d2032b07e2ef1e` |
| `tests/test_reach_evidence.py` | `7bf2b4b2d6d8df2812e44ece398c981dbf4f20916f3dad67789081a4f48125f9` |
| `.planning/milestones/python-command-reachability/notes/phase-1-reach-report.json` | `a0dfc7a2e1cf842767e29e02aacbd4f999de4a6669cd360449c5c9bc55a415a0` |
| `.planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/BRIEF.md` | `5d1ceebfd5a7e4fa1130a5db05e39fa61400a515541372ad8debe6623b5be79b` |
| `.planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/FINDINGS.md` | `163ce94a41efc8a984ccbced81688f0615d7567da1dac14dbf8b086b85482a4b` |
| `.planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/brief.json` | `125cf7d5c60fef47eddea0191c69fe0f4868f3ae7f35b7752e26749bd283befe` |
| `.planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/diff.patch` | `58b9c9e6758dbb82608c2e978db061754052ec65fb2666f60beed47b69c5faa5` |
| `.planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/review.md` | `e39cf7bc4259c17d774591318325027395392ce638a43a6b3d45589fc2e9ad4e` |
| `.planning/milestones/python-command-reachability/notes/reviews/phase-1-r1/run.json` | `b16d4d2bf81140c7ed59e204803d1f989c7c48ef910466de35a4ef9176b3bb3b` |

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
