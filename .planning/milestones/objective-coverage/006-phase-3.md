---
milestone: objective-coverage
station: "phase-3"
skill: "n/a -- repository development, not a run of a project workflow skill"
scope: phase-3
date: 2026-12-30
gates:
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close"
    exit: 0
    output: "1 passed in 924.94s (0:15:24)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close"
    exit: 0
    output: "1 passed in 973.14s (0:16:13)"
  - command: "uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close"
    exit: 0
    output: "1 passed in 1462.44s (0:24:22)"
  - command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
    exit: 0
    output: ""
  - command: "uv run --no-project --python 3.11 python devtools/plugin_parity.py"
    exit: 0
    output: "plugin parity: 8 solo, 12 dual, 210 paths, 63 executable pairs, 0 skipped, sha256=0ef19f7974eea173f871b86cc0ccf819361a2283cc2ff0e0ed68d2a694136aef"
  - command: "dvt-python plugins/dvtm/skills/components/scripts/components_index.py changed --base 3a1c0da0ab584ffc8234613f13400b7bd1c6825a --strict"
    exit: 0
    output: "changed against 3a1c0da0ab584ffc8234613f13400b7bd1c6825a (3a1c0da): 304 file(s) differ; 0 to fix, 0 warning(s), 0 to reread"
  - command: "dvt-python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/objective-coverage/notes/phase-3-REACH-START.json --summary"
    exit: 0
    output: "enforced cumulative: 60 obligations, 0 missing, 60 removals not exercised; enforced local: 69 obligations, 0 missing, 69 removals not exercised"
slow_cadence:
  command: "uv run --no-project --python 3.11 python devtools/build_plugins.py --check"
  trigger: "After regeneration and at close on beast-3"
  reason: "Verify generated plugin contents against shared source"
