# Owner rulings on the plan's open questions

These are the owner's rulings, given 2026-12-21 in this milestone's session, on the questions left open in the approved plan (`notes/generated-scope-pins-plan.md`, SHA-256 `5a271acf80b8c21e2f94f372d02c0f2fb0948848c178b3933075e81261261b6a`) and its record [001-plan.md](../001-plan.md). They do not change the plan's bytes.

| Question | Ruling (the owner's choice, verbatim) | Effect |
|---|---|---|
| Q1, design | "Pin file list (Recommended)" | Option A: `"pin": "paths"` in the row and the ruling. Binding to the builder stays out of scope. |
| Q2, `devtools/ci_local.sh` | "Keep content pin (Recommended)" | Option (a). O6 stays deferred and is not done in this milestone. Edits to that script still need the owner's approval. |
| Q3, names | "Use these names (Recommended)" | The field is `pin`, with the one value `paths`. The subcommand is `scope-refresh`. |
| Q5, #246 | Settled outside this milestone: #246's digests were approved, and PR #249 carries that fix (reported by the session working on #246). | None. |
| Q6, delivery | "One PR (Recommended)" | Phases 1 and 2 ship in one pull request. Phase 3 follows in its own pull request after the release is installed. |
