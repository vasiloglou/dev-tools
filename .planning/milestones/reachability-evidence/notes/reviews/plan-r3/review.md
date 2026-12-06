I reviewed the plan against `c4776d7` and the pinned GND. My recommendation is **changes requested**: two gaps in the plan itself change gate outcomes and need a sentence or two each before approval. The other findings can go to the phase-1 and phase-2 specs.

Both file hashes match the brief, and HEAD is `c4776d762c34`.

## 1. Findings

**F1 — Plan blocker. The behavioral fallback never says what the test or trace must show, so many required rows have no meaningful evidence.**
- **Where:** `reachability-evidence-plan.md:35`, `:39–41`, `:44`; `phase-1-spec.md:47` (A1).
- **What's wrong:** The plan makes every combination of required root, subject and side its own obligation (line 39: "Other unanswered required relationships retain separate obligations"). Each one with no witness needs "a focused test or trace exercising the relevant behavior". The plan never defines "relevant". Two common cases have no relevant behavior to exercise:
  - a root that really never uses the subject;
  - a deletion of truly dead code.
- **What someone would see:** Either such rows can never be satisfied, which breaks line 5 ("supplying adequate evidence must allow both to succeed"). Or they are satisfied by an empty check, such as "it exists at base, it raises AttributeError at head". That check is just the Git deletion, which line 33 rejects for roots but nothing rejects for subjects. In that case the spec's A1 test that "an unrelated test cannot discharge it" has nothing to test against. The fallback then gives no protection in the case it exists for: a deletion hidden behind general gaps.
- **How to reproduce (by reading):** Round two's own example is the build_plugins root against the target `release_plugins:main`: exit 0, no witness, 226 general gaps.
  - `grep -n release_plugins devtools/build_plugins.py` finds only a comment at line 39. The two are unrelated.
  - Under rulings 1 and 3, this row still needs a disposition and a replayed behavior check.
  - No behavior links that root to that target.
- **Fix:** Say in the plan what the observation must establish for each subject kind. One option: a trace entered through the named root, with the subject's span or caller site seen on the side in question. Also give an explicit route for roots that are not linked to the subject.

**F2 — Plan amendment. The pinned worker can't tell the decision table's rows 3 and 4 apart, and legal code can block the gate for good.**
- **Where:** plan `:41–42`, `:52`; `python_reach.py:125`, `:993–996`, `:1092–1094`.
- **What's wrong:** Row 3 allows a fallback and row 4 forbids one. The worker reports every failure the same way: exit 2, `status: "incomplete"`, and a free-text reason. I ran it under Python 3.13 (from the GND venv, which lacks the pinned GND) and got:
  - unsupported symbol: `"unknown target: build_plugins:Nope.method"`, exit 2;
  - missing engine: `"cannot import name 'api' from 'gnd'"`, exit 2;
  - legal Python using `typing.overload` (pydantic/v1): `"multiple definitions of _hypothesis_plugin:_registered"`, exit 2.
- **What someone would see:** The duplicate-definition check fails the whole source snapshot, before GND runs at all. Suppose a PR adds `@overload` definitions at module level to any file in scope:
  - The readiness check passes on base, then every query on head fails.
  - If that counts as row 4, the gate is red with no possible remedy, which contradicts line 5.
  - If it counts as row 3, the enclosing query fails too, and only the behavioral replay is left.
  - Python would be sorting failures by matching message text.
- **How to reproduce:** pipe a JSON payload into `python3.13 -I skills/components/scripts/python_reach.py`, as I did above.
- **Fix:** In §3, give phase 2 a typed failure interface alongside the evidence export, and say which row a whole-snapshot extractor refusal belongs to. Adding typed failures doesn't expand extractor precision, so it doesn't conflict with D4.

**F3 — Phase-2 spec issue, with a plan clarification. It's unclear which decision-table row applies to subjects smaller than a function.**
- **Where:** plan `:39–41`, `:46`; spec `:33`, `:39`.
- **What's wrong:** The spec routes `removed_arm`, `removed_lines` and `declared_removal` to the enclosing function. That function is supported and usually reachable, so it could fall under:
  - row 1: witness plus disposition is enough; or
  - row 3: "a witness for the enclosing target is evidence only for that target", so a behavioral replay is also needed.
- **What someone would see:** The same evidence passes or fails depending on which reading phase 2 picks.
- **A related point the owner should know about:** Deleting reachable code needs only a witness and a written disposition (row 1, §9 "a reachable deletion with a caller disposition"). Deleting unreachable code needs a replayed test. The riskier deletion carries the lighter evidence requirement.

