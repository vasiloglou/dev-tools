# Register a trial

The registrations below use roadmap state. With selected native milestone
`dvt-execution`, use the approved `trial_of` track as the registration,
the committed asset and code inventory from `milestone wave-rehearse` and
the separate human spend marker. Inspect the project's named no-cost rerun
and both modes before recording its actual result. Compare the same inputs
at `wave-start` and `wave-resume`. Keep every write in that wave outside
the rehearsed code and assets. Keep trial work in its own clone.
Only a reviewed substitution with `wave-audit --adopt` and an exact adoption
decision can enter the combined result. Both candidates remain reachable
as parents of the landing. Confirm permission to share them before selecting
a trial. Keep private observations and logs outside the commits.

When a trial is proposed, record its question, the frozen asset it uses and
the command that reruns it. New phase contexts declare `trial_home`, relative
to the project root. Register a trial with the phase tool from the project
root. The response gives the experiment id.

```sh
${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py trial --new --phase 04 \
  --question "Does the replay produce the expected report?" --asset data/sample.json \
  --rerun "${CLAUDE_PLUGIN_ROOT}/bin/dvt-python scripts/replay.py"
```

Add `--branch` when the trial needs its own branch. A paid trial needs
`--paid --decision DEC-NNN` referencing an existing project decision.
For a GND experiment, put the evidence and `CONCLUSIONS.md` in the trial
folder. Resolve the questions, cite files within that folder and declare
the disposition. Record the close with `trial --close EXP-ID --phase 04`.
A native close records the question outcomes as its result unless you supply
your own `--result`.
A kept method cites that trial id and an evidence folder inside the home.
`status --phase 04` lists trials and branches. `check --prove 04` checks
the method record against registration and close evidence.

Native experiments and the rule judge use the components checker's
`gnd_command` setting. Install the pinned GND release for these checks.
Without GND, a trial
uses a marked plain folder and a local registration. Give its result and
disposition on close. The plain-folder digest covers the recorded result text.
Other files in the folder can change independently. Native conclusions carry
the question resolutions and evidence references that GND validates.
In an unpaid, plain-folder phase, `check --prove` checks the method table
and prints a note when GND is unavailable to judge the trial rules.
Existing contexts without a trial home retain their old method-record format.

Trial writers share `.trials.lock` in the trial home. Leave the file in
place between commands so concurrent writers use the same lock. To keep
it out of Git status, add `/.trials.lock` to that directory's `.gitignore`.

## Paired claim controls

A lending check that always allows can look right on an active member.
Before measuring, write down a case that must fail too. To require this
pair, set `claim_controls: required` alongside `trial_home` in the phase
CONTEXT front matter. Omit the setting for existing behavior. Use
`prove_format: 2` in prove.md. Under §4 add the template's single
`### Claim controls` table. For each Go and measured Pivot in CONTEXT,
supply exactly one method row and one binding with the same goal and
registered trial id. Use the lowercase SHA-256 of the exact controls.json
bytes. A shared trial repeats that digest for all its retained goals.

For example, save these three UTF-8 JSON objects in the kept trial's own
directory. Use regular files without links. Replace each digest placeholder
with the lowercase SHA-256 of the named file's raw bytes. Keep only these
fields, with unique keys and nonblank text.

1. Write opaque case inputs in `inputs.json` before running the subject.

   ```json
   {"a":"active member","b":"inactive member"}
   ```

2. Record independent answers in `expectations.json` before measuring.

   ```json
   {"a":"allow","b":"deny"}
   ```

3. Write the observed results in `controls.json`.

   ```json
   {
     "version": 1, "trial": "EXP-001-trial",
     "inputs_sha256": "<inputs digest>",
     "expectations_sha256": "<expectations digest>",
     "claims": [{
       "goal": "G1", "hypothesis": "Only active members may borrow",
       "scope": "One available copy at one branch",
       "falsifier": "An inactive member borrows", "limits": "No renewals",
       "controls": [{"id":"a","observed":"allow"},{"id":"b","observed":"deny"}]
     }]
   }
   ```

Use one claim per retained goal, both labels per claim and each case id
exactly once across the trial's claims. The same ids must appear in all
three files. Keep failed explorations and killed goals in raw results and
conclusions. For a Pivot, bind the measured replacement and preserve the
earlier evidence separately. Keep the usual deferrals and owner decisions.

`check --prove NN` checks registration, kept close, file bindings and
agreement even for a plain folder. Missing evidence, a mismatch or an
inconclusive `unknown` observation exits 1. The oracle summary cannot
override the files. This checks structure only. It neither runs the subject
nor establishes who wrote the answers or when.

## Rehearse a paid launch

A project that declares paid entry points configures a zero-cost rehearsal
command, its code paths, a minimum number of distinct assets, and a safe probe
command for each launch mode. Start and resume are distinct modes. Run a
rehearsal from its registered trial. Supply the same structured request to
the check in the launcher before dispatch.

The declared paths follow Git's inventory. Track every input whose changes
must invalidate a receipt. Nonignored, untracked files in a declared
directory make it dirty. Git-ignored, untracked files are outside the digest.

```sh
${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py rehearsal --record \
  --phase 04 --entry report --request '{"report":"sample"}' --asset data/sample.json \
  --mode start --mode resume --trial EXP-ID
${CLAUDE_PLUGIN_ROOT}/bin/dvt-python ${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/phase_tool.py rehearsal --check \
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
