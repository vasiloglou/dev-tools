# Phase 3 CRLF approval repair

The controller confirmed active phase-03 Codex capture before the regression was added. The installed capture check exited 0 during the turn. The controller owns completed-turn capture. See [capture.log](capture.log) and [environment.log](environment.log) for the active check and pinned Python 3.12.13 and GND 0.7.1 environment.

## Review finding and reproduction

The CRLF denial is a blocking defect in the delegated milestone spec gate. The regression installs the normal guard in a disposable Git repository, commits a CRLF spec and a CRLF `auto-intake.md`, and submits a supported implementation write through each callback adapter. The ruling uses the committed spec's raw SHA-256, followed by a separate notes paragraph. The fixture asserts the exact spec and ruling blob bytes and confirms Git presents the ruling as an added CRLF line.

The pre-repair parser matched the delegated heading and ruling regex. The `\n\n` paragraph split missed the CRLF separator, so the extracted line kept its trailing carriage return. Git's diff line splitting removed the carriage return, so the added-line match failed. The parser trace records both stages and the distinct raw and normalized spec digests. [Parser trace](parser-stages.log)

The same regression command exited 1 before the repair with two false denials and 12 green controls. It exited 0 after the repair with all 14 cases green. The controls exercise a digest computed from normalized bytes, worktree-only line-ending changes to each authority file, duplicate headings, a ruling carried from an earlier commit, and approval text in the second paragraph. [Command](regression.command) · [Red](red.log) · [Green](green.log)

## Repair and refactoring review

The existing `routing.prompt` component owns the gate. The repair normalizes CRLF in decoded ruling text after the exact blob comparisons and reads the first line of the section body. The spec hash still uses raw bytes and approval still requires the matching added line in the current Git diff. The component search and existing adaptation decision cover this parser. [Component search](component-search.log)

**None needed.** The existing gate keeps Git byte binding, heading selection, ruling grammar, and revision binding together. Parsing now reads only the line the gate uses. Extracting another parser would add an interface around that single read, and the shared gate already serves both adapters. The public setup and authority contract described in the existing adopter guidance still applies.

## Verification

Each gate below retains its command, output, and exit in this directory. The staged and reachability gates used a private index and object directory based on `f961db0c`, with the actual object store as a read-only alternate. The staged tree includes the phase 3 product, tests, receipts and existing evidence. The real index stayed clean.

| Gate | Result |
| --- | --- |
| Focused phase 1 through 3 suites | Exited 0 with 409 tests. The paired commit-range cases returned exits 1 and 0 for each of plugin and sync delivery with local hooks disabled and identical implementation blobs. [Focused run](focused.log) |
| Generated plugins and version | Build check exited 0. The bump rebuilt both plugins at 0.1.92. Version status exited 1 with its release-ready result. [Build](build-check.log) · [Bump](version-bump.log) · [Status](version-status.log) · [Hashes](post-repair.sha256) |
| Component index | Generated index check and strict comparison against `f961db0c` exited 0. [Strict comparison](index-changed.log) |
| Staged checks | Exited 0 for the private staged tree. [Staged check](staged-check.log) · [Tree](staged-tree.sha) |
| Reachability | The first check exited 1 because the repaired runtime inputs changed nine obligation IDs. Each old ID matched one current obligation by scope, root, relationship, subject and base span. The existing replay scenarios were rebound, and the rerun exited 0 with one cumulative and eight phase-local obligations covered. [Initial check](reach-before-rebind.log) · [ID mapping](reach-rebindings.json) · [Final check](reach-check.log) · [Report](reach-report.json) |
| Frozen review packet and spec | The first checksum check exited 0. The final check exited 1 after a concurrent update to `FINDINGS.md` outside this repair. Every other checksum matched, including `review.md` and the spec. The ledger captured in the staged snapshot matches its entry checksum and is retained here. [Final checksum verification](frozen-check.log) · [Entry ledger](findings-at-entry.md) |

## Native evidence

The original 13 verified Codex native cases are bound to the pre-repair companion and version 0.1.91. The supervisor's host recheck separately verified all 13 cases. An offline reconstruction matched all 13 recorded hook definitions to the rebuilt 0.1.92 delivery and checked each recorded target digest against its expectation. The CRLF-specific cases were verified through the offline callbacks above. [Original binding](../native-codex-binding.json) · [Supervisor results](codex-native.log) · [Repaired binding](codex-native-binding.log)

Claude Code native `PreToolUse` behavior remains unverified at the provider quota boundary recorded in the frozen review. Both Claude and Codex callback adapters were exercised offline. The original Gemini review remains the independent review of the pre-repair bytes. [Frozen review](../../../notes/reviews/phase-3-r1/review.md)
