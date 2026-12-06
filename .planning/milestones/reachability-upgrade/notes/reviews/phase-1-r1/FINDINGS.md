# Phase 1 findings

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Unresolved configured roots could yield ready | yes | blocking | fixed | 002-phase-1 | Committed missing path, top-level identity and source scope checked in the inspector. |
| F2 | Missing phase choice was treated as explicit standalone | yes | blocking | fixed | 002-phase-1 | Full install requires the committed standalone choice or a recognized phase driver. |
| F3 | Milestone plugin lacked the phase driver reference | yes | blocking | fixed | 002-phase-1 | Both bundles now ship the driver's digest. The same positive control runs through both. |
| F4 | Parse errors omitted the input path | yes | blocking | fixed | 002-phase-1 | Invalid manifest, missing destination and invalid committed project metadata name the input. |
| F5 | Literal multiline and quoted CI commands were missed | yes | blocking | fixed | 002-phase-1 | Indented and quoted literal invocations use the same parser. Dynamic input stays diagnostic. |
| F6 | Older generic checker was mistaken for a stale reach verifier | yes | blocking | fixed | 002-phase-1 | Check the actual reach verifier first. An old checker with no resolver-compatible worker yields missing. |

The focused red run had three failing review controls. Additional controls cover pre-reach installations, overlapping callable identities and a package with a directory-only worker mapping. The reviewer read the original bytes. The repairs were checked locally.
