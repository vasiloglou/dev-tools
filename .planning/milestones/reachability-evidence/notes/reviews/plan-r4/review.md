# Review: plan-r4, the milestone plan and phase-1 spec

**Bytes checked.** Both files match the brief's SHA-256 values at `c4776d762c34`. I compared them with the round-three inputs: the only changes are the two amendments, the F4–F8 carry-forwards and the edits to the provenance and status lines. To keep this review independent, I did not read the `plan-r4/review.md` or `FINDINGS.md` already in the folder.

**Answer.** The owner should not approve these drafts yet. One small plan fix blocks the gate (F1), and one completeness fix should go in with it (F2). Everything else can go to the phase specs.

## 1. Findings

**F1 — blocking (plan). Nothing observable shows that a growth replay ran the changed code.**
- **Where:** `reachability-evidence-plan.md:44`, with `:39` and `phase-1-spec.md:33`.
- **What's wrong:** Amendment 1 lets a replay be checked with "a revision-bound probe of the subject span **or a specific caller site**". It then asks that one head replay "exercise the changed behavior", but never says what counts as exercising it.
- **The data gap:** The phase-1 row passes on only "base span anchors for later probes", plus a function-level `source span` and line counts. No row carries the head-side added-line anchors a growth probe would have to hit.
- **Consequence:** Suppose a function gains 30 lines inside a new `if flag:` branch. A head replay that enters the function and returns its expected outcome is accepted, because the caller site or the function span shows a hit, even though no added line ran. That falls short of row one's "growth still requires evidence of the changed behavior", and C1 is not met for growth.
- **Repro:** I found this by reading the plan and spec; I ran nothing.
- **Suggested fix:** For growth, require a probe hit on at least one head line added by the comparison. Have phase 1 emit those added-line anchors in the row.

**F2 — completeness (plan, small). The acceptance tests for both amendments live only in the phase-1 spec.**
- **Where:** plan `§1` lines 13–19, `§4` line 67, `§9` lines 88–90; spec line 47.
- **What's missing:** Plan §9 has no tests for:
  - a controlled non-hit compared with an uninstrumented run;
  - a failed trace positive control;
  - a growth replay that misses the changed code;
  - a deletion that has a static witness but no head replay;
  - whether the old span of a partial deletion was observed;
  - a whole-snapshot overload limitation;
  - an unknown cause code;
  - fallback chosen from the exit code or message text alone.

  Neither §1 nor §4 lists the typed cause codes as a phase-2 deliverable.
- **Where the tests sit instead:** Spec line 47 says "Phase 2 tests must…". But that spec puts the evidence work out of scope (line 51), and it can be amended at its own gate.
- **Consequence:** A phase-2 spec written from §1, §4 and §9 could meet every listed plan obligation and still leave out the amendment tests. The criteria behind C1 and C2 exist, but in a document that does not govern phase 2.
- **Suggested fix:** Move those test sentences into §9 and add the typed failure codes to §4 phase 2.

**F3 — hardening (phase-2 spec). A whole-snapshot limitation on the base hides whether a root is missing.**
- **Where:** plan:33 (readiness resolves every root on the cumulative base) together with plan:46 (the limitation route opens only after readiness).
- **Reproduced:** I ran the released worker under Python 3.12 on a scratch package containing a valid `typing.overload` pair:
  - entry `a:main` → `incomplete`, "multiple definitions of a:f";
  - entry `a:missing_root` → the same output.

  The index fails before any root is checked (`python_reach.py:126`, then `:1003`).
- **Consequence:** If roots are resolved through the analyzer, an overload anywhere on the base leaves two bad options. Either the gate refuses, which contradicts the scoped route, or it skips the missing-root check.
- **Suggested fix:** The phase-2 spec should resolve logical roots with the Python AST producer, independently of the analyzer's index.

