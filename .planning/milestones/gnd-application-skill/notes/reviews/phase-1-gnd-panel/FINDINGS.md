# Findings and dispositions

| ID | Panel concern IDs | Class | Reproduction and disposition |
|---|---|---|---|
| F1 | codex/provider-fd-stdout, glm/glm-8f094979-c2 | Blocking | At 8f094979 a false provider using os.write(1, …) produced exit 1 and stdout 99. The child process, pre-bound logging and buffered writes also leaked. Fixed at abc7814d. Both provider outcomes now exercise this boundary. |
| F2 | qwen/containment-guards-wrap-provider-call-only | Hardening | A checker raising SystemExit(0) produced exit 0 and empty output. Fixed at abc7814d. Checker diagnostics and exits now have regression cases. |
| F3 | kimi/gnd-p1-f5-removal-narrative | Completeness | Repeated the mutation on 8f094979. The observed behavior matched the first checkpoint. The exact substitutions and outputs are retained in mutation.txt. |
| F4 | kimi/gnd-p1-size-unmeasured | Completeness | The checkpoint omitted the size. The numbered phase record measures the four files. |
| F5 | glm/glm-8f094979-c1 | Completeness | The badge trial belongs to phase 2 under the approved plan. Phase 1 establishes the independent prime exercise only. |
| F6 | glm/glm-8f094979-c3 | Completeness | The earlier suite covered malformed integers, but lacked zero- and two-argument tests. Both already gave exit 2 and empty stdout. Added both cases in abc7814d. |

Gemini approved with no concerns. The five valid responses met the quorum of three. The owner’s ruling requires resolution of blocking findings before phase 2. Four focused cases failed before the implementation change. Both post-repair test layouts ran 35 cases with zero skips. The panel reviewed 8f094979. The coordinator verified the repair at abc7814d using executable regressions.
