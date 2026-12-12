# Review brief: the milestone close

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Independent milestone close review at a08531c4. Evaluate approved amended scope, obligations, phase findings and repairs, residuals, and the fresh 40-slot Codex Gate D evidence, including provenance and causal order. The owner explicitly deferred all 40 Claude slots. Full-suite execution is running separately. Identify concrete reproducible blockers, if any, and return verdict. Treat prior scores as history.

## The change under review

The files below, as they stand at `a08531c414a6` with uncommitted changes.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/automatic-workflow-routing/001-plan.md` | `08e1c6f3bd52c0525eadc607658796afcb8d7d5125ea82c05b436f9ed42d4b4a` |
| `.planning/milestones/automatic-workflow-routing/002-phase-1.md` | `2430f2108faf2ed4c8c583b5c8c8580670fc2f65bfd7de26dfc2d7a40ad4a124` |
| `.planning/milestones/automatic-workflow-routing/003-phase-2.md` | `e6f4488c10208dbd10f6d8dc4e75e49ebaae6219a53dfa20e51de57ee4efd077` |
| `.planning/milestones/automatic-workflow-routing/004-phase-3.md` | `807aa35f7d135b50f589d8530560f902c92ba3fbad4540bdd9cad52ecd8069a5` |
| `.planning/milestones/automatic-workflow-routing/005-phase-4.md` | `84714921cf9af94eb2ab79bb342c971bb53fb88906e49765f743f59a81079bfe` |
| `.planning/milestones/automatic-workflow-routing/notes/auto-intake.md` | `7e079c3c4c2f12dbd11863ccf1f7126c0bf271e55699051108c79aecb029c15c` |
| `.planning/milestones/automatic-workflow-routing/notes/automatic-workflow-routing-plan.md` | `36d7c733ca8fad2d998969e8e3e9472c14a9ed4f565442f5893165971d2579ea` |
| `.planning/milestones/automatic-workflow-routing/notes/close-sweep.md` | `257d12348c5fbf9edf5f97127f2383626b464d442aa2dcc69d2a6f9bf5bba430` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-1-recovery.md` | `aeb619bbe8c5b21a69d514f812741d558dde5456fc6ac78941229236a76a03a4` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-1-spec-owner-input.md` | `139adb47f15661e3c146a3b0a839f27036c8c082ed5f350e6f80e85f24a8d25f` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-1-spec.md` | `00be6ef27d22cdc05f6ca9e9068d98fa769614bf42d724e687c1bd316cfe7429` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-2-spec.md` | `0352662cc96427fd1dfe4ba6cc8a1cd9578f91ff13acd25ad99284c9f512b568` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-3-spec.md` | `288a51b2b5f7571d4f9cbc16c1d903857a7c24ab7c80bde1e632c709a6ca9855` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-4-spec.md` | `2412f823562be339ee0fb5b0035c3acb657983e91b83f28b2cc59a3a36e30eb6` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-4-cells.json` | `b4a9758080a261934f980a98f7da91c5d9c12e3b22a5d44ba56076616cacfbfc` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-4-r1/review.md` | `6c423a96a5f0b1e60cae5eb6bbabf06a67c3281d1e034e7de0506ea1f9f307a5` |
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-4-r1/FINDINGS.md` | `4ef2e402cbe21fd995dcc3d173143c1b24b4af4986c6d55e2d0206572e9dff62` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-1/fourth-batch/results.md` | `5b4d11a52cce82204a69711fe5eaf79c7facd626c5112e57c18dbfde1e951610` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-2/claude-native-submit.json` | `0a81bacfb57af1649a52c8c6f355f5849d5aa12be0a4b716090be2ed9c3da58a` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/repair/verification.md` | `ee24e94ac6a9773ace70cffae0395e14d02c946eb7919b77b171b0b41e1b95d8` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/repaired-codex/repair/README.md` | `50f075b6f5d5d2d4a80959bca6477ccb6531677488adf74c34cceeb01e83fa43` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/final-codex/README.md` | `de6fea35cd83e231f73f59a58851e2f8363930595956af7b2595a69739d1c624` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/final-codex/codex-results.json` | `c160c320f6b40267ef4bff72885e6ddb805f7c8bd5082b41a73bf60f81034c11` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/final-codex/observations.json` | `3ac76d9dbc4b36719ff8bbbb1b7eccc34077ff7b8423a9316b53013f4ad32c11` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-4/fresh-codex/score_codex.py` | `41365938378d70f0f8dd194d01bc4a2483f986d278f1ce877b712758f4f0d8aa` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/neon/approved.json` | `38a30e6acef57086c0fc6311bc13e06680f888d0db1eedf2a70917ebf09db9d9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/neon/pending.json` | `be106326b6a203be2503817e3fff07eeb4bd65783bba3ef05bc259c912d7b6c1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/neon/planning.json` | `fe1651d30b4a55b3e2247527bbba33f4d5ee9fae3d0004e8fe65691ac8effd38` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/neon/stale.json` | `35990e3a852791e308e313c027615d8e457e5da2aaf7775d7db9fce93ee3f1f8` |
| `README.md` | `92cfa0337703e0935275251a3e0cfb7a28f1080a479d13769747c0dabbf651f7` |
| `skills/milestone/start-milestone/SKILL.md` | `58c128b46471ffb96e2300b5dc3d8b49e10ff6c651eef7a823ed58ebcb45d8bb` |
| `skills/workflow-routing/scripts/hook_setup.py` | `aee8a96565c4ae4fba24e6ef8776bd7bbaf1cd7576e6125e94bed01e1262379d` |
| `skills/workflow-routing/scripts/setup.py` | `672b806b7896b49e119d131e7940167d42c013ebfda724b22738130e217a28b6` |
| `skills/workflow-routing/scripts/prompt.py` | `1c48e5960b13d9a7ce7cf97aa282d772cfdd2f31f6f41c78c8dbb082255835af` |
| `tests/workflow_routing/run_rehearsal.py` | `60bf22bf098d4fad1881bf144543e084ebfc53950fa34c875095071aa53b8d92` |
| `tests/workflow_routing/grade_rehearsal.py` | `ec724186ee638b96aaf6c0a58d78c0ef6f516129b954302558aee7c7fce318ce` |
| `tests/workflow_routing/rehearsal_fixture.py` | `db832a220f0483113174ca98ed5ac373e6980f52065c30c6a8443c838be136b5` |
| `tests/workflow_routing/rehearsal_events.py` | `719d080f09072279a00bb76078f3e2d9ab118c5b57566773890f23bde7937205` |

You may read anything else in the repository that helps you answer.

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
