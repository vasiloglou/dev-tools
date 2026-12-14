# Phase 3 · Capture after an installation move

## 1. Status

Delegated approval (auto=true), 2026-12-13. See the [ruling](phase-3-ruling.md) for exact inputs.

## 2. Provenance

[Issue #144](https://github.com/vasiloglou/dev-tools/issues/144), [plan](milestone-permissions-plan.md) §§0–10, [plan ruling](../001-plan.md), [phase 2](../003-phase-2.md) and [intake](auto-intake.md). Start at afdf96466811893158f38bb79035b715063a5d5a, released dvtm 0.2.14, standard workflow. This run leaves the obsolete inherited capture hook alone. Only disposable copies are in scope.

## 3. Obligations

| Source | Required result | Proof |
|---|---|---|
| 3A, #144 behavior 4, #142 proposals 1–2, R1, R3 | Resolve the selected provider first, distinguish routing from capture and identify all relevant sources and controllers. | U1–3 |
| 3B, D4, A2, R1–3, phase 2 boundary | Preview an exact replacement. No execution during inspection. Require independent trust and explicit coverage of inherited impact. Keep underlying choices for a verified path move. | U1–5 |
| 3C, ask-phase-capture-hooks 002 and 003, enforce-phase-token-tracking 002 and 003 | Preserve both driver gates and prior gaps. A grant, a successful edit or a transcript alone cannot qualify a phase. | U6 |
| §§5, 8, 9, R5–6, plugin-feature-parity 008 and 011 | Paired installed behavior, real disposable inputs, both client instructions, site and negative controls. | U1–7 and G |
| Phase 1 F2 and phase 2 first round F4, R4 and D5 | Preserve prompt minimization, future caller binding and spending restrictions. No action dispatch in this phase. | U5, §§7–9 |

## 4. Standing rules

| Rule | Discharge |
|---|---|
| Owner authority | Verify the installation independently and require explicit owner approval over the exact edit, impact and commands. A repair cannot increase grant rights. |
| Independent evidence | Keep plan, spec, capture checks and review opinions separate. |
| Bounded effects | Revalidate the sources and approval before a single atomic edit. Refuse drift, unknown visibility and duplicates. |
| Private by default | Fixed public labels and errors. Full terms and counters stay in private owner storage. |
| Paired delivery · Every feature ships in both plugins | Check shared paths, real isolated imports and refusal controls under each namespace. |
| A script change comes with a test | Cover every new public operation in §8 and verify the paired probe on wrong answers. |
| The plugins are rebuilt, and released under a new version | Run the bump, build and installed checks, without tagging. |
| A wording change says what prompted it | #144 describes repeated questions and a stale installation. Explain only what is implemented. |
| Shared skills stay general | Host trust, action terms and restrictions carry no defaults specific to this repository. |
| Both agents read the same file | Keep Codex's resolved root and Claude Code's plugin root on the same canonical source. Test both clients. |
| Captures on the site are real output | Give command instructions only. No transcript or capture replacement. |
| The page that describes it is updated too | Update the affected site pages in §6 with the implementation. |

## 5. Goal

From either client diagnose an evicted path, identify the one file the owner must review and repair a known pair there once. Keep client reload, the review of changed commands, scope eligibility and observed usage as separate decisions.

## 6. Design

Adapt milestone.grants to authenticate the edit under decision 7ba8f0689067470ea709e9095108939a. Reuse coders.capture as-is under 85ff269b7d4146b4b8e1faad4b355144. Adapt plugins.parity under 8fdce3b6305141cda2c6b9f48063e9c6. routing.setup owns routing definitions only. Reuse its read-only resolution. Its ownership receipt cannot grant a capture change. The existing path hash in coders.usage cannot recognize a replaced worktree. No new executable module selected.

Search receipts in order of use — usage capture f91f0d0c1f9e49a79dde5820399145de, capture journal 54744d180e434ebd84dda31f1de8ebe7, hook setup f1f1131d32d24b149a27a848d4bd3988, hook migration e10db801b21a4cff9bb6e7277fda49f3, trusted installation b3086e25c3b040c88a8d4047bb69ea17, owner signature 6c6d74ffe3204c37b85fd13a68bd4dc6, plugin parity 9d597b3e23b2447da04074a6448eea6b, effective sources 6dc20c9ef3084d20a53392502f431563, worktree identity ca358f221f2448d882d6b1649d2f8630.

### Interface and effective sources

Use a small capture inspection and migration service in the authenticated installed milestone helper, keeping the ordinary capture writer independent of opt-in enrollment. A separate module is permissible only with a recorded decision and installed, tested coverage. Prefer adapting the existing grant and capture modules. Expose an explicit private owner CLI via the installed milestone_grants.py using the existing isolated runtime. No automatic migration on install or workflow resolution. Keep a useful manual inspection path in guidance for unenrolled users. Accept further internal factoring or equivalent operation names. Bind the chosen interface in the findings before review.

```python
def capture_preview(request: dict) -> dict: ...
def capture_apply(request: dict, approval: dict) -> dict: ...
```

Use the read-only workflow guard for workflow entry. Reuse the installed resolver, registration and host checks for the target clone and client. Read only bounded regular files and known settings through verified, non-redirected paths. Cover .codex/hooks.json in main and the current linked checkout plus any other applicable sources. For Claude Code cover .claude/settings.local.json and other loaded settings, including project handlers. Do not assume every physically present file is active. Separately account for user, managed, plugin, parent and other effective definitions and authorized controllers. Obtain an independent inventory from the owner through trusted client inspection for anything the files cannot establish. Bind it to the exact request at preview and recheck before editing. An incomplete, unknown, inconsistent, or unsupported view produces a diagnostic and a safe next action. A project assertion alone is never enough. Preserve unrelated handlers including the routing guard. Do not run any discovered command, import unverified code, pick the newest version, fetch, reload or grant client trust.

Recognize only a well-defined pair of synchronous handlers at UserPromptSubmit and Stop using the literal usage_capture.py hook command with matching absolute Python, script, harness, journal and trace arguments. Accept the documented safely quoted form. Treat expansion, redirection, ambiguous escaping, wrappers, changed handlers, mixed pairs and duplicates conservatively. The trusted replacement must come from the current authenticated package, with a verified absolute interpreter, fixed safe arguments, bytecode suppression, unchanged private journal and authorized trace boundary. Keep private data out of every public result. The owner-only view includes the exact stale path, old and new commands, file and affected checkouts, reason, trust change and one next action. Distinguish missing, stale, current, controller, incomplete visibility, duplicate, unknown and unsupported cases.

### Repair authority and data

Require fresh independent owner approval for the exact change, never a boolean switch, a replayable preview digest or a checkout receipt alone. Reuse detached signatures or a comparably authenticated independent owner channel. Bind the complete inventory and terms, source identities and preimage, replacement, affected trees, client and installation, active denials and a short expiration. An inherited main edit requires coverage of every affected checkout. Revalidate the full impact set and all inputs at use, including after a newly registered worktree or changed secondary source. Authenticate the active provider and current installation before loading any code. Serialize writers, reject unsafe ownership, modes, links, duplicate keys, stale approval, malformed state and drift. Restrict support to a trusted quiescent operator interval if other clients cannot be locked. Require owner coordination and document this boundary. Publish at most one edit by same-directory, durable atomic replacement. No shadow pair, new implicit opt-in, edits of foreign sources, loss of unrelated values or action on an ambiguous write. Repeat inspection on success. Require separate reload and trust review before a fresh measured prompt.

Phase 2 includes the absolute installation root in the signed binding. Preserve a path-only move only with positive proof. One option is to independently provision the new root and use the original root with the fully authenticated identical payload map to recompute the signed digest. Restrict equivalence to that one path difference, same provider and signed interpreter and data. Do not weaken independent host verification or accept a declared old hash alone. The old installation can be absent. Different code requires fresh installation trust and reevaluation of affected rights. Never reconstitute an evicted identity by executing it. No changes to signed grants, counters, expiry, lineage, denials or producer roles from a repair. New authority still uses the signed amendment protocol.

### Verification and delivery

Reuse the phase capture lifecycle. Exercise arm, actual new installed command pair driven by synthetic stdin and trace files, live check and completed check on the same run. Preserve activation, sessions, role, independent trace observations and recovery semantics. No new waiver or automatic pairing of a failed turn with an earlier success. Keep existing check and hook commands compatible. Include the coders skill, milestone phase capture instructions and docs/coders.html, docs/token-accounting.html and docs/milestone.html. Describe both namespace paths and clients, authenticated setup, refusal, exact review and reload boundaries. Keep the install-wide workflow selection read-only and synced projects usable.

Extend the existing paired semantic probe and behavioral mutation tests. Keep both transitional maps empty. Preserve the original exports and current delivery count unless a separately recorded new entry is necessary. Include relevant catalog, cell, runner, CI and release pin updates and all affected tests. Generate both plugins and component index with G.

## 7. Decisions

Approve D4 by delegation on 2026-12-13. Prefer an authenticated narrow edit over a permanent launcher. Installation trust precedes the helper. Restrict writes to explicitly approved, complete inventories on the supported POSIX host. If the active client cannot show everything, explain manual inspection and stop automatic edits. The existing signed host fixture, disposable Ed25519 signer, actual linked Git directories and isolated prompt fixtures make this falsifiable without touching a real account. One supervised implementation driver, one turn at a time, and one independent diff reviewer with at most one follow-up for blocking findings under the shared intake limits. No optional spec review.

## 8. Tests and selection

U1–U7 are the [stories](phase-3-corpus.md) and [answers](phase-3-answers.md) in order. Land failing executable controls first. Run the installed upgrade, capture and grant cases, then affected routing, paired behavior, release, CI, graph, toolchain, plugin and sync consumers. Test all positive and negative results and actual file counts. Include a permissive mutation. Keep the eight solo and twelve dual cases with zero skips.

- Run once per payload change with `uv run --no-project --python 3.11 python devtools/release_plugins.py bump`. Regenerate the index with `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py write`. Never edit generated copies.
- Run the selected focused commands below from the worktree. Require exit 0 for all positive gates and assert each refusal in the tests. Record the red selections before implementation. Use only isolated fixtures and the default project exclusions.
- Recheck every changed script, package, expectation, pin and affected consumer after repairs. If a release or parity caller changes, rerun the affected behavioral controls. No credit across changed inputs. The wider historical replay remains outside the phase. Full CI runs on the numbered close reaching main. See the ruling for admission and base-specific checks.
- Run `uv run --no-project --python 3.11 python devtools/build_plugins.py --check` and repeat with `--parity-base "$(git merge-base origin/main HEAD)"`. Run `bash devtools/ci_local.sh parity` and `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict`. Record `uv run --no-project --python 3.11 python devtools/release_plugins.py status` separately. Expect exit 1 for a ready release candidate. No tag.
- Keep readiness and reach start. Require reach phase, strict changed components, staged and range checks, and pending and final coder checks. Resolve missing investigations against the corresponding base bytes and retain the reports. Record any gap. An observed entry and completed check are mandatory on each implementation turn.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_capture_upgrade.py tests/test_usage_capture.py tests/test_milestone_grants.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_workflow_routing_hooks.py tests/test_workflow_routing_setup.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -k 'capture or milestone or inventory or independent_cases or offline_parity or parity_behavior or parity_job or parity_wiring or parity_selection or migration' -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_own_index.py tests/test_toolchain.py tests/test_plugins.py tests/test_sync.py -q
```

## 9. Out of scope

No live settings, trust, grants, controller launch or client firing. The historical native firing residual remains. No authority to launch, charge or commit through the new feature. Phases 4 and 5 retain the dispatch and intake obligations.

## 10. Size

Estimate 350–750 lines of inspection and repair logic, 300–650 test lines, 20–80 probe lines and affected guidance, pins and generated outputs. Reassess factoring during review.

## 11. Approval instrument

Corpus-first. The delegated ruling fixes seven independently described groups and their expected answers. Keep failure evidence before implementation and repairs. Reopen an outcome change with the owner.

## Implementation findings · 2026-12-14

The preceding sections remain the approval input at 4ceacf86. Keep U1–U7 unchanged. Adopt the choices below by delegation for this milestone.

- Use milestone_grants.py capture-preview and capture-apply. The owner provisions an independent capture-inventory.json and the verified new root with previous_root. The old signed digest must match the actual authenticated payload with just its root changed. Require the exact physical interpreter from the signed terms and isolated invocation of the helper. A separately signed five-minute repair binds all affected roots and observed preimages. The two command tokens are the only edit targets. Keep external writers stopped until reinspection and separate client review.
- Usage capture stays independent. Exercise the repaired handlers with synthetic client events. No client discovery or firing is inferred. Unknown effective sources, unverifiable moves and other installed versions require manual inspection and trust reevaluation. Preserve one-time choices.
- The historical plugin protocol test failed against the changed instructions. Keep the historical comparison outside the capture section and pin the reviewed change separately. Keep the release subsystem description. Only the two tool pins changed in release_plugins.py. Its release-to-build flow is unchanged.
- Reuse routing.setup to resolve routing. Reject using provider_settings alone for full hook visibility. The hand-off inventory, live test checker, component fact reader, GSD summary and reach proposal cannot authenticate releases, worktrees, transactions, effective sources or edits, respectively. The phase state publisher writes phase artifacts and does not revalidate signed hook preimages. Keep the existing grant lock and shared checks instead.