evidence:
  - path: .planning/milestones/objective-coverage/evidence/phase-3/attestation.json
    sha256: 41e5a886c95408978fd699a8e3199c71507c41c9fc9ed06075ce073a6f0efb0e
  - path: .planning/milestones/objective-coverage/evidence/phase-3/verification.json
    sha256: bfdccd764f7272e72fc854ff92c998508d600c711b09a915293523de341df33b
  - path: .planning/milestones/objective-coverage/notes/phase-3-REACH-START.json
    sha256: cbcf25440498e5e3d23f67c06192c4af9d0088592fae400a1544697181ac2410
  - path: .planning/milestones/objective-coverage/notes/phase-3-approval.json
    sha256: 6bbab092fc7fb94dae5d1cea22354ff0f5a28c25d16ca21b8b760efa1686dd2e
  - path: .planning/milestones/objective-coverage/notes/phase-3-cases.md
    sha256: 6fe20db4aea1cf7ed9ab072586eec61bf25e22577dfd5d84aeb6e2817581f436
  - path: .planning/milestones/objective-coverage/notes/phase-3-progress.json
    sha256: 0298f0214b52b1e2a75b6fcfb732af6831fa2a0fbe797e1eb85df58677ca5fcb
  - path: .planning/milestones/objective-coverage/notes/phase-3-readiness.json
    sha256: c7b772bbfc1c81ed7cdcfcbb63a97109c80da26a25d2df7c4e7527ba281ca8b7
  - path: .planning/milestones/objective-coverage/notes/phase-3-ruling.md
    sha256: 8152b584247992a3eb0bc5bfccac5006a2836e91da4aa5c71920648b5f698d1e
  - path: .planning/milestones/objective-coverage/notes/phase-3-spec.md
    sha256: d4467006cbe4a00e1099a09a6627e8b69cc894b6264df3cd554339060615173e
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r1/BRIEF.md
    sha256: 69bd4795c6ce6c6b0dcd97b8073aa47824676a723cb6feb07e2cbfb3f2e1818d
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r1/FINDINGS.md
    sha256: 02f5a39a75ad6b3b42d978bbc49163c5fecc44b43acea4abad5eb7ab2ff99222
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r1/brief.json
    sha256: 4089980a17cd6f20b6ac6a94bcadea1a5f319beabe03cc369706b952d1e3cfc9
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r1/diff.patch
    sha256: c1fe5aefa8ce48b4e8741028eca2033ca5ce0a5241e443811c47a7c48a723823
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r1/review.md
    sha256: cfecf8d1521f37b2017f0c8dc35a93a6d1ac5bc9e4977ebaf95141f34c1b4f4f
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r1/run.json
    sha256: d72962fa3157a0e1dd438867152ab53c7348b9bfcbdf700a2852d382c97e2038
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r2/BRIEF.md
    sha256: 14517b2c3f21e5d259c2f92fa6336ec816c71a1f0c1f9b9d96e00d09ebd44350
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r2/FINDINGS.md
    sha256: e9982de99c9e3ea0bb7e0080ac6be8b69a12ee7edc75413d103dbad098e6c004
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r2/brief.json
    sha256: 7527ecb2cd746db74e6b1f48ba89b85d432f49d40ccb35b3fa263b795bb335f2
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r2/diff.patch
    sha256: a1540c7e1fc1c6594b6c34598828b3e8d235ff6fba6a5fdd7d00f66a5600666c
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r2/review.md
    sha256: 4525051609acb883a4be85d936548f143b8e72eeddf3a47daace8d6212e294fa
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r2/run.json
    sha256: 23a55bb73fdbd8ebb8b2ae3e2d9abbb017be7e2246bf13814d4278a377a8bfba
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r3/BRIEF.md
    sha256: 6f124107f53cb7aefa0a377d5f7db0fd09187cc47208bb25e12825aa2ab0635d
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r3/FINDINGS.md
    sha256: 9e83b9cd53c48f0cc819e163963a6b77135b2cc1d9ede8e9fb9d0dbac82318f1
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r3/brief.json
    sha256: cc4d1dd54db54cda8183a1307d293922a038e933b9fc799e42ef637bacb03b68
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r3/diff.patch
    sha256: 7fe65b87ed7e1a862f6eb93da8e39aa27c13a7832c6b4676747b46414743481e
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r3/review.md
    sha256: c60d00c62e85c738150df0f76c53246f0e8281a2ea2c7188de6037953189217d
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r3/run.json
    sha256: f92bb14a2fcc675b182a4f401628afc81aa837a616bcb815e26710e513c3d4a3
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r4/BRIEF.md
    sha256: 5803b4580d9d85b4f12d0ff2f4a6c9c00f626d6eaa770d35a4352452dae0f141
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r4/FINDINGS.md
    sha256: bcf8bd615c0105589efd5309c713d349d28c4491ef9160a22a0cff34d16031aa
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r4/brief.json
    sha256: 8f671ebbb94ee83b4ba92245a9ebafa39c59bab9e867f0e1942fd4d5bdb7bb0e
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r4/diff.patch
    sha256: 7c36092b9351d9c17ac129f886166064bb24a90d5d004de3826a800fa5578233
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r4/review.md
    sha256: 0be71142855cc65fcad9e04e12cc91750ee109d0f1bbe9914da5d2e1f7fad3d8
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r4/run.json
    sha256: c1a25d4447a51e90d53c9cba5ec495ffc8a2c3f7f9f95731ab1df67dbcf5316e
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r5/BRIEF.md
    sha256: 2d0fb828eff816f3b69e83d38e40915e3e522135ae03c41a1ed95021b192b73a
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r5/FINDINGS.md
    sha256: 52c9e957d061d4a78ee1233303d63983aa148c3b59defb67aa95ee66c0cfb773
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r5/brief.json
    sha256: 078bd32579445fd89a255bed6380eb5abf0c277a6ee4aab21078254cb8952ff4
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r5/diff.patch
    sha256: d53ae0283f3cf01238a6c945892e822d5ea8a0fbd72fd3a78af772b5bec07af7
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r5/review.md
    sha256: dd3a92fffb28b254c05c2391fdbc76970d1091c54cc0c2cc6cd4cb0714cddde2
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r5/run.json
    sha256: b6e1e36d5d743f817247c7d0b87ce165b15aa648be70b1543b2628f26662495d
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r6/BRIEF.md
    sha256: 267897582cdda6ba401e43eda41129ba84f821c5544cf8e172cff8b214c82085
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r6/FINDINGS.md
    sha256: cc2c93f9894b766de3e15bcce3828949fd983475091a0eea1b489946de9a5eac
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r6/brief.json
    sha256: 341770e6dfc23f81867da81c0a37cf72ae65fba4be26c5a2473de4ec5a9e341c
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r6/diff.patch
    sha256: 1bbacd554cd9ada27685dfac83e525ca088145ff163b30d4870e749fa7bcab44
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r6/review.md
    sha256: 8e572c8488e25cf17e7ae2f91be9d3e6b447de14c570f622643ebfbfbfdfab73
  - path: .planning/milestones/objective-coverage/notes/reviews/phase-3-r6/run.json
    sha256: cc3c383278dc0620e4bee155fc55c7f2f6743e5956d63ba579fcda0a9b57c1f0
---

# Claim

A milestone or roadmap in either plugin cannot complete while an approved outcome lacks its proof. New version 2 proofs name the code that must run. The tool runs the approved command itself and records each call to that code. Reported times alone no longer establish live work or overlap. One upfront authorization carries an automatic run through its reviews, repairs and verified close.

