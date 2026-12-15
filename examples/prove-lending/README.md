# Which desk can authorize a loan?

A local patron number can identify different people at different desks.
At time 10, desk 1 sees a grant for patron 7 from desk 2 at time 9.
Should it lend the copy? The independent answer is **deny**. A subject
that ignores the desk answers **allow**. This example turns that difference
into a regression and checks what a later phase can reuse.

## Prepare once

Use Python 3.11 or newer, Git, and GND 0.7.4 with synth. Before going
offline install the pin in CONTRIBUTING.md and copy the entire example and
one built plugin to a disposable directory. From the dev-tools root run

```sh
uv tool install --python 3.11 "get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@a3d23770ee9cff395b18614345e26040d0ffb7bf"
demo=$(mktemp -d)
cp -R examples/prove-lending "$demo/example"
cp -R plugins/dvtp plugins/dvtm "$demo/"
cd "$demo"
gnd --version
```

Disconnect from the network. Only the example, plugin, Python, Git and the
installed GND executable on PATH are needed. The driver creates a new local
Git project with a synthetic author and one snapshot commit. It refuses an
occupied destination. No service, model, push or payment is involved.

## Measure and inspect

```sh
provider=dvtp
tool="$PWD/$provider/skills/process-phase/scripts/phase_tool.py"
project="$PWD/lending-$provider"
python3 -B example/walkthrough.py "$tool" "$project"
```

The driver registers two plain trials in phase 04, one each for seeds 17
and 29. The local phase tool sees Git alone on PATH for these registrations.
GND generates conforming and violating populations. The adapter also uses
authored controls and separate decision keys. The shared budget is 50 cases
and 30 seconds per seed. Keep the original baseline for real work.

Inspect `trials/04` in the new project. Compare the paired controls, manifest,
variation inputs, observations and reductions. Each run detects all seven
designated faults. Withholding the cross-desk cases leaves ignore-branch
undetected. The required proof check exits 1 because empty and unsupported
variants remain uncovered. The driver checks this refusal. Both discrepancies
reduce to the same facts but have different origins.

Review `.planning/phases/04-example/04-TESTS.md`, the test and helper under
`tests/acceptance/p04_replay` and `tests/fixtures/p04_replay/checkout.json`.
Compare the proposal to the original seed 17 row and verify the decision.
The test must fail only on the expected wrong answer. The same-desk
contrast must allow the loan. See [the manual procedure](regression/README.md).

## Approve only the disposable lock

After reviewing the unchanged demonstration, explicitly authorize its first
lock. This command is only for the project prepared above.

```sh
python3 -B example/walkthrough.py "$tool" "$project" --approve-demo
```

The driver checks the proposal again, locks the fixture, helper and test,
runs the reference and proves an edit in a separate copy is refused.
Phase 05 registers fresh local methods and imports the earlier snapshots
without executing the subjects again. Inspect each `inheritance.json`
and the phase 05 CONTEXT pins. Even an exact match leaves checkout untested
because the source measurement was inadequate. Both driver invocations
exit 0 when the expected successes and refusals occur. To check the other
installation repeat both sections with `provider=dvtm` and its own project.

## Upgrade an existing workflow

Update the installed or synced reader and references together. Existing
methods need no migration. Start in advisory mode and retain previous
approvals. For verified reuse follow the installed `references/trials.md`.
Bind each requested obligation to the original descriptor and its reviewed
source. If a fully covered issuing-desk policy stays unchanged and a
reciprocal policy is added, request both IDs. Reuse the first and measure
only the second locally. Unknown dimensions need clarification. Switch to
required mode only when the project elects to enforce all methods.
