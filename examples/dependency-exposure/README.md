# Who needs to talk before work starts?

A bookshop has spent all five credits for the day. The next title needs a
translation. Who should agree on how to pause the import without losing the
work already paid for?

## Predict the connection

Start with the [plans before work](before/.planning/phases/01-book-import/).
The three plans in the first wave can start together. No two write the same file.

| Plan | Writes under `src/books/` | Goal |
| --- | --- | --- |
| 01-01 · Catalog | `stops/` | Keep completed titles when the import pauses. |
| 01-02 · Translation | `translate.py` | Ask before buying another translation. |
| 01-03 · Covers | `covers.py` | Give missing images a placeholder. |

<details>
<summary>Which two need to talk?</summary>

**Catalog and Translation** need to agree on when to ask and what the answer
looks like. Plan 01-01 owns the whole directory. Plan 01-02 names
`src/books/stops/policy.py` in `read_first`. Matching only identical file
names would miss this connection.

- **Before work**, [translate.py](before/src/books/translate.py) already imports
  `DAILY_LIMIT` from that policy on line 1.
- **At the first integration**, [the translator](first/src/books/translate.py)
  checks the limit itself. It still imports only the constant.
- **After repair**, [stops/offers.py](repair/src/books/stops/offers.py) defines
  `ask_limit`. Line 2 of [translate.py](repair/src/books/translate.py) imports
  the new helper. The original plans gave a reason to talk before this helper existed.

The placeholder in [covers.py](first/src/books/covers.py) needs neither the
limit nor the question. Covers can proceed independently.

</details>

## Preview the first wave

Use Python 3.11 or newer and Git. From the root of a dev-tools checkout,
copy only the plans and sources from `before/` to a disposable project.
The subshell keeps your current directory unchanged.

```sh
(
  set -e
  tool="$PWD/plugins/dvtp/skills/process-phase/scripts/phase_tool.py"
  demo=$(mktemp -d)
  cp -R examples/dependency-exposure/before/. "$demo/"
  cd "$demo"
  export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null
  git init -q --template=
  mkdir .devtools
  echo '{"version":1,"workflow":"phase","delivery":{"codex":"plugin","claude":"disabled"},"providers":{"codex":"dvtp"}}' > .devtools/workflow-routing.json
  git add .planning src .devtools
  git -c user.name=Example -c user.email=example@example.invalid commit -qm "Draft plans"
  base=$(git rev-parse HEAD)
  python3 -I -S -B "$tool" --format json wave-exposure 01 1 --base "$base"
)
```

In `data.pairs` find the single row from 01-01 to 01-02. The two witnesses
point to the import on line 1 and the planned read of the policy file.
Ask Catalog what the limit check returns and Translation how it will keep
completed work. Leave Covers out of that discussion. Try wave `2` to see
why an empty list can miss a reader.

In a real roadmap project, explicitly invoke `dependency-exposure` in
the selected plugin or [sync the skill and routing files](../phase-project.devtools.toml).
Use `--harness codex` or `--harness claude` for that client and
`--source-root lib` if Python packages live in `lib/`. Use `--source-root .`
for a flat layout. Inspect the limitations and verify the base, roster
and plan digests at admission.
The repository ID hashes the local Git common directory. Moving the
repository or using another clone changes that ID. Keep the admission's
integration branch with each attempt, even when the preview input ID repeats.
Skip the preview to continue the usual manual checks. It changes no plans,
approvals or scheduling. A saved milestone stays in its own workflow.

## Compare the first integration and the repair

From the root of a dev-tools checkout, use Python 3.11 or newer with Git
on an absolute entry in `PATH`.

```sh
python3 examples/dependency-exposure/compare.py
```

[compare.py](compare.py) builds a temporary repository from `before/`.
For each stage it puts the three plans on separate commits from the same
base, checks the changed paths and assembles their files. It pins each
manifest before calling the installed command. The preview flags 01-01 →
01-02. The first candidate has no new cross-plan import. The repair adds
`ask_limit` at line 4 of `stops/offers.py` and imports it on line 2 of
`translate.py`. That match belongs only to the repair.

