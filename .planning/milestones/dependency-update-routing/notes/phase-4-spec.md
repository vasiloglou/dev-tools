# Phase 4 · Retain native steering

## 2. Provenance

2026-12-11. The milestone plan §§0–10, records 002 through 004, the [baseline ruling](phase-3/baseline.md) and the [release hold](phase-3/coordination.md) determine the branch. R3 was inconclusive. No recurring job, new channel or shared skill is warranted.

## 3. Harvest

- Plan §§4–5 and §9 require retirement after non-adoption, retention of fixtures and evidence, default legacy compatibility and a fresh project on each harness. R1 leaves the replay controls. R2 leaves restart and tamper checks. R3 selects native steering. No further model comparisons or retries.
- R3 separates slot failures from missing observations. The independent review led to two offline repairs. Do not erase failed results, rerun a slot or change a reviewed record. Keep the exact code browsable in Git.
- The owner holds publication until #112 can close. C3 is separate work. No change to its files or budget.

## 4. Standing rules

- **A. Authority** — the owner retains merge and release. The delegated decision permits retirement and the two local compatibility cases.
- **B. Evidence** — keep exact fixture bytes, review packets and comparison history. Check the digests and reproduce the outcome from passive data.
- **C. Comparison** — no further experiments. Verify actual CLI session continuity and update delivery on a fixed local transport.
- **A script change comes with a test** — use failing controls for retirement and preserve independent replay and passive comparison checks. Verify fresh projects separately.
- **The plugins are rebuilt, and released under a new version**, **Shared skills stay general**, **The page that describes it is updated too**, **Both agents read the same file**, **Captures on the site are real output** — negative branch. No product edits, generated files, new examples, delegation guidance, site captures or release. Existing pages and guidance already describe the unchanged behavior.
- **A wording change says what prompted it** — retire launch instructions because R3 lacked evidence for adoption.

## 5. Goal

No active pilot or comparison launch path in the checkout. Default steering and frozen-review inputs work on both clean projects. Retain the three replay fixture histories and the original comparison, with all 18 entries including both failures. Record any observed incompatibility.

## 6. Design

Remove tests/dependency_trial.py and tests/dependency_routing_pilot.py and retire the pilot instructions. Remove pilot-only tests. Leave R1 replay coverage intact. Replace active trial tests with passive checks on notes/trial/attempts.jsonl, summary.json, packets.json, verdicts.json and review bytes. Keep the historical runner instructions available at their recorded Git revision. Use the normal existing review helper for digest-checked inputs. Avoid new helpers in the shipped product.

For each fresh project copy the unmodified generated milestone plugin, materialize a legacy spec and use review_tool.py brief and bound_packet. Check that the same bytes remain readable after steering and a tampered input is refused. Use the installed native CLI to handle a reader assignment on v1 followed by ordinary steering to v2 on the same conversation. Verify the second request carries the original exchange and the new bytes. No special routing event. Require the final mapping to extract x. Exercise transport with deterministic local model responses. Use only loopback, isolated homes and synthetic local credentials. No external inference or access to user credentials. This exercises actual CLI continuation and packet handling, not model quality or subscription availability. The earlier Claude weekly limit and zero-spend ceiling preclude relying on paid fallback.

## 7. Decisions

D1 retire all executable pilot surfaces. D2 preserve R1 and a compact, offline comparison regression. D3 run the two authorized local compatibility checks using installed CLI transports with local responses. Retain actual observations only. No live rerun. Round two of R3 left a rate-limit matcher observation. Verify the entire affected code path is absent. Freeze exact invocations in the compatibility appendix before dispatch.

## 8. Gates

- Run `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_dependency_routing.py tests/test_dependency_trial.py tests/test_review_tool.py -q`. Use the existing mock-based review suite. No new review model outside authorized packets.
- Run the two isolated CLI checks in the appendix exactly once per harness and inspect post-run evidence. Require ordinary continuation and fresh input verification on both.
- Carry forward the phase 3 plugin, strict index, changed, staged and reach gates with this phase's base and reach-start.json. Re-run affected gates after relevant changes. The numbered close record on main triggers full CI.

## 9. Out of scope

No roll-out, public docs edits, bump, release, model evaluation, context runs, publication or external messaging.

## 10. Size

Expect net deletion of over 1,000 lines. Preserve evidence separately. No additions to shipped Python. One milestone-local test transport under notes/phase-4 is permissible.

## 11. Approval

Use auto=true under the existing intake. Require admission, component receipt, measured driver completion, independent diff review, refactoring review and a numbered record.


### Delegated ruling · 2026-12-11

Under auto=true approve D1–D3 after 004-phase-3.md at d365dca577ed22f48b868592ab180941c7d5514c. The six searches in .devtools/components/decisions/208f6f19130848b4a01bbbd03ac5e17d.json covered the local modules. Use the existing bound packet validator. Verify real CLI transport with a local response fixture and no billing. Only the two authorized fresh cases may launch. No continuation of the R3 comparison.
