# Phase 2 · Adopt one decision and change the renewal policy

## Sources and authority

The [approved plan](gnd-application-adoption-plan.md) at SHA-256 `e1c9253947aabd1cd0a7a2fbc74cb701cedb7d6c037580876d36594e0fa85cc7`, §§0–10 and #160 govern this phase. Start at `3a422eb367c4c3f2613240d665e62405d13b95ab`. Phase 1 record at 7994e6df2c72c63c2afb7d2791eac04363aa848c. Verified ancestor `7994e6df2c72c63c2afb7d2791eac04363aa848c` (002-phase-1.md). Verified ancestor `2d7493a4dbf0ed0026cc02fdc0e1a10d29e5a698` (003-phase-2.md). See [integration evidence](phase-2/integration.md) for the combined replay, contracts and ledger review.

## Decisions and acceptance cases

**Recover before changing** by repeating the verified phase 1 equivalence comparison on the GND-free host. **One decision owner** requires actual transition outcomes from the new operation, with no host fallback. **Protect unrelated files** using the approved renewal boundary, a fresh subtree and full inventories. **Explain every requirement** by binding L1–L5 and the sole changed case to source, native facts and outputs. No external Python observation for loans.

| Trial | Observable outcome |
|---|---|
| Adopt | Replay recovery on the original. Prove equivalence separately, including summary and invalid input. A new operation requires positive current and unreserved facts. Leave existing definitions intact and switch the renewal command. |
| Policy | Current and free renews. Current and reserved alone changes to exit 1 and "denied reserved". Both overdue rows print "denied overdue", regardless of report order. Verify operation identity, both failed IDs when applicable and absence of denied effects. |
| Incomplete | Detect an unrelated regression and an unsupported requirement separately. |
| Refuse | A collision, partial integration, stale target or missing baseline prevents any write. A repeat on a complete connected application reports extension and stops without writing. |
| Compatibility | Repeat the extension trials against both updated packages, including the original hidden-file guard and the typed external roster lookup. |

Use the plan's pinned GND on disposable copies. Review the additive proposal and preview against the approved change before apply. Bind the model, compatible references, inputs and expected effect. Stop on an unsupported operation. Keep original and changed trials separate. Recheck public behavior, validation, conformance and permitted file scope after application.

## Standing rules and delivery

- **A script change comes with a test.** Start with failing controls in the focused application and plugin tests. Exercise both policy files, missing or permissive metadata and evidence tampering.
- **The plugins are rebuilt, and released under a new version.** Use the release helper's local bump and rebuild. No tag or publication.
- **A wording change says what prompted it.** #160 requires changing a nonempty project. Use the observed refusals to explain stops.
- **Shared skills stay general.** Keep badge and loan fixtures in tests. The shared skill describes ownership, decision boundaries and evidence for any application.
- **Both agents read the same file.** Require explicit selection in both clients and offline checks of the two invocation settings.
- **Captures on the site are real output.** Use verified text or retain existing captures.
- **The page that describes it is updated too.** Update the adoption, GND application and index pages together.
- **Every feature ships in both plugins.** Reuse plugins.build, plugins.parity, plugins.release and sync.copies from the index. Keep both sync examples current. Review the independent catalog, shared source, pinned callers and both installations together. Keep both transitional maps empty.

## Verification selection and ruling

Use this prose and the table as the approval instrument for a procedural skill. Test real applications through fresh copies of each installation offline. The operator records per-plugin command, input and installed skill digests, actual exits, effects and file differences under notes/phase-2. Compare with independent expectations. Require `DVT_GND_REPLAY=required` for delivery and close, reading retained evidence from the milestone notes. Missing, skipped or stale evidence must fail. Ordinary pytest uses isolated fixtures. No live client sessions.

Run the following plan §9 gates on beast-3, each with expected exit 0. Re-run affected controls for any changed input including generated files and evidence. Refresh the component index where needed. Check strict index, changed entries, attribution, project rules, reachability and commit checks against the start revision. Gemini reviews the tested diff independently. The close suite runs once after the phase record.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
```

The delegated ruling covers the cases and delivery above. Exclude destructive migrations, in-place changes to existing operations and live writes. Keep the original new-application workflow untouched.

```text
dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"milestone close","reason":"Focused application and delivery gates cover each phase."}}
```