**F4 — hardening (phase 2). A pull request can switch off static investigation on its own head.**
- **What happens:** One added `@overload` makes the whole head snapshot a limitation, as F3's repro shows. Every head-side investigation, including R3's check of new dependencies for growth, then moves to the behavioral route.
- **The gap:** Plan §6 surfaces self-relaxations of the threshold and roots, but not a limitation the change itself introduces.
- **Consequence:** A pull request that introduces the limitation loses the new-dependency investigation for all its growth subjects, and the gate says nothing about it.
- **Suggested fix:** Surface any limitation present on head but absent on base for review, as §6 does for policy changes.

**F5 — hardening (phase-1 spec, phase boundary). R1's phase-local comparison still reads literally, and its owner is unclear.**
- **Where:** plan:27, spec:43.
- **What's wrong:** R1 still says to compare "the recorded phase-start revision to its head". After a rebase, that literal rule charges upstream deletions to the phase (round-three F4). The spec defers the fix to its own gate, but:
  - `classify_changes` is pure, and "the caller resolves §2 R1";
  - phase 3 owns the wiring at phase completion.
- **Consequence:** The rebase and merge fixtures the spec requires test a caller that phase 1 does not deliver.
- **Suggested fix:** Note in R1 that the phase-1 spec refines this rule. Name which phase owns the caller.

**F6 — hardening (phase 2). Receipt reuse and verifier re-execution pull against each other.**
- **Where:** plan:27 allows reusing a receipt when its inputs match; plan:48 says "the trusted verifier re-executes it".
- **Consequence:** It is unclear whether a behavioral replay runs again at every gate. That decides both the cost and whether a flaky replay that passed once can be reused.

**F7 — style. The plan says "released analyzer", but phase 2 must change it.**
- plan:9 says "Use the released Python/GND analyzer". Phase 2 must modify the worker anyway, for the typed cause codes and the evidence export (§3).

## 2. What I checked and found true

- **Missing engine, unknown root and unsupported target are indistinguishable today.** I ran the released worker and saw:
  - missing engine: "No module named 'gnd'";
  - unknown root: `nope:main`;
  - unsupported targets: `a:C.m` and `a:C`.

  All exit 2 with the same `incomplete` envelope through the single catch at `python_reach.py:1092`. The wrapper at `components_index.py:2793` folds worker crashes into that envelope too. Amendment 2 closes this correctly: codes must be typed where the failure happens, unknown codes refuse, and the exit code or message text alone cannot select fallback.
- **The enclosing-target route.** The analyzer supports `a:f`, `a:<module>` and `file:` targets, but not classes or methods. So the nearest supported enclosing target for a method is its module, and the plan correctly says that witness counts only for that target, with behavioral replay still required.
- **Other R3 safeguards are present:**
  - every deletion needs a head replay, even with a witness;
  - a retirement needs a positive control and a specific expected outcome;
  - an empty root set never counts as success;
  - the engine control is independent of project roots;
  - an infrastructure failure cannot be cleared by fallback.
- **Policy and replay safeguards.** The policy uses positive clauses only, completeness is checked in the verifier, proof requests are batched, and an irreducible proof-limit refusal stays non-green. These address round-three F6. Both negative replay controls (round-three F7) are recorded in §3.
- **Earlier findings.** Round-three F5 is fixed: replacement and retirement now belong to phase 2. Round-three F8's recap is fixed.

## 3. What I could not check

- **The GND engine.** It is not installed here. Installing it would change the machine, which this read-only review rules out. So I did not reproduce the witness limits, the proof-replay exit codes, the why-not output or the behaviour of the policy model.
- **The phase-2 and phase-3 interfaces.** Their specs do not exist yet.
- **Cost.** I could not measure the number of replays per root, subject and revision on representative pull requests.

I left one scratch directory outside the repository, `/private/tmp/plan-r4-probe` (the overload repro). It is safe for you to delete.

VERDICT: CHANGES_REQUESTED
