# Phase 2 · owner approval · 2026-12-16

The owner ruled in this chat on the [spec](phase-2-spec.md) at 4361d424 and [stories](phase-2/README.md) at 0045c8f9.

> yes, approve the phase 2 spec, D1–D4 and estimates, authorize the measured Codex launcher under the same conditions as phase 1 and continue with implementation

| Decision | Owner ruling |
|---|---|
| D1 | Separate v3 launch journal, explicit scope, stable key and recovery receipt. |
| D2 | Refuse failed registration before dispatch. Preserve process results after dispatch and report collection failure separately. |
| D3 | Join only proven identities or membership. Preserve gaps for uncertain overlap. |
| D4 | Approve the fixture corpus, §8 checks and §10 estimates. No separate spec review. |

Use the released controller with the pinned Codex CLI 0.177.4 and gpt-6.2-astra, the current linked checkout, a separate private phase 2 state directory, and only the launcher's own traces. Limit this phase to twelve measured turns including qualification, up to one hour each. Verify entry and completion. Independent diff review follows verification. No publication.

## Fixture inputs (SHA-256)

    139d5be9e24b81aa0e32221352b9f4e51b37bbbcfb66edc1ad062d4fcfc4b5e6  phase-2/README.md
    3756c306646edd7d6424a9b87b7aabd7f4c1729abbfcac7a2a9eb8d2952d9b96  phase-2/cases.json
    310816df9d34727ee814c5737bc9d73070828dc2a04e4d263dacea696404992b  phase-2/answers.md

Owner approved the spec and estimates on these bytes.

## Bound inputs (SHA-256)

    73a7325a9e62c57d826d5cb31c20f82c8a076afd7bbdd2a6be0926740e544d50  delegated-token-accounting-plan.md
    19146acdd37691b2045c8bfe857d509dc4cb9c8112c9d9efb878c758853be334  phase-2-spec.md