For your own roadmap wave, follow the [manifest instructions](../../skills/dependency-exposure/SKILL.md#compare-the-first-candidate-or-a-repair).
Use the same phase tool, base, source root and harness as the preview.
For example, with the supervisor's first assembled commit in `first` and
the separately recorded SHA-256 of `first.json` in `pin`, run

```sh
python3 -I -S -B "$tool" --format json wave-exposure 01 1 --base "$base" \
  --candidate "$first" --stage first --manifest first.json --manifest-sha256 "$pin"
```

Inspect `data.comparison.sites` for the two owner lists at each end.
Compare `planned` with `tracked` pairs. Shared files and missing owners
limit attribution. Moves and new indirect bindings can also leave coverage
partial. In that case, keep the confirmed matches. The totals for extra
alerts and missed pairs are unknown. Check `lower_bounds` for verified
pairs and treat a null field as unknown.
If the first snapshot is missing, append only `--missing-first` to the
preview command. Use `--stage repair` with a separate file, pin and candidate
to examine a repair. Neither observation runs a reader test.

## Will the next import start?

In the second wave only plan 01-04 is assigned. It saves a notice in
`run.json` even without a standing policy. The reader expects just `limit`.
Predict what it will do with `{"limit": 5, "stop_notice": "Ask before spending"}`.

Use Python 3.11 or newer. From the repository root, run these commands
separately. [round_trip.py](round_trip.py) uses only the standard library.
Each run writes and reads a fresh temporary file, then removes it.

```sh
cd examples/dependency-exposure
python3 round_trip.py notice original
python3 round_trip.py notice repaired
```

<details>
<summary>Compare the results and try the other cases</summary>

The original reader rejects `stop_notice` and exits 1. Only the repair adds
[plan 01-05](repair/.planning/phases/01-book-import/01-05-PLAN.md) to update
the reader. The repaired reader accepts the same notice and exits 0.
The writer worked alone at the start, so there was no second plan to pair
it with. Before changing a saved file, ask who will check that its reader
can load the new file with the default settings.

Replace `notice` in either command with a case below. Both readers require
a positive integer limit. The repaired reader also accepts two optional
nonempty strings.

| Case | Fields added to `limit` | Original exit | Repaired exit |
| --- | --- | --- | --- |
| `base` | None | 0 | 0 |
| `policy` | `stop_policy` | 1 | 0 |
| `notice` | `stop_notice` | 1 | 0 |
| `both` | `stop_notice`, `stop_policy` | 1 | 0 |
| `unknown` | `unexpected` | 1 | 1 |

Exit 1 lists unrecognized fields in alphabetical order. Try `unknown` to
check that the repaired reader still rejects an unrelated field.
Invalid command arguments exit 2. If an I/O error interrupts the run, the
script prints a message to standard error and exits 3.

</details>

The snapshot files are for inspection only. The example runs offline and
leaves the plans unchanged. Open the [illustrated walkthrough](../../docs/dependency-exposure.html)
locally to compare the two runs side by side.

## Would a hidden forecast have helped?

From the root of the checkout, run the [forecast.py](forecast.py) example
with Python 3.11 or newer. It uses only the installed offline helper.
No model, credentials or network access are needed.

```sh
python3 examples/dependency-exposure/forecast.py
```

<details>
<summary>Why does one warning count even when there are no pairs?</summary>

Each wave gets three scripted calls. One abstains. In wave 1 two calls
pick the same direction, but only one predicts the duplicated check.
The shared helper appears in the repair. There are no first hits.
In wave 2 two calls agree on the file, reader and failure mechanism.
That earns one repair warning without creating a pair. Test a change to
a saved format with its oldest supported reader before splitting the work.

The interface, affected role and failure mechanism identify a repair.
Two calls can agree on all three while naming different pairs. Count
that repair once and score each direction separately. A missing or failed
call leaves the vote unknown. An abstention is a completed call.

These are synthetic results. The example projects the original preview
and comparison onto the checked snapshots. It keeps original plan IDs,
paths, byte digests and declared files. Stable content hashes stand in
for temporary repository and Git IDs. Wave 1 uses the first track files.
Wave 2 uses the saved notice, the reader test and the later reader plan.
The [independent pins](forecast-pins.json) bind the inputs, three call
slots, rule evidence, first outcome and repairs separately. Changing a
scripted answer without its original pin causes refusal.

For a real roadmap, explicitly select the optional
[shadow experiment](../../skills/dependency-exposure/references/forecast.md)
in the saved plugin or synced skill. Keep both the preview and forecasts
hidden. Separate owner approval, private storage and blinded evaluation
are essential. A solo wave is useful for this exercise and ineligible
for the prospective sample. No model benefit or time saving is established.

</details>
