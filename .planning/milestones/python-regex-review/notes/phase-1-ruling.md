# Phase 1 owner ruling

**2026-12-16 · America/New_York · Manual approval** on `codex/python-regex-review`, following the [plan ruling](../001-plan.md) at ccca4021.

> I approve the phase 1 spec and all six decisions. Record the ruling, commit locally and start phase 1 implementation.

The owner approved the [spec](phase-1-spec.md), D1–D6, the estimates and verification selection. The approval instrument is the [fixture corpus](phase-1-corpus/README.md), [policy](phase-1-corpus/policy.json) and [separate answer key](phase-1-corpus/expected.md) bound in §11. No spec review, delegation or hook exception. The first checkpoint is the linked-worktree inventory test at the first focused run or 60 minutes of implementation, whichever comes first.

The [presented draft](../evidence/phase-1/presented-spec.txt) has SHA-256 `7f58ce1494f30c65cfd686c31d2b4cb280ed82611d7016ef40d1cac7d340dc8e`. The dated owner marks and the relocated planning evidence link are the only updates. All acceptance stories, commands and estimates remain unchanged.

## Reachability evidence

The [planning start](../evidence/phase-1/planning-reach-start.json) and its original Git ref preserve the pre-approval baseline. This filesystem treats the approved command’s lowercase filename and the native checkpoint’s uppercase filename as the same path. Retain the native start under `notes/phase-1-REACH-START.json` in the implementation checkout. For the approved REACH command, restore the planning bytes at the original lowercase path with the matching original ref in an isolated verification copy of the same candidate. Keep the native start and ref intact for native attestation.

## Execution

The owner authorized a separate local Codex CLI implementation session in this checkout with the existing usage hooks. Require fresh measured entry and observed completion. Record the first demonstration separately from later verification. No release, push, or further review is requested.

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"python-regex-review","phase":"phase-1","scope":"spec","plan_sha256":"dd60fba2d8e5b424ed2225534138624d6eba8397091037b303bf04c6ec35b7c4","spec_sha256":"25c49515d245e6ff5ad41c6a6676781ad1d8e0146c83c7ee9573d1497b016b36","decision":"owner approved","delegation_sha256":null,"hook_exception":null}

## Delivery amendment · 2026-12-16

Delegated approval (auto=true) under the [milestone intake](auto-intake.md). The approved receipt at a3e35e04 omitted the mirrored example from its paths. Extend O5 to include it and two independently falsifiable checks, GOVERNED and CATALOG. The changed project files and protected baseline provide their inputs. The prior owner's decisions, budget, corpus and compatibility choices stand. Use the configured Claude Code diff review within the authorized limits. No extra spec or plan review.

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"python-regex-review","phase":"phase-1","plan_sha256":"dd60fba2d8e5b424ed2225534138624d6eba8397091037b303bf04c6ec35b7c4","spec_sha256":"adb90d062fa0de6799cf868ba3edb5a25476676f6ed8a59dbc95254d66200d38","scope":"spec","decision":"delegated (auto=true) approved","delegation_sha256":"a4c07d770d455ea931f349b5b38a6b8d44014631d4c40268f65e16830e8887a5","hook_exception":null}

## Status entry · 2026-12-16

The [quota status](auto-intake.md#phase-1-status--2026-12-16) changes the digest of the delegation note. Retain the delegated approval (auto=true) of the identical spec and original six decisions. This updates the note binding only. It confers no new review authority or waiver. Keep the prior receipt and its measured results in history.

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"python-regex-review","phase":"phase-1","plan_sha256":"dd60fba2d8e5b424ed2225534138624d6eba8397091037b303bf04c6ec35b7c4","spec_sha256":"adb90d062fa0de6799cf868ba3edb5a25476676f6ed8a59dbc95254d66200d38","scope":"spec","decision":"delegated (auto=true) approved","delegation_sha256":"fa65c44a44619966ca4c3a5c6e5cf16e5506b432718739cd9954e10c9bae1b1f","hook_exception":null}

## Gemini review authority · 2026-12-16

Delegated approval (auto=true) continues for the identical spec and decisions. Rebind the review authority to Gemini via agy without changing the verification requirements.

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"python-regex-review","phase":"phase-1","plan_sha256":"dd60fba2d8e5b424ed2225534138624d6eba8397091037b303bf04c6ec35b7c4","spec_sha256":"adb90d062fa0de6799cf868ba3edb5a25476676f6ed8a59dbc95254d66200d38","scope":"spec","decision":"delegated (auto=true) approved","delegation_sha256":"128c5f89d4016041e7199d90cd435fcabc0726e104031e9f0b1fd72728e09fa5","hook_exception":null}

## Explicit uncertainty · 2026-12-16

The owner approved the [redesign](phase-1-uncertainty.md) committed at 3480e740 and requested implementation with auto=true. This amends reader precision and the affected fixture expectations in §12. Resume independent Gemini review after verification. Keep local commits, tests on beast-3, the existing two usage observers and the same review restrictions. No external review was dispatched during the pause.

dvt-decision {"project":"e8a08fc66fcb11b91cdd3c46d2256863f9997e4a","planning_dir":".planning","milestone":"python-regex-review","phase":"phase-1","plan_sha256":"dd60fba2d8e5b424ed2225534138624d6eba8397091037b303bf04c6ec35b7c4","spec_sha256":"a675b6ff4d3c36c7d7ba96fd4c1eede0b03d51ed911b05167905a72762969014","scope":"spec","decision":"owner approved","delegation_sha256":null,"hook_exception":null}
