Both input files match the SHA-256 values in the brief, so I reviewed the bytes it names. I only read files. Plan mode allowed no fixture runs, so every reproduction below is a path traced through the code. I wrote nothing in the repository, including `plan-r1/review.md`.

Paths: **plan** = `plan-r1-inputs/reachability-upgrade-plan.md`, **spec** = `plan-r1-inputs/phase-1-spec.md`.

## 1. Findings

**F1: a stale installed verifier reads as `present`, so the inspector can report ready falsely, and no repair path exists (blocking).** spec:42 gives four check states: present, missing, manual and inapplicable. plan:25 says to "show each missing, stale or ambiguous piece", but the spec has no stale state.
- A plugin adopter whose committed `.devtools/commit-checks` came from an older plugin has every file, so it gets `present` and possibly `ready`.
- The trial cannot correct this. `reach_gate.py:178` pins the verifier from the proposed tree, so the trial runs the project's old bytes, not "the shipped verifier" that plan:27 promises.
- Phase 2 has nothing to repair with. When an existing unit differs, `install.py:79-83` raises "differs from the delivered file; update the unit before installing" (exit 2), and `install.py` has no update mode.
- Adding `reach_upgrade.py` to `RUNTIME` (spec:36) makes that refusal hit every existing plugin adopter.
- Reproduce: install the unit from plugin N, upgrade the plugin to N+1, then run `install.py`. It exits 2.

**F2: the inspector can find the worker where the verifier will not, which is another false ready (blocking).** spec:31-34 resolves tools with the sync and `check.locations` conventions, which follow directory mappings. `pinned_verifier` (`reach_gate.py:72-90`) looks for the worker only:
- under `unit/plugin/...`;
- at the destination of an exact `source == "skills/components/scripts/python_reach.py"` entry;
- at `skills/components/scripts/python_reach.py` or `scripts/python_reach.py`.

It also needs the unit and worker committed at the revision (`blob(...)`), not just present on disk.
- Reproduce: map `skills/components` → `.claude/skills/components` with no `exclude`. The inspector would mark the worker present, but the verifier refuses with "install the reachability worker at the policy revision".
- The same happens when the unit exists but is untracked or ignored.
- Spec:44's "fresh clone" wording covers only the global plugin cache. The spec needs to say the inspector resolves files exactly as `pinned_verifier` does, reading committed or proposed blobs.

**F3: choosing roots means running project code, and the plan has no state for "roots but no runtime" (blocking, plus an owner decision).**
- `reach_evidence.py:301` refuses any policy without `runtime: true`.
- `verify()` then runs the positive control and per-root queries under GND's Python (`:115-160`).
- So no valid policy can avoid runtime replay. The "automatic immutable trial" (plan:39, D4) runs project code as soon as roots are chosen.
- plan:9 and plan:47 treat choosing roots and authorizing runtime as separate consents.
- Consequence: a maintainer who picks roots but declines runtime gets a policy the verifier refuses. Alternatively, a `sync apply` runs project code the maintainer never consented to.

**F4: the comparison target is unspecified, so the local trial can use a different base from the CI run (wrong snapshot).** plan:27 says "current target merge base" but names no target and no fetch policy.
- `phase_tool.py:3510-3512` uses `origin/<base_branch>`, falling back to the local branch.
- CI uses the PR's base SHA.
- Consequence: with a stale local `main`, the local trial prints a merge base that differs from CI's, with different obligation counts.
- `reach_gate.py:28` also refuses when there are several merge bases (criss-cross history), and the plan doesn't route that case.

**F5: candidates come from HEAD, but roots must resolve at the merge base (wrong snapshot or refusal).**
- `reach_evidence.py:361-363` raises "missing mandatory base root" for any root absent at the base.
- spec:44-46 draws candidates from tracked files at HEAD, plus uncommitted upgrade files (plan:27).
- Reproduce: on a branch that adds a `[project.scripts]` entry, run the upgrade and select that root. The inspector offers it as selectable, and the trial refuses.

**F6: test A contradicts the spec's own state rules.**
- spec:42 reports `missing` only when no reachability-specific capability is configured or delivered.
- A project synced from either released example at 0.1.46 already has `reach_gate.py`, `reach_evidence.py`, `scripts/python_reach.py` and the reachability-aware `components-check.yml`.
- By spec:42 that project is `partial`, yet test A (spec:58) expects `missing`.
- The spec also doesn't say which manifest "identical managed bytes" refers to. As written, the test or the rule must give way during implementation.

