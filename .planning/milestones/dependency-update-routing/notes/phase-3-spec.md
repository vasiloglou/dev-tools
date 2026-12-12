# Phase 3 · Compare ordinary steering with verified notices

## 2. Provenance

2026-12-11. The amended [plan](dependency-update-routing-plan.md) §§0–10 and R1 and R2 records define the scorer, pilot and experimental boundary. Retain a negative or inconclusive result.

## 3. Obligations

- Plan §§0–4, §6 and §9. Compare paired native Codex delegation and coordinator notices using R2. Keep a single implementer for description only. Independently judge every slot, including failures. Record the selected baseline for C3.
- Plan §8 and §10. No launch until local controls, command freeze, authorization and subscription checks. One attempt per slot. No peer arm. Keep private session metadata outside Git.
- Plan-r3 F1, F2 and F3. Preserve all attempts, separate missing observations from inapplicability and count only assignment-to-result resources. Include tests of threshold arithmetic, missing evidence and post-run costs. R4 alone integrates or retires the result and runs two compatibility checks.

## 4. Standing rules

- **A. Authority** — a serial driver controls the checkpoint and application of worker edits. Neither worker may change the treatment, controls, review or rulings.
- **B. Evidence** — hash exact UTF-8 JSON bytes. Preserve attempted slots immediately. Use independent tests on worker output and a masked frozen review for each slot.
- **C. Comparison** — paired fixtures, identical role prompts, fresh worker threads, reversed order across fixtures. No tuning after launch.
- **A script change comes with a test** — test schedule, worker event parsing, pilot steering, run accounting, summary and refusal to repeat against fakes in tests/test_dependency_trial.py. Exercise the normal run path in tests/dependency_trial.py before live use.
- **The plugins are rebuilt, and released under a new version**, **Shared skills stay general**, **The page that describes it is updated too**, **Both agents read the same file** and **Captures on the site are real output** — test-only controller and measured milestone evidence, no shipped change or site capture here.
- **A wording change says what prompted it** — document the precise clock and review boundaries prompted by plan-r3.

## 5. Goal

Account for 18 attempted slots and compute the plan's decision, including unknowns and relay ratios. Exit 0 for the focused tests and local gates. An implementation failure is a trial result, never permission to silently replace a slot.

## 6. Experimental design

Use a small Python coordinator around native Codex app-server threads and the R2 Pilot. The coordinator delegates assignments and steers continuations. It is deterministic and consumes zero model tokens itself. Use the same app-server client in all arms. Explicitly describe the limits of controller-driven delegation. Use a separate immutable filename for each publication, with no case aliases. No other agent role and no private project context.

Use the actual R1 output/v1.json and v2.json bytes (`label` becomes `name`). The consumer edits a JSON field mapping for extracting the x value. In the dependent case the producer changes output, in the independent case metadata changes and output stays at v1. The reader owns only the output mapping. An implementation is a declarative edit to an independent JSON mapping, never executable model text. Freeze initial, expected and submitted bytes separately. The driver applies a proposed edit before independently checking it. Do not replace a worker answer with the oracle.

Use six blocks, repeats 1–3 on each fixture. In each block attempt single first. Alternate native-first for odd dependent repeats and even independent repeats, routed-first otherwise. Do not overlap slots. In the single arm one implementer gets both assignments. In the paired arms start two native worker threads concurrently, with a producer assignment and a reader preflight on v1. At the same barrier after both replies commit the verified producer edit. Deliver native steering offered by the producer in either arm. Permit a producer to signal a change to the reader. Keep that choice and prompt identical. Before the reader edits, resume the same reader thread. Add only the R2 notice and verified current artifact when an affected assignment receives a notice in the routed arm. Perform the R2 verification even if a notice is missed. For independent work do not send an unrelated change. Use the same schema for final reader field and digest used. The reader can return its original verified digest. Record both publication and first verified use of the new artifact against the same monotonic clock. A stale attempted edit counts even if later rejected. Require a current reported digest for integration and a reader field actually matching the pinned contract. Preserve any disagreement or failure as a separate outcome.

