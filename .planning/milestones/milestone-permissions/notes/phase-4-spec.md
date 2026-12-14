# Phase 4 · Action and budget limits

## 1. Status

**Draft blocked on D5.** The owner retained the hard ceiling on December 14, 2026. [Qualification evidence and conditions to resume](phase-4-launch-ceiling.md) remain open. No approval to implement this draft or launch an automatic reviewer.

## 2. Provenance

[Approved plan](milestone-permissions-plan.md) §§0–10, SHA-256 `e8e910ee0b36137e3ddc96b8ee866629fec6a1173a8f22ffce4c2efac5fd4513`. [Phase 3](../004-phase-3.md) ended at `b12c23bb0813a594fa8de27aeecc9596b0919219`. The current [intake](auto-intake.md) and [reviewer amendment](reviewer-change.md) apply only to development of this milestone. The new permission feature cannot authorize its own development.

The released dvtm 0.2.14 resolver returned milestone. The following commands exited 0 with X set to the released bin/dvt-python, S to its skills directory and N to this notes directory.

```sh
"$X" "$S/workflow-routing/scripts/setup.py" resolve --project . --harness codex --requested milestone
"$X" "$S/components/scripts/ontology_admission.py" --root . start --kind phase --target milestone-permissions/phase-04
"$X" "$S/commit-checks/scripts/install.py" --phase-readiness --root . --target origin/main
"$X" "$S/commit-checks/scripts/reach_gate.py" begin --target origin/main --state "$N/phase-4-reach-start.json"
```

Retain [admission](phase-4-admission.json), [hook readiness](phase-4-readiness.json) and the [reachability base](phase-4-reach-start.json).

## 3. Obligations

| Source | Obligation | Qualification and tests |
|---|---|---|
| §4 4A, plan review F4, [phase 2](../003-phase-2.md) F4 | Recheck actual caller, private choice, authorization, model, packet and policy at each launch. Keep existing separate panel consent. | A foreground and background dispatch test must count zero effects on any mismatch. |
| §3, §4 4B, §10 D5, review F3 | Qualify external billing control, then account under a shared lock. Both ceilings must hold across worktrees, interruptions, replacements and repeats. | B1–B3 below. A1 depends on proof of a real enforced maximum. |
| §4 4C, project commit rules | Restrict the exact Git operation, attached worktree, paths, parent and staged tree. Delegate neither push nor a bypass of hooks. | C1 and C2 below. |
| [Phase 1](../002-phase-1.md) F2 | One approved combination must cover the whole action. Never join partial matches. | Test incompatible rows. Keep question wording for phase 5. |
| [Phase 3](../004-phase-3.md) | Grant eligibility supplies no producer or usage proof. | Require single producer and live entry and completion independently. |
| §§5–7, §9 | Preserve old paths, invocation rules and privacy. Pair the two providers. | Installed tests and G. No real paid test or remote publication. |

## 4. Standing rules

- **Owner authority.** Consult verified private state and all applicable project restrictions at use.
- **Independent evidence.** Reject missing approval, missing billing proof and missing usage independently.
- **Bounded effects.** Reserve before dispatch. A consumed or uncertain reservation never authorizes another launch.
- **Private by default.** Public results contain only action type, decision, reason category and permitted aggregate counts. Test for absence of identifying data and replayable receipts.
- **Paired delivery.** Exercise success and refusal in both namespaces and detect a mutation even if the two copies agree.
- **A script change comes with a test.** Bind each actual function to a failing control before implementation.
- **The plugins are rebuilt, and released under a new version.** Use one release bump per changed payload and check generated copies.
- **A wording change says what prompted it.** Use the measured quota and cap limitations to distinguish forecast from enforceable maximum.
- **Shared skills stay general.** Keep this project's commit permission and review policy in project files.
- **Both agents read the same file.** Test Codex resolved paths and Claude Code plugin-root expansion.
- **Captures on the site are real output.** Use disposable command output only.
- **The page that describes it is updated too.** Update docs/milestone.html and docs/coders.html with supported routes and explicit limits.
- **Every feature ships in both plugins.** Retain the canonical review helper, its roadmap symlink and all four installed paths. Recount pins when the route is selected.

## 5. Goal

Show that every automatic effect uses one current owner decision within both spending limits. The present result is a refusal to qualify any automatic reviewer route. Existing one-time decisions are independent.

## 6. Design

| Capability searched | Existing component | Reuse decision |
|---|---|---|
| review dispatch | review.rounds | Retain review_tool.py command, cmd_run, watch, reviewer_command and packet_cli_review. Require verified authority at actual dispatch even when the watcher starts separately. |
| milestone grants | milestone.grants | Reuse locked, Transaction.eligible and remaining in milestone_grants.py. GrantStore.check reports a comparison. It cannot reserve an effect. |
| commit branch | commits.check and coders.attribution | Preserve staged checks and attribution. Add exact operation verification at use. A clean check on another tree is insufficient. |
| usage capture | coders.usage and coders.capture | Preserve the existing lifecycle checks. Observed counters cannot supply a prospective monetary bound. |

Use the project's component index. Record the final searches and decisions against the chosen interface before creating a module. No product code is proposed at this gate.

The trusted side must bind the exact client, provider, authenticated billing route, subject, recipient, command inputs, packet digest, data boundary, expiration, private scope marker and stable milestone identity. Debit calls and integer micro-USD at both levels in the same transition. Consume the private reservation at most once. A pending outcome remains charged. Keep launch count distinct from underlying requests. No local review file may carry authority. For commits recheck the attached topic ref, parent, approved paths and staged tree at the commit boundary.

The missing input is the real enforcement interface and its independently verifiable account evidence. Obtain it before fixing the adapter signatures, reservation schema, failure exits, reviewed executable set or final size estimate. A mock or parser-only test cannot settle those decisions.

