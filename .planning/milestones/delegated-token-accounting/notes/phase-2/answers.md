# Phase 2 answer key

| Story | Expected result in each installation |
|---|---|
| Combined | Four measured attempts of seven. Fresh input 80 + 30 + 40 + 8 = 158. Reads 20 + 10 + 10 + 2 = 42. Inclusive input 200. Output 12 + 5 + 8 + 3 = 28. Reasoning has 5 known and two unknown rows. Missing native sibling, unsupported agy and interrupted helper each contribute one gap. Partial on every replay. |
| Helpers only | Two measured calls yield 100 inclusive, 80 fresh, 20 read and 16 output. Redelivery adds nothing. Both driver checks refuse, coverage partial. |
| Stream | Count 50 inclusive and 8 output once. With the incomplete second turn and no valid summary, keep 20 and 3 with a gap. If only the final total has uncertain membership, retain verified disjoint increments and quarantine the total. |
| Recovery | Initially one pending launch and no counters. After recovery day one has one launch resolved later. Day two has one carried-in measurement for phase 2, no new attempt. Both days together have one attempt and 50 inclusive. There is no second dispatch. |
| Review | One registration per real launch. Only delegated state changes. Text, digest, verdict or failure and process status match the corresponding control. Retain counters on nonzero exit. Timeout is interrupted. agy usage is unsupported regardless of verdict. No driver means partial. |
| Mixed | Codex alone has 100 inclusive. Project fresh 88, read 23, writes 2 known with any missing fields flagged. Output 12 known and one unknown row. With explicit zero the unknown output row disappears. No combined inclusive input. |
| Collision | Same call counts once. Conflicting amounts are excluded. Conflicting phase assignments contribute once as unassigned. A proven distinct call with equal amounts counts again. |
| Consent | Invalid setup or failed registration refuses before dispatch. A terminal write failure preserves the process result, leaves a pending attempt and emits a safe diagnostic. Revocation refuses further collection. No fallback driver write. |
