# Plan review: `codex-qualification-reuse` plan-r1

The plan's SHA-256 matches the brief (`5eccc88d…e950d`) and HEAD is `55aac1522ed6`. Every finding below comes from reading source; I ran only `shasum`, read-only `git` and searches, and no tests, gates, probes or helpers.

## 1. Findings

**F1. The effective configuration depends on the checkout, but the shared key excludes the checkout (feasibility).**
- **Where:** `skills/coders/scripts/usage_controller.py:1078-1085`, `1111-1129`; plan §2.3, §2.6, §9 O3.
- **What:** The drift digest covers effective flags, MCP registrations and capabilities "inherited from the checkout" (comment at 1078). The plan indexes one result by version, account and model, binds it to the "canonical effective configuration", and keeps the #197 drift retry.
- **Gap:** The plan does not say what happens when branch B's inventory legitimately differs from branch A's. O3's "matching evidence, refusal or exactly one bounded drift recovery as applicable" leaves the expected outcome open.
- **Consequence:**
  - With `max_startups`, session B needs three free startups (line 1715), so "only work capacity" fails.
  - Without `max_startups`, line 1713 re-raises and B is blocked.
  - If B's requalification republishes, A drifts on its next session, so the two checkouts alternate and each pays a no-edit turn.
  - If it does not republish, B pays on every fresh ledger.
- **Also:** On a hit there is no local `previous` row, so lines 1077 and 1123 need the stored account and the three category digests. §2.5's "minimal result" must name them, or the "flags, registrations, capabilities" diagnostic (1125) is lost.
- **Reproduce:** Read 1111-1129 with 1703-1724; compare `test_preflight_drift_and_resume` (`tests/test_usage_controller.py:874`).

**F2. The lookup needs the account, but the reservation fixes purpose, journal and tool set before the server is contacted (feasibility).**
- **Where:** `usage_controller.py:1373-1384`, `1399-1404`, `1419-1421`, `1072-1077`, `1093`; ledger rules at `861-862`, `872-875`, `811-815`; plan §2.2.
- **What:** `drive` persists a row with `purpose`, `journal` and `charge` before `connect`. The account is known only after `account/read` on that connection. `dynamicTools` (empty or `WRITE`) follows from the earlier choice.
- **Gap:** "Move account discovery ahead of the lookup" and "charge a bounded startup" need one of two shapes, and the plan picks neither:
  - A separate discovery row. A `startup` charge is legal only with `max_startups` and only for a refused or requalifying row (872-875). On legacy grants every row costs a turn (811-815), so session B needs `max_turns ≥ 2` and "only work capacity" is false.
  - A late-bound row with no journal while pending. That breaks the journal check at 861-862, the `latest` map at 1367-1373 and `settle` at 1280-1290 for a crash in that window.
- **Consequence:** O1's "two separate work charges" can exit 0 while session B silently consumes an extra turn or startup.
- **Suggested shape:** Look up candidates by version, model, executable and policy before connect, choose the purpose then, and verify the keyed account after `account/read`, as line 1077 already does. That needs no ledger schema change.
- **Reproduce:** Read the cited lines; SKILL.md:182 states the charging rule.

**F3. Precedence between a local qualification, the shared result and an explicit clear is undefined, and three plan sentences conflict (contract).**
- **Where:** `usage_controller.py:1376`, `1656-1662`; plan §2.1, §2.3, §2.5, §5.
- **What:** The plan says "preserve explicit manual qualification", "never infer shared evidence from legacy rows", and "a matching local route alone cannot bypass invalidation".
- **Gap:** A pre-upgrade ledger and a cleared key look the same: a locally qualified row with no shared entry. The plan names no tombstone, generation or row marker to tell them apart.
- **Consequence:** One of two things happens:
  - Clear does not stop a session that qualified itself, so O2's "fresh qualification after clear" fails.
  - Every in-flight ledger loses its qualification at upgrade and must pay again, possibly with no capacity left.
- **Also undefined:**
  - Whether a manual `drive(purpose="qualification")` publishes.
  - Whether a bare `drive(implementation)` may consume a hit. `test_t05…[unqualified]` stays green either way because its store is empty.
  - Whether T05 `checkout` (same ledger, other branch) must stay refused.
  - Whether "revokes outstanding proofs" voids a completed work turn at later `_measured_proof` rechecks (1623).
- **Reproduce:** Read `tests/test_usage_controller.py:473-496` against §2.

**F4. Admission currently refuses before any host effect; the plan does not say where a miss without capacity is detected (acceptance).**
- **Where:** `usage_controller.py:1781-1784`, `1649-1659`, `821`, `1733-1736`; `tests/test_usage_progress.py:595-618`.
- **What:** `run` calls `runway` before `plan`, `prepare` and `ready`. `runway` opens the ledger without `O_CREAT`, so a fresh state directory fails there today.
- **Gap:** The account, and so hit or miss, is knowable only after a charged startup. Either admission spends a startup, which is F2's cost, or the miss surfaces in `worker` after `plan`, `prepare` and `ready` have run.
- **Consequence:** A session with only work capacity and a cleared or invalidated key stops mid-phase with host effects already performed. This weakens the "no effects, no launch" property that `test_progress_admission_before_any_effect` asserts.
- **Missing case:** O4 lists no "miss with only work capacity produces zero host effects" case.

