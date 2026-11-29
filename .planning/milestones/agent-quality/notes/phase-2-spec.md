# Phase 2 spec — repairs and rewrites from history

## Gate and provenance

Delegated approval (auto=true), 2026-11-29. The receipt binds this spec and the additional phase 2 corpus. Base c2f6fc2. Record 002 discharges the attribution prerequisite. Its post-commit check exited 0. Record 001 and plan sections 0, 2, 4, 5, 6, 7, 9 and 10 bind this phase. The independent instrument remains the read-only Claude subscription review with one initial diff opinion and at most one follow-up for a blocking repair. No optional spec reviews or provider trials.

## Obligations and selection

| Source | Deliverable and falsifiable evidence |
|---|---|
| C3, P2.1 | Two independently authored files lose three and five lines. Charge exactly three to repair and five to rewrite. |
| P2.2, D7, K4, K5 | An optional repeatable Repairs trailer or conventional fix type marks one repair commit. Count distinct finding ids separately. Add-only repair charges zero victims. Exercise stamp, pending and committed check, and report. No ledger reads. |
| P2.2b/c, D8 | Removed text lines belong to exactly one category. Compare the complete sorted coder names for self/other rewrites, including a joint author. |
| P2.3, D9, K1 | Pin all row keys and the numerator, denominator and rate. Zero denominator gives JSON null. Include the unknown standing-line count. |
| P2.4/5/6, Q1 | Addition-only, pure rename, edit after rename, a bounded commit and a bounded ISO date each have a fixture. Pure rename contributes zero churn. |
| Q8, r2 F10 | A clean merge adds no integration event. A merge with a resolution uses its first parent for old line ownership on paths that differ from Git's reconstructed merge, and the merge commit as actor. Count a replacement once per resolved path in that integration event. Test parents with different coders. A historical integration can move lines already counted on the merged branch. The report measures commit events. |
| C8, C9 and sections 5/9 | Report mode in the skill and site, both review instructions stamp fixes, both plugins rebuilt and bumped. Run attribution tests, all tests, build check, strict index and changed-file check. Run the built report with --since d878631 --json and retain output in the record. CI runs before a push. |

## Interface and reuse

Searches for “repaired lines” and “credit commit” found coders.attribution, review.rounds and components.index. Reuse the attribution tool's trailer reader, coder grouping, Git paths, counted exclusions, merge reconstruction, component map and standing-line reader. Add history-delta accounting in the same file. Git returns changed names with NUL framing. Read numeric zero-context hunk ranges for regular text blobs and visit old blame intervals to assign removed lines. Keep the two workflows' existing review processes.

`stamp --repairs ROUND/FN` prints one Repairs trailer independently of author stamping and may repeat. Round identifiers are an ASCII alphanumeric name with hyphen/underscore/dot separators. F is uppercase and N a positive decimal integer. A malformed finding id on a counted commit is a refusal in check. Historical report rejects malformed finding references with exit 2. The fix subject grammar begins with conventional type fix, optional scope and/or breaking-change marker, then colon and space.

`report [--since COMMIT|ISO-DATE] [--by coder|component] [--json]` returns the bound, grouping, unknown standing lines, distinct repair-commit and finding-reference totals and rows. A commit bound excludes that commit and its ancestors. A date includes commit timestamps at or after midnight UTC. Standing lines always describe HEAD and the component map uses the current index. A component request needs the index. Rows identify group and inferred status, lines written and standing, repaired lines, repairs charged, repairs made, lines repaired by the actor, findings named, self rewrites and other rewrites, and repair_share (repaired lines divided by all removed lines). Rates express a proportion. Repair commits count once per affected group regardless of files or references. Only regular counted text files contribute lines; paths crossing the exclusion boundary enter or leave the counted population. Parsing errors exit 2.

## Design rules and boundary

S0.1 reuses coder_of including unknown and inferred. S0.2 binds each rate to its counts and pins row keys. S0.3 uses Git trailers, byte-framed change metadata, structured row construction then rendering. S0.4 uses disposable Git fixtures. S0.5 writes only finding identifiers in the new trailer. S0.6/S0.7 start no paid models or trials. S0.8 uses the standard library in the existing standalone script. S0.9 preserves phase 1 outputs for its existing inputs. Repairs and rewrites describe Git history and declared commit intent. Reuse of an old statement of authorship carries forward record 002's boundary.

**A script change comes with a test** — the history and grammar tests run the standalone tool. **The plugins are rebuilt, and released under a new version** — bump and build check. **A wording change says what prompted it** — P2.2 needs repair provenance at both review sites. **Shared skills stay general** — Git trailers and measured line changes work in any project. **Both agents read the same file** — check source and plugin commands from both layouts. **Captures on the site are real output** — capture a two-file fixture. **The page that describes it is updated too** — update docs/coders.html and the README row.

The gate uses a corpus for the trailer and counting contracts and prose for the UI. The first-parent choice settles Q8; the alternative of charging both parents could double-count a resolution. Q1 remains uncharged for an addition-only repair. Estimated size 190–260 implementation lines and 90–160 test lines. Rounds, version polling, paid models and trials belong to later phases.

## Implementation findings, 2026-11-29

The approval digest remains the spec at 19f73a7. Per-file comparison uses the actual old and new blobs after Git supplies historical text/binary decisions, so a path crossing the excluded population or a binary transition is accounted as entry or removal. The report and who share blame interval parsing and the same coder history. The independent phase-2-r1 review found three discrepancies. The delegated clarification counts distinct ids in the selected history and validates every in-range Repairs value, even when its file contributes no lines. The fix type remains lowercase with one literal space after the colon. Four red regression cases became green at 686c7e4.
