# Replay the badge extension

Use beast-3 with the [pinned GND installation](../../../../../CONTRIBUTING.md) on PATH. From the repository root, run the following in a shell with a fresh output directory.

```sh
out=$(mktemp -d)
GND_EXTENSION_EVIDENCE="$out/extension.json" uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py tests/test_gnd_application.py -q --junitxml="$out/gate.xml"
```

Omit `GND_EXTENSION_EVIDENCE` for an ordinary run. Export requires a new filename outside the repository in an existing directory. Inspect the exit and JUnit together. For this file require 42 cases across T1–T7 (1 baseline, 8 membership, 1 literal UTF-8, 14 boundaries, 1 scope, 1 equivalent replacement, 2 regression, 13 refusal, 1 coverage) with no skips, errors or failures. A partial run can also produce JSON.

The [test](../../../../../tests/test_gnd_existing_applications.py) copies the [whole historical trial](../../../gnd-application-skill/notes/phase-2/trial/) and adds two sentinels before freezing the baseline. It runs `python evidence/replay.py ../replay` there. Regeneration in temporary storage must reproduce the manifest. The trial's model and native fixtures are inputs. The service manifest identifies derived code and artifacts, and extension files including the authored architecture contract. The contract identifies the authored caller and provider. Only `app/service/roster.py` may receive the [replacement](../../../../../tests/fixtures/gnd-existing-applications/extension/roster.py).

In each copied `app/`, the test runs `gnd conformance model.orm.yaml service --format json` and exercises `python -m service.badge --native fixtures/native.json --roster ../../active.json --person Ada`. The roster changes outside the copy. The Unicode case also supplies a separate native population. Injected failures and call counts use the same CLI's `main`. The native facts omit shift membership, so the provider must observe one bound String person and return a Boolean. Only true supplies a row. GND checks both conditions and computes the effect. A denial can include a hypothetical post in the report. Publication requires exit 0 and exactly one entry on stdout.

## Reading the evidence

[Failing controls](red.txt) from `badgeRed5` ran before implementation. [Remote observations](observations.json) summarize the JSON read back by a temporary probe in `badgeExport1` on beast-3. The probe was removed after capture. Each case lists original exit, candidate exit, Boolean observation or null, outcome or diagnostic, published JSON or null, then any failed condition. The full export retains argv, cwd, SHA-256 input hashes, both streams, exits, GND reports in stderr, replay logs and trees. Each tree value holds the type and mode from stat, then a file digest, link target or null.

| ID and intent | Scope and implementation | Expected and observed in the candidate |
|---|---|---|
| B1 · Admit only enrolled members | Preserve `model.orm.yaml` operation `record_entry` | Only eligible requests published exactly one named entry. |
| B2 · Observe membership once | Preserve `service/badge.py` lookup of `rostered.person` | The four checked calls agreed with the audits. Coverage stayed undeclared. |
| B3 · Enforce both conditions | Preserve `requires_enrollment` and `requires_current_membership` | Array on/off/restored exited 0/1/0. Both unenrolled cases exited 1 with no publication. |
| B4 · Distinguish unavailability | Preserve caller diagnostics and `fixture_provider` errors | Missing inputs, absent provider, exceptions and integer results exited 2 before transition. |
| B5 · Verify the empty entry relation | Preserve `fixtures/native.json` and `entry` | Verification accepted zero declared entry rows, also checked in each real transition. |
| R1 · Accept an exact members envelope | Change only `service/roster.py` parsing | On/off/restored changed from 2/2/2 to 0/1/0. Escaped Zoë matched only her own name. |
| R2 · Reject malformed envelopes | Preserve refusal through the same provider | Wrong, extra or repeated keys, non-list, mixed types and invalid JSON exited 2. |
| U1 · Enumerate people | Separate `evidence/control/extension.json` request | Incomplete. The membership service requires a bound person and returns only Boolean. |

The export maps each supported ID to its case names under `plan`. Compare `original` with `candidate`, then inspect `arrays` and `sentinel` for independent regressions. The refusal controls count attempted writes and compare snapshots. Staging here is a single-file experiment on isolated copies with no concurrent writers.

The [pre-repair controls](review-controls.md) isolate the intended replacement digest, exercise a literal UTF-8 name under an ASCII default and freeze nine manifest conflicts before the baseline comparison. Only exact, distinct regular file claims are accepted. See [executed IDs](executed.txt) for the repaired run.
