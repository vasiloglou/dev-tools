# Review: panel scheduler, synthesis and `panel-synthesis` CLI

I reviewed the diff text only and ran nothing. `PanelCoordinator`, `finalize_panel_round`, `preflight_panel_round` and the rest of `review_frozen_packet` are not in the artifact, so findings that depend on them are marked conditional.

## Blockers

**1. `panel-synthesis` does not enforce the "authoritative" coordinator.**
- **Sequence:** the command is dispatched before `load_settings()` and builds `PanelCoordinator` from caller-supplied `--database`, `--witness` and `--project`. A caller can point it at any database/witness pair it created through the module's own API, containing a fabricated finalized round.
- **Consequence:** the output shows `eligible: true`, `coverage: sufficient` and "agreed" findings for a round that never ran on the configured coordinator. The test passes only because it supplies the fixture's own paths.
- **Related:** the read goes through `coordinator.transaction()`, and the constructor runs on arbitrary paths. If either one creates or commits state, a nominally read-only command writes. That is not visible here.
- **Fix:** resolve the coordinator from settings as dispatch does, or refuse paths that do not match it. Use a non-mutating read, and fail on a missing database instead of initialising one.

**2. Citation validation accepts trivial quotes, so labels can be manufactured.**
- **Sequence:** submit a cluster with any claim and two citations of `quote: "e"`, `stance: "support"`, each with the correct answer digest. `quote.strip()` and `quote in answer` both pass, and the result is `status: "agreed"`.
- **Consequence:** a claim no reviewer made carries the strongest label. Stance is asserted by the caller, not derived, so the docstring overstates what is checked. This is the one finding fully provable from the diff.
- **Fix:** require a minimum quote span, such as a full line or a set number of characters. State in the output and docstring that stance is asserted by the synthesizer.

**3. The scheduler's deadline-refusal branch is untested and writes raw state.**
- **Sequence:** when `remaining < minimum` with seats still pending, the code overwrites `round_["attempts"][name]` with a bare `refused/deadline_exceeded` dict. No test reaches this branch: the 0.15 s test exits through the `wait` timeout, and the 0.6 s test never has pending seats at the deadline.
- **Consequence:** the write replaces whatever admission record preflight stored, without rechecking that the round is still pending. It then finalizes on the non-recover path, so the resulting eligibility is unpinned. Because a round with one `deadline_exceeded` seat is still eligible, three completed seats plus four never-dispatched seats may report as eligible with sufficient coverage.
- **Fix:** route the refusal through the coordinator's existing refusal path and recheck pending inside that transaction. Add a test that drives this branch and asserts the eligibility.

**4. The published-helper test cannot pass on the artifact as supplied.**
- **Sequence:** the test requires `plugins/{dvtm,dvtp}/skills/review-panel/SKILL.md` and runs each plugin's `process-phase/scripts/review_tool.py panel-synthesis` with `check=True`. The diff contains neither `skills/milestone/review-panel/` nor regenerated plugin output.
- **Second gap:** the first `PLUGINS` entry maps `process-phase` to `skills/phase/process-phase`, which this diff does not touch. Unless that script is the same file, argparse rejects the subcommand for that product.
- **Consequence:** the build or test fails, or one product ships a `review-panel` skill whose helper lacks the command.
- **Fix:** include the skill source and the rebuilt plugins, and show that both products' `review_tool.py` carry the change.

**5. Pre-dispatch refusals strand the round.**
- **Sequence:** a partial preflight (some admissions, some outcomes), a bad `gate_seat` or a bad `deadline_seconds` raises `authorization_invalid` before the `try/finally`.
- **Consequence:** the round stays `pending` indefinitely, so `current_panel_report` returns `round_incomplete`. Any reservations preflight made are never released, and the real refusal reasons in `preflight.outcomes` are hidden behind a generic code.
- **Fix:** validate inside the guarded region and finalize or abort the round with the actual reasons.

## Needs proof (conditional)

- **Thread safety:** this diff introduces in-process concurrency, with up to three workers plus the main thread calling `coordinator.transaction()`. If the coordinator shares one sqlite connection or relies on per-process POSIX locks, updates can be lost. The seven-of-seven fixture run is weak evidence under 60 ms sleeps.
- **Post-deadline dispatch:** after `finalize(recover=True)`, a worker that has not yet recorded `started` must refuse before sending. The new guard only covers the result write, and `len(seen) <= 3` does not test this race.
- **Timeout overrun:** `subprocess.run(..., capture_output=True, timeout=...)` can block past its timeout when grandchildren hold the pipes. One overrun past the 2 s margin makes the whole round `interrupted`. The abandoned non-daemon worker then blocks interpreter exit.

## Non-blocking

- **One-second floor:** a seat can be dispatched with about 1 s left, which sends the packet with no realistic chance of an answer.
- **Budget arithmetic:** three waves of 60 s exceed the 150 s light budget, so the seventh seat is structurally starved.
- **Coverage rule:** `roster` is fixed at `len(PANEL_SEATS)` and the threshold at 3, ignoring the grant's recipients and the gate seat's outcome.
- **Error handling:** `cmd_panel_synthesis` does not catch `KeyError` or `sqlite3.Error`. If `PanelRefusal` subclasses `ValueError`, `round_incomplete` is relabelled `answer_invalid`.
- **Untested path:** the empty-admissions return, including `row.reviewer`, is never exercised.
- **Flakiness:** the tests depend on 60 ms margins around real transactions.

## Proof status

- **Local fixture proof:** every test uses `adapter._replace(send=...)` fakes or the local fixture coordinator. If they pass, they show concurrency of at most three, gate seat in the first wave, late results discarded and report idempotence. No run output was supplied.
- **Live-provider proof:** none. Real timeout behaviour, concurrent provider CLIs and abandoned-call behaviour are unproven.

VERDICT: CHANGES_REQUESTED
