# Phase 2 · Deliver extension for a modeled application

## Sources and authority

The [approved plan](gnd-application-extension-plan.md) at SHA-256 `6341e7637c9088703bd0f6f9754013f3fac8b78a941129cf3ad4ccde6c824b9b`, §§0–10 and #160 govern this phase. Start at `b12f8aebd9df0e23bce310cc9b26710e90ff6c10`. Phase 1 record at b12f8aebd9df0e23bce310cc9b26710e90ff6c10. The original badge trial, E1–E3 and the plan review ledger supply the baseline and refusal cases.

## Decisions and acceptance cases

**Baseline before edits** and **preserve ownership** require the original CLI, provider and complete tree comparison on a copy before any target write. **Account for every ID** by replaying B1–B5, R1–R2, the unsupported U1 and the check-out cases separately. **GND owns decisions**. Python supplies only the external membership Boolean for the bound String person because no native roster exists.

| Trial | Observable outcome |
|---|---|
| Provider | Old arrays preserved. New envelopes admit or deny. Unavailable is distinct. Only the approved adapter changes. |
| Incomplete | Old-array regression despite working envelopes, or U1 without an enumeration source. |
| Refuse | Ambiguous ownership, escaping path, missing or conflicting model, dirty target or stale preview including source drift. No attempted target writes. |
| Check-out | Add a new operation requiring an entry and removing it. A caller exercises acceptance with the exact effect and denial without it. Preserve the original operation and CLI. Recheck conformance, ownership and unrelated files. |
| Original workflow | A hidden file alone still prevents a new application. Exercise the installed instructions without altering that skill. |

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
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py tests/test_sync.py tests/test_plugin_parity.py tests/test_release_plugins.py tests/test_ci_local.py -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
```

The delegated ruling covers the cases and delivery above. Exclude destructive migrations, in-place changes to existing operations and live writes. Keep the original new-application workflow untouched.

```text
dvt-verification {"driver":"codex","slow":{"command":"uv run --no-project --python 3.11 --with pytest python -m pytest tests -q","trigger":"milestone close","reason":"Focused application and delivery gates cover each phase."}}
```