**F5. Cross-process serialization conflicts with the local ledger lock and the deadline (hardening).**
- **Where:** `usage_controller.py:819-826`, `1359-1433`, `1688`; plan §2.5, §9 O2.
- **What:** The ledger lock is non-blocking and held for the whole `drive`, including the turn. "Single successful producer" needs the per-key lock held across the producer's turn, which can last up to `timeout ≤ 3600` seconds.
- **Consequence:** A waiter has already reserved, charged and connected, because the key needs the account. It waits holding its own ledger lock, so `milestone_usage` and `settle` report "Another supervisor holds the controller reservation". Its `route["timeout"]` and `milestone_budget.seconds` keep running.
- **Gap:** O2 does not state the loser's ledger delta: refused, startup or turn charge, or retry. It also does not say whether a producer left `uncertain` in checkout A blocks checkout B until A's ledger is settled, or whether B may qualify independently, which gives two paid turns.

**F6. Account identity is email only; the stop condition is deferred past the plan gate (hardening).**
- **Where:** `usage_controller.py:369-370`, `1072-1075`; plan §2.3, §10.
- **What:** The consumed contract is `{type: chatgpt, email}`. The test peer also returns `planType` (`tests/test_usage_controller.py:128-129`), which the controller ignores.
- **Consequence:** Two workspaces or plans under one email share a key. O3's "varies account" on a fake that varies only email cannot detect this.
- **Recommendation:** This is the plan's own stop condition, so settle the discriminator before the plan ruling, not at spec time.
- **Privacy note:** Local ledgers already hold an unkeyed `digest(email)` at 1075, so the store's keyed derivation alone does not make the identifier unlinkable.

**F7. "Controller policy revision" has no definition in the source (completeness).**
- **Where:** `usage_controller.py:28-45`, `61-76`, `366-387`; plan §2.3.
- **What:** The policy is `REQUIRED_OFF`, `LOCAL_FEATURES`, `PINNED_STAGES`, `DECISIONS`, `CONTRACTS` and the fixed qualification prompt. None of it is versioned.
- **Consequence:**
  - If the revision is the plugin version or a file hash, every `release_plugins.py bump` invalidates all results. There are three release tags since 0.2.110.
  - If it is a hand-kept constant, a policy edit can keep stale results valid.
- **Also open:** Whether `dvtp` and `dvtm` installations share one store or one entry.

**F8. Two named gates do not reach the behavior they are cited for (acceptance).**
- **O1 gate file.** The O1 and `dvt-mvp` gate selects `tests/test_usage_controller.py`. That file imports the source `skills/` copy (line 19), has no use of `advance`, and has no installed-provider fixture; those live in `tests/test_usage_progress.py:101-147`. For a source copy `_verify_provider` returns early (`usage_controller.py:1448-1449`). So "in each provider demonstration" is not exercised unless the plan names the fixture move.
- **Parity gate.** The `slow` gate `bash devtools/ci_local.sh parity` runs `plugin_parity.py:1787-1839`, which covers `inspect` and unmeasured walks only (`capture` false). It exits 0 without touching qualification.
- **Pinned hashes.** If the parity cells are extended, the gate fails with "missing or unreviewed" until the hashes and summary at `devtools/ci_local.sh:35-44` are re-pinned. §5 names neither that file nor `devtools/plugin_parity.py`.

**F9. Stale baseline statement (style, low).**
- **Where:** Plan §1, "Released dvtm 0.2.112 governs this milestone".
- **What:** Tag `plugins-v0.2.113` points at the base `a1daff59`, and both manifests read 0.2.113.
- **Recommendation:** Say that 0.2.112 is the installed version, or correct it.

**F10. Scope: one phase holds decisions that are the contract (scope).**
- **Where:** Plan §4, §10.
- **What:** Five items are deferred to spec time: account discriminator, storage and clear interface, lock ordering, startup accounting and recovery transitions. F1 to F6 are exactly these.
- **Consequence:** The plan gate would approve O1 to O5 without the facts that decide whether O1 is achievable. The phase also carries the store, the ledger changes, the model, both installations, documentation and parity.
- **Recommendation:** Settle F1 to F3 in the plan, or split the store and identity work from the `advance` integration.

## 2. Checked and found true

- **Baseline claim:** `drive` (1376) and `runway` (1656) require a local qualified row. Today's first use needs a manual `drive` qualification (SKILL.md:167-171, 375).
- **Route binding:** `route_digest` binds state, repo, branch, trace root and binary inode and mtime (1236-1238). `_Progress.review` refuses a ledger with rows from another branch (1594-1597), which supports §6.
- **#197 behavior as described in §2.6:**
  - Reordering is harmless (sorted digest at 1117; `test_preflight_reordered_catalog`).
  - There is a single retry (1705-1724) and repeated drift stops (1127-1128, 1719-1720).
  - Only `ConfigurationDrift` triggers the retry (1712).
  - The retry is feasible on a hit if the baseline comes from the store (see F1).
- **Publication conditions:** §2.4's conditions match the existing reconciliation at 897-902 and the proof at 1225-1229.
- **Reproduction count:** The "19 cases" are consistent: 6 in T05, 1 truncated-ledger case, and 6 outcomes times 2 providers in `test_desktop_preflight_retry`.
- **Gate commands:** The flags exist: `--parity-base`, `--check --strict`, `--range`, `ci_local.sh parity`.
- **Other references:** The prerequisite corpus path exists. The F6 carryover is recorded as due before the next controller spec gate. The components `coders.controller` and `milestone.grants` exist.

## 3. Could not check

- **Issue #264 and #197 text, and #264's acceptance numbering.** They are not in the repository and network commands are barred. O1 to O5 were judged against the plan's own paraphrase.
- **Real `account/read` fields on Codex 0.179.0** (workspace or plan identifiers). Probes are barred and the corpus holds no account data.
- **The prerequisite directory digest `8a7a921e…`.** The digest algorithm belongs to a helper I did not run.
- **The component-search claim in §1 and the beast-3 run of the 19 cases.** I did not execute either.
- **Which plugin version is installed on this machine or on beast-3.**

VERDICT: CHANGES_REQUESTED
