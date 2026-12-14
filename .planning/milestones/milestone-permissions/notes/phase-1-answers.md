# Phase 1 · Draft answer key

Use this key after the [case reading](phase-1-corpus/README.md). A field list follows the result label in comparison order. Empty lists mean no field labels. Invalid input raises only `ValueError("invalid scope comparison")`. All outputs exclude input values. No result authorizes a launch.

| Case | Expected result | Why |
|---|---|---|
| C01 | `matched []` twice | A smaller set of actions retains exact alternatives. |
| C02 | `omitted []` | The action was never requested. |
| C03 | `changed [data]` | The approved reviewer is unchanged. |
| C04 | `changed [reviewer]`, `changed [budget]`, `changed [branch]` | Each difference stays independent. |
| C05 | `changed [reviewer, budget]` twice | Exhaustion and different terms share one budget label. |
| C06 | `blocked []` | Denial precedes any permission question. |
| C07 | `unselected []`, then `blocked []` | A missing choice differs from a restriction. |
| C08 | `matched []` for capture, `changed [commands]` for setup | The technical diagnosis and approval of new commands are separate. No claim of working capture. |
| C09 | `changed [reviewer]` in both orders | No complete alternative matches. Equal distances favor the earlier differing field. Reconfirm the complete tuple on amendment. |
| C10 | `matched []` at 3 and 128 rows. Invalid input at 129. | One exact alternative is enough within the bound. |
| C11 | Invalid input twice | Validate all rows before branching. |
| C12 | Invalid input three times | Unsupported action, inapplicable flag and wrong type. |
| C13 | `changed [source, data, budget]` | Keep field order and include exhaustion exactly once. |
| C14 | Invalid input three times | Exact lowercase digest grammar. |
| C15 | `blocked []` five times | A current refusal cannot be converted into an amendment request. |
| C16 | `unselected []` | A missing initial choice precedes budget comparison. |
