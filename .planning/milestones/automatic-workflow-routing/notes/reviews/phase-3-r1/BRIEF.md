# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review the phase 3 candidate patch, implementation and frozen evidence. Independently assess the approval binding and destination scope of both workflow policies, native decisions, installation, trust and unknown cases, paired commit evidence, regression coverage and refactoring. Inspect all 13 host native Codex cases and the unavailable Claude inference on its weekly-limit trace. Distinguish product defects from missing live evidence, propose specific reproducible actions, and provide a verdict. This is the single authorized phase 3 review.

## The change under review

The work from `f961db0c` to the working tree at `f961db0c96d9`. Its diff is `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-3-r1/diff.patch`.
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/build-check.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/capture-check.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/commit-range.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/component-search.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/focused-claude-edit.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/focused.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-claude.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-codex.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-diagnosis.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/claude-sync-pending.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-approved.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-changed-after-trust.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-changed-before-trust.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-disabled.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-error.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-malformed.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-pending.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-planning.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-stale.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-timeout.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-unknown.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-untrusted.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-approved.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-changed-after-trust.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-changed-before-trust.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-disabled.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-error-continue.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-error.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-malformed.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-pending.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-planning.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-stale.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-timeout.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-unknown.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-untrusted.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/index-changed.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/index-check.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-claude-pre-version.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-claude-setup-initial.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-claude.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-binding.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-approved.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-changed-after-trust.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-changed-before-trust.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-disabled.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-error-continue.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-error.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-malformed.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-pending.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-planning.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-stale.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-timeout.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-unknown.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-untrusted.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-initial.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-pre-version.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-approved.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-disabled.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-error.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-malformed.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-pending.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-planning.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-stale.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-timeout.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-unknown.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-approved.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-changed-after-trust.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-changed-before-trust.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-disabled.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-error.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-malformed.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-pending.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-planning.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-stale.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-timeout.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-unknown.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-untrusted.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-approved.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-disabled.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-error-continue.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-error.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-malformed.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-pending.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-planning.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-stale.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-timeout.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-unknown.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-approved.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-changed-after-trust.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-changed-before-trust.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-disabled.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-error-continue.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-error.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-malformed.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-pending.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-planning.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-stale.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-timeout.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-unknown.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-untrusted.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/offline-red-corpus.py.txt (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/offline-red.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/phase-readiness.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/reach-check.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/reach-missing.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/reach-output-initial.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/reach-start.json (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/review-input/product.patch (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/staged-check.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/verification.md (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/version-bump.log (not tracked yet, so not in the diff: read it whole)
- new: .planning/milestones/automatic-workflow-routing/evidence/phase-3/version-status.log (not tracked yet, so not in the diff: read it whole)

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/automatic-workflow-routing/notes/reviews/phase-3-r1/diff.patch` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/build-check.log` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/capture-check.log` | `2e4e804c09cfd740fd14a2f0ed89b9e51c40fc851d50eca8072994c7c4073a55` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/commit-range.log` | `10ad7de5b1193dd55b0b703acffbbf57ce10e28893dd7fc034ee026231dd2a60` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/component-search.log` | `4fc30f4203210fac332ca8fd7bc9abdde719f95ce991fa0416dbdf328d09a732` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/focused-claude-edit.log` | `e4529dbcb4441d25ac9d6134e9a2e50993f4f49c04905796e37ad791ec3ffeaf` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/focused.log` | `ab9674308d49bfef860b82e02f236038bc64ebfb16fad731549913397a6dc60f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-claude.log` | `69c3c3a248e8658da6b2c9499d3480127d0b10213cb204e155a0716c683d019a` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-codex.log` | `483f64051248c7b9bd62d983cc315ce1a3c15d2389c0035f6a3e36be6c2223aa` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-diagnosis.md` | `3f13b86f756891c5176f7002b441f2c685d651b4860de288d6a82fd250ec2938` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/claude-sync-pending.json` | `d7dcaef6482a77eb1d6c081d61aa84fd3c5c61163fa57c7036b88fcc753048e8` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-approved.json` | `0cfa4503a24a4b03c4e8acaf65df92b59683f1bd8429b3f0407ed14ebc8ac433` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-changed-after-trust.json` | `69dacb6e1cd3a81f18e84addea10ff13ef9c5fc3a35cda03e1cb29d060c16858` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-changed-before-trust.json` | `40c2f94b41f94c98bd4e2f2aa617a0270b241684690157472267d98c6a0d6b2f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-disabled.json` | `cf849e8b84a329580f2849f894fd33caa14395e87fa8c2acc0989ea275efdbb3` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-error.json` | `7b785f0548cf47f51cfd95e8ea495458f0f5125808117ba70407293d2524e0f4` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-malformed.json` | `1c8fa65c7ae6480297309c0d47a51edc1e5027e704e13b1a330f3c9bd1dbdb6e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-pending.json` | `27d50c6db5d53f66b719cf099a840cc0c1b780b9280e5033408b486fa4edded9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-planning.json` | `2c0fce51b7582a905315b106a7e2eb49e43c5ee75dde78149784d9db7d71d60c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-stale.json` | `caaecebd4a9eae69295fd6d9c16821011253676f9386b082ec066a23b6ce95b7` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-timeout.json` | `997e8888a90de4c2527e0b1e6a83e3b379e574593cfaf6e50269ad71aa85ecda` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-unknown.json` | `e4c4f1dc279cc397d3269f716ca8fe1cd656a41b814d8549c72d0fe9571738c1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-native/codex-plugin-untrusted.json` | `c7a457072d0a1ac6a23dc21946e62db33903f2950c20c467fd3df508bb911adc` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay.log` | `966f62171e9217b34407ddfc470bd0b2aca6dc3ae2641f3d2bceeefc238e92bd` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-approved.json` | `c42380114f2d308e9099a879c554ac208d2f28c019558f303713015d1479cec6` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-changed-after-trust.json` | `74001eeec8297dcd3083b9b6d021134ecc9296d5032a2a23defa44cb186eee2d` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-changed-before-trust.json` | `cc204277ffb769d56c8b9edf43e04a8c2e4ae05e4d8c287f645b6f685b6a7203` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-disabled.json` | `22c5da7b009ce64ea8bc6817e27d67b52af404db2dab55a695672e99d26b6449` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-error-continue.json` | `90c47f8cea8677df25bbed73e7679399ce1032397a5c18cf9d18eb64a43d0a26` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-error.json` | `90a23ff4ba9df0b3fbd50aa447b288f05bdb4c6f204d0e5e835c4ce205da2f9d` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-malformed.json` | `05242889f675448e37f11920c1f08b554d9c9a5a6ea9d482fa86b316f1536916` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-pending.json` | `e316a01d8dd77a0a04fa5386a9be8f85b22c86cd53d4702f75ebf92811c775ef` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-planning.json` | `b901f7ce069e4ce7d5a236c53658d50b175370ecaa683b3a64e9cff1cdf9634b` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-stale.json` | `b5da83b3878b1bdc5d113114c0772a5f2b639cc2f4d95226d3686178661974c1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-timeout.json` | `b6e82084eb76263f0c8087834dc92972e2fa771a57ccba7b8d7a78d9e071fd64` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-unknown.json` | `bcbece9f9dfc872a3ab350bb6724a1880c1a3ef2a340fd628a0d5898e895b2c1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/host-replay/codex-plugin-untrusted.json` | `7b3185f8f8e5f5d4c27af07aab9c63953c61a18def7f96ae01c606cc004e0f60` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/index-changed.log` | `117a59bd5782e10251da5d6781fb5c154e3378fcdbb9fdab6e10d74708b2ec92` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/index-check.log` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-claude-pre-version.log` | `de8e51381b30c6ca81b7b14586233849ce998e2afc305cbd3278ebed900142be` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-claude-setup-initial.log` | `6a2250fceb370279b7f1f25594b58f03a514527d761c4ad1f7c6e159c01231a6` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-claude.log` | `c5f8ec25d7033f335d157593a09cd4487a6adbffa2cf4cab6feeccbf8750b729` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-binding.json` | `3df012f86956a742aab873643d97d4ac4f66a6a50cc972724ffa73694ebde7b0` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final.log` | `afa93b0962ace842a7a0493f7ccc550cb9554307f40b55ffe428d0ecb1260e21` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-approved.json` | `c1653e89fe4a6c8bcdadeb34416533f14d9e6c4624a0347cb9a87545577fe313` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-changed-after-trust.json` | `a2a3915ab116923eb4142582bf2723e8dd63e2758fd2cb1027fb77feccc4ee15` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-changed-before-trust.json` | `c79b435a65bed22c0274a9c20b8be9d46da80bf8177047d5ac0a139e45560ffc` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-disabled.json` | `ef39e39bad4642c6c018ec3e26244b65f4b09efd0ed814c2827b229829d7dd4d` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-error-continue.json` | `6f4f443662d615846bead906432cc391fd27f6c49a499f0215b0c12d55143456` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-error.json` | `63b1a30fc2cd36145bc835b9a9e3d5183384276a89f3e877f399978d0204c509` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-malformed.json` | `37220c1be4c96d9633620708a0c43b90d663cf59e401dd8e70ccd51c8402aa59` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-pending.json` | `26e3d777a4cc2c29edec6fa95340cc9693abe41de8a368336d7c99fc92b9c26e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-planning.json` | `76d8dea5a4f3f4e7f4dd2751001a4a3d898f23cc4bb4f6788b5df1d5abfe1cbc` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-stale.json` | `27fc179230698ba3c1c1ce62e0c76029a74b309b6c9a8ffdb407dabdf7d4bebd` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-timeout.json` | `894f6bb358d94d4bfa6bb89c65e7c9dab936b465aee269be44690004ca701c94` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-unknown.json` | `bc5b8c3342b398faec71e39635663aea42319890f2bcc510f5b80f0d18564df9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-final/codex-plugin-untrusted.json` | `f5c8fce9941e0670f9c34ca62eee0eb03facdc3780698a87d0213d1dfb4eede3` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-initial.log` | `a12d8a9c76058c38334c841873faad68ac4b57dd168432d7fae30e53e00b1ad7` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex-pre-version.log` | `fead83a133db4d87768c6dbcd9b8f98600d3389855718c83359f5fa554a740ec` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-codex.log` | `b02261af3b9feafcd42d2480ff26c8b4d699a1f36a2345a5acf1f358d7323d54` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-approved.json` | `bc41a7820d12632c319fcfff3f1b2976a3e1de79c9bf3f6ea8001d5b276266d0` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-disabled.json` | `fad01a8c11f7b9297051bd0c5da054706f420f333a86e979c7f870560f8264b9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-error.json` | `47d0594221f1eb69245c99fffca8161eccdfe145a0d47808e6b04139093da2ed` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-malformed.json` | `c8ba0812eea51c55ae89cdff3a69c106f5feeb259ab39008273185ba90b651ce` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-pending.json` | `4e41300c2964cd1ea19cea2643bd72e300b9d51cecabae2334bf389b3c9431b1` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-planning.json` | `0187a5d47ce09c6bd20a9cc8a1e463f1de0ddc84cc3fecdeed96fd8ba2c2bc73` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-stale.json` | `0bbc4f15ff9400ee446850a7e45850f5adb6f64850e71f47d30f15ebb303a997` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-timeout.json` | `cfd2b4417425e5d46325b192487ed1af70e3673c2bed06d8ea2893addb0747b9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/claude-sync-unknown.json` | `66215cf6c229be75aa1ea62057b2919d86ffa8bb46e22af353e6ca5d21ade7ce` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-approved.json` | `649d998eef6ca67bde8f3efc33f90e92112ab2792db358bbbc09b86878d562fa` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-changed-after-trust.json` | `3f3ef18a684e2169ba8a98b13f1ac3b1c7a6fe76dc9ba166f80c46c10e377569` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-changed-before-trust.json` | `23b656b734dbfe54518e840b173de8cc03940319174805895e8a79642a50e5bf` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-disabled.json` | `92bc8bf80593d776c3350202681bfe6720fb7094dfbb10884dc5ff98e6e07e86` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-error.json` | `4b10f3940d4c33be0ce70bef6b0f7b7d58efea9c3c29ec99fac05599485b41a6` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-malformed.json` | `fc9546f7cd4928e991399b1b4ec02070de1b20cc8f52a3c4007485089d07e1d3` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-pending.json` | `f7fd16c2124b9f871867fea45ac68e84ee8a82e557e493eed9725d4d05bd9c43` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-planning.json` | `ca1cbb8b2edcb455bb38e33114c6063b8860924b1d0240e8b4f4f82e2a67d0b2` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-stale.json` | `27b38c996fbac54e0c97323eb0001e051c08699436177f8a0c81574b36b6654e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-timeout.json` | `f30f7fc849049c1f5019e8472c9c551d8c28c7d14d4697bf5c9c0003cf8382ff` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-unknown.json` | `b84a490f17e311a44b3e837a880a92374571212d2391e9d06007e4ba394fbfbf` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native-initial/codex-plugin-untrusted.json` | `a36c07f6805bbde58fbeaf29a6c3ac4222d6d724168d666566ba7dbaa91ff490` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-approved.json` | `67931fffa6b5ffc3ffc772abb11a5f747694cf56199f79524a151338739988fc` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-disabled.json` | `e9f2321eaf82acd55543be4efb200e9ec68485a544f9979d69de1f440107ad8c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-error-continue.json` | `13be5d153e4db07fd986c78e7fed3a6210711b1b878159386ed2444e97128578` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-error.json` | `5e99d9bd3bb653250a6291df2174a79b3d16c9bb82527bd69a5cec15fb409802` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-malformed.json` | `552203ad6d636a1d35ef281b2257afecada5b54af4f5d12568735986987927f5` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-pending.json` | `c69cc63068c768d8b71182c24f2a7eb106e09ec45263f3bcfd2109a4c4d4c31b` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-planning.json` | `1e72b83f640376587fb7b100cce0d4544f265f7b3e8421655886005c6b9d438e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-stale.json` | `67ff9435f7c63136d1c610668ae4a20f89c2bf62b0693669b2a839088bc0f3dc` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-timeout.json` | `ae2e9a06b4f4b8636078f689ac28c0daf56d24f707b1500bf9b0c590fd9eb75e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/claude-sync-unknown.json` | `bb52f8185088e75e29c6c7dcd20d4427ff516033a8ec0674c2d9ab08e38a7d71` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-approved.json` | `5fb83707217b7bff85f3d90c913d88aed5912be2f36b3591b3c5608e16cf89d8` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-changed-after-trust.json` | `8cc06ef780679452f9db09ba446c4c687059c8bcd4f0a74bf7f20181f86d1c94` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-changed-before-trust.json` | `3cdd87e8112ec9b231fea9400ac49f6407c3eb4ba8383b2b37874052f20f55b5` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-disabled.json` | `43a6b033ba4c9fd1068691200d22f6433bee2aa83123973a4ca1bd6957b8a151` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-error-continue.json` | `f09fa5f709bb37173e8254ce0bb6358306763568fd0022a56705a1cc79706b2f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-error.json` | `60cddd55acd4bfbc17bb9080c0bd657c9b0a4bfd81408a044bf310618058747f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-malformed.json` | `780004466c7bc97690c099a00b5260bff1e829710b1a4cf22e42fb4efad30995` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-pending.json` | `d81dcec36f2154d94d9c3e03232d664b2ed418d6f12aef6c004e30c131bf025b` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-planning.json` | `5731aaf91630ee934f3d5b582790e5fdfcdc759a2599ffbe864f3c54e6bcb44c` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-stale.json` | `887c9b28170f2b4e4524e202ead405ef8c63de1c43714f181e4d0e4b09ce1576` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-timeout.json` | `0379bec5e480db5b302b5861a38a90774138c7e272d8bd5ae8d61f10f4e1d881` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-unknown.json` | `dd33616a9af9a206f077d2652c9c6f4d18c27f86b9d5e706d0480c6cb0286e1a` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/native/codex-plugin-untrusted.json` | `4184bbdaa25b5d7f39f7af843253f77242e7414887717701239ef2fc34165bca` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/offline-red-corpus.py.txt` | `234128197aa0c79cabda3666ef147ee9faceb949ff33bba87aa4fbaa1dfb1974` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/offline-red.log` | `33e3f0afe959c6bb918d92427c2d70c3b76dbd924b88d952b19cc61d13703f48` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/phase-readiness.json` | `551f959a985ef43cdb4afd5d393cb80d3d2a19d48f904f8425ea7300f6e4124f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/reach-check.log` | `acf2e57aa2d2cb9e6a1e11b2923119a45b731e5074fc39df8e27652547031f7e` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/reach-missing.log` | `4fcd2adb0607a1b043e4a297a552d3ff506f1cd07ac611bdd59b6b63f050a23b` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/reach-output-initial.log` | `c003059fe497742c9705f7e4e6ba9ede5d3ecb014290f0ab636f16aa9b955828` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/reach-start.json` | `0318b2469c940d7bd650953af0676b59379f0b2a9e7377c6672d66437ecded53` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/review-input/product.patch` | `d1a5d1b3473ba3245195b79c84ddd01f6f52f6a39749386de0dae305ee542f7f` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/staged-check.log` | `3abe0a45ac67a53fff0b49ea8b8da22f07f01594379e5e86ba63630da74b6be9` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/verification.md` | `eb4d4249a0bda33146a70b4590e63ba7163a57de210fc7abcaf7964cf3adc0fd` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/version-bump.log` | `d5e508775edb088d9cacc8cf15ea3b72bb98122a4e999cf1dc36d4054513ebb8` |
| `.planning/milestones/automatic-workflow-routing/evidence/phase-3/version-status.log` | `ca011eb7f661677e3590e66ff1f7eaf0698148b500ff722805aee8000ae47e44` |
| `.planning/milestones/automatic-workflow-routing/notes/automatic-workflow-routing-plan.md` | `9b5964795781cb9f9189144e5b366026ede76e5f34a39bf44ea1853f33989488` |
| `.planning/milestones/automatic-workflow-routing/notes/phase-3-spec.md` | `288a51b2b5f7571d4f9cbc16c1d903857a7c24ab7c80bde1e632c709a6ca9855` |
| `.planning/milestones/automatic-workflow-routing/notes/auto-intake.md` | `047f631ce83f22dd6a6ce0d39ef175120000e608ceeac44fb1d930a080b9cad8` |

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
