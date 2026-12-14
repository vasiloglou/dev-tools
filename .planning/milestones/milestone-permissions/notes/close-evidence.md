# Close evidence for milestone permissions

At 9206455eeb95aeb4e50d6634a603caf0f455a917. The owner approved the original plan. The delegated workflow used dvtm 0.2.14. The two generated packages in this branch are local changes. The working client was left alone. No publication follows.

## Verification

The coordinator checked each record against its creation commit and recomputed every path digest at that commit. The last column counts matched evidence entries.

```text
001-plan.md ab3a259ab5d5 7 matched
002-phase-1.md e3b53e11660c 46 matched
003-phase-2.md afdf96466811 63 matched
004-phase-3.md b12c23bb0813 67 matched
005-phase-4.md 06d1ace34c27 69 matched
006-phase-5.md 9206455eeb95 65 matched
```

## Close gates

- `"$X" "$S/components/scripts/components_index.py" changed --base origin/main --strict` exited 0. changed against origin/main (f1b498d): 283 file(s) differ; 0 to fix, 0 warning(s), 0 to reread
- `"$X" "$S/coders/scripts/coders_tool.py" check --base origin/main` exited 0. check: 28 commit(s) checked after origin/main, 0 refused
- `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict` exited 0.
- `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_milestone_permissions_journey.py -q` exited 0. 78 passed in 176.66s (0:02:56)
- `uv run --no-project --python 3.11 python devtools/build_plugins.py --check` exited 0.
- `bash devtools/ci_local.sh parity` exited 0. plugin parity: 8 solo, 12 dual, 184 paths, 50 executable pairs, 0 skipped, sha256=72b34960b23ce4b929c94f7cac6cfd8f435ad27e30f001fbb43cf7eec74d87c0
- `uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"` exited 0.

## Independent review history

The status helper rechecks named files against the current checkout. An earlier review does not cover later edits. The failed Claude attempt has no opinion. The owner moved remaining reviews to Gemini 4 Neon High.

- phase-1-r1 exited 1. phase review by claude (claude-fable-5-2), done, 4 finding(s) in the ledger
- phase-2-r1 exited 1. phase review by claude (claude-fable-5-2), done, 7 finding(s) in the ledger
- phase-2-r2 exited 1. phase review by claude (claude-fable-5-2), done, 5 finding(s) in the ledger
- phase-3-r1 exited 1. phase review by claude (claude-fable-5-2), failed, 0 finding(s) in the ledger
- phase-3-r2 exited 1. phase review by agy (gemini-4-neon-high), done, 4 finding(s) in the ledger
- phase-3-r3 exited 0. phase review by agy (gemini-4-neon-high), done, 1 finding(s) in the ledger
- phase-4-r1 exited 0. phase review by agy (gemini-4-neon-high), done, 6 finding(s) in the ledger
- phase-4-r2 exited 1. phase review by agy (gemini-4-neon-high), done, 0 finding(s) in the ledger
- phase-5-r1 exited 0. phase review by agy (gemini-4-neon-high), done, 3 finding(s) in the ledger
- phase-5-r2 exited 1. phase review by agy (gemini-4-neon-high), done, 3 finding(s) in the ledger
- plan-r1 exited 1. plan review by claude (claude-fable-5-2), done, 9 finding(s) in the ledger

## Records

The following excerpts reproduce the bodies after the front matter. Each SHA-256 covers the complete record including gate outputs and evidence digests.

### 001-plan.md

f6ec5408b486914f6d5cbd5de32fb6bdd84b0eb6aac705c95a64f81c99afaf83

# Claim

