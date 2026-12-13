# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the independent minimum and actual coverage of the installed commands, both workflows and client controls. Check that PR, local and release callers cannot silently omit required behavior or certify a different candidate. No actual publication, tags here, live services, private traces or settings.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. 9A No active migration exceptions and no dropped public feature.
- C2. 9B Every path has an executable probe or instruction control and every required cell must produce positive or negative evidence.
- C3. 9C One-sided changes, identical but broken implementations, missing evidence and single-route failures block shipment.

## The change under review

The work from `300ca411` to the working tree at `5b8fff101bf1`. Its diff is `.planning/milestones/plugin-feature-parity/notes/reviews/phase-9-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/plugin-feature-parity/notes/reviews/phase-9-r1/diff.patch` | `10d036b4d352ca5755d79d1a01d88d282ff5ad4a88e87d3115f6f90208557d33` |
| `.devtools/components/COMPONENTS.md` | `c6e482030a30c72a09343fa6f16bef03ac17ed9b8b8c30e984742b5180ec32cb` |
| `.devtools/components/decisions/14c9346b4aff465f979703c167b04bd3.json` | `48284c203f60f027ff184553c1de166bc2635711fe706c2177a6de06bc033ca7` |
| `.devtools/components/decisions/2e9184e85776466dbb883f86cb4f902d.json` | `a622f204b04a22f806fec942110c5da82ca08dcc8053ac96e1d79de12a852083` |
| `.devtools/components/decisions/c22bb76b7a3a4a5a90136aa8533267c6.json` | `7dc1206772ebfe6107f2270e277760f17c746a5476fb42406417f97a18b81a0d` |
| `.devtools/components/decisions/c72d0a0a9b984bc99a111ba8eb41abf7.json` | `51406af5c327f5e5d5c23e931cb610a33faacfda67cbb0995f3ab666b2964161` |
| `.devtools/components/graph.md` | `6ff4b05bb6f3b697442e87e4a23892f1f265919f05b2630c965cb1c009f2c5a2` |
| `.devtools/components/modules/_root.md` | `3ca585a06ff7552c9f6e98d611f57ac5e9f13b970e2440b156195a783fd882ff` |
| `.devtools/components/receipts/176567f34c454363adb7e7e7ae8f0caa.json` | `d23f0dc1676f1b6f86cdebcb31cf1fea7376ab436c60c36f1ba1be8d5a19362b` |
| `.devtools/components/receipts/1968440d3d0849faa47393a8b9df326f.json` | `60c45d282d4bfbb5971cba2302ac856e5749904b3ef7b4b06f049d54b869bbe5` |
| `.devtools/components/receipts/39689691a0a94d2faab5bbef8f07b8f2.json` | `275667a4758eb785e62e4f693f35eb9fc71ee7a8ca4162d041affcc9ff1a3817` |
| `.devtools/components/receipts/bfd376e0f0ca41d6913d55931bb9cac6.json` | `cd56bbee16e8cc7151c6b335504cb0e5a9e4044b71c09663af280ed7e11a8ad9` |
| `.devtools/components/receipts/cfcaac44aaf0427b803a4e77731fe74b.json` | `d9cbd046bf1a8c48466bd87f7f313b98f0d52e064f88708a3743d4efed75369c` |
| `.devtools/components/receipts/d1298dd07d94424eb4eaa8b0187184b0.json` | `e86c73c44f3cc984fa7090d2bbf15fdfdb96e6f9d9376d44bef761cb2d7786df` |
| `.devtools/components/receipts/d7e1c665a49f4c8499552f512bf07314.json` | `fffa16ce85a3a8cb5a16b77b26b3e118f3d64cdcc136bd52d2db177bbecec790` |
| `.devtools/components/receipts/e3caa73b54724040a6ba81b582dfc10e.json` | `0ec7824cb01e3d2204ba1f68df56db77344545b7c821a8cd10f661fde7cff91b` |
| `.devtools/project.md` | `3e95c740006fba2940bc7ee5daa4744d3cee355565032ea95a0148b36ed2f241` |
| `.devtools/reach-evidence.json` | `71eae02b453e4a2f46168a3c4cbee56e83c61b3a6bd4374428442ec6eb7886e8` |
| `.github/workflows/gates.yml` | `89c1945981fd53e3fe530f07e58f1499aceb649ee0d32f7b832ea09d9203c1d2` |
| `.planning/milestones/plugin-feature-parity/README.md` | `b88dde5a3f2a3c29ec563b2520d3ac62de0d243b13fa4f970ae14a0dcf7a58fe` |
| `.planning/milestones/plugin-feature-parity/notes/phase-9-ruling.md` | `6f0a8871c3fdbf0d6347f63573ea0755010393c6ce52f3359791852f19da0df3` |
| `.planning/milestones/plugin-feature-parity/notes/phase-9-spec.md` | `ba25528250202b665b9971c0bb20d3f3748f7a95148f1ecd63068e691ae0cb00` |
| `.planning/milestones/plugin-feature-parity/notes/phase-9/component-review.md` | `20de9a4c00c9aec4d7bcd833833cb9e59f6714ae753e663d4b5282502f1982d9` |
| `.planning/milestones/plugin-feature-parity/notes/phase-9/initial-tests.md` | `fdabe4a8a6ffb10d6f88f048c87001bd06e6a6b48a54eea8fe81e8d402a8c24b` |
| `.planning/milestones/plugin-feature-parity/notes/phase-9/reach-start.json` | `186b459b215e2abdb1808fa3cac5311fb2bc8ee3529680b652edeaebe4b1eff6` |
| `.planning/milestones/plugin-feature-parity/notes/phase-9/readiness-initial.json` | `dde302ebaa9776d6a2ac8426d2111b17f7ae2701c524ae15e5085496d4a0768b` |
| `CONTRIBUTING.md` | `5b51bdcbdddc2aa7d75566e714452913fb41d097bd167d225f899f2fb31a093c` |
| `README.md` | `6ce30251d0c78d591e63cf06d86c52533bdb578717876cf2c2bba9e28e68a01e` |
| `devtools/ci_local.sh` | `2d374b688f83c48fd69c43f6a4af4afae2f6c4445bdd19feb27fa21d02c5af51` |
| `devtools/plugin_parity.py` | `f6cb8c31767e1cd9b40db040f476db4aff380860f137a6838ef2ec650e539159` |
| `devtools/release_plugins.py` | `b08e8026add3e7224e5e0c8bd99c8a5631e5aa0439b94f4a02e484e0824d81b2` |
| `docs/adopt.html` | `333d7f13b62b68f745fa5820d55fac904e3a307250753cf741b3df7026a05070` |
| `docs/contribute.html` | `b4e7cda25de4846ecf9b016c06f35378612fae8d56428d99aa970e19b75ee208` |
| `docs/index.html` | `17229d98fb8bd21c00515740ebad6adbf92c95d31a87db6ad2d50c2a4d956a24` |
| `examples/milestone-project.devtools.toml` | `0d9c7d019fc72977d8cf2c68aa6f6d5c1d7eeb352a8f0a01c0d04df157011729` |
| `examples/phase-project.devtools.toml` | `29b70aabd316fedc2645a6a24dc4fea49d221f8343998f68afaa60f4b36b1376` |
| `tests/fixtures/plugin-parity/cells.json` | `c9b76f4e8a1baa401756ee6fca5e9dc9e1ad51f32663d1d674e59fccc7a836db` |
| `tests/test_ci_local.py` | `41dd31aa0c22f5cc23a270e3f0dde378ed86afc374e53a31b937b47d1497f3b2` |
| `tests/test_own_index.py` | `a1bfe435765b7f5204b554f07f2bba00d0dd5860070b0ead46dbf3ef66951e97` |
| `tests/test_plugin_parity.py` | `f2b61ead5d59fa6db5b21f93c37804aa2c6cf935b12d47cbf79cde6c356f08e0` |
| `tests/test_release_plugins.py` | `d52557242756b42d3d5090191942289ad616c6feb3f31913347ae6b4926b9115` |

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
