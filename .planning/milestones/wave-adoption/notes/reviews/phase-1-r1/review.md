**The working tree no longer holds the bytes this brief names.** All 54 hashes matched when I started. At about 22:59 UTC, mid-review, someone edited the working tree, and by 23:01 UTC `plan-r1/review.md` had grown from 0 to 8,252 bytes. The files that now differ are:

- `skills/phase/process-phase/scripts/phase_tool.py` and its `plugins/dvtp` copy
- `skills/components/scripts/ontology_admission.py` and both plugin copies
- both `phase_tool.sha256` files
- `tests/test_tools.py` and `tests/test_ontology_admission.py`
- `.devtools/ontology/REVIEW.md` and `.devtools/components/modules/skills.md`
- `plan-r1/review.md`

This review is of commit `2c579482eb38`, whose blobs are the bytes the brief hashes. Checks after 22:59 read from that commit with `git show`. The uncommitted edits are unreviewed, and I did not read the new `plan-r1/review.md`.

## 1. Findings

**F1. A phase reaches complete with no adoption receipt (C1, "retains audit provenance").**
- Where: `skills/phase/process-phase/scripts/phase_tool.py:3732-3737` and `cmd_complete` at `:4165`.
- What is wrong: the receipt is read once, at `advance --to implemented`. Nothing at `verified` or `complete` requires it to exist or be committed, and `STATE.md` gets no pointer to it.
- Evidence in the change: the committed fixture reaches `complete` without a `commit(project)` after `wave-adopt` (`tests/test_tools.py:4541-4561`), so the receipt and the transition are untracked throughout.
- Consequence: after `implemented`, the only durable trace is the DEC row. The `audits_run: false` statement lives in an untracked file and in one line of command output.
- Reproduce: insert `receipt.unlink()` before `tests/test_tools.py:4560`. By reading, `complete` still exits 0. Not run.
- The uncommitted edits add `require_retained_adoption`, which appears aimed at this; those bytes are unreviewed.

**F2. The verifier cannot tell an independent ruling from one the author wrote (C2, "independent").**
- Where: `skills/components/scripts/ontology_admission.py:83-100`.
- What is wrong: a ruling is a pure function of its mapping. Run in memory: I changed the `phase.state` locator digest, computed a fresh ruling naming reviewer `vasiloglou`, and `verify_review` accepted it under the repository policy.
- In this change: the `bootstrap-phase.state-2` and `bootstrap-components.ontology-2` rulings arrive in `93ccbe13`, credited `Coded-By: codex/gpt-6`, the same commit that changes the source they cover. `REVIEW.md:58` says the locators "were refreshed".
- Mismatched identifiers: `REVIEW.md:70-71` give the reviewed drafts as `aaea4cbb…` and `33e76a79…`. The committed policy and mappings are `dd5dbe21…` and `8dac778b…`.
- Consequence: the repository does not show that the owner ruled on the committed bytes of those two claims. Removing signatures is the owner's ruling; what is missing is the plan naming this residual. Plan §7 says the independent reviewer requirement is not retired, and §6 lists no control for it.

**F3. No committed test refuses on reviewer authority.**
- Where: `ontology_admission.py:83-93`; `tests/test_ontology_admission.py` at the pinned commit.
- What is wrong: `require_reviewer` is now the only independence control. No test supplies an expired window, a same-harness reviewer or an undelegated author. The only invalid-ruling case is a changed digest (`:105-110`).
- Consequence: by reading, deleting the `require_reviewer` call from `verify_review` leaves the committed suite passing. The spec's "A script change comes with a test" is not discharged for it.
- The function itself behaves correctly in memory on all those cases. The uncommitted edits add two such tests.

**F4. The diff is under review before the plan or spec has a ruling.**
- Where: `wave-adoption-plan.md:7`, `phase-1-spec.md:3-5`, `plan-r1/`.
- What is wrong: the code was committed at 22:48:52 UTC, `plan-r1` started at 22:50:16, and the plan and spec were committed at 22:51:02 saying their review is pending. This round started at 22:52:50 with `plan-r1/review.md` empty and its ledger unfilled.
- Consequence: the change holds no plan-gate ruling and no spec owner-gate ruling, yet the spec is defined as approved before any code is written. The plan discloses the order; it does not record a ruling that accepts it.

