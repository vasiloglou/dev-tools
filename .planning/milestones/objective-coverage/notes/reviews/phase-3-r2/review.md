All 217 SHA-256 values in the brief match the files I read. Nothing under review was executed, so every finding below is by reading and needs a confirming run on `beast-3`. I ran only `shasum`, read-only `git`, and one standalone hash recomputation of the two runner pins.

## Findings

F1. **Blocking by the round 1 ledger's own reasoning, by reading. The repair of the delegated-range matcher lets a delegated register ruling for this very phase through.** `skills/phase/process-phase/scripts/phase_tool.py:9034-9035`.
- **What is wrong:** the repair added a word gate, so a delegated row is only considered when its decision cell contains `plan(s)` or `approv…`. The gate is fitted to the fixtures: every committed row says "Approve plans …" or "Approve phase-1 plan".
- **Breaking input:** `| DEC-008 | 2026-12-30 | Delegate phase 1 gates | Rule | delegated (auto=true) approved |`, checked for phase `01`, with a valid manual `objective-source` row and note.
- **Returned:** no refusal, because the `elif` is false before `roadmap_delegation_applies` is asked. The manual confirmation is accepted.
- **Expected:** `delegated approval requires independent plan review`. The baseline at `3a1c0da0` raised it for any delegated row naming this phase, and so did the round 1 state.
- **Contract:** `skills/phase/process-phase/references/plan.md:299-301` says a "delegated register ruling for this phase still requires independent comparison", with no condition on wording. Case 5 asks the same for groups and ranges.
- **Other direction, still open:** a delegated row such as `Approve the release checklist` has the word and no phase, so it blocks manual confirmation for every phase.
- **Reproduce:** in `delegated_ranges` (`tests/test_objective_coverage.py:1316-1321`) add `row.format("Delegate phase 1 gates")` and expect the refusal.

F2. **Blocking by the same reasoning, by reading. The restore repair recovers only from a missing DEC row; a harmless reformat of the declaration still cannot be superseded.** `skills/phase/process-phase/scripts/milestone_state.py:988-990`, also `:1003-1005`.
- **What is wrong:** the `successor` and `no_scope_progress` recovery sits only behind `MissingScopeRuling`. The zero-change refusal at `:990` is raised for a historical ruling before any recovery is considered.
- **Breaking input:** ruling 1 approves declaration line L. Ruling 2 is reviewed and re-serializes the same JSON (one added space or sorted keys). Ruling 3 is reviewed and restores L byte for byte.
- **Returned:** `setup` at ruling 3 refuses with `restore the original approved objective declaration`, raised from the replay of ruling 2. The remedy named is what was done.
- **Expected:** `plan_record` `003-plan.md`, as the new `restore` case gives for an outright unauthorized removal. A reformat is now less recoverable than a dropped outcome.
- **Same class, two more exits:**
  - A ruling with a valid DEC that touches a completed phase is refused by `scope_assignment` at `:1003-1005` on every replay.
  - A ruling commit that edits its own pre-existing row is refused as a plain `ValueError`, because the prior register holds every marker.
- **Consequence:** the milestone is recoverable only by rewriting Git history, the consequence round 1 reported. The baseline compared only the first anchor with the current declaration and recovered.
- **Reproduce:** add a case to `scope_transition_case` that writes the same `source` with `json.dumps(source, sort_keys=True)`, rules, restores the original line in round 3, rules and runs `setup`.

F3. **Hardening, by reading, and a regression against the baseline for these inputs. A ruling committed too early still blocks every later ruling.** `skills/phase/process-phase/scripts/milestone_state.py:784-789`; `skills/phase/process-phase/scripts/review_tool.py:4002`, `:4029`, `:4093-4125`.
- **What is wrong:** `UnapprovedPlan` is raised at four sites (missing round, grant, declaration not reviewed, delta). Faults raised inside `history()` are equally fixed by the committed bytes at the ruling's own revision, but stay plain `Stop` and are re-raised as `PLAN_REVIEW`.
- **Breaking input:** `plan-r1` is committed with its reply and the ledger still the template. Ruling 1 is committed. The ledger is then classified and ruling 2 approves the same plan.
- **Returned:** `setup` at ruling 2 refuses with `plan review: retain a classification on the draft`, which is ruling 1's fault. Ruling 2's own replay passes.
- **Expected:** `plan_approved`, as the baseline gave and as the `no-delta` case now gives.
- **Second input:** review settings edited between the round and ruling 1 give `review settings changed before approval` on every later ruling.
- **Why not blocking:** case 5 names "a genuinely unapproved correction", which the `no-delta` case covers. Refusing is right for faults that depend on a movable ref, as `retained_ruling` shows; these two do not depend on one.

