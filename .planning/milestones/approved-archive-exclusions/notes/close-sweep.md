# Close decisions for approved archive exclusions

The close review at 32202309 returned APPROVE. These decisions answer its
five findings and the [prior questions](../evidence/close/verification.json).
The owner delegated these decisions for #238. They do not start another
milestone or authorize publishing.

## Evidence boundary

1. **F1.** The approval history is append-only. The plan recorded
   `9d99e02bca1919c9690bc832f76e077f3bb702a3c92d70fe9c23eda71131ffd3`
   at b3d9e288. [The extended intake](auto-intake.md) at 2718df4a has SHA-256
   `67e09c3c192eab353e434597c57f22b071ddc8925a6dcce6a9bd8c592d9ee2c3`.
   It records the procedural exception and owner approval of
   `bc51ae8d089a2a79e13224cd9eee739fdab533d1f87a82cade5a25945d36b10a`
   in both clones. Retain both records at their original revisions.
2. **F2.** The staged evidence tree in the verification file is the tree
   of 2718df4a. Its range covers through 5e809ce5. An additional replay
   on beast-3 ran `uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD`
   through 32202309 and exited 0 for nine commits. The record can bind
   only earlier results. Verify the final tree and range after committing
   the close and report those exits separately.
3. **F3.** O4 holds on 34e4d29a. The dev-tools owner retains integration
   of [#251](https://github.com/vasiloglou/dev-tools/pull/251) before a PR
   for [#238](https://github.com/vasiloglou/dev-tools/issues/238). Keep
   main's path pins for both plugin folders and its content pin for the
   CI runner. Reconcile the generated files, version and site. Obtain
   approval for the resulting scope and regenerate the search proof.
   Repeat build, parity, index, focused tests, staged and range checks.
   Review the integrated bytes separately.
4. **F4.** The owner allowed local procedural completion with driver
   usage unavailable. Native setup reported BAD_APPROVAL. No native phase
   receipt, attest-close, native close or token coverage is claimed.
5. **F5.** The two phase findings below have separate dispositions and
   targets within #238. The current behavior is an accepted limit.
   Further work is deferred and requires its own selection.

## Question sweep

| Source | Disposition | Evidence or owner and target |
|---|---|---|
| 001, eligible paths | Resolved | O1 and O2 in 002. Only a content-pinned real directory strictly below a named milestone qualifies for this exception. Link validation, approval, inventory and disjoint source roots remain mandatory. |
| 001, retargeting | Resolved | O3 in 002. The index first rejects a mismatched link blob. A staged change to the raw target digest invalidates the proof. |
| 002, source estimate | Resolved | In cece7182..5e809ce5 the index, scope and reach evidence contributed 51 of 78 source additions. The other 27 fit the estimate. Account for these generated records separately in later estimates. No additional phase. |
| 002, renamed planning folder and phase-1-r1 F1 | Accepted residual | The literal root .planning link is the only exception, even with planning_dir set elsewhere. The dev-tools owner retains any change to that rule for #238, phase-1-r1 F1, before extending support to renamed links. |
| 002, guide and phase-1-r1 F4 | Deferred | The dev-tools owner retains #238, phase-1-r1 F4, for the #251 integration review before a PR. Clarify the root and ancestor restrictions in skills/components/references/build.md and renew its parity pins. The site already states the limits. |
