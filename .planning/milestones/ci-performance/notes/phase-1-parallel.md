# Phase 1 amendment · 2026-12-15

The owner approved parallel pull request checks, faster component checks and a local commit under the existing auto delegation. Keep the full matrix unchanged. No new review, publication or full suite.

## PR workflow

The [previous job](https://github.com/vasiloglou/dev-tools/actions/runs/49696004630/job/153081295639) ran parity for 105 seconds followed by 148 seconds of commit checks. Both jobs now start independently with the same checkout, PR validation, pinned judge and read permissions. The original Phase checks status requires both jobs to succeed, including on manual dispatch. Queueing, extra setup and the final status affect the potential saving. No hosted improvement is claimed.

## Component checks

The source profile attributed most search time to repeated Git ancestry checks. Reuse one bounded history walk per revision. Keep the original merge-base comparison for unresolved heads when the walk reaches its limit. Continue judging each receipt, its ontology and all decisions on both sides. No shared verdict or persistent history cache.

On beast-3 three alternating pairs of the search check on the same parent and revision at `90d4eccd` took 3.823, 3.212 and 3.152 seconds before and 1.270, 1.211 and 1.121 seconds after. Median elapsed time fell 62%. Search facts matched byte for byte. The independent index check stays in place. This change ships in both generated plugins at local version 0.2.46.

## Evidence

The pre-change regressions exposed the missing combined gate and four Git lookups in one revision. Afterward 55 wiring, history and search cases and 21 caller refusal cases exited 0. Workflow comparison found every original check and the unchanged push matrix. Live CI parity and the release behavior check matched all 56 pairs and 20 routes against the pinned observations after accounting for input hashes and the plugin version in command output. All 196 paths remained covered with no skips. The strict index, export comparison, search rule examples and all 14 cumulative obligations exited 0.

The search reused the existing Git reader and receipt validation. The suggested hand-off helpers find a base ref and ignored files. Neither determines ancestry for all receipts. Keep the installed parity check independent from the commit audit's workflow inspection so a standalone release still checks its pinned workflow.
