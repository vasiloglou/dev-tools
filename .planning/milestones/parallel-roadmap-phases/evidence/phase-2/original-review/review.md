All 39 SHA-256 digests in the brief match. Nothing was executed here: every finding below is from reading, with inputs for the driver to reproduce on beast-3. Line numbers are in `skills/milestone/process-roadmap/scripts/dispatch.py` unless a file is named; the two plugin copies are byte-identical by digest.

## Findings

### Required repairs

F1. **Blocking — an interrupted publication cannot be recovered after the first one (C3).** `integrate_phase` 835–863, `refresh` 1178, effects at 898–903.
- **What is wrong:** if the run stops between `update-ref` (898) and the book update (903), resume takes the replay path with `merge == expected_tip`. It then calls `available(..., tip=merge)` (860). The book still pins `.planning/ROADMAP.md` and `STATE.md` at the previous merge, the new merge changed both, and `refresh` raises `Wait("refresh …")`.
- **Consequence:** every resume exits 1 with `17.3 phase-1 held uncertain worker effects`. The ref is published, the owner row stays held with the shared files reserved, and later publications are blocked on `path .planning/ROADMAP.md`.
- **Reproduce:**
  1. `host = numbered_integration(s, dispatch_api, ("17.2", "17.3"))`.
  2. Patch `dispatch_api.PhaseContext.check_tip` to raise `Held` once, the first time `expected == host.accepted["17.3"]["merge"]`. That is the call at line 900.
  3. `host.execute()` should exit 1 with `integration` at that merge.
  4. Append `dict(ticket=host.tickets[-1], slot="17.3", state="stopped", settled=True)` to `host.operations`, set `host.prepare_integration = host.attach`, and run `host.execute("resume")`.
  5. Expected: exit 0, `17.3 completed`, `released == ["17.2", "17.3"]`, no owners. Predicted: exit 1 on every resume.
- **Control:** the same injection with keys `("17.1",)` in a fresh repository should exit 0, because nothing is pinned yet. `test_selected_phase_recovery_published` only covers that first-publication case, and only a lost release.

F2. **Blocking — writer pins outlive the run, so a later run cannot publish (C2).** 902, 1216–1219, 1178.
- **What is wrong:** each merge pins every changed path, including ROADMAP and STATE, in the shared book's `accepted` map. Nothing in phase mode retires or advances a pin (`evidence=None` on every call).
- **Consequence:** once ROADMAP or STATE changes outside a run, or the integration branch is squash-landed, every later publication in that repository raises `Wait("refresh .planning/STATE.md")`. Workers run and are charged, then each is held.
- **Reproduce:**
  1. Run `numbered_integration` for `17.1` to exit 0.
  2. In the root: `git merge --ff-only integration`, add a line `team: x` to the STATE front matter, then `phase_save`.
  3. Start a second run at the new head: `run_id="run-249"`, `integration_ref="refs/heads/integration-2"` created at that head, `selected=["17.2"]`. `numbered_supervisor` hard-codes the ref and run ID, so it needs parameters.
  4. Expected: exit 0, `17.2 completed`. Predicted: exit 1, `17.2 held uncertain worker effects`, `integration-2` unmoved.

F3. **Required — a reserved new topic whose setup never happened cannot be settled (C3, P31 "interrupt at launch").** `launch` 618–643, `finish` 663–666, `audit_phase` 764, `checkout` 936.
- **What is wrong:** any failure after `host.reserve` holds the row and keeps the slot. On resume, `finish` requires `audit_phase`, which requires the checkout directory to exist. The milestone route has `retire_unused` (1682) for this case; the phase route has no equivalent.
- **Consequence:** the charge and reservation are stranded, and the phase reports `held reservation` on every later run.
- **Reproduce:**
  1. With `numbered_supervisor`, set `host.reserve = lambda t: seen.append(t) or "slot"` and `host.setup = lambda t: False`, and record calls to `host.release`.
  2. `host.execute()` should exit 1.
  3. Append `dict(ticket=seen[0], slot="slot", state="stopped", settled=True)` and resume.
  4. Expected: one `release("slot")`, empty owners, exit 0 with a wait. Predicted: exit 1, no release, row still held.
- **Related, inherited from the milestone route:** a stop between the book reservation (609) and `host.reserve` leaves a row with no host operation, and every resume then fails `operation inventory` (1644).