**F5. The reviewer-ID pattern is left over from the signers file.**
- Where: `ontology_admission.py:89`.
- What is wrong: `[a-zA-Z0-9_.@-]+` was the grammar of an `allowed_signers` line. `docs/ontology.html:40` says to authorize "a distinct person or harness" and states no ID grammar.
- Input: a policy with reviewer `"Jane Doe"`, harness `human`, a current window and a delegated author.
- Returned: `Pending: no independent reviewer authorization for Jane Doe`. Expected: accepted, or a message naming the ID format. Run in memory.

**F6. After an adoption, a later gap wave cannot be audited.**
- Where: `phase_tool.py:3292-3310`, read at `:3732`.
- What is wrong: the receipt is consulted only when its file name equals the current tip. `wave_previous` never reads it.
- Consequence: after `implemented → gaps_found → plan_approved` with a new plan, `wave-start` for the new wave fails on the earlier waves' missing acceptance. The only route is a second adoption, so the gap work also runs no audits.
- Read only, not run. Issue #120 does not ask for this.

**F7. Style: wording that still describes signing.**
- `ontology_admission.py:187`: "manual sources need signed evidence".
- `.devtools/components/COMPONENTS.md:535`: "signed ownership reviews".
- `.devtools/ontology/REVIEW.md:60,62`: "signing", "signer"; `:3` still says admission is pending.
- `docs/ontology.html:78`: section id `sign`.

## 2. What I checked and found true

- **Rulings bound to source.** At `2c579482`, all 20 mappings resolve to a distinct committed ruling, `check_mapping_review` accepts each, and every evidence digest equals the SHA-256 of its source blob.
- **Edited mappings refuse.** The committed `phase.state` ruling refuses a mapping with an edited locator digest or an edited assertion ("ruling does not bind the selected mapping").
- **Census.** `selected_scope` on the repository policy gives 2,351 tracked paths, 46 governed, each with exactly one disposition.
- **Admission state.** The local state under the Git directory shows `wave-adoption` and `wave-adoption/phase-1` admitted, and `verified.json` at revision `2c579482` with 46 sources. I read this and did not run admission.
- **No SSH left.** No `ssh-keygen`, `public_key` or signature handling remains in `ontology_admission.py`. A leftover `public_key` field in a policy is ignored.
- **Marker matcher.** I ran `approval_markers(cells[2], "wave-adopt PHASE_ID [0-9a-f]{64}")` with `decision_cells` on 22 rows:
  - Accepted: plain five-column row, code span, bold, trailing period, link text, escaped pipe in an earlier cell, the three-column fixture row.
  - Refused: `~~` and `~` strike, `<del>`, `<s>`, HTML comment, marker in the Reason or Date cell, two markers, a pipe inside a code span, uppercase hash, double space, non-breaking space, phase `13.50`.
  - No breaking input found. A blank "Approved by" cell is accepted, as the existing DEC gates do.
- **Adoption logic, by reading.** The marker binds phase, ref, reviewed head and plan-set digest. `wave_decision` with `wave_supervisor_paths` allows exactly one new DEC row and keeps every old line. The tree difference must be `DECISIONS.md` alone. The gate recomputes the whole receipt, so an edited receipt refuses.
- **Other matchers, read only.** The `changed.split("\0")` comparison reads NUL-delimited git output, which is the right tool. `paths != sorted(tracked)` demands code-point order where the docs say only "sorted order"; I built no breaking input, so that is style.
- **Fixture shape.** Fourteen plans, seven waves, one admission and zero acceptances, matching issue #120, which I read with `gh issue view 120`.
- **Versions and copies.** Both plugin manifests say 0.1.86, and `phase_tool.sha256` equals the SHA-256 of `phase_tool.py` at the pinned commit.

## 3. What I could not check

- **No test was run.** This session was read-only, so I created no scratch repository and ran neither the 13.5 fixture nor the admission tests. C1's "reaches complete" rests on reading, and F1 and F6 are unrun.
- **Full `verify`.** It writes state under the Git directory and materializes a temporary checkout, so I ran its parts in memory instead.
- **`build_plugins.py --check`.** It exited 0, but against the working tree after the concurrent edits, so it says nothing certain about the pinned commit.
- **The component index, commit-range and rules gates.** Not run.
- **Who wrote the two `-2` rulings, and what the owner saw.** The repository does not record either.
- **The author's own gate results.** The change retains none to compare against (plan §8).

VERDICT: CHANGES_REQUESTED
