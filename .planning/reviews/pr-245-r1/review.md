Review of PR #245 at `f0902fa6` (read only; nothing executed except `shasum`, `git`, read-only `gh`, and a key listing of one JSON file). Both SHA-256 values in the brief match.

I found no defect in the changed guard code. Two items need action before merge, and neither changes the guard logic: an owner approval that is not yet in place (F1) and a missing GND-first declaration (F2).

## 1. Findings

**F1. The head `scope.json` digest is not in the owner's CI approval.** `.devtools/components/scope.json` (whole file; rows at lines 137-150 changed).
- Head digest is `5dcd2523e7cffb4dcd67371d8d38da3c818097b8fdf8b0b2d7e7905a71184742`.
- The repository variable `DEVTOOLS_COMPONENT_SCOPE_APPROVAL` lists five digests, including the base `b1ded702…`, but not this one.
- `components_index.py:3334-3339` raises `IndexHold('ambiguous_scope')` when the committed digest is not in the list.
- Consequence (by reading): the manually dispatched "Plugin checks" admission step (`gates.yml:97-106`) and "Commit checks" (`gates.yml:126-128`) would fail at this head. Both are currently skipped, so GitHub has not exercised this.
- `CONTRIBUTING.md:326-337` makes adding the digest the owner's step before dispatch. The PR body says ownership admission exited 0 on beast-3, which needs that clone's local approval to hold `5dcd…`; who added it there is worth confirming.
- Reproduce on beast-3: `shasum -a 256 .devtools/components/scope.json`, then `gh variable get DEVTOOLS_COMPONENT_SCOPE_APPROVAL` and `git config --local --no-includes --get-all devtools.componentScopeApproval`. With only the variable's value in the config, run the admission command from `gates.yml:106`.

**F2. No GND-first declaration for the changed decision is in the files.**
- Changed public outcome: the guard's allow or deny for a prerequisite-bound plan set.
- Decision owner: `roadmap_gate` (`skills/workflow-routing/scripts/prompt.py:833-853`), mirroring `phase_tool.plan_set_id` (`phase_tool.py:2126-2128`).
- Guarded rule: none. The project is Incremental (`.devtools/gnd-adoption.json`), `.devtools/gnd-decisions/` does not exist, and neither the commit message nor the PR body says "Procedural" or records an owner ruling that this decision stays in the standalone hook.
- The substance is there: issue #244 gives the consumer, the input and the expected result. What is missing is the classification that `rules.md:336-345` and `:379-383` ask for.
- Consequence: no `adoption --verify` can replay it, and the static check does not cover a three-argument function.
- Input and consumer: the issue's 16.5 two-plan example with `prerequisites_sha256`, against `prompt.py:roadmap_gate`.

**F3 (style, missing proof). No test feeds the guard the bytes the writer produces.** `tests/test_workflow_routing_guard.py:466-477`.
- The test takes only `plan_set_id` from the installed plugin. The manifest is compact `json.dumps(catalog)` and the pointer line is hand-written `{"01":"…"}`.
- The writer produces `indent=2` plus a newline (`phase_tool.py:2510-2512`) and `{"01": "…"}` with a space (`:7992`).
- By reading, both parse correctly, so I have no breaking input. The decision record's "exercise the writer in regression tests" overstates what is run.
- Driver input: in the same fixture, write the manifest as `json.dumps(catalog, sort_keys=True, indent=2) + "\n"` and the pointer with default `json.dumps`; expect allow.

**F4 (style). The adoption guide sentence can be read as more than the guard does.** `docs/adopt.html:1081-1084` says the guard "checks it together with the plan files".
- The guard checks that the digest is 64 lowercase hex and is bound into the pointer. It does not compare it with the `dvt-prerequisites` declaration in `NN-CONTEXT.md`.
- The PR's own allowed case shows this: `"a" * 64` with no `CONTEXT.md` is allowed.
- This matches the issue's scope; only the wording is loose.

**F5 (style). An unrelated row of `scope.json` was re-encoded.** `.devtools/components/scope.json:97` changed `’` to `\u2019`. It parses identically, and the digest changes anyway because of the plugin inventories.

**Outside the diff.** `prompt.py:795` and `:817` accept two-digit plan numbers only, while the writer accepts `\d+` (`phase_tool.py:2987`, `:7792`). A third plan `01-100-PLAN.md` included in the plan set would be denied at head and at base. `plan.md:26` documents two digits, so the writer is the loose side. This is not a regression of this change.

## 2. Checked and found true (by reading)

- **C1.** The manifest is read from HEAD and must equal the worktree bytes (`prompt.py:838-840`). The identity is recomputed at `:852` with the same expression as `plan_set_id`. The writer's selection is `None` or a SHA-256 hex (`phase_tool.py:2098`), so its truthiness test at `:7986` agrees with `is not None`.
- **C2.** Lines 783-832 are unchanged: branch check, `phase_branch`, inventory, and committed against worktree bytes. `type(record["version"]) is not int` is evaluated only after equality, so it rejects `true` and `1.0`.
- **C3.** Tracing the issue's script through head: both formats return `""`.
- **C4.** The three `prompt.py` copies are byte-identical (`40ffeb02…`). `PLUGIN_VERSION` and both `plugin.json` files say 0.2.100. The line numbers in `modules/skills.md` match the file. The automatic "Phase checks" job ran the generated-plugin and strict index checks at this head and succeeded.
- **C5.** At base, all three copies were blob `f8fc5ad0`, hashed files only, and required exactly three fields, so a prerequisite-bound pointer was denied. The base also accepted `"version": true`, so the new files-only case fails there too.

Matchers I tried, none executed:

| Matcher | Inputs | Result |
|---|---|---|
| Pointer, `[0-9a-f]{64}` fullmatch (`:835`) | `5`, `null`, uppercase hex, 63 and 65 characters, `"../x"` | Deny before the path is built |
| Selection, same pattern (`:847`) | `"invalid"`, `null`, uppercase, integer | Deny; same result as `phase_tool.py:960-965` |
| `record != expected` (`:851`) | list, `{}`, extra key, missing key, duplicate key | Deny |
| `frontmatter` reader on the pointer line | writer's spacing, several phases | Parses |
| Format confusion | files-only manifest with a bound pointer, and the reverse | Deny |

No second parse of rendered output was added. The duplicated identity rule is inherent to a standalone hook, and the parity test ties it to the installed `plan_set_id`.

## 3. Could not check

- Any test run, `build_plugins.py --check`, or the claims of 101 tests and exit 0 on beast-3: the brief forbids running project code here.
- The inventory digests in the scope rulings and the new `verification.json` hash: these need the index tool. Only the CI "Phase checks" result supports them.
- beast-3's local scope approval, and any fast-lane declaration made in the driver's conversation.
- The manual macOS PR checks: skipped at this head.

VERDICT: APPROVE