## 7. Decisions

D5 remains mandatory. The owner explicitly kept the hard ceiling. No automatic fallback to one-time approval. Keep previously approved one-time use and local preparation separate from any future remembered action. Reopen only with evidence satisfying the [qualification conditions](phase-4-launch-ceiling.md). No independent phase 4 reviewer has been launched.

## 8. Tests and selection

Plan §9 requires “`tests/test_review_tool.py`, `tests/test_phase_branches.py`, `tests/test_commit_checks.py` and new accounting cases. Observe exact remaining units, one winner in a last-slot race, zero out-of-scope dispatches and no branch drift.”

| Proposed control | Observable result |
|---|---|
| A · dispatch and watcher, R1–3 | Valid fixture launches once. Changed authority, reservation, packet, subject, account, route, caller or expired approval yields zero launches. Keep panel and producer restrictions. |
| B1 · qualification | Require observed refusal through the real control interface before accepting an enforceable maximum. Unknown or stale proof leaves both automatic paths unavailable. |
| B2 · counters, R4 | Two worktrees contend for one call. Exactly one wins. Exercise exact spend, one unit over, each budget separately exhausted and both exhausted. Verify remaining calls and micro-USD. |
| B3 · recovery, R4 | Stop before and after dispatch, retry, resume, revoke, amend and change milestones. Count one effect at most per reservation. Never silently refill. |
| C1 · scoped commit | In a disposable checkout observe one authorized local commit on the expected parent. Confirm hook and coder checks. |
| C2 · drift | Refuse a different branch, parent, tree, changed staged bytes, added path, protected branch, detached state, conflicting policy or failed hook. Check the original tip and zero remote changes. |
| G · delivery, R5–6 | Run the same claims and privacy canaries under both installed plugin names. Mutate the refusal and require the paired gate to detect it. |

Require exit 0 for the test commands, with exact refusal assertions inside each test. Run the three named files plus the new accounting tests using Python 3.11 and pytest through uv. Include capture, grant, review panel, plugin, sync, release and parity consumers affected by the final diff. Check devtools/plugin_inventory.json, tests/fixtures/plugin-parity/cells.json, devtools/plugin_parity.py and both release and CI pins. Rebuild and check the plugins against the merge base. Run offline parity, strict index, range, reachability and attribution gates. Update references/review-tool.md and relevant driver and local commit guidance. Keep the full suite for the numbered close on main. No phase 4 implementation test is claimed here.

## 9. Out of scope

No paid experiment, replacement reviewer, client trust change, panel opt-in, repair to live hooks, automatic acceptance, history reconstruction, remote operation or issue #142 audit. Phase 5 owns intake, hand-off and the installed two-milestone journey.

## 10. Size

Pending the real control interface. The known surfaces include the shared review helper, grant transaction, local Git boundary, tests, two site pages, generated providers and their parity controls.

## 11. Approval instrument

Retain the existing plan and owner ruling. Before approval bind the final interface, expected outputs, verified control, corpus, exact artifact hashes and focused selection. A delegated ruling cannot waive 4B. Keep separate measured implementation, independent Gemini review within the remaining authority, refactoring review and numbered record. No phase 4 completion or approval is recorded.

## Amendment · local-only qualification · December 14, 2026

Supersedes the blocked status, missing interface and size estimates above for the local route alone. Preserve the draft at f82d0075. The [qualification](phase-4-launch-ceiling.md) satisfies the prerequisite for implementing an offline route. All other automatic reviewers and all automatically launched controllers remain refused. Native measured capture stays independent. No extra operational delegation follows.

- Use the installed milestone_grants.py, its Transaction and the same private state lock. Add an installed local_review.py adapter. Retain review_tool.py as owner of the actual review packet, dispatch and watcher. A trusted launcher outside any checkout must reconstruct a closed request and the exact approved action from verified evidence. Accept no authority or command from a review directory. A missing or unsupported automatic request must never fall through to a paid legacy path. Retain unmodified one-time behavior, restrictions and panel requirements.
- The private request binds version, action, client, repository, milestone, unique request identifier, exact authorized action, scope authority and action-specific inputs. Bind private invocation evidence to the current user, active milestone and live restrictions, independently of the checkout. Prove resume does not grant a second dispatch. Lock through final verification and launch. Debit before launch, hold ambiguity charged and never reset cumulative counters. Reuse the existing calls and micro_usd dimensions. Zero remaining dollars suffice for proved zero-cost use only when calls remain and the ceiling has not been exceeded. Unknown price refuses. Test positive accounting separately with a controlled transport.
- Expose a narrow local review adapter with a fixed sandbox profile, absolute verified paths, owner-controlled immutable model and runtime, exact recipient, pinned executable and model identity, no remote settings, empty inherited environment, private working directory, bounded input and output and a strict final verdict. Verify outside-checkout configuration and request bindings on every dispatch. Limit this route to explicitly opted-in local packet reviews. No claim about panel or model quality follows from qualification.
- Restrict commit to exact grant paths, worktree, topic branch, parent, staged tree, message and invocation. Preserve hooks and attribution. Recheck the real boundary and report any concurrent mutation honestly. Do not police unmediated Git.
- Implement against tests/test_milestone_actions.py using the existing disposable Lab. Test A, B1–3, C1–2 and G above on actual helper entry paths and controlled transports. Use tests first within each lane, preserve red output and expected answers. No optional spec review. Scope estimate 500–1,000 implementation lines plus tests, caller pins and guidance. Run the plan's three named suites and affected tests, release and paired gates. One independent Gemini review and at most one follow-up under the existing limits. Stop after the follow-up or earlier under the review convergence rule.