F4. **Hardening, by reading. An outcome whose behavior has a pipe inside a code span still has no acceptable owner row.** `skills/phase/process-phase/scripts/phase_tool.py:2148-2165`, `:5080-5087`, `:7364-7366`; `milestone_state.py:733-736`.
- **What is wrong:** two readers disagree. `scope_rulings` now takes cells from `_prove_lines`, which keeps a code span whole. `owner_row` still splits with `decision_cells`, which splits inside it.
- **Breaking input:** behavior ``Stream `producer | consumer` output``.
- **Returned, unescaped row:** `owner_row` sees seven cells and refuses.
- **Returned, row escaped as `\|`:** the span is kept raw with its backslash, so cell 3 does not equal the description.
- **Expected:** acceptance of one of the two forms. Instead the result is `pending …: scope_change_valid` for an exact owner row.
- **Same class:** a replacement behavior ending in whitespace has no acceptable row, as round 1 noted.

## What I checked and found true

- **Lost evidence against invalid attempts, the brief's question.** For the missing-row path the distinction holds.
  - The first judgment reads only the registers at `gate^1` and `gate`, which later commits cannot change.
  - A row withdrawn later fails the second judgment at `:1007`, outside the recovery handler. It cannot be classed as missing, because the approved register holds every marker.
  - The progress window runs from the refused ruling to the next plan record, exactly the span in which that ruling was the latest.
  - A skipped ruling leaves `previous` on the last authorized declaration, so a later ruling must still carry rows naming that plan digest.
  - I found no way to launder a change through the skip.
- **Superseded rulings, fail-open direction.** All four `UnapprovedPlan` sites depend only on bytes at the ruling's revision. `objective_question` reads through `ls-tree` at that revision. A ruling skipped on replay was therefore also refused while it was the latest.
- **Escaped pipe.** The `pipe` case reads correctly: `_inline_row` unescapes `\|`, `decision_cells` keeps six cells, and the physical-line comparison uses the raw row.
- **Granted offline reviews.**
  - `Owner.review` requests, authorizes and invokes through the installed action, then checks the ledger reservation and the packet bytes the client received.
  - `ready` reads the remaining balance from the installation and counts launch lines in the action log.
  - The allowed case, the refusal (`refuse_outside_grant`) and the bypass control (replay of the close request exits 2 with ledger and log unchanged) are all present.
  - I accept the mapping of the controlled reply onto peer metadata, as the brief states.
- **Pins.** My recomputation gives `85ddaa75…e58d1` for the runner and `5b08302b…6a7d` for the 16 dependencies, the committed values. `validate_pins` runs before any launch, reads the pins with `ast`, and the release export now carries `devtools/release_plugins.py`.
- **Paired copies.** The three changed scripts have one hash each across `skills/` and both plugins. `phase_tool.sha256` holds the hash of `phase_tool.py`.
- **New cases.** `test_scope_at_close` now reaches the restore, wrong-outcome, withdrawn intermediate row, malformed declaration, delegated range and branch paths in both packages.
- **Matchers tried, by reading only:**
  - `roadmap_delegation_applies`: `from phase 2 onward`, `phase 0+`, `phases 1-3`, `phases 1 and 3-5`, `phase 2 and beyond`, `after phase 1`, `except phase 3`, a list and a null note phase all apply or fail closed. The failure is the word gate in F1.
  - `scope_rulings`: plain escaped pipe passes; the code-span pipe fails as in F4.
  - `validate_pins`: an annotated or duplicated pin assignment fails closed.
  - `FINDING_LABEL`: this answer follows it.

## What I could not check, and why

- **Any execution.** The brief forbids tests, builds and reviewed code on this Mac, so all four findings are predictions.
- **The journey itself.** Whether the capture entry writes to the action log, and whether the four launches complete inside 720 s, needs the run on `beast-3`.
- **Hosted checks.** No PR has run the pinned runner step.
- **Generated plugins.** I compared hashes of the paired copies but did not run `build_plugins.py --check`.
- **Archive and generated indexes.** I did not read `.planning/reviews/pr-*`, `.devtools/components/` or `reach-evidence.json` beyond their hashes.

VERDICT: CHANGES_REQUESTED
