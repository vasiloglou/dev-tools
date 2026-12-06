# Phase 2 first review

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Same-line repeat calls collide in GND | yes | blocking | fixed | phase-2-r2 input | Include AST columns in dependency identity. Two same-line calls now enumerate separately. |
| F2 | A present alias can be declared retired | yes | blocking | fixed | phase-2-r2 input | Reject an observed present entry even when a receipt predicts it. |
| F3 | Replacement needs a verifiable change anchor | yes | blocking | fixed | phase-2-r2 input | Require a new/changed destination definition or an actual console entry migration. |
| F4 | Phase-local root override skipped the transition | yes | blocking | fixed | phase-2-r2 input | Independently execute the transition-only origin-to-phase-base comparison and require its policy receipts. |
| F5 | Default comparison scope can exceed analysis directories | yes | hardening | fixed | phase-2-r2 input | Default classifier includes to configured analysis directories. Explicit out-of-analysis subjects refuse. |
| F6 | Relative imports and package submodules receive wrong labels | yes | hardening | fixed | phase-2-r2 input | Resolve relative modules against package context and module-member calls against the imported submodule. |
| F7 | Retirement import can modify the static snapshot | yes | hardening | fixed | phase-2-r2 input | Use a fresh copy, covered by a marker-file fixture. |
| F8 | A nonobject evidence row causes a traceback | yes | hardening | fixed | phase-2-r2 input | Reject malformed row/transition containers with a configuration diagnostic. |

Five original counterexamples exited 1 together before fixes. The review used a single Claude seat; the unchanged published program witnesses were independently replayed.
