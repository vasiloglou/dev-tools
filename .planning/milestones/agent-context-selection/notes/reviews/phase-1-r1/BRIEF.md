# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Try to refute the phase 1 criteria on the approved scope. Can a damaged hand-off be accepted or a valid control fail? Report reproducible consequential findings concisely and review refactoring opportunities separately. State any limitations of packet-only inspection.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. All mandatory omissions, stale replacements and missing references are detected. Only informational progress proven superseded in-scope may disappear.
- C2. Both synthetic histories have independent semantic and evidence bindings.

## The change under review

The work from `e8a4932409eeb6e0971d8014c8cceaa118018bbf` to the working tree at `e8a4932409ee` with uncommitted changes. Its diff is `.planning/milestones/agent-context-selection/notes/reviews/phase-1-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/agent-context-selection/notes/reviews/phase-1-r1/diff.patch` | `8e5017b6c2850d804201c84157093136cf0b68fadcdc486ca8aec902f010e0b0` |
| `.devtools/components/decisions/eaf563b8666d440e9dcd77383f563bbd.json` | `4a79aad5813b3ebb202b8dd3bdc52c9f25570057f7d05682abc3e42e4fbaf3bb` |
| `.devtools/components/receipts/21580962de7a48a8bc52fe393fa64196.json` | `7b4d632acabbdf19b9620a24cb613ff58541c1d7317359d9aa784139b7dfc647` |
| `.devtools/components/receipts/3c693eacf18240c58730fce97da2fe20.json` | `c95b42d4d37c9288f232f44bf80cd5507923c7f6ed6ea0c89d85a95445766859` |
| `.devtools/components/receipts/42b8274350564108b26ccc00983cad29.json` | `ef3de62cc9efb354e8995bea104d9009bd0e0228abddc3b6f00f5ceb3ba51143` |
| `.devtools/components/receipts/6d391101393d4d95baec4a09c0d042ff.json` | `c49cb5b69dd0f28cf7532f1d887bbd986cb8f526221197886f59e09515ea842e` |
| `.devtools/components/receipts/7e5db1688d4a4f5a9e576b5b3771b143.json` | `22329a2704f76b929ee91beddb1c1aeabea8817a7795b4a1f93dbdd38c527aca` |
| `.devtools/components/receipts/f5faa5cf15384dad87df513bec3c4183.json` | `3c4409b3277808e5959e81463c4e338741b402de4e961c19fa5ed718268fe8be` |
| `.planning/milestones/agent-context-selection/notes/phase-1-gate.md` | `15210afc81969015ac393e985dccef435f5e7cc042feccc37cb01eb26feb7818` |
| `.planning/milestones/agent-context-selection/notes/phase-1-spec.md` | `a7ac2369361f2d14cfb0d9e7ba9c19e8885bedd6a792eba98529219f89fab6f6` |
| `.planning/milestones/agent-context-selection/notes/phase-1/admission.json` | `bbf7e55b4a03d7ebdb16323caf349f728e4da76a6dd4e5ccf9aa93e449f967ad` |
| `.planning/milestones/agent-context-selection/notes/phase-1/capture.md` | `7bb039aaf4128fff13a70ca8140abb04c16152bc70adcb1155859630375575b6` |
| `.planning/milestones/agent-context-selection/notes/phase-1/reach-start.json` | `516efa1c043e9e472884e70f6bfbceb67e0afe9c4faf715df6b887d4c83061e5` |
| `.planning/milestones/agent-context-selection/notes/phase-1/readiness.json` | `69b2bbcb1a14c62d629a96fff4120c839d9a434d56f784bedfd47a9f3eecc7e2` |
| `tests/fixtures/agent_context/README.md` | `aa80f5fba019300b6e917241197d066c13fe07151676d4df176840307e864059` |
| `tests/fixtures/agent_context/interface/evidence/approval.txt` | `08c1ab66c136eaf685665d78a973b2ffb8f40b428d395a9f1493e555f7442990` |
| `tests/fixtures/agent_context/interface/evidence/cache-finding.txt` | `d97c1ba1a6436e77a53754214bb4e7b30a4521cad9b8a3a9d29df35a051c0cfe` |
| `tests/fixtures/agent_context/interface/evidence/decode-claim.txt` | `c55003b283b16df6af3a1fd0f3047c71960b1f5cca8fbfbe85d7e9a566cceebe` |
| `tests/fixtures/agent_context/interface/evidence/decode-gate.txt` | `bc6f9f577fdfc26320a0458028371d5dfdbe3fc112a134f87494a4d07a033e7e` |
| `tests/fixtures/agent_context/interface/evidence/goal.txt` | `1d64a6fe6b5a30de63f83e57693aecf45af6ff866108c2d9733c89c6ac102934` |
| `tests/fixtures/agent_context/interface/evidence/legacy-failure.txt` | `4395dcff61e074f4ffc2c20e3f99ba79262aeb851b26c220c4f8cf301283a0c3` |
| `tests/fixtures/agent_context/interface/evidence/replay-finished.txt` | `ae6dcd4226e6e03baa25ba3fffc9e8a6a950093f0aa988b62a170bec5df200f7` |
| `tests/fixtures/agent_context/interface/evidence/replay-started.txt` | `c77732f0f9d19a37fd689688de2df38359abc1f39972ab8758bbf25ea9189378` |
| `tests/fixtures/agent_context/interface/evidence/resume.txt` | `16348412acc91be9991f912c9a946ab6e550005df21189ebcfca46346ba703ff` |
| `tests/fixtures/agent_context/interface/evidence/retry-failure.txt` | `40aa3d8e6bc2b476d2a413cf04fff11571b63f5c82738bb9c4710bbb09bfbbe4` |
| `tests/fixtures/agent_context/interface/evidence/schema-v1.txt` | `0a8da8a5379d3fd33a8ffb335960b8eb9c0d92d1594aff9b6872bd24a2da164b` |
| `tests/fixtures/agent_context/interface/evidence/schema-v2.txt` | `65a2ba05f4d0bd8d1caee828dc6dcc2ea881d867bdd6f8945ca3524d533e3b9e` |
| `tests/fixtures/agent_context/interface/evidence/worker-v3.txt` | `237916445024e680e17f80aa81c55a83ce90017e6da2ba9aaf0db915ae76d05b` |
| `tests/fixtures/agent_context/interface/full.json` | `6572a224c33582bfc397b0bfcf6d62ce7a521e77cae9fe8669c02aaf535e716a` |
| `tests/fixtures/agent_context/interface/selected.json` | `94a3430d582f3bfc1428562a45605ffd614da2731cc1e8f489c9110dac2d9eb4` |
| `tests/fixtures/agent_context/interface/source.json` | `d1b0f6c747f21e4c28b44bfea0ce7b71fd4fc402ce6f9827fbd6bb28f132e8b9` |
| `tests/fixtures/agent_context/progress/evidence/approval.txt` | `dea451be75b7e2b176a441e53b87041a4af64915697741f385407cb962c36640` |
| `tests/fixtures/agent_context/progress/evidence/credit-checkpoint.txt` | `445545119cb583c64967691d8ab4aa42426840844db22340a937380c7ac0edb0` |
| `tests/fixtures/agent_context/progress/evidence/credit-r3.txt` | `b3d8f59d032755a0b45c244df461fd0122448a7123da1816f1f31632db64d448` |
| `tests/fixtures/agent_context/progress/evidence/goal.txt` | `6db6d3b6376afe9f54093e857eb6d92fb39961118504dbe4218d2f61a13835e3` |
| `tests/fixtures/agent_context/progress/evidence/invoice-health.txt` | `5071e041596df1f097a00390ca93903c9ca8629ff88dc98a5ece010b6d0d790c` |
| `tests/fixtures/agent_context/progress/evidence/invoice-r1.txt` | `348746c798dcd729e65ed164bf97a43622df99800279df15dce3b80df1c35037` |
| `tests/fixtures/agent_context/progress/evidence/invoice-unattributed.txt` | `0b0237311c53c3f02d184a24a7f0535c8d16501e49924283d5325ec5ae1e8564` |
| `tests/fixtures/agent_context/progress/evidence/reconcile.txt` | `ba48cd78d5b42d8acc7625f823cac475efbc0ed0f246b4dc308346990ca6d0d0` |
| `tests/fixtures/agent_context/progress/evidence/replay-checkpoint.txt` | `4971743f35502d539e31130e405b4c7d1b295c5e1836a1ffa51e55a1acda145a` |
| `tests/fixtures/agent_context/progress/evidence/replay-job.txt` | `792a18a6be813d58f56b5eae14fc5aa49116268f3b62e3ed67ef8753e49d48cc` |
| `tests/fixtures/agent_context/progress/evidence/replay-queued.txt` | `204a7e81eecacedbcc9aef20e92316944caf75415f52c0ef45da701cd8344dc9` |
| `tests/fixtures/agent_context/progress/evidence/replay-running.txt` | `87e6c0e98de77860006abd506d83d94204322691f4e3e659102a99d2c842fd2b` |
| `tests/fixtures/agent_context/progress/evidence/resume.txt` | `05775213487d0dea62a60e07840e7cb8ef3698c1c14377c683377474ea20ea42` |
| `tests/fixtures/agent_context/progress/full.json` | `8e76d3b11fd781abfbce2daf399fc6488a34d5676b46d041c733110838e32713` |
| `tests/fixtures/agent_context/progress/selected.json` | `8681512f13048ee36830197f1d10495f132d6376681239cbe2d1da480c43c285` |
| `tests/fixtures/agent_context/progress/source.json` | `60fca1d840719f647356c4a467c2ff0da94f657823bcb3f9aa47265d3549cc0a` |
| `tests/test_agent_context.py` | `beb0ad7797e9c4d0080ed05e7abf1a1b3705c29ea59b29b5000fcebf5d4bf765` |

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