## What shipped

The scope reader keeps missing outcomes pending through deferral, changed rulings and close. A delegated decision reaches this phase unless it is an exact tool marker or selects other phases. A separate owner decision is required to change an outcome.

The observe command writes a witness with the calls it saw. Overlap needs two outermost calls that ran at the same time. A dependency needs the second call to start after the first one ends. Python 3.12 and later use sys.monitoring. Python 3.11 uses the profile hook. Version 1 proofs remain readable for history.

The automatic close scenario runs in both plugins, in the pull request workflow and in the release check. The workflow is wired locally. GitHub has not run it.

The merge of main through PR 340 brought the repaired reachability check. The version is 0.3.27.

## Verification history

Only focused cases ran, on beast-3. The gate exited 1 at 659e2cb3 and 899afbeb, then 0 at 7bfe9fb9, a1cad8a2 (1436.59s), 20d79d13 (1189.14s) and the recorded revision. The new upgrade case failed 4 of 12 before its repair and exited 0 after it.

Installed attestation at 1a779305 exited 1. The checker from the old base could not rebuild a branch that had merged upstream. Upstream had already repaired this in PR 337, so the branch took main instead of changing the checker. Replaying the milestone with the new tool then refused every approved phase. Releases 0.3.21 to 0.3.26 wrote plan briefs without the outcomes line that this phase requires at approval. Commit 40cb958a accepts that exact form, which binds the whole declaration by digest.

A wider selection of fourteen test files on the recorded revision had 2758 cases exit clean, 5 skipped and 7 failed. All 7 predate the milestone and are listed below. The witness file also exited 0 on Python 3.12 and 3.14 with 16 cases each.

Release 0.3.26 attested the reviewed revision and completes this phase. A first record at 41e88fbb paraphrased the refactoring rationale and was refused. It never left this machine and is retained under refs/dvt-backup/phase-3-record-1.

The approved command exited 0 three times on this revision. The second run was meant to retain its files but missed one receipt. The observed outcomes come from the third run, copied by a separate process while it ran.

The candidate tool from this branch does not accept this phase as proven. Its evidence check exited 1 because the phase was approved with a version 1 proof under a released tool, and it asks for renewed approval with version 2. The phase finishes on the release line that started it. The report prepared for the new tool is retained under refs/dvt-backup/phase-3-report.

The controller refused several launches during sign-in and registration refreshes. Each was requalified. The turns are charged in retained private state. The final driver turn completed with observed usage.

## Observed outcomes

Each item compares a value computed from the committed inputs with the value the installed tool wrote, then reads it back from Git or a second file. All cover both plugins.

- coverage-replay. The approval stored digests of the owner request and the plan set. They match the digests of the committed files.
- evidence-replay. The phase attestation lists eight evidence digests. Each matches the committed bytes.
- continuity. The close retained comparisons and proposals. It retained only proposals where the owner had removed comparisons.
- installed-scope. The roadmap phase completed with proposals alone after the owner row in DECISIONS.md.
- auto-close. One prompt and four reviews led to a close record whose digest and revision match the repository.
- standing-check. The shared runner reported two cases, no failures, no errors and no skips, one for each plugin.

The digests below cover the canonical value of each item. Expected, written and read back values were identical.

- coverage-replay 1ebfdd814ed763ca8d214ec5346dae8ae8c8431a74ac421b9c6f87c64b2d2c53
- installed-scope 26b7746e422152fd08f575f0c809e80f316724734d6540a99d614259e520e725
- evidence-replay 211f4ab72653ac795088d39616dc3c2a7a17efcef9e34ed1669a04f70754b663
- continuity 2499e2648b51ad58a41822d2ec0f5bc48b6c25726de9a5eef5b10374bd40ff29
- auto-close 58905a8ab185c5d106d5643086a28623dc95e615844a7adc9d72e7b3fbd7f901
- standing-check e3bd4ba650d8a135b45b74cd5c7a003bbe80142ba709a1f10cbf3d3d6ec9bc84

## Predating failures

These cases fail on the base of this milestone as well. They are not repaired here. Four adoption hook cases in test_sync, seven in test_from_gsd, two in test_reach_gate, eight in test_phase_round_checks, twelve errors in test_phase_rehearsal and test_the_index_shows_which_script_runs_which in test_own_index. One dispatch delivery case failed once and then exited 0. They still fail after the merge of main.

## Cost