F4. **Completeness — the decisive observation is proved on a path production cannot reach (C1).** Test at `tests/test_process_roadmap.py:3371–3392`.
- **What is wrong:** `test_selected_phase_dispatch` (P21–P23) subclasses `PhaseContext`, never calls `bind`, and replaces `launch`, `settle` and `phase_observation`. It therefore runs with `integration == "HEAD"`, which `execute_phases` never does. The `"HEAD"` forks at 359, 410, 421–427, 479–484, 491 and 523 exist only for this test.
- **Consequence:** no test runs two real tickets concurrently through `launch`, `finish` and `integrate_phase`. The bound tests use `workers=1`, or exit 2 before launch. The case of a sibling finishing with `tip=base` after another merge landed is unexercised; I traced it by hand and found no break.
- **Needed:** one bound test with `workers>=2`, 17.2 landing first and 17.3 starting from that merge while 17.1 is live. Then remove or justify the `"HEAD"` mode.

F5. **Completeness — the spec's own model rule is not discharged.** Spec §4 requires a new model operation for new multi-fact decisions about phase acceptance or recovery. The diff adds both as `need(...)` chains (acceptance 876–881, recovery 688–691 and 1652–1667) and does not touch `phase-preview/model.orm.json`. Either declare the operation with its comparison, or record why these are not such decisions.

### Optional hardening

F6. **A rejected candidate keeps the shared files reserved.** Line 862 widens the row to include ROADMAP and STATE, and no failure path narrows it back. With `workers=2`, keys `("17.1", "17.2")` and `verify_integration` false for 17.1 only, 17.2 is predicted held on `path .planning/ROADMAP.md` although its candidate is valid.

F7. **A wait before any effect exits 1 as "held".** `execute_phases` 1995–1996 maps `Wait` to exit 1, while `dispatch.md:262` and `SKILL.md:41` say waits exit 0. Input: `phase_observation` returning a stale `head` on `run` gives `held stale phase observation`.

F8. **The nonbreaking-space repair matches one code point.** `roadmap.py:1021` accepts `team\u00a0lead: x`, but `team\u202flead: x` (or U+2007, U+3000) still returns `error invalid-roadmap`. State the rule as NBSP-only or cover the class of visible spaces.

F9. **Bound status refuses a proxying host.** `roadmap.py:1565–1568` uses `getattr_static`, which is shaped by the test's `Mock()`. A host that serves `saved_run` through `__getattr__` gets `error invalid-option`, while `resume` accepts the same host.

F10. **A direct commit on the integration branch exits 2 instead of holding.** Line 450 unpacks three values, so a single-parent commit raises `ValueError` and `execute_phases` reports `error invalid phase request or authority` rather than `held unrecognized integration`.

F11. **Preview and run disagree on a colon in a scope path.** `phase_path` accepts `src/a:b/` and preview offers a slot; `admit` (470) raises `Invalid`, reported as `held invalid reservation or authority` with exit 1.

## Checked and found true (by reading)

- **Publication guard:** the merge must have parents `[integration, topic]` in that order, and the ref moves only by compare-and-swap against the expected tip. `check_tip` refuses an integration branch that is protected or checked out in any worktree. Outside the shared files, the merge may change only the worker's audited paths.
- **Evidence before publishing:** the candidate merge is re-evaluated; the phase's own proof must be valid at the merge and no other landed phase may become stale.
- **Worker checks:** attest and local-close require the tested revision to equal the current one, and regression requires a clean tree. The schedule fingerprint is bound to the grant, and the work-unit naming matches `usage_controller.py:1066`.
- **Legacy routes:** the `coordinate` refactor preserves the milestone call order; the `refresh`, `saved_owners` and `release_stopped` changes are gated on `PhaseContext`. The worker branches only on `grant["workflow"] == "phase"`.
- **Refusals:** Claude and no-supervisor requests exit 2 before `PhaseContext` is built.
- **Matchers tried:**

  | Matcher | Input | Result |
  |---|---|---|
  | `phase_request` argv parser | `status --harness --run-id`; `--workers 2` with no operation | both refused |
  | `RUN_ID`, worker-count regex | flat tokens | whole grammar, fine |
  | slug from `key.replace(".", "-")` | `17.1` against `17.10` | distinct slugs |
  | folder check `startswith(key + "-")` | `17.10-x` for key `17.1` | refused |
  | `r[7:]` on worktree records | detached worktree | no branch line, fine |

## Could not check

- Nothing was run, so F1–F3 and F6–F11 are predictions; the six gate commands were not re-run.
- The trusted host's `prepare_integration`, `verify_integration` and `replay` are stubbed in every test, so the decisions, requirements and catalog recomputation has no evidence in the product.
- The `.devtools/components` and `reach-evidence.json` regeneration was taken on the digest only.
- The docs pages were skimmed, not rendered.

VERDICT: CHANGES_REQUESTED
