# Replay first adoption and extension

Use a clean checkout on beast-3 with [pinned GND](../../../../CONTRIBUTING.md)
on PATH. Review the [approved cases](../../../../.planning/milestones/gnd-application-adoption/notes/phase-2-spec.md).
For each installation separately, read the installed `gnd-existing-applications`
and `gnd-application` skills. Follow their instructions offline on disposable
copies. These trials exercise the real commands without launching either client.

1. Check [the original](original/) against the [frozen evidence](../../../../.planning/milestones/gnd-application-adoption/notes/phase-1/README.md).
   Verify recovery and compare [the first adapter](adoption/src/renewal.py)
   with the original before changing policy. L1–L5 cover renewal, denial,
   summary, input validation and file scope.
2. Inspect `renewal_proposal` in [the driver](../../../test_gnd_application_adoption.py).
   The reviewed additive preview at SHA-256
   `ad2fcdeb3be6de57dbce2502faf756809718a640b4703cfb7ce9c09a2976ffbd`
   adds `unreserved(loan)` and `renew_available(loan)`. Both positive facts
   come from validated Boolean flags. The only effect asserts `renewed`
   for the same loan. Stop on any input, reference or impact change.
3. Check that only [src/renewal.py](policy/src/renewal.py) and the fresh
   `renewal_gnd/` subtree change. Inspect validation, generated project
   conformance and the public results on the candidate and applied copies.
   The old caller must still work against the evolved model.
   Only current reserved loans change to exit 1 and `denied reserved`.
   Overdue takes priority in either verdict order. Denials publish no renewal.
   The original tests and docs remain baseline evidence for the old policy.
4. Inspect refusal outcomes and writer counts, including the repeat request.
   Check the [badge cases](../extension/README.md) separately.

Capture each installation separately in a fresh external directory.

```sh
out=$(mktemp -d)
for plugin in dvtp dvtm; do
  DVT_GND_PLUGIN="$plugin" DVT_GND_CAPTURE="$out" uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py::test_installed_adoption || exit 1
  DVT_GND_PLUGIN="$plugin" DVT_GND_CAPTURE="$out/extension" uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_existing_applications.py::test_installed_extension || exit 1
done
```

Retain the four reviewed JSON files with that layout under
`.planning/milestones/gnd-application-adoption/notes/phase-2/`. Leave phase 1
and the earlier extension milestone untouched. At delivery and close replay
all four against fresh runs. Any byte difference or missing trial fails.

```sh
DVT_GND_REPLAY=required uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py tests/test_gnd_existing_applications.py tests/test_gnd_application.py
```
