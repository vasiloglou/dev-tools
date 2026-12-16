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

## From the planning decision through rollback

Run the planning replay and the independent policy controls on beast-3.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_gnd_application_adoption.py -k 'gnd_first_adoption or test_policy_model_owns_decision'
```

The replay previews Incremental from Legacy, selects only renewal and binds
the library CLI to a committed copy of the original tree. The current
reserved loan must still print `renewed L7` on this baseline. The milestone
plan and roadmap CONTEXT use the retained baseline results and a measured
omission of the renewal adapter. Missing permission, an extension permit or
damaged evidence must stop the first-adoption route before any write.

Both plugin copies exercise both workflows for Claude Code and Codex. The
offline roadmap sync reads the skills delivered to each harness. Each delivery
then runs recovery, equivalence, evolution and application once. The separate
model controls exercise a changed precondition, a missing model and a checker
failure. Restoring Legacy changes the planning default. To undo the applied
change, first verify the complete candidate inventory, restore `src/renewal.py`
and remove the introduced `renewal_gnd/`. Require the complete original
inventory and replay its three tests and all frozen public results.

## Historical captures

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
