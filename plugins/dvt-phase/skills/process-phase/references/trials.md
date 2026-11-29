# Register a trial

When a trial is proposed, record its question, the frozen asset it uses and
the command that reruns it. New phase contexts declare `trial_home`, relative
to the project root. Register a trial with the phase tool from the project
root. The response gives the experiment id.

```sh
python3 ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py trial --new --phase 04 \
  --question "Does the replay produce the expected report?" --asset data/sample.json \
  --rerun "python3 scripts/replay.py"
```

Add `--branch` when the trial needs its own branch. A paid trial needs
`--paid --decision DEC-NNN` referencing an existing project decision.
For a GND experiment, put the evidence and `CONCLUSIONS.md` in the trial
folder. Resolve the questions, cite files within that folder and declare
the disposition. Record the close with `trial --close EXP-ID --phase 04`.
A kept method cites that trial id and an evidence folder inside the home.
`status --phase 04` lists trials and branches. `check --prove 04` checks
the method record against registration and close evidence.

Install the pinned GND release for native experiments. Without GND, a trial
uses a marked plain folder and a local registration. Give its result and
disposition on close. Existing contexts without a trial home retain their old
method-record format.

## Rehearse a paid launch

A project that declares paid entry points configures a zero-cost rehearsal
command, its code paths, a minimum number of distinct assets, and a safe probe
command for each launch mode. Start and resume are distinct modes. Run a
rehearsal from its registered trial. Supply the same structured request to
the check in the launcher before dispatch.

```sh
python3 ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py rehearsal --record \
  --phase 04 --entry report --request '{"report":"sample"}' --asset data/sample.json \
  --mode start --mode resume --trial EXP-ID
python3 ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py rehearsal --check \
  --phase 04 --entry report --request '{"report":"sample"}' --mode start
```

Use `--asset` for each distinct input required by the configured minimum.
The rehearsal command receives the invocation metadata in
`DVT_REHEARSAL_INPUT`. Rehearsal receipts are bound to the phase, request,
modes, assets and declared code. Recording another mode keeps the earlier
receipt. A launch needs one receipt that covers its request, mode, code and
asset minimum together. Before Verify, pass `--dec DEC-NNN` to the launch
check with the id of the decision that authorizes the early launch.

When the owner authorizes a launch with a missing receipt, commit a JSON
file under the phase directory's `rehearsals/overrides/`. For example,
this record covers the start mode for one report request. Set `files` to
the entry's declared paths and `decision` to an existing decision id.

```json
{
  "version": 1,
  "phase": "04",
  "entry": "report",
  "request": {"report": "sample"},
  "mode": "start",
  "files": ["scripts/replay.py"],
  "reason": "The owner approved this sample run while its rehearsal fixture is unavailable.",
  "decision": "DEC-001"
}
```

The checker prints the record, decision and reason when it uses an override.

Explicitly run `check --probe 04` to exercise the configured launch modes.
Each command must call the check and propagate its refusal. The transition
into Verify requires a matching recorded probe for every mode. The probe
observes the call and exit status. The adopter supplies the no-cost
rehearsal and a safe probe command.

The JSON envelope for `facts --trials --phase NN` holds the trial population
in `data.facts`. To inspect a paid request, use `rehearsal --facts` with
the same entry, request and mode as the launcher. The `data` object can be
given to `rules_check.py check --trials FILE --format json`. Run
`rules_check.py test --trials --require` to judge every shipped example.
