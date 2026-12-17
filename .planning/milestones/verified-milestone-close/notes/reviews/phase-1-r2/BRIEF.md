# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Can either installed submit handler report an unproved or stale close, suppress a supported close, or affect phase or write authority under plan section 2? Check parity and refusal coverage. Use unique F1, F2, etc. on findings and one terminal verdict. Review read-only. Use static packet analysis only. Trace concrete counterexamples through the code with file and line references. Do not claim to have run commands. Review #176 product changes and tests, ignoring prior review artifacts and generated duplicates.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. O1. Both clients retain the original revision, residual source and correction count through unrelated history.
- C2. O2. Only an eligible record-format ruling or complete native proof can yield completion. The native count matches the question sweep. No fallback follows ambiguity.
- C3. O3. Routing and guards retain their prior authority. Reads are bounded, local, race-aware and leave no private text.
- C4. O4. Both plugin installations, sync and upgrade exercise the shipped reader. Parity fails when the reader loses completion.

## The change under review

The work from `d0d8f97a498db5a8c9d3bd604309949ae0acb6d5` to the working tree at `48d1c435375c`. Its diff is `.planning/milestones/verified-milestone-close/notes/reviews/phase-1-r2/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/verified-milestone-close/notes/reviews/phase-1-r2/diff.patch` | `00a5e6e4c7a076183d3377a1b5596869f946191995cd2556597d3d96b908fe30` |
| `.devtools/components/COMPONENTS.md` | `f782b24fcda2d15e9f7de88a066d88aeadcaf48a1bcab53b65c739bb585f0fd4` |
| `.devtools/components/modules/_root.md` | `a0eb2abb2f2d0f7cc20af8576b2e41d49e1cfacfc30b0d019ddd43fe5e913795` |
| `.devtools/components/modules/skills.md` | `98a5d2c5da350de9ab38b6a3aaeeb320cd07bbf92283df73772ecb02fd95454d` |
| `.devtools/components/receipts/077bdcb42fb740ac9f50a4821e40eee8.json` | `a70429b4fc49d8bf9341f4ce1efd5b3387e7a1d222ed52b8b9e64629c21239db` |
| `.devtools/components/receipts/0e972e71bd4f45e9b8eeca224b5e9529.json` | `9f222b6fb5cb2febe937b2a5b3a18f3d985ff5501ae2d8824034699e8c87e701` |
| `.devtools/components/receipts/13a6fef1e6cd41e6ba69202dab34fcad.json` | `e013830f95314c369b0ceb8821a22182e1622c907bec67bc2bab11703d31b517` |
| `.devtools/components/receipts/35c3bd2916b64bbe92867bea379c4cec.json` | `6f001724be2657be9929f1a9d3f472ad0352936af8d189ca7dd97c54f9ab2690` |
| `.devtools/components/receipts/82a682f4e1d94e489cb5841493d172d5.json` | `8562538c2fe2b69cda6ebb12e09f8f7359c85d5ebcabd1cc94c21fd3860574dd` |
| `.devtools/components/receipts/ceeb59b61499474e805f413667c32bf4.json` | `e966c0bac566f674e6a019ce80a6ada39ba9c4b21c32da034a67881ce9a74a82` |
| `.devtools/components/receipts/df6c335d2ba740159826333670e6b7e0.json` | `5eb7717ad54e58fa349f442953a608422c1517b7bc9dc1824fff89f90b7cefbb` |
| `.devtools/components/receipts/ee87e24c4671455eb99ac433a973df92.json` | `8948a414a915959e43fdc581e92d7ecf0a807e0dc60285087e19500ff28cecd3` |
| `.devtools/reach-evidence.json` | `63ac4a757aa13ca1808f3036fd949f3061d5429ce61458576768ada4f2b6e837` |
| `.planning/milestones/verified-milestone-close/evidence/phase-1/T1-close-observations.json` | `c534982da2ecb64d28822d9f07ff21fd1031f40034acdcf045481eadc312711c` |
| `.planning/milestones/verified-milestone-close/evidence/phase-1/T1-failure.txt` | `caa1fe779a18822fe2016b2c4e171e59b8eca39611e25fea3595a5f7453e5dc0` |
| `.planning/milestones/verified-milestone-close/evidence/phase-1/T1-green-observations.json` | `fb72b22eb282a37e5780a57b6abfeb2ce7012e3b8da1741aeb4b5bb4789d2fa2` |
| `.planning/milestones/verified-milestone-close/evidence/phase-1/T1-reader.md` | `a85c78ec9379192f46fd1785de9a9b78acc7be7b95f95ab98b8adca51e4209db` |
| `.planning/milestones/verified-milestone-close/evidence/phase-1/T1.md` | `34ae3cf72a0b58c18e0c5fe6d60036d90f02e7f9d6795d308d2ab47e3a851e71` |
| `.planning/milestones/verified-milestone-close/evidence/phase-1/reach-report.json` | `5b8a7b09b69cd6a19b627e09bf8def14ee80dfaab1aa41af2d7c395f66926aec` |
| `.planning/milestones/verified-milestone-close/evidence/phase-1/reader.txt` | `5fb644d5b065d4c3a49e8df8dd0d99fee464f3f55cb23f5010f2461eddf90b0f` |
| `.planning/milestones/verified-milestone-close/evidence/phase-1/readiness.json` | `5c39efa695eba21fc4ea67698df8619aa648ca414657afd960fa0e0c3f4adbec` |
| `.planning/milestones/verified-milestone-close/evidence/phase-1/review-attempt.md` | `a582d457e4bf40ef4e4d8e290a27a304a6971c9399a9bc8f26ca989e5e4e12e7` |
| `.planning/milestones/verified-milestone-close/evidence/phase-1/timing-first.json` | `cef70b88398d8d9eb300865d2b928d79c4449a0cc6c90c0736bf1fd30fef9388` |
| `.planning/milestones/verified-milestone-close/evidence/phase-1/timing-focused.json` | `f8c842e9f661ce18357a647f6c933633681cf5b30eb16a1c3a41e6cb54f0722c` |
| `.planning/milestones/verified-milestone-close/evidence/phase-1/timing-routing-full.json` | `df604e23e1c959fb3b31db2d5aec9a5357b4b5d6368217d6bcc586e14d210133` |
| `.planning/milestones/verified-milestone-close/evidence/phase-1/timing-routing-second.json` | `b99722e60d916a68e5d39b405049f04a9840179e3c74fdaf69818af7ad7ecab5` |
| `.planning/milestones/verified-milestone-close/evidence/phase-1/verification-notes.md` | `692e11808598c4a613309e13c8dba053bc9941c61b89af5f7163b7bf3a686c0f` |
| `.planning/milestones/verified-milestone-close/notes/auto-intake.md` | `917364a190734d09166a92955f5e88639e7d08a7754ab16c11261efe2ccc7239` |
| `.planning/milestones/verified-milestone-close/notes/phase-1-corpus/README.md` | `ae821ddf7a5fe5d7ed2064379ecfafded4fa7bb3c0482bca0a7c94278ae2f514` |
| `.planning/milestones/verified-milestone-close/notes/phase-1-corpus/answers.md` | `6bc536ec47ee24d0f77c509f5b4f231333512ad6b13a4c09ef08217e19cd47b0` |
| `.planning/milestones/verified-milestone-close/notes/phase-1-gate.md` | `ce7e6e4af807cf5842e467736a3dd05e5a3567e9a792bae78329827726afe129` |
| `.planning/milestones/verified-milestone-close/notes/phase-1-spec.md` | `a559745802a387cb587aa30cd637c46fba91e8403e620ba4c213835ca958f44c` |
| `.planning/milestones/verified-milestone-close/notes/phase-1/reach-start.json` | `1a7a5e1f1c07c9e8db8073d1499efbddd441c193d145f2a1ed9c52286a4f053d` |
| `.planning/milestones/verified-milestone-close/notes/reviews/phase-1-r1/BRIEF.md` | `d414c14f3f8be485f6924674cda203cebb204b32187cc7de1a435d5dfb581e08` |
| `.planning/milestones/verified-milestone-close/notes/reviews/phase-1-r1/FINDINGS.md` | `437956488775f121871775a24faec11853c18ed44b418c1a36fc4b1e465ebd29` |
| `.planning/milestones/verified-milestone-close/notes/reviews/phase-1-r1/brief.json` | `4dea517b39dfc52aa936fb28b33b707b9fe6ebd1e10406d0b973a03f2f2f8bd8` |
| `.planning/milestones/verified-milestone-close/notes/reviews/phase-1-r1/diff.patch` | `da794990200d25c2ce514a66a7b46bb6588d8402211c5946980f30d42aff09e9` |
| `.planning/milestones/verified-milestone-close/notes/reviews/phase-1-r1/review.md` | `6b713761854558fa690a9edaf646517c7a4008fb2ff77729ea1db4e4ff9994f7` |
| `.planning/milestones/verified-milestone-close/notes/reviews/phase-1-r1/run.json` | `a5b014efe5e3d892b5f4f884080127320c99525a3a811c512be4db5964c066b0` |
| `devtools/PLUGIN_VERSION` | `ecf912855fcf6c6566a9163b535e690f3540403e86fdaf4fd1a9cf216b7ab40f` |
| `devtools/ci_local.sh` | `43b30a5bbcdc944d29ce59c59dbe3deed766791905a062092d83b4e65f76e147` |
| `devtools/plugin_parity.py` | `398f84e4fd5306209c01bce70d3319651186c0d69cd5287928240ad988096b01` |
| `devtools/release_plugins.py` | `aa63a7aa79202b1f926560883e06cc00a629a5a19c5a2a426451567ddc73d7c3` |
| `docs/adopt.html` | `426df298a46946c9861370dbfa0f8b90f9e1be3e8fca98ea40b7d2f93b07463f` |
| `docs/milestone.html` | `aab41e89d854b73aa237aecad0cc81fd617017bb914685dc421a72aca94c442d` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `a1bcd50b8c66726dfe977279f7628429917a40427d2089c37472c5349f5fe93a` |
| `plugins/dvtm/skills/workflow-routing/SKILL.md` | `b21e5ae98bc4d5dd5fad252c1286ef74943df806d18f5f991ad1c8ac4f41764f` |
| `plugins/dvtm/skills/workflow-routing/scripts/prompt.py` | `c145442880a64fd264a86b6b0dbb8c793abaf3e866fb91fa9a98daf7e267c0cf` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `bc4788869cad3808c8ae6b609fe3d63ce93429ba05ea4e8875448711ce418a0a` |
| `plugins/dvtp/skills/workflow-routing/SKILL.md` | `5b93edee9e74be460f192f34dee95794aef6c321bbf2c43f1a240815390721d4` |
| `plugins/dvtp/skills/workflow-routing/scripts/prompt.py` | `c145442880a64fd264a86b6b0dbb8c793abaf3e866fb91fa9a98daf7e267c0cf` |
| `skills/workflow-routing/SKILL.md` | `db4fd39ef8d608c472d3a239c8ac1b7c5fdd31dc8a869c1a7575cb8ca065384e` |
| `skills/workflow-routing/scripts/prompt.py` | `c145442880a64fd264a86b6b0dbb8c793abaf3e866fb91fa9a98daf7e267c0cf` |
| `tests/fixtures/plugin-parity/cells.json` | `83191923bf512d7e55f9c65a2274ef94ce3f98a66ceb9fc6dea8df12323cbc91` |
| `tests/test_plugin_parity.py` | `a4b300aadd9f51bc96b6818d7790312b972ff07fe55f8cb3d0b80a5101cb0f39` |
| `tests/test_sync.py` | `4e0b8232667b35290d939a210727dac4b717cce25b9e7daebe1f8b990d1f6acd` |
| `tests/test_tools.py` | `c74d01e19d1c15e77fb9ab12affc4f679ecacbba6c9f63060b62f97dd1a7d65f` |
| `tests/test_workflow_routing_guard.py` | `ff5b2188f405bcfaa37774864a09ac8ab6921f811bfe2bbe7efb39e18950c55d` |
| `tests/test_workflow_routing_hooks.py` | `3759260052a81e4fe8e4ea6250b5a82e568f1fbcc2fd1fb75009a9fa530a40ff` |
| `tests/test_workflow_routing_setup.py` | `e4b00149331f6981e20120f69daecc3d9811f485fd24afe1cb38b4b62465c099` |
| `.planning/milestones/verified-milestone-close/notes/verified-milestone-close-plan.md` | `6cc118902d975ffb80ec8a36450382b5c8f47266ff7597c7b0a63fb01816413f` |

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