The planning comparison from 3a1c0da0 to 40cb958a measured 4017 source lines against 500 to 3500, 2604 tests against 260 to 1300, 35 fixtures against 4 to 170 and 6874 generated lines against 900 to 6500. The range includes the merged upstream work. Component index pages contributed 1139 source lines. Tests exceeded the estimate twofold because of the witness, authority and recovery repairs.

## Review repairs

Six independent rounds ran. One reviewer is one reviewer. Rounds 1 and 2 found narrow readings of delegated wording and lost recovery after a refused ruling. Round 3 approved with three open findings, which were then repaired. The owner asked whether the milestone met its goal. It did not, because simulated work labeled live was accepted. The observed witness replaced that trust.

Round 4 found that nested calls on one stack counted as overlap and that the dependency search did not end. Both were reproduced and repaired. Round 5 approved with two deferrals. Round 6 covered the merge and the upgrade repair and approved with no findings. During round 4 the reviewer ran a pure function on beast-3 although its brief said to run nothing.

## Gate output (verbatim)

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close
1 passed in 924.94s (0:15:24)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close
1 passed in 973.14s (0:16:13)
```

```text
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_objective_coverage.py::test_scope_at_close
1 passed in 1462.44s (0:24:22)
```

```text
uv run --no-project --python 3.11 python devtools/build_plugins.py --check

```

```text
uv run --no-project --python 3.11 python devtools/plugin_parity.py
plugin parity: 8 solo, 12 dual, 210 paths, 63 executable pairs, 0 skipped, sha256=0ef19f7974eea173f871b86cc0ccf819361a2283cc2ff0e0ed68d2a694136aef
```

```text
dvt-python plugins/dvtm/skills/components/scripts/components_index.py changed --base 3a1c0da0ab584ffc8234613f13400b7bd1c6825a --strict
changed against 3a1c0da0ab584ffc8234613f13400b7bd1c6825a (3a1c0da): 304 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
```

```text
dvt-python skills/commit-checks/scripts/reach_gate.py phase --target origin/main --state .planning/milestones/objective-coverage/notes/phase-3-REACH-START.json --summary
enforced cumulative: 60 obligations, 0 missing, 60 removals not exercised; enforced local: 69 obligations, 0 missing, 69 removals not exercised
```

## Refactoring review

Refactors EXECUTED. One timing test now serves matching and judging of witnessed calls. One closed reader decides whether a delegated decision reaches this phase, in place of three rounds of vocabulary matching. Hook exceptions, wave decisions and objective rulings share one marker reader. The roadmap guide keeps short actions and links to the reference that holds the detail. Reported timing remains in a separate reader only to replay version 1 history.

## Boundary

This milestone approved its own spec with a version 1 proof. Its six outcomes rest on the gate and on effects read back from that run, not on the new witness. A person or an agent chose which effects to read. The prompt count in the automatic close comes from the scenario itself.

A witness shows that a named function ran. It does not show that the function did useful work. An edited witness file, a stub inside the named function, forged code identity, a worker that calls the function again and a command that writes its own calls can all still count. The reporter chooses item windows. The guides tell the reviewer to check these.

The gaps_found repair and the upgrade repair were not in the original spec. Both fix refusals caused by this milestone. Four upstream files from the merge are outside the approved paths, namely .claude/settings.json, reach_evidence.py, reach_evidence.orm.json and test_reach_evidence.py. The intake names component scope digest 7272e819. The owner later approved a3558fa50526d7736905ba5548869c646df73277dd95a0daec29ce7ffc2cf68e, which is current. The GitHub variable still needs that value before delivery.

The attribution check over the whole phase range flags the merged commit 9b2369f6, which has no trailer. Commits on this branch carry theirs. Nothing was pushed, published or posted.

## Refuted premises

Reported start and finish times do not show that work ran. An approval from round 3 did not establish the goal. Requiring new text in an old review is not neutral, because it withdraws approvals that were valid.

## Open questions

- The continuity gate runs 44 independent cases one after another and takes about 16 minutes. Run them in parallel and drop the repeated automatic close scenario where another check covers it.
- Phase-3-r5 F1. An observed command can write its own witness calls. Name this beside the forged identity limit.
- Phase-3-r5 F2. The focused check runs only Python 3.11. Add a newer Python so that the monitoring path has a standing check.
- Repair or retire the failures that predate this milestone.
- The assignment search grows quickly when many outcomes share one entry. Measure it before a plan with many outcomes per entry.
- Outcomes that share a group can be named for a sibling's failure. Report only the outcome at fault.
- Decide whether future estimates count index and reachability files apart from source.
- The new release shows a version 3 phase completed under 0.3.21 to 0.3.26 as pending, because it has no objective report. This milestone is one. Decide on a migration path before release.
