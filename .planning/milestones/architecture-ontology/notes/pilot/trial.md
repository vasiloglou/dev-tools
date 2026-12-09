# Gate A public extraction trial

**Disposition: escalate for incomplete extraction evidence.** The published pilot requires a reviewed mapping in both families, a witnessed typed relation, complete census, zero unsupported promotions, verification controls and measured effort. The pinned scanner emitted no symbol evidence for either sync/migration component. Repeating inventory reproduced the same evidence and census after excluding the diagnostic absolute root. Only the release version value was modeled. Its structural verification succeeds. Independent semantic review and human effort are unmeasured. Phase 2 stays on hold.

| Path | Census | Mapping or limit |
|---|---|---|
| devtools/release_plugins.py | parsed | plugins.release, 12 symbol locators. The candidate responsibility is advancing the version. The recovered value is PluginVersion. |
| devtools/build_plugins.py | frontier, dynamic namespace | plugins.build resolves in index facts only. |
| devtools/sync.py | frontier, dynamic namespace | sync.copies resolves in index facts only. |
| devtools/from_gsd.py | frontier, dynamic namespace | migrate.from_gsd resolves in index facts only. |
| docs/assets/shots/components.png | frontier, binary | Expected unsupported control. Zero promotions. |

The endpoint query in facts.json found all four component-module pairs. The development-only endpoint pilot.absent_component had no catalogue row. The source witnesses in public-fixture.md remain available for an independent manual ruling. The public trial established zero independently reviewed family mappings. There was no ranking or vocabulary tuning on sealed cases.

## Reproduction

Use a clean detached checkout of 314499028d906e3ef41633959ef3b7af95fc7f5d. Its Git census is 1,311 tracked paths, 17 indexed components and 24 counted Python modules. From that root, the clean-input test exited 0 and shasum -a 256 -c on INPUTS.sha256 matched every file. Python 3.12.13 ran the unmodified facts --modules command. The GND install's direct_url.json identifies get-nick-done at 391db8dea8f0fd488d1e07fce7fae34d3579bb52. Use this pin to recreate the tool if unavailable. The GND controller runs locally. Authorship requires an interpreter of the source and separate semantic adjudication.

Create an empty trial root and copy exactly the five tracked paths above from the pinned checkout, preserving their relative paths. Individual file arguments to the pinned inventory returned exit 74. Directory selection against the same five-file projection exited 0. Copy the three artifacts in bundle/ into the trial root for verification. From there run:

```sh
gnd recovery inventory "$PWD" --source devtools --docs docs/assets/shots --out inventory.json
gnd recovery verify "$PWD" model.recovery.json
gnd recovery verify "$PWD" model.recovery.json
```

Both verification commands exited 0 and their JSON outputs compared identically. In a separate copy, appending a comment to devtools/release_plugins.py produced exit 3 and stale-digest. Retained results are verify-1.json, verify-2.json and verify-changed.txt. GND's complete verbalization and the original inventory are retained in the bundle. The 60-minute manual-effort criterion remains unverified. A reviewer has not adjudicated these results.

## Custody

The source labeller and independent Claude Code label reader each work from source before seeing baseline output. The owner routes questions privately to the fresh label session, retaining original labels, prior exposure, reasons and source-cited adjudication. Keep the independent family key, prompts, adjudicated key and baseline transcripts outside the shared checkout. Only opaque digests, counts, replay result and custody attestations belong here. The separate blinded decision session is reserved for phase 3, after both candidate digests are frozen. Its packet contains anonymized alternatives in counterbalanced order. The decision session receives neither the answer key nor tool identities.