**F4 — Phase-spec issue (hardening). The phase-local comparison picks up other people's deletions after a merge or rebase.**
- **Where:** plan `:27`.
- **What's wrong:** The local diff is a plain comparison from the recorded phase-start revision to head. R1 handles a moved merge base only for the cumulative comparison.
- **What someone would see:**
  - If the branch merges an updated target mid-phase, `git diff <phase-start> HEAD` contains deletions made upstream. The phase gate then demands evidence the phase didn't create.
  - After a rebase, the phase-start commit is no longer an ancestor.
- **How to reproduce:** By reading only; this follows directly from how Git diffs two revisions. I didn't run it because the review is read-only.

**F5 — Phase-1 spec issue. The proposed interface has no way to declare a root replacement or retirement, so test V1 can't be written against it.**
- **Where:** spec `:33` and `:47`.
- **What's wrong:** `classify_changes(base, head, *, policy, declared_removals=())` takes no declarations of root replacement or retirement. None of the row kinds covers a root transition. Yet V1 requires "replacement and retirement as distinguishable inputs", and plan line 33 requires an explicit replacement or retirement row.
- **What someone would see:** Phase 1 either can't meet V1, or quietly adds an interface the owner never approved.

**F6 — Constraint on the phase-2 spec. GND's certificates limit what the "single executable policy decision table in GND" can contain.**
- **Where:** plan `:54`; pinned GND witness contract (gnd-public@391db8d, `src/gnd/skills/gnd-export/references/witness-contract.md`).
- **What's wrong:** Certificates refuse negative premises and aggregates, and cap a request at 256 targets and 10,000 nodes.
  - Rules like "a fallback cannot clear an infrastructure failure", or "all required rows satisfied", can't be derivations with a witness.
  - A large PR that has adequate evidence hits a resource refusal. Line 54 treats that as non-green.
- **Fix:** Restrict the GND rules to positive ones. Treat exclusions as Python preconditions or positive facts. Batch witness requests by target. The overall "everything satisfied" check stays in Python.

**F7 — Completeness / accuracy. The scratch probe at line 56 proves less than it seems to.**
- **What's wrong:** Per the pinned contract, exit 3 means "binding-stale", a changed bound input. A forged proof gives exit 1. Removing a premise from the population changes the bytes the certificate is bound to. So that probe tested the digest check, not the kernel rejecting a bad proof.
- **What someone would see:** Tampering tests written to expect 3 would pass without the kernel ever checking a forged proof.
- **How I checked:** By reading only.

**F8 — Style.** Spec line 43 lists only "the four plan rulings", while spec line 7 says it carries both rounds of rulings. There is no observable consequence.

## 2. Checked and found true
- **Plan line 52 is accurate.** The worker writes the population to a TemporaryDirectory that is deleted, and keeps only the source sites projected from the certificate (`python_reach.py:846–903`). A phase-2 export is genuinely needed.
- **GND has the needed calls.** The pinned API exports `witness`, `replay` and `why_not` (gnd-public@391db8d `src/gnd/api.py:114–127`).
- **Row 2 matches the worker.** The worker's per-root `unproved` reasons are "target-linked gap", "only general gaps" and "no modeled path" (`:1038–1046`).
- **Row 3 works for methods.** Method targets are refused, while `file:` and `<module>` targets are accepted (`:993–996`).
- **Dead-code findings stay advisory.** The candidates report sets `advisory: true` (`:1078`). Line 54 keeps candidate labels out of the satisfaction rules. Line 46 says the gate judges evidence and the owner decides on deletion.
- **All six round-two findings are addressed in the text:**
  - F1: no route by owner ruling alone (line 44);
  - F2: root transitions (line 33);
  - F3: the per-root table;
  - F4: receipts invalidated by unrelated analyzed changes (line 27);
  - F5: the agreement wording (line 27);
  - F6: left to the spec gate (spec line 39).
- **Policy is consistent.** It is pinned to the base and applied going forward (lines 25, 29, 72, 68).

## 3. Could not check
- **I couldn't run the pinned GND.** It isn't installed. The local `gnd` clone is at `80fdf19` and has no `gnd.api`. The commit `391db8d` isn't in `vasiloglou/gnd`; I read its source from `gnd-public` via `gh api`. So the replay exit codes, the scratch probe and the why-not limits are checked by reading only.
- **dev-tools' configured roots don't exist yet**, so I couldn't count obligations per PR.
- I didn't run Git experiments for F4 because the review is read-only.

**Recommendation to the owner:** Don't approve yet. F1 and F2 need short amendments to the plan text. F3–F7 can be assigned to the phase-1 and phase-2 specs.

VERDICT: CHANGES_REQUESTED
