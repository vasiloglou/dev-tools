# Phase 2 spec · implementation findings

## 2026-12-14 · Coverage before approval

The §9 row is “`tests/test_tools.py -k mvp_roadmap` must exercise the roadmap equivalent in both plugins, including the unclaimed test, failed first proof, filter, retry, adoption and gap cases.” Cases A–D in the spec divide that obligation.

On a0c6d70a with only the first test delta (SHA-256 a22d3b5f88624fc8b206b639095ced01c63d3e1216451e8308828c8a79d0b45b), the single plan check exited 0. The plan set named test_skips_hidden as uncovered. The direct transition still returned plan_approved with exit 0. The two installed regression tests exited 1 on that unexpected approval. The failure occurred before the prototype wave or any new CLI option.

The expanded test delta (SHA-256 378c636e925e3072b86e924c0010fb9f97553ec543343ad21a5e74275c08a59f) collected 20 roadmap cases, all red. Both installations admitted a partial listing candidate and accepted adoption without an observed call. The new authorization option also does not exist on this revision, so those parser refusals establish no coverage. The isolated one-sided mutation raised no error. The historical control uses the f1b498de writer in a full clone. Wave audit tests use the documented process-phase script and both installation paths exercise approval.

## First-result checkpoint

Against 4330e4bd plus the minimal generated installation delta 7d040bce4943c5a14d367747d16d6fcf911ab0dea82576f6103e6757080f996f, both listing journeys exited 0. They distinguished a failed partial result from a successful list and filter. Both unclaimed approvals still failed their controls. The next build fixed coverage but exposed two adoption and two replay failures. The build from 8c9e8ce32049ef6f42bd39039e9c914dbc0d2d1528e339322f4895699c656ae4 exited 0 for all 20 cases.

Old tests using a new initializer had neither a prototype lock nor complete claims. Preserve their original contract with the pre-upgrade writer only for initialization in temporary projects. The 30 impact tests then exited 0. Ten further sync cases required the existing plugins-v0.1.9 Git tag in the temporary test clone. Repeating the same selection with that historical ref gave 26 cases and exit 0.

Deleting the version and receipt before the first commit initially went undetected. Track initialization independently in STATE and check the effects of deleting all visible markers after a commit. Absence of one note must never grant a downgrade.

## Compatibility, cost and measurement

The retained-history check now follows the phase number after a directory rename. A collected call, a skip or a second positional test inserted via pytest addopts cannot admit the prototype. Replaying an old acceptance after the next wave requires an intact chain. The independent leaf fixture and guard remain legal. The one-sided mutation initially detected drift but the parent's last-line error dropped the script and exit. Preserve them on one line.

Each phase.state match in the index is an adaptation of the same planning, test observation, approval or replay contract. The paired probe calls the installed reader. The release pin change has no hand-off behavior to reuse. The same historical writer and two-file sample reduce new fixture work. Report the final counts against §10 at record time.