The owner approved the revised five-phase [milestone plan](notes/milestone-permissions-plan.md) for [issue #144](https://github.com/vasiloglou/dev-tools/issues/144) on December 13, 2026. This record supersedes the pending status in the approved plan without changing its bytes.

## Gate output (verbatim)

    approved

The owner replied in this conversation on December 13, 2026 to the question “Do you approve the revised milestone plan?” The ruling is personal and limited to the plan. Manual owner gates remain in effect.

## Independent plan review

The released dvtm 0.2.14 review helper ran one independent Claude Code review with claude-fable-5-2 at high effort. The [review](notes/reviews/plan-r1/review.md) requested changes on SHA-256 `d2350ce85bb4f5337afe60f06dadcdadd42be35690bcbcd37184391fdcbb3a26`. The [reverse patch](notes/reviews/plan-r1/plan-to-reviewed.patch) reconstructs that draft from the approved plan. The owner approved the revision without a second review. One reviewer is one reviewer.

The [findings ledger](notes/reviews/plan-r1/FINDINGS.md) retains all nine findings as open pending commit evidence. The owner accepted the design responses below. Verification remains with the named phases.

| Finding | Class | Response in the approved plan |
|---|---|---|
| F1 | Hardening | Test already enrolled worktrees and refs separately from additions in phases 2 and 5. |
| F2 | Blocking | Phase 2 verifies signed terms against an independent trust source. |
| F3 | Blocking | Phases 2 and 4 separate signed ceilings from mutable usage and detect single-store rollback. Joint restoration lies outside the guarantee. |
| F4 | Blocking | Phase 4 must qualify a route that enforces both limits. Keep automatic reviewer reuse blocked without that evidence. |
| F5 | Blocking | Phase 5 distinguishes offline workflow evidence from live client behavior. Real implementation turns still require measurement. |
| F6 | Hardening | Phases 2 and 5 preserve restrictive choices privately and exercise loss of local evidence. |
| F7 | Hardening | Phases 1 and 5 compare complete alternatives and group dependent differences. |
| F8 | Completeness | Phase 5 adds six dual-installation configurations to the isolated cases. |
| F9 | Completeness | The plan maps acceptance case 2 explicitly and links the separate phase 1 draft. |

## Boundary

This plan ruling grants no approval of the phase 1 spec, standing permissions, implementation, paid calls, capture changes, commits or publication. The revised bytes have no independent review opinion. No spending control or native client behavior was demonstrated by this ruling. The record and evidence are local and uncommitted. The digests can be checked in this worktree pending an authorized commit.

## Open questions

- Phase 1 must settle the approval instrument, comparison decisions and optional spec review at its owner gate.
- Phase 4 must demonstrate a bounded launch route before reviewer reuse can satisfy A1.

### 002-phase-1.md

bf11e11aec00a868793dcdde022abd5d7d00a13b4d05a0271ca0d8f0a8b87bb8

# Claim

The focused comparison, parity and smoke command exited 0 after repair. All six branch mutants and the paired non-commit mutant caused installed parity to exit 1. Five additional mutants failed the focused installed probe.

## What shipped

The [delegated ruling](notes/phase-1-ruling.md) bound the first 11 sections of the [spec](notes/phase-1-spec.md) at 4719d205. The appended implementation findings preserve that input and the approved answers. The phase base is ab3a259ab5d5940510f351c4982ada16ea2a0d4e.

- **1A.** The 83-line milestone_permissions.py validates exact built-in types, all fields, flags and every alternative, including rows after a match. It accepts 128 alternatives and refuses 129. Unsupported action names and other invalid inputs share one closed error.
- **1B.** Eligibility and omission precede comparison. A single closest complete row supplies the differences. Field positions break ties. Exhaustion adds the budget label once after selection. All C01–C16, every changed field combination and both tie orders are exercised.
- **1C.** The new module performs no I/O. The installed probe calls both entry paths on each side. Six mutations retain shared bytes while changing runtime behavior on one or both sides. The independent catalog and release callers require 178 paths and 44 executable pairs, 8 solo and 12 dual controls, zero skips. The 168-path baseline, transitional maps and workflow pin remain unchanged. Both plugins are at 0.2.15. The site explains the limit.

The red harness at ede50ca1 covered 45 helper cases, six mutation prerequisites and one probe registration. All failures named missing artifacts. f0416feb added the implementation, count and catalog consumers, release pins and documentation. The new test file has 223 lines. Generated products account for 334 insertions in six files. The index, receipts and decisions account for 607 insertions across twelve files. The index entries milestone.permissions, plugins.parity and plugins.release explain the new behavior and invocation edges.

## Gate output (verbatim)

The commands, exits and verbatim summary lines are in the front matter. X is dvtm 0.2.14's bin/dvt-python, S its skills directory, T its review helper, N this milestone's notes and g a private output directory. The release diagnostic has its own exit convention.

The owner authorized a single supervised Codex driver at a time. A fresh arm, submit, entry, matching stop and completion were required for each turn. The completion checks observed 27, 43, 39 usage rows respectively. Private traces, identifiers, journal, counters and complete raw logs are outside Git. The checks establish these turns only.

The first selection ran 136 comparison, parity and smoke tests. Release and CI checks ran 60 tests with 11 deselected. Sync and plugin tests ran 358 and the graph consumer ran ten. All four focused commands exited 0. The earlier release diagnostic omitted untracked plugin additions. The committed status exited 1 for a ready candidate, as selected.

The initial reachability and range checks identified the same three missing investigations at 355cf238. The original parity routing loop and skipped-cell increment remain intact. The release guard changed the required summary counts. 15b81967 records the three dispositions. The staged replay and committed range both exited 0 with three obligations and zero missing. Build-root replay alone does not execute the parity or release functions. Their focused tests exercise them directly. The pending coder check first refused the reach evidence for missing attribution. It exited 0 after recording the coordinator attribution. The implementation driver wrote the tests and product. The coordinator handled the verification evidence separately.

## Independent review

The [review](notes/reviews/phase-1-r1/review.md) requested changes against 355cf238. Claude Code checked all 39 digests, compared randomized cases, confirmed copy equivalence and ran build, parity and index checks. It could not run pytest or rebuild mutations. The coordinator rebuilt a disposable mutant with both providers accepting every non-commit action. An exhausted review matched and parity exited 0. The first attempt omitted builder inputs and produced no behavioral evidence.

The [ledger](notes/reviews/phase-1-r1/FINDINGS.md) records all four findings and the [delegated response](notes/phase-1-review-ruling.md). Six regression tests failed against the earlier runner. 5ee6f266 hardens the probe against those six mutations and narrows the branch assertion to the correct direction. The focused 13 tests exited 0. No comparison, catalog or approved oracle changed. The review helper status exited 1 because six files changed after review. The authorized follow-up is for blocking repairs. No second opinion was obtained for hardening.

The first post-repair component comparison hit an unreadable Git tree. The exact tree and its objects were readable on retry and connectivity exited 0. Two concurrent pytest selections lost their parent before producing an exit. Neither supplies evidence. Both were restarted. The strict comparison exited 0. The repair changed the blob IDs, requiring new investigations of the same three arms. The final phase and range checks exited 0 after updating the evidence at 0c2f2252. The generated plugin payload was unchanged, so the earlier sync and plugin selection still applies.

## Refactoring review

None needed. One field table and one row validator serve the five actions. The ranking expression operates on positions, keeping ordering and the exhaustion rule separate. The small installed probe uses the existing loader and observation checks. The test rows and independently reviewed catalog remain separate so a schema error in the product cannot supply its own expected answer. No refactor deferred.

## Boundary

One reviewer is one reviewer. The opinion covers only the bytes in the brief. The later reach evidence and this record have no review opinion. No enrollment, key custody, signature verification, persistence, clock or expiry handling, host trust, prompt rendering, launch, spending, local commit authority, hook migration or driver authorization follows from these comparisons. The measured driver checks apply only to this implementation. No native hook firing, provider billing, release publication or full CI result is claimed.

## Open questions

The plan assigns owner proof and recovery to phase 2, native capture limits to phase 3, enforceable spend and commit boundaries to phase 4 and user-facing decisions to phase 5. Phase 5 must resolve F2. How can intake show the fewest necessary changes when the nearest alternative and an exhausted budget together produce two labels? It may never combine permissions across rows.

## Refuted premises

A pair of matching installed copies can agree on a wrong answer that the initial two checks do not cover. The pre-repair six failures and the paired M2 rebuild refute the broader claim in phase-1-r1/BRIEF.md. The findings ledger and review ruling above bind that result. Claim coverage only for the demonstrated controls.

### 003-phase-2.md

519522495fa8566944c51c903f7dda29abae106bcf3ec46a523754c49b636558

# Claim

With an independently provisioned POSIX account and authenticated installation, the focused grant and comparison selection exited 0 for the signed terms and refusal paths described here. No use of a real owner grant was attempted.

## What shipped

Phase 2 began at e3b53e11660ce959e589f1cf924bba264e32da0a under the [delegated ruling](notes/phase-2-ruling.md) at 9afc27d1. The later findings appendix records the concrete choices. The first harness (7e715baa) produced 30 missing-module or missing-probe failures. The first implementation (dcdc2617) generated 0.2.16. The first repairs (bb4b3108) generated 0.2.17. The second repairs (38555090) generated 0.2.18. The cases, answers and prior phase record keep their approved bytes.

- **2A.** milestone_grants.py is shared by both plugins, with canonical and stable entry paths. The independently provisioned account supplies trusted tools, principals, installation, clone and tree identities. The operator privately prepares and signs complete terms. Apply checks the pending challenge and generation under a lock. Two linked checkouts and a future allowed topic ref exercise the same terms. Tests cover both clients as explicit caller inputs.
- **2B.** The helper verifies active provider and checkout relationships, installation, signature, UTC expiry, restrictive choices and action scope. The owner can inspect or revoke from outside the checkout. Verified state and a separate revision witness must agree. Cache metadata, Git identity and adverse publication cases have specific controls. Emergency denial uses an independent hold when the state pair cannot safely record it.
- **2C.** Amendment replaces complete signed terms. The ledger retains consumption. Restrictive milestones survive a change of checkout. Recovery with uncertain liabilities blocks spending. A once-only marker never stores positive authority.
- The owner guide documents the trusted terminal, Ed25519 keys, bootstrap format, private inspection and recovery. Disposable fixtures ran the examples. The runner, catalog and both preflight callers now check 180 paths and 46 executable pairs, preserving the 168 original paths, eight solo controls, twelve dual controls and zero skips.

## Gate output (verbatim)

The commands, exits and verbatim summary lines are in the front matter. X is dvtm 0.2.14's bin/dvt-python, S its skills directory, T its review helper, N this milestone's notes and g a private output directory. The release diagnostic has its own exit convention.

The owner authorized a single supervised Codex driver at a time. A fresh arm, submit, entry, matching stop and completion were required for each turn. The completion checks observed 44, 77, 63, 87 usage rows respectively. Private traces, identifiers, journal, counters and complete raw logs are outside Git. The checks establish these turns only.

The initial focused selections ran 83, 380, 76 and 369 tests. The initial range check exited 2 on an unreadable Git tree and reported a search obligation on ontology_snapshot.py. Both endpoints contained the same blob. Git connectivity, an isolated comparison and the repeated full range exited 0. No override was recorded.

After the first repairs 102 grant and comparison, 380 routing and usage, and 369 graph, smoke, sync and plugin cases exited 0. A migration fixture failed during Git checkout of the historical tree before running the product. That case exited 0 in isolation. The repeat straddled edits to the runner and invalidated its pins. Three checks failed. Discard that result as acceptance evidence. The four final selections ran in a disposable checkout of 38555090e8f7dbc870dda4d91e3db329ec1a7cb6 on the owner's additional Mac with isolated homes and temporary directories. The final selections exited 0 with 123 grant and comparison, 380 routing and usage, 86 installed and release, and 378 graph, launcher, plugin and sync tests. The toolchain selection includes all ten tests. This is 967 results on one commit. The first component gate in each reach comparison identified three base arms per comparison. Each pair of updated investigations replayed with zero missing obligations. The routing loop, skipped-count increment and release rejection were examined separately. A build-root replay cannot establish the signature or routing claims. The ready-candidate release diagnostic uses exit 1.

## Independent review

The first [review](notes/reviews/phase-2-r1/review.md) requested changes. The [findings ledger](notes/reviews/phase-2-r1/FINDINGS.md) and [ruling](notes/phase-2-review-ruling.md) bind seven findings, including three blocking. The first reviewer checked canonical forms, checkout authority limits, installed equivalence and the absence of dispatch. They did not run the real-key tests or an on-disk store. They reported examining client cache metadata and the presence of account directories beyond the worktree. The reproductions used synthetic cache state, disposable keys and linked checkouts. The follow-up brief restricts the reviewer to the worktree.

The old installed refusal held even with verification disabled. The new installed checks require a correct signature and distinguish missing, incorrect and stored invalid proof. Five adverse implementations failed before repair. The recovery controls first failed on interruption between intent and ledger publication and on attempted revocation while the witness was absent. The repaired tests cover both, including conservative closure on uncertain restrictions and actual Git rather than its macOS dispatcher.

The [second review](notes/reviews/phase-2-r2/review.md) confirmed the three earlier blocking cases and requested changes. The [ledger](notes/reviews/phase-2-r2/FINDINGS.md) names five fixes. Two were blocking. All five came from earlier repairs. The [ruling](notes/phase-2-followup-ruling.md) applies the stop rule. No further opinion covers the changes. The reviewer read the worktree and used in-memory cases. The supervised controls first produced two launcher failures, nineteen grant failures, five mutation failures and two more publication failures. The final controls ran against real disposable installations, signers and ledger files.

The verified launcher now suppresses bytecode writes. Provisioning and verification refuse Python caches. A separate child with -I alone ignored the inherited variable and wrote two compiled files on a disposable copy. Require read-only sources for these routes. Real client marker formats remain unverified. Loss of either positive readiness or the separate witness now prevents reuse. A second interruption is recoverable under the hold and an unknown scope stays closed after repository restoration. The installed probe now rejects foreign signers and alternate namespaces on correct messages.

## Refactoring review

The helper separates pure term validation, host verification, locked transactions and the six administration and eligibility operations. Keeping the trusted host and transaction code in one authenticated module avoids a second unverified import. The common lock and publication path serve all operations. The installed probe and tests construct inputs independently. Rejected capability matches are recorded in the spec. close_scopes modifies denial history during recovery and cannot use the pure compare_scope ranking function. The two identical launcher sources keep the existing delivery contract. The same payload scanner now covers provisioning and verification, and the same emergency operation covers failed publication and restrictive operations. No further refactoring is needed or deferred.

## Boundary

One reviewer is one reviewer. Both rounds used the same tool. A review opinion covers only the bytes named in its own brief. The test signer, clients, clock and accounts are fixtures. The provisioned trust model requires one enrolled clone per protected account, trustworthy interpreter and operating system, verified installation, owner key outside the agent account, and a witness and hold excluded from the corresponding backups. Mode checks do not establish absence of ACLs. There is no protection against privileged joint rollback, unrestricted same-account execution, inode reuse with all other identity evidence restored or a privileged clock change. Use is unavailable without sufficient recovery evidence.

No native hook repair, launch, spending, final prompt or commit effect is claimed. A caller-supplied client and milestone name cannot prove delegation. A returned private comparison input grants no effect. Component admission remains under the project grace policy. Historical ownership evidence cannot authenticate the modified launchers or parity callers. The selected CI cadence and published plugin version have not changed.

## Open questions

Carry phase-2-r1/F4 into phases 4 and 5. Recheck the real caller, declared scope and prior private marker before any effect, including resume and hand-off. Phase 3 owns trust changes for equivalent migration. Phase 4 must qualify a real spending control. Phase 5 must preserve lineage across provider changes and address phase-1-r1/F2.

## Refuted premises

A missing-signature refusal alone does not show that a verifier ran. The paired no-op rebuild in the first ledger and the failing verification-mutant tests disprove that assumption. The first recovery design also assumed a published intent implied a published ledger. The pre-ledger failure and witnessed-recovery tests disprove that implication. The first review response and regression cases cover both. The second review disproved two further assumptions. Losing a hold can revive a previously healthy pair, and an ordinary installed launch can change its own pinned payload. The second ledger and its executable controls cover each.

### 004-phase-3.md

8f53bc6e76f7424fe290c71cba50cfd6023f09fa3c93e02f5acf10d62f63929e

# Claim

A verified installation move can preserve an existing grant while the owner approves an exact repair to the source of the inherited Codex pair or the local Claude Code pair. An inventory alone cannot authorize changing the main checkout. This covers 3A–C in the [approved plan](notes/milestone-permissions-plan.md) within the offline boundary of A2.

## What shipped

- The [spec](notes/phase-3-spec.md), [original ruling](notes/phase-3-ruling.md) and [scope ruling](notes/phase-3-scope-ruling.md) retain U1–U7. At b3fe6872 the missing upgrade path gave 43 failures. e7a771a6 added preview, separate approval, locked replacement and renewed inspection. Keep the external inventory and the quiescent owner interval.
- U1–U3 distinguish a stale pair from missing, current, duplicate and unsupported producers. An omitted inheritor blocks the edit. Sibling local pairs remain independent. U4–U5 check the publication boundary and preservation of grant restrictions, balances and expiry. A separate repair signature binds the observed impact and old settings. No grant authorizes client trust.
- U6 exercises the existing usage lifecycle with disposable inputs. U7 checks both plugin names, both installed phase paths and both clients. Parity exercised 8 solo and 12 dual configurations with 180 paths, 46 executable pairs and zero skips. Generated payload version 0.2.21 is local only.
- Component review reused routing resolution, grant verification and the locked transaction. The seven suggested matches and their limits are addressed in the spec implementation findings. The index now includes signed worktree coverage. The release and build flow is unchanged. Replayed the same build root against changed inputs and preserved initial reports for each refusal.

## Gate output (verbatim)

The commands, exits and verbatim summary lines are in the front matter. X is dvtm 0.2.14's bin/dvt-python, S its skills directory, T its review helper, N this milestone's notes and g a private output directory. The release diagnostic has its own exit convention.

The owner authorized a single supervised Codex driver at a time. A fresh arm, submit, entry, matching stop and completion were required for each turn. The completion checks observed 49, 122, 60, 49 usage rows respectively. Private traces, identifiers, journal, counters and complete raw logs are outside Git. The checks establish these turns only.

Python 3.9 from the system path could not import contextlib.chdir for parity. Selecting Python 3.11 on PATH resolved it. An early reach check refused unstaged inputs. The staged run required 16 dispositions. See the [initial scope report](evidence/phase-3-reach-scope-initial.json) and [replay](evidence/phase-3-reach-scope-replay.json). The local parallel pytest selections were interrupted to move them to beast-3. Only the completed runs count. The isolated checkout there started at 9ddf0915 with the same 15 changed product, test, documentation and index files as fb16613, checked by SHA-256.

The four final test selections ran 161, 422, 93 and 378 tests respectively. All four commands exited 0, covering 1,054 tests. The first attribution check identified the missing coder on 55958de2. I amended only the local message. The tree stayed identical at 82a06881. I stopped a duplicate local range run against the superseded history. The revised range and reach checks ran on beast-3 with the original begin ref. J denotes the private gate directory. The local scope regression failed before fb16613 and exited 0 afterwards. The scope and denial controls ran 12 cases and the installed checks ran eight.

## Independent review

The [first attempt](notes/reviews/phase-3-r1/FINDINGS.md) ended without an opinion. The owner changed the reviewer to Gemini 4 Neon High. [Round 2](notes/reviews/phase-3-r2/FINDINGS.md) gave two blocking and two hardening findings. The first packet was truncated in additional context. 57c8eda7 corrected sibling visibility, literal spelling, unrelated synchronous groups and the private journal diagnostic. [Round 3](notes/reviews/phase-3-r3/FINDINGS.md) identified one blocking omission in signed coverage. fb16613 fixed it after a failing test. The denial claim did not reproduce. The grant verifier already consulted the main checkout. The two opinions both requested changes. No independent opinion covers the final repair. The review budget and convergence decision are in the scope ruling. Status on the third packet covers only its recorded files.

## Refactoring review

None needed. Both preview and apply already derive their proposal in capture_plan. Keeping the membership check there protects both paths while allowing inspection of a current pair. Moving it into project_sources would also reject a linked checkout's local repair. The fixture uses a single setup with an explicit signed membership choice.

## Boundary

The installation, signer, inventory and private state must be provisioned independently. The operator keeps writers stopped until reinspection. Native reload, actual trust and event delivery remain unobserved. Synthetic events qualify the helper behavior only. The measured implementation driver used the separately authorized controller. No live grant or hook was modified by the milestone. No automatic reviewer or controller launch is qualified by this record.

## Open questions

Carry the inherited real-client firing residual to phase 5 and close. Phase 4 owns verification of a hard spending limit before automatic dispatch. Local repair approval does not establish that limit.

## Refuted premises

Equivalent hooks need not have the same literal spelling. Registered sources and effective producers can differ across linked worktrees. Presence in a host inventory is insufficient for an inherited edit. These observations refine implementation within 3B. The plan already requires full coverage.

### 005-phase-4.md

63be19f98a7ed7ba6c2599e4fb00171c80ceb4c00429893190ebd9de68ec7d56

# Claim

The [amended spec](notes/phase-4-spec.md) and [delegated ruling](notes/phase-4-ruling.md) cover 4A–C. The verified local route can spend one remaining call with a zero dollar balance. No automatic cloud or controller route qualifies. The independent reviewer for this milestone remains Gemini.

## What shipped

- 265d5d91 binds the exact private action to the signed scope and checks the installed helper, invocation and measurement. The review returns in memory. A reservation survives ambiguity. Locked rechecks keep cumulative and milestone limits across retries and replacements. Commit uses the approved topic ref, parent, staged paths, tree, message, hook bytes and coder attribution.
- The [installed observation](notes/phase-4-local-result.md) follows the [runtime qualification](notes/phase-4-launch-ceiling.md). A real local Qwen generation on the synthetic packet returned the expected verdict. Replay refused at the same single call and zero microdollars. The final observed scripts match 029ebe9c.
- 029ebe9c shares the capacity calculation, requires a genuine pending review before any watcher mutation, documents the supported Git subset and verifies the local hook directory. Preserve old invocation pins and check current guidance separately. Both plugins were generated at 0.2.22 then 0.2.23. The client remains on the released 0.2.14 workflow.

## Gate output (verbatim)

The commands, exits and verbatim summary lines are in the front matter. X is dvtm 0.2.14's bin/dvt-python, S its skills directory, T its review helper, N this milestone's notes and g a private output directory. The release diagnostic has its own exit convention.

The owner authorized a single supervised Codex driver at a time. A fresh arm, submit, entry, matching stop and completion were required for each turn. The completion checks observed 153, 75 usage rows respectively. Private traces, identifiers, journal, counters and complete raw logs are outside Git. The checks establish these turns only.

The first action run failed 44 cases before implementation. The initial compatibility runs found six inventory and guidance failures and one older-Python caller failure. Repair controls reproduced nine action, three watcher, two log and two parity failures in overlapping selections. The final focused repair selections ran 46 cases and exited 0. An initial sync fixture tried to fetch. HTTPS was blocked before transfer in the repair turn. Subsequent runs used local sources. No remote changes were made.

The final six pytest selections exited 0 with 928 tests successful and one skip. They ran on beast-3 from tree 217d3017664c7f07477ecd43143c8ed57846d7a9. The first commit attempt required component reread notes. Only that metadata and reach dispositions differ from the committed tree. The two suggested reuse matches concern ignored inventory and static table reads. Neither implements a committed release preflight or launch budget. Keep those responsibilities separate. Release status exit 1 indicates a release is due. No publication.

The initial reach reports and replays retain both iterations. The [final replay](evidence/phase-4-reach-final.json) and range used the committed tree with the original anchor. Five cumulative and eleven local obligations had zero missing. The paired gate exercised eight solo and twelve dual configurations, 182 paths and 48 executable pairs with zero skips. One opt-in panel test remains outside this selection.

## Independent review

[Round 1](notes/reviews/phase-4-r1/FINDINGS.md) requested changes. The [review ruling](notes/phase-4-review-ruling.md) records the reproductions and convergence. [Round 2](notes/reviews/phase-4-r2/FINDINGS.md) approved the repair packet. No opinion extends beyond the recorded files. The coordinator checked generation and digest consumers separately.

## Refactoring review

The common launch_capacity now checks remaining calls and the exact balance at both levels for reserve and resume. Keep invocation, grant and capture checks separate because each proves a different prerequisite. Keep ordinary pending starts separate from synchronous local dispatch. No further extraction needed.

## Boundary

The operator must provide protected state, an independent launcher, runtime, weights and private proof. Synthetic controls do not establish native event delivery. Local compute uses hardware and power. No provider billing or paid qualification was tested. Hooks and Git remain under ordinary owner control outside the supported action.

## Open questions

Phase 5 must connect coordinator, resume and hand-off to live decisions and count actual permission questions. Carry native client verification and cloud billing limitations to close.

## Refuted premises

A short local answer did not establish that the full packet fit the same output cap. A zero balance differs from an overrun. Git on this host resolves core.hooksPath. The plan already requires real qualification, so no plan repair follows.

### 006-phase-5.md

71cafc617c77cb7f9e6badd89941e73bf1ce2586a7749b9795cd438046edc319

# Claim

The installed intake distinguishes a separately delegated second milestone from resume. It emits no repeat question for the covered pair. A fresh refusal cannot create standing permission. The [spec](notes/phase-5-spec.md) and [delegated ruling](notes/phase-5-ruling.md) bind 5A–C under the approved plan's offline evidence boundary.

## What shipped

- 54e26711 introduced milestone_intake.py under both plugin names and both phase paths, private host instructions, paired controls and generated version 0.2.24. A read returns a decision. A write checks the active request, persists the marker and opens a new read. A public receipt cannot launch anything. 39d15db2 narrowed stored coverage, separated one-time checks and rebuilt 0.2.25.
- A1 ran the two named milestones in two linked trees and in one checkout switching to its other enrolled ref. Each journey emitted one initial bundled question and no repeated questions. The separate entries, completed observations and delegated decision digests were distinct. The fixture started with 3 calls here and 10 overall. After the first review the balances were 2 and 9. The second began with 3 and 9 and ended at 2 and 8. Each ordinary topic commit ran the hook. Neither commit spent a review call.
- A2 removed the referenced installation, identified the affected source and approval requirement, edited disposable hook bytes, exercised the actual event handlers and tested missing usage. A3 compared reviewer, data, budget and branch separately, reviewer plus budget, a new checkout plus ref and a new checkout with a known ref. The exhaustion case preserved prior spend through a signed amendment. The signed contract requires one common budget for all alternatives. The differently budgeted alternatives in phase-1-r1/F2 cannot coexist in that contract.
- A4 checked missing and changed evidence, local-only, one-time, never, revoked, manual, direct and missing reviewer cases. Private refusals survive deletion of an intake note and a checkout switch. A fresh scope needs independent active authority. This discharges phase-2-r1/F4. Existing standing restrictions survive grant expansion. An independently verified once choice never authorizes the standing dispatcher.
- Both clients exercised dvtm and dvtp. Six additional dual configurations checked two distinct installed versions, unbound refusal, transfer, trust and return. The tests counted decision fields separately from setup diagnostics. The guidance in start, coordinator, phase, hand-off and takeover preserves one-time use and requires renewed decision bindings.

## Gate output (verbatim)

The commands, exits and verbatim summary lines are in the front matter. X is dvtm 0.2.14's bin/dvt-python, S its skills directory, T its review helper, N this milestone's notes and g a private output directory. The release diagnostic has its own exit convention.

The owner authorized a single supervised Codex driver at a time. A fresh arm, submit, entry, matching stop and completion were required for each turn. The completion checks observed 156, 66, 42, 15 usage rows respectively. Private traces, identifiers, journal, counters and complete raw logs are outside Git. The checks establish these turns only.

After fixture corrections, the original journey exited 1 with 26 missing-helper or probe cases and two successful unbound controls. The first full implementation ran 33 cases. The expanded repair selection then reproduced 36 failures with one existing success. All 37 repair cases subsequently exited 0. The eight compatibility and journey selections at 39d15db2 ran 944 tests. The first repaired product tree was d7675d205392becc2d6b1956997f28e8fa1c93de. The independent build and merge-base checks, offline parity with 184 paths and 50 executable pairs, strict component checks and [reach replay](evidence/phase-5-reach-scope-final.json) cover both providers. Release status exit 1 indicates a release is due.

The initial beast-3 fixture omitted the historical plugins-v0.1.9 tag. The hand-off cases required it. The separate archive lacked Git history and a temporary home lacked the bundled Claude validator. The hand-off selection exited 0 with the historical tag and all three local plugin validations exited 0 with the installed CLI. One routing assertion failed in a parallel run and all 158 routing and capture cases exited 0 on the isolated rerun. No cause was established for that transient result. The final remote selections used separate home and temporary directories and the existing historical tag. Only completed commands count. The local measured turns and remote test copies shared no private authority.

The M2 mutation still caused the full gate to refuse the intentionally permissive installation. The new intake probe reports changed data first. The older test expected the reviewer diagnostic and exited 1. c8336359 changed only tests/test_plugin_parity.py. It checks the exact intake failure, runs the reviewer probe directly and confirms unchanged output after each refusal. No product change or version bump. The seven unaffected remote selections and the corrected local 93-case selection exited 0 with 952 tests in total. The superseded remote parity run had already shown the same failure before the correction. The subsequent reach check used the [test-only revision](evidence/phase-5-reach-tests-final.json).

## Independent review

[Round 1](notes/reviews/phase-5-r1/FINDINGS.md) requested changes to fresh coverage and one-time choices. [The ruling](notes/phase-5-review-ruling.md) covers all three repairs and the convergence limit. [Round 2](notes/reviews/phase-5-r2/FINDINGS.md) approved its recorded packet with three minor comments. The final hardening at 56805eeb shares the exclusion predicate across preview and record. It verifies the subsequent decline and retains the existing identical-budget requirement. The focused control moved from six failures and four successful cases to ten successful cases. Both installed copies in both plugins were rebuilt at 0.2.26. The complete journey exited 0 with 78 cases. No independent phase opinion covers the last change. The final test snapshot dddb13ee699b7f21c4e491675c6e3f06022d2a95 differs from the commit only in the reach evidence ledger.

## Refactoring review

Keep the intake layer separate from grant storage. The common locked restriction writer avoids a second decision between verification and persistence. GrantStore.check is the live comparison, while the paired probe deliberately exercises that interface from an installed caller. The suggested matches for ignore-file inventory, phase test selection and wave state do not implement release checks, worktree identity or append-only intake history. No further refactoring carried.

## Boundary

A provisioned trusted host, private proof and verified installation remain prerequisites. Tests used disposable accounts, real linked Git checkouts, synthetic events and a controlled local reviewer transport. Separate real MLX evidence is in phase 4. These tests do not establish actual native hook firing, installation discovery, cloud price or model quality. No real standing grant, client setting or publication changed.

## Open questions

Close must reconcile A1–A4 and the inherited live-client, storage and cloud limitations. No request to publish follows.

## Refuted premises

An empty difference set alone cannot establish approval. One-time permission is independent of standing spend. An older expired standing grant did not break a pre-existing verified once resume in the control. The original plan already distinguishes those choices. No plan amendment required.


## Close review correction · December 14, 2026

The first close packet is preserved at 0d72d69a. The [new real observation](close-local-result.md) covers the changed grant helper on 0.2.26. The independent review history above reports the released helper's status, which checks the run, ledger, stored digests and current coverage. Exit 0 means no status problem on the named artifacts. It does not mean the reviewer approved the change. Exit 1 here reflects an interrupted run or later edits to reviewed inputs. A frozen diff can remain unchanged while the corresponding source has evolved.

| Round | Verdict | Status at 9206455e | Coverage limit |
|---|---|---|---|
| plan-r1 | CHANGES_REQUESTED | 1 | The owner personally approved revised plan bytes in 001. |
| phase-1-r1 | CHANGES_REQUESTED | 1 | 5ee6f266 hardening followed the sole opinion. |
| phase-2-r1 | CHANGES_REQUESTED | 1 | bb4b3108 repaired the first findings before the follow-up. |
| phase-2-r2 | CHANGES_REQUESTED | 1 | 38555090 followed the final opinion. |
| phase-3-r1 | No opinion | 1 | Claude attempt interrupted. |
| phase-3-r2 | CHANGES_REQUESTED | 1 | Additional context was truncated. 57c8eda7 addressed that packet's findings. |
| phase-3-r3 | CHANGES_REQUESTED | 0 | Packet unchanged. fb166136 repaired the blocking finding after review. |
| phase-4-r1 | CHANGES_REQUESTED | 0 | Packet unchanged. 029ebe9c repaired the blocking findings. |
| phase-4-r2 | APPROVE | 1 | Approved the repair packet. Grant source changed in phase 5. |
| phase-5-r1 | CHANGES_REQUESTED | 0 | Packet unchanged. 39d15db2 repaired the three blocking findings. |
| phase-5-r2 | APPROVE | 1 | Approved the repair packet before 56805eeb and c8336359. |

The [sweep](close-question-sweep.md) explicitly retains residual review limits. The close opinion cannot substitute for a missing independent phase opinion. Full CI remains scheduled by the repository's existing merge trigger. The parallel routing failure was not reproduced in the isolated rerun.