**F7: the spec gives two exit codes for an ambiguous module (a normal update can be missed).**
- spec:44 rejects "ambiguous module resolutions", and test D (spec:58) expects exit 2.
- spec:46 gives "ambiguous… targets" a diagnostic, which means exit 0.
- Example: a repo with both `shop/cli.py` and `src/shop/cli.py`. Under the first reading the whole assessment fails with exit 2, and phase 3's upgrade discovery shows nothing.

**F8: the existing `declined` key and the sync unit report are ignored.**
- `.devtools.toml` already has a project-local `declined` list (`sync.py:650-667`).
- `unit_report` (`sync.py:690-735`) already reports untaken units, but marks a unit "new" only until the next apply. That is the real reason a no-op sync goes quiet, and plan:15-16 doesn't mention it.
- plan:31 proposes a second, separate decline preference, and the spec never reads `declined`.
- Consequence: a project that declined `skills/commit-checks` is reported `missing` on every upgrade, and two decline mechanisms can disagree.

**F9: the report schema has no `source_dirs`, which the policy requires.**
- `reach_evidence.py:303-305` needs a non-empty `source_dirs`.
- `module_name` (`:41-44`) needs each function root to sit in exactly one source directory.
- The v1 schema (spec:40) has no `source_dirs` field.
- Consequence: a function candidate outside the source directories phase 2 chooses is offered as selectable, but the trial refuses it with "expected exactly one analysis source directory". Widening `source_dirs` also widens `include` (`:322`), which changes what gets classified.

**F10: the milestone workflow has no phase wiring in code to recognize (completeness).**
- For milestone adopters, reach begin and complete exist only as prose in `skills/milestone/process-phase/SKILL.md:30`. Only `phase_tool.py:3507` performs them in code.
- spec:44 asks for "start and completion wiring". For milestone adopters, `present` can only mean "the file holds those bytes", which conflicts with plan:47's rule against treating text as proof.
- This can't be observed until a milestone adopter reads as `ready` while its agent skips `begin`.

**F11: the CI template hard-codes the runner path, so custom-destination repairs conflict with sync (owner decision).**
- `examples/components-check.yml` hard-codes `.devtools/commit-checks/scripts/check.py`.
- A sync adopter with a custom unit destination (spec test C) receives a workflow that can't run.
- Hand-editing it per spec:44 turns it into drift, which the next apply refuses (`sync.py:256`).
- Phase 2 needs a repair route that doesn't edit a managed file. I did not check whether sync's `values` substitution applies to this file.

**Owner decisions, separate from the findings:**
- Whether the trial may run project code automatically (F3).
- How the target ref is resolved and whether to fetch (F4).
- Whether to reuse `declined` or add a new preference (F8).
- How custom-destination workflows are repaired (F11).
- Whether a bad policy (exit 2) inside a no-op `sync apply` may break the "successful no-op" contract in plan:47.

## 2. Checked and found true

- The trial is honest about missing evidence: `reach_gate.py:205` sets `ok=True` and `evidence_ok` to the real result, as plan:27 says.
- §9's "add 30 counted lines" does trigger the gate, because `reach_changes.py:213` uses `>=` against the default of 30.
- CI selects the base runner only when the merge base has a policy (the components-check template), so the first-enablement PR is judged by its head and later PRs by the base. §9's substituted head runner tests this.
- `check.py --range` calls the gate whenever the merge base or the tip has a policy.
- `after_apply` runs only when files changed (`sync.py:531`), matching plan:16.
- Every root has the shape `{path, name}`, and an empty name means a script. This matches the candidate schema apart from `source_dirs` (F9).

## 3. Not checked

- **No fixtures run:** plan mode allowed read-only actions only, so every reproduction above is a traced code path.
- **Analyzer refusals:** I did not run GND or the worker, so their refusal behaviour is unverified.
- **Plugin builds:** I did not build or inspect the plugin layouts under `plugins/`.
- **Other files:** I did not read `docs/adopt.html`, `reachability-evidence/005-close.md` or the commit-checks `SKILL.md` beyond line 26.

VERDICT: CHANGES_REQUESTED