Use Codex CLI 0.174.0 app-server --stdio with gpt-6.2-sol, low effort, ChatGPT login only, approval never, read-only sandbox, ephemeral fresh threads in an empty private directory. Disable hooks, apps, MCP providers, web and unneeded worker tools. No credentials in prompts or Git. Require one constrained JSON reply per worker turn and no tool activity. Use the local app-server schema for thread/start, turn/start with outputSchema and token notifications. Fail closed on timeout, wrong model or bad event identity. Preserve failure, no paid route or automatic trial retry. No unbounded clocks. Stop on a provider billing or authorization error. Use a private append-only journal or exclusive slot reservation for safe continuation. No hidden live tests.

Record assignment ID, fixture, repeat, treatment, status, attempt, ordered observations, hashes, redacted edits, publication and relay timestamps, verified use, stale edits, displaced or duplicate changes, retries, missed dependencies, message count, cause of each redo and test exits. Measure elapsed time from assignment to last implementation response or failure. Include both workers' final cumulative tokenUsage.total.totalTokens exactly once per thread. Require complete observations for every turn. Count coordination prompts via worker input. Keep separate test and independent review costs outside the interval. Distinguish null for lost telemetry from an observed zero and from inapplicable. Store unknowns as such, never fill by estimate. Include an explicit outcome for never used and blocked tests. Check output shape in a focused evaluation, both artifacts together in integration, and verify stale classification against R1 where applicable.

Use a masked batch of frozen, individually keyed post-run packets and require a separate agy verdict for each slot. Never expose treatment, other reviewer answers or token metrics to the reviewer. Record review time separately. Do not let a missing verdict count as success. Report all six pairs, both independent medians and the three dependent relay ratios and apply the exact §9 rule. Missing required observations, nonpositive denominators and unattempted runs must be tested. Treat a low or missing relay denominator only as the plan specifies.

## 7. Decisions

D1 use native app-server delegation with the same deterministic controller across all arms and a single bounded mapping edit. No shell work or secondary repair prompt. D2 use a masked independent packet batch, with one keyed verdict for every slot. D3 use prose and failing fake tests because the trial is internal and experimental, with no installed serialization contract. Freeze exact commands, prompts and implementation hashes in a separate prelaunch record before launching the first slot.

## 8. Gates

- Run `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_routing.py tests/test_dependency_trial.py -q`. Test the schedule, fake success, fake failure, malformed events, identity, exact token and elapsed boundaries, review keys, missed steering, repeated slot refusal and decision thresholds including missing costs and altered evaluation costs.
- Run the exact live command in the prelaunch freeze only after focused tests. Retain 18 slots in notes/trial and validate the summary independently. The delegated ruling covers only the owner's 18 slots on existing subscriptions, with no additional spend.
- Apply the R1 gate table to the R3 phase base, including changed and strict component checks, search, plugins, staged gate and reach phase with notes/phase-3/reach-start.json. Repeat on affected input changes. Use the scheduled close CI for the full suite.

## 9. Out of scope

No rollout, fresh harness compatibility launch, new communication service, trained model, paid call or peer experiment.

## 10. Size

Estimate 300–500 runner lines plus 150–250 test lines. Record actuals.

## 11. Approval

Require delegated spec and prelaunch rulings, private usage capture, focused gates, independent trial and diff review, refactoring review and a numbered record.


### Delegated ruling · 2026-12-11

Approve D1–D3 under auto=true at f97242ef for implementation and offline tests only until the freeze. The six searches in .devtools/components/decisions/5b516a2e81414fcf8af9ef94b6e9dd8e.json cover the 30 indexed modules. Reuse the R2 pilot. The controller consumes per-thread usage with explicit observation checks. No synthetic test may send requests. The user's cap covers exactly the existing 18 slots. Run compatibility checks separately in R4.
