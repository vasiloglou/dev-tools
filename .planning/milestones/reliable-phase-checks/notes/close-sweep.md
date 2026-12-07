# Reliable phase checks question sweep

| Source | Question or decision | Disposition |
|---|---|---|
| Plan §10 and #87, #93 | Select the minimum supported Python and the treatment of GND revision drift. | Resolved in [Phase 1](../002-phase-1.md). Python 3.11 or newer through the configurable launcher. The tested GND revision and observed provenance are reported separately. Drift is diagnostic. |
| Plan F5 | How do existing adopter workflows follow the tested pin? | Resolved in [Phase 1](../002-phase-1.md). The adopter test updated the managed workflow, refused wholesale replacement of a customized copy, and preserved the custom bytes during the pin update. |
| Plan F1–F2 and #88, #89 | What should fresh and in-flight phases do with a missing hook or an unconfigured policy? | Resolved in [Phase 2](../003-phase-2.md). A new entry needs an effective hook or a recorded phase exception. An in-flight wave reports readiness and retains its audit controls. Enabled-base reachability remains authoritative. |
| Plan §10 and #90 | Which wave refusals may be accepted? | Resolved in [Phase 3](../004-phase-3.md). A verified refusal can be accepted with a DEC scoped to the exact changed tree and findings. Required audits and ref protection remain in force. |
| Plan F4 and #90 | How should an earlier branch already advanced by hand recover if it has no receipt? | Deferred to the plugin maintainer for the historical wave-recovery follow-up under [issue #90](https://github.com/vasiloglou/dev-tools/issues/90). This milestone covers admitted candidates and ordinary historical receipts. |
| Plan §10 and #91 | Should a high capability score block a commit? | Resolved in [Phase 4](../005-phase-4.md). The lead is advisory. A configured ownership rule can enforce the direct allocation counter store separately. |
| Plan §10 and #92 | Which dispatch forms produce suggested declarations? | Resolved in [Phase 5](../006-phase-5.md). Literal stage tables and the supported decorator registry yield source-spanned context. Dynamic lookup and ambiguous binding cases remain diagnostic. |
| Plan F3 and §§3, 5 | How do generated deliveries stay synchronized across independent phases? | Resolved by local sequential integration. Each product commit rebuilt both plugins and ran the selected generated-build and reachability gates. |

The local topic branch retains the common base at `7a3b194`. The remote-tracking target advanced to `6849821` during execution. The range gate resolved the common base from those histories. Main-branch CI, publishing and the GitHub issue state remain outside this local close.

The first full suite exposed a plain-facts compatibility issue and three historical fixture mismatches. The [close repair](../007-close-repair.md) records those results and the corrected compatibility checks.
