# Findings ledger for phase-2-r1

Incomplete packet. The CLI exited 0, but the reviewer reported truncation by 148,378 bytes and did not return the marker. Treat item 1 as a transport failure. The retained response supplied the following independent leads. Their numbers match the response.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F2 | Splicing the outer object emits invalid JSON for an empty report and duplicate keys for a report with context | yes | hardening | fixed | 66d5b81911e7b054e83b3bb40b0e5fb963e6745c | _print_context with an empty dict gave Extra data. test_pilot_context_json_merges_report covers both inputs. Serialize once. |
| F3 | The path description omits the ban on embedded colons | yes | hardening | fixed | 66d5b81911e7b054e83b3bb40b0e5fb963e6745c | The timestamp label in item 3 raised invalid context evidence path. Keep portable labels. test_pilot_handoff_reference_forbids_colons_anywhere and test_pilot_invalid_logical_path cover the contract. |
| F4 | Percent-encoded keys survive in inline evidence and Markdown | yes | blocking | fixed | 66d5b81911e7b054e83b3bb40b0e5fb963e6745c | The synthetic encoded key was visible in _context_events despite metadata redaction. test_pilot_refuses_encoded_secret_in_required_prose and report controls cover mixed and encoded cases. |

The other observations supply no incorrect supported invocation. The public parser rejects negative budgets, documents long options, and keeps ordinary invocations. IDs are exact strings. No normalization is promised. Keep readiness and source revalidation separate. See the record for refactoring review.
