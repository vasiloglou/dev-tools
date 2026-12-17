# Phase 1 owner gate · Preview the six milestones

2026-12-15 · Owner ruling in Codex, following the [plan ruling](../001-plan.md).

> ok I approve D1–D4, the fixture-first approach and estimates. skip the optional spec review, commit the ruling and proceed with phase 1 implementation and local commits

The owner adopted [§7 D1–D4](phase-1-spec.md#7-decisions), the §8 focused verification scope and slow cadence, and the §10 estimates. The approval instrument consists of the [fixture stories](phase-1-corpus/README.md), their manifest and the [separate answers](phase-1-answers/README.md). The optional spec review was omitted. The later independent diff review and refactoring review remain required.

The owner saw spec SHA-256 `e28b4e7c7b882624731bd4d5c7ed328476b1a6ce79a853daab7662736f07e58e`. The only edits to that draft are the dated status in §1 and the four ruling cells in §7. All fixture and answer bytes are unchanged. The original bound spec at 7552fda1 includes those owner marks.

The owner authorized phase 1 implementation and local commits. The original ruling selected manual Codex capture in the linked checkout. The amendment below supersedes only that choice. Commit the failing harness before product code. Retain both G1 results and elapsed time against the 90-minute checkpoint. Run focused CI on beast-3. This ruling grants no delegation, paid reviewer launch, push, publication or merge.

## Capture amendment

2026-12-15 · Owner ruling in Codex

> ok authorize the measured Codex controller within the proposed limits and proceed with phase 1 implementation and local commits

The manual prompt had no matching measured entry in the linked worktree. The owner amended D4 for phase 1 only. The earlier [spec](phase-1-spec.md) digest at 7552fda1 was `bf8d1c5400d413dd71b47743e7c4755fa282d0f97e1c84f4c0cfe4206a066abb`. Only D4 and the corresponding capture instructions in §11 changed. Preserve the estimates, verification, examples and other rulings.

Use the released dvtm controller with Codex CLI 0.177.4, gpt-6.2-astra and the existing ChatGPT account in the approved worktree on `codex/parallel-milestones`. Allow one no-edit qualification and up to five phase 1 coding turns, each bounded to 900 seconds. Retain private usage records outside Git. No reviewer launches, client settings changes or push. A refused attempt counts against the limit. Require confirmed measurement before crediting any work.

## Pinned executable amendment

2026-12-15 · Owner ruling after the global CLI changed during the first coding turn

> ok authorize the private pinned 0.177.4 installation and one additional qualification, keep the four remaining coding turns and proceed with phase 1 implementation and local commits

Keep the first qualification and measured test-writing turn in the original ledger. A preflight rejected 0.178.0 before launch. Use a separate private installation of 0.177.4 and a new route ledger capped at five launches. This authorizes one no-edit qualification and four remaining coding turns, seven launches in total across the two ledgers. Preserve the 900-second limit, model, account, checkout, review restrictions, spec and fixtures.

## Controller extension

2026-12-15 · Owner ruling after two configuration refusals

> Allow up to four additional launches including up to two qualifications, stop when the implementation checks are satisfied.

The original two launches and the five reservations on the pinned route remain charged. Two of those five were refused before turn entry when the effective configuration fingerprint differed. The digest alone does not identify the changed setting. Retain both ledgers. Authorize a further ledger capped at four attempts, including at most two no-edit qualifications, for native evidence integration and verification repairs only. Preserve the private pinned 0.177.4 executable, model, account, checkout, 900-second maximum and zero reviewer launches. Stop as soon as the implementation checks are satisfied. The spec, examples and estimates are unchanged.

## Phase 1 review repairs

2026-12-16 · Owner ruling after the last reservation was refused before editing

> ok authorize up to four additional launches including up to two qualifications, fix F1–F3, run the regression tests on beast-3 and commit the fixes locally

Keep all eleven previous reservations charged. A separate ledger permits at most four additional launches, including at most two qualifications, for [phase-1-r4 F1–F3](reviews/phase-1-r4/FINDINGS.md). Retain the pinned 0.177.4 CLI, model, private capture, 900-second limit and zero review launches. Stop when the repairs and their verification are complete. Preserve the approved fixtures. No push or publication.

Owner approved the spec and estimates on these bytes.

## Bound inputs (SHA-256)

    90c7db935b365558ba15f147d73f696660a46c49bd14641bbb7234432bbd5973  parallel-milestones-plan.md
    a1ef41cf03d2a5e2efe722cf9601878861301ebcaf43a8e4e8643398535cc70e  phase-1-spec.md
    b2caa55906a59ac87e52529dea7d5725d645271fd26f4e882bc347c55003bb6b  phase-1-corpus/README.md
    2d617d164b1da0000db9fdb97cd23e45ad7545c92ac9fd54b6910757bceccbe5  phase-1-corpus/derivation-backends.json
    cdcadd0c5480a15e47d311a9d05f11e3c47bb71a06be1e17981659228bd62bab  phase-1-answers/README.md
    cf2adb611a92ab6f99e28592ef11278866ebdc81d3f2b8048aeed6b0928ad9ae  phase-1-answers/drafts.txt
    e7551801d0f65b684c212d567a0d9080bddacbc0ab3d914371472b750b886418  phase-1-answers/early.txt
