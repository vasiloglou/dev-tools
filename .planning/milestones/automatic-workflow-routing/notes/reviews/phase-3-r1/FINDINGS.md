# Phase 3 round 1 findings

Gemini returned CHANGES_REQUESTED. The independent round covered the frozen patch in evidence/phase-3/review-input. Subsequent repair bytes have local verification.

| Finding | Reproduced | Class | Disposition | Evidence |
|---|---|---|---|---|
| CRLF line endings cause false denial of a valid committed milestone approval. | Yes, both adapters denied an approved fixture. | Blocking | Fixed in worktree, pending phase commit. | The repair's red log records two unexpected denials. The green run verifies 14 cases, including approved, stale and malformed controls. Normalize CRLF for parsing the ruling while preserving the original Git bytes for binding and hashing. |
| Claude native write decisions and fault behavior lack live confirmation. | Yes, the host provider rejected the prompt before a tool call. | Blocking | Open | The sandbox reported missing credentials. The host reported the weekly account limit. Retain both diagnoses. Gate C requires real tool decisions and observed destination bytes after reset. |

Owner disposition, December 11. The native Claude finding is deferred under the explicit Gate C amendment. All four Gemini substitute cases exited successfully. Claude coverage remains pending. The repaired product has local regression and native Codex verification. Gemini's original verdict applies to the pre-repair bytes.
