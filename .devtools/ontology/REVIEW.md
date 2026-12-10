# Repository ontology bootstrap

The owner approved the census and ownership claims on 2026-12-10. Source baseline is `main` at `9dcf832c31b4323a66028193bcf6ebb1645fbd9f`. The `wave-adoption` milestone for issue #120 was admitted using the committed rulings.

## Proposed scope

The census classifies all 2,321 baseline paths. It governs 46 paths across 20 implementation components. The component index assigns the 29 regular Python files. The policy proposes 17 manual assignments for shell launchers, rule and verifier data, toolchain inputs, and CI workflows.

| Area | Tracked | Governed |
|---|---:|---:|
| `.github/` | 3 | 1 |
| `devtools/` | 9 | 8 |
| `skills/` | 113 | 37 |
| Other paths | 2,196 | 0 |
| Total | 2,321 | 46 |

The proposed scope covers executable behavior and the inputs that drive it. It excludes authored skill and agent instructions, templates, examples, tests, public documentation, and historical records from governed ownership in this first baseline. Authored skill exclusions name exact files so new paths under a skill receive their own scope decision. Generated plugin copies are excluded in favor of their canonical implementations. The phase copy of `review_tool.py` is a Git symlink and the regular target in the milestone skill supplies the ownership evidence. `devtools/PLUGIN_VERSION` is a release counter, while the implementation that changes and publishes it is governed.

## Proposed ownership

Each claim points to line ranges and the exact Git-source SHA-256 for its supporting files. Open [the machine-readable claims](mappings.json) for the locators.

| Component | Claim | Sources |
|---|---|---:|
| `cleanup.scan` | Discover development artifacts and assess or apply cleanup to explicitly selected rows. | 1 |
| `coders.attribution` | Record and check coder attribution, inspect contributions, and manage configured coder trials. | 1 |
| `coders.capture` | Bind opt-in harness events to a repository phase and record observed turn evidence. | 1 |
| `coders.usage` | Import and aggregate usage observations and verify backfill by replay. | 1 |
| `commits.check` | Run staged and committed gate checks, classify reachability and safety obligations, and replay their evidence. | 11 |
| `commits.install` | Install and inspect the commit gate, including reachability adoption and the local launchers. | 6 |
| `components.index` | Read, search, and verify the component catalogue, composition, and module ownership. | 1 |
| `components.ontology` | Reconcile component snapshots and verify independently reviewed ownership before starting governed work. | 3 |
| `components.reach` | Extract Python reachability facts and explain possible paths and analysis limits. | 2 |
| `components.rules` | Judge repository component, branch, hand-off, trial, and search observations against their rule definitions. | 5 |
| `handoff.notes` | Record and validate development transfer evidence and resume from a hand-off. | 2 |
| `migrate.from_gsd` | Survey and convert a GSD planning tree while preserving the source material. | 1 |
| `phase.coder_pool` | Resolve configured coder accounts and effective track capacity. | 1 |
| `phase.codex_gate` | Check a Codex turn against the configured phase scope and project checks. | 1 |
| `phase.state` | Maintain phase state, approval gates, approved plan sets, and wave admission and acceptance evidence. | 2 |
| `phase.test_selection` | Select pytest cases for the requested or already completed phases. | 1 |
| `plugins.build` | Generate plugin distributions and their toolchain bindings from canonical source files. | 3 |
| `plugins.release` | Bump the shipped plugin version and tag and publish a verified release. | 1 |
| `review.rounds` | Prepare, run, and verify independent review rounds and their bound evidence. | 1 |
| `sync.copies` | Survey and reconcile copies of development tooling delivered to consumer projects. | 1 |

## Admission rehearsal

The released admission tool ran against a disposable clone of the same baseline with this census and these ownership claims. A synthetic reviewer and an ephemeral Ed25519 key supplied the signatures only in that clone.

| Case | Observed result |
|---|---|
| Missing signatures | `start` exited 3 and kept the request pending |
| Tampered signature | `resume` exited 3 and reported failed signature verification |
| All synthetic signatures verified | `resume` exited 0 for the same request, with 46 governed paths and 20 active mappings |
| Phase tool changed after signing | `resume` exited 3 and identified stale `phase.state` evidence |
| New path under an existing prose-only skill | `resume` exited 3 and named the unclassified path |

The disposable clone was removed after the rehearsal. The owner approved the claims and directed removal of signature verification. Committed rulings bind the claims and exact source bytes. The two changed source locators were refreshed to cover the requested admission and wave-adoption changes.

## Owner review and committed rulings

1. The owner approved the scope and claims on 2026-12-10 and selected `vasiloglou` as the independent human reviewer for the Codex-authored claims. The policy records one year of UTC dates, through 2027-12-09 inclusive.
2. Commit the policy, mappings, and independent ownership rulings together. The policy identifies the owner as the independent human reviewer, with the approved validity window.
3. Resume the existing `wave-adoption` admission using the committed files and the updated verifier.

The ruling format and maintenance procedure are in [the repository ontology guide](../../docs/ontology.html).

## Identifiers of the reviewed drafts

- `ontology-policy.json` SHA-256 `aaea4cbbdf5c9a7e4adbb4096bf1bc28fa6c47788e54d9391c1358e731eef7ff`
- `mappings.json` SHA-256 `33e76a79dd0ceee4a1c98a7f4a3e214b3e2a09645d8a072ba4f8b19c07560035`
