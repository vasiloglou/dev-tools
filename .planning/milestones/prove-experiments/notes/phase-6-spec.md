# Phase 6 — Reuse measured scope and run the lending example offline

Owner-decided (2026-12-14, delegated under auto=true). Implementation requires measured entry on the next prompt.

## 2. Provenance

The approved plan §§0–10 at SHA-256 3d43bdb5c656de4bf077a48c66147436d244dafacbd5b43c616c74b6c43bf1b7, auto-intake.md and records 001–006 through 522f4c4d. Plan-r1 F1–F6 drove the amendments on generation, independent controls, measurement and enforcement. Phase-5-r2 read the diff through bb72e4d0 (brief e0e668254f9a75f09a96085e061f2cf02d5c47b385ad904f0afdca99be1230c0) and requested changes. The last repair at 87cc55e6 has executable verification. No review opinion covers that repair or this spec. Record 002 governs the continuing evidence lane.

## 3. Obligations

| Source | Obligation | Discharge |
|---|---|---|
| §§1, 4 C6, 9, 10 and record 006 | Carry the demonstrated scope with earlier evidence. Compare revision, source digests, rule and assumptions. Keep unaffected credit when a new policy needs focused measurement | D1–D3, T1–T4 |
| §4 r1, plan-r1 F4 and F6, PROVE.md method record | Import into a new local registered trial. Reject foreign methods and verify each source obligation separately. Preserve ordinary unselected inheritance, prior exits and advisory default | T2–T5 |
| §§0, 2, 3, 6, records 002–005, held-by-checks Q6 and Q8 | Reproduce refutable claims, genuine pinned synthesis, independent labels, variations, reductions, seven designated faults, negative view and honest gaps. Preserve limits of a single bounded model | T4–T7 |
| C5 and record 006 | Reproduce the failing assertion, reference success, normal initial approval and unchanged exact lock. Keep approval separate from reuse | T5–T6 |
| §§5, 8, 9, CONTRIBUTING.md | Public end-to-end example, upgrade and offline recipe, both installed workflows, both sync paths, documentation, pins, inventory and independent diff review | T5–T7, §11 |
| Intake, §7 and 002 | Only dev-tools, existing GND and fictional inputs. Preserve native limitation, open questions and separate close verification | §9, §11 |

## 4. Standing rules

- Independent expectations. Freeze the requested scope and compare to the separate phase-6-corpus key. Preserve earlier decision and fault keys. T1, T4, T6.
- Visible limits. Report exact counts, missing assumptions, source defects and remaining work. T1–T4.
- Reproducibility. Pin immutable challenge and validation roots, source revision and each obligation. Keep the two seed identities. T2, T6.
- Compatibility. Keep ordinary method rows, paid rules, explicit enforcement, approval and legacy behavior. T5.
- A script change comes with a test. T1–T5 cover the reader. T6 runs the example. T7 checks installed probes and mutations.
- The plugins are rebuilt, and released under a new version. Apply release_plugins.py bump locally and build_plugins.py --check. Leave publication to the owner.
- A wording change says what prompted it. Explain why copying the earlier method row can misstate coverage for a new policy.
- Shared skills stay general. Compare structured obligations without borrower or branch semantics. Keep the policy and examples in examples/prove-lending and tests.
- Both agents read the same file. Check both relocated clients and paired plugin deliveries. T5–T7.
- Captures on the site are real output. No simulated output or diagram. Use only observed output for any excerpt.
- The page that describes it is updated too. Update docs/phase.html and point to the example and its limits.

## 5. Goal

A complete matching source satisfies the registered target with zero new measurements and required exit 0. Adding reciprocal borrowing preserves the original credit and leaves exactly one untested obligation with exit 1. Measuring that obligation alone to support restores exit 0. An exact copy of the real lending trial retains its empty and unsupported gaps and required exit 1. Both offline deliveries demonstrate C1–C5 and the new scope comparison.

## 6. Design

| Capability | Component searches and inspected definitions | Decision |
|---|---|---|
| Registration and import | inherit evidence, trial facts, git grep trial_facts, check_challenge and _fault_bindings | Adapt phase.state and reuse its local method, kept-close and strict file checks. The existing copy instruction cannot bind a later trial |
| Compare obligations | challenge manifest, scope comparison, git grep _challenge_manifest, _challenge_validation and _validation_status | Reuse the validated manifest and verdict. Add typed comparison here. Component search scope_parameters describes Python parameters |
| Run an offline example | fixture lock, acceptance test, git grep generate, measure, exercise_promotion_lock and mixed_example | Reuse C1–C5 commands, example and lock. Provide a self-contained walkthrough without importing tests or .planning |
| Installed checks | installed parity, offline plugin, git grep installed_probes, _validation_probe and _promotion_probe | Adapt plugins.parity and tests/test_plugins.py installation pattern. Keep the base parity gate independent of GND |

### Selection and files

Use skills/phase/process-phase/references/trials.md as the normative home. In scripts/phase_tool.py under the same skill, extend check_challenge(pl: Planning, nn: str, methods: list, *, facts: dict, notes: list | None) -> list. Add _challenge_inheritance(folder: Path, *, phase: str, pin: str, local_pin: str | None, proposals: list | None) -> tuple[str, str] and _scope_match(source: dict | None, target: dict) -> str. Adapt _challenge_manifest(folder, trial, pin=None, *, proposals=None, details=None) to return the existing status and counts and expose validated data to an optional internal dictionary. Avoid a second verdict calculator. Reuse the C4 flat binding grammar with an exact inheritance_ prefix. Record searches and reuse decisions before adding governed modules.

Use the normal local method row and kept close in the new phase. Pin the raw SHA-256 of the target's inheritance.json as inheritance_<local-trial-id> in CONTEXT. Freeze the reviewed source and requested obligations before any focused measurement. Keep the normal separate fault_plan_<local-trial-id> binding for a new local measurement. Neither selection nor import runs saved code, writes files, creates a trial or changes a lock. An unbound report or dangling binding gets no credit. Omission of both preserves ordinary behavior. The method table names only local registrations. Ordinary unselected inheritance guidance remains available.

Use one prior source snapshot per import trial. Multiple methods can import independently. Copy the original C2–C4 evidence to the fixed directory inherited/<source-trial-id>/ inside the new trial. Keep original bytes and IDs. Validate the trial ID before constructing any path. Require real directories within the trial and refuse links, traversal and nested import chains. The source is a snapshot of a previously reviewed kept trial, never a foreign method registration. Check its phase, revision, plan and root hashes against the reviewed original when preparing the import. The checker validates the supplied bindings offline. It cannot authenticate a Git revision, authorship or an owner who replaces the external pin.

Illustrative inheritance.json. Replace angle brackets with actual lowercase hashes. revision is the full 40- or 64-digit source Git object ID. phase is a canonical numbered source phase. Require the source phase to precede the local phase in numeric phase order. A later phase may reuse a phase-local ID string.

    {"version":1,"trial":"EXP-002-trial","source":{"phase":"04","trial":"EXP-001-trial","revision":"<commit>","challenge_sha256":"<hex>","validation_sha256":"<hex>","plan_sha256":"<hex>"},"obligations":[{"id":"demo","rule_sha256":"<hex>","scope":{"desk":1},"required":["eligible"],"dependencies":{"model":"<hex>","generator":"<hex>","adapter":"<hex>","decisions":"<hex>","gnd":"<hex>"},"source_sha256":"<hex>"}]}

Each requested row is a C2 obligation plus source_sha256. For an ID present in the source, compute the canonical SHA-256 of the following object with the actual entire source descriptor and original C2 row. The source roots transitively bind the manifest, seed, cases, expectations, C3 adapter, subjects, variations, observations, reductions, controls and outcomes. For a new ID only, require JSON null for source_sha256. Compare every requested ID independently. A change to the measured subject, variant protocol or designated control set requires an explicit change to the reviewed descriptor. Represent a changed application or protocol by updating the relevant reviewed dependency or rule digest. A later checkout revision alone supplies no evidence of equivalence.

    {"source":{"phase":"04","trial":"EXP-001-trial","revision":"<commit>","challenge_sha256":"<hex>","validation_sha256":"<hex>","plan_sha256":"<hex>"},"obligation":{"id":"demo","rule_sha256":"<hex>","scope":{"desk":1},"required":["eligible"],"dependencies":{"model":"<hex>","generator":"<hex>","adapter":"<hex>","decisions":"<hex>","gnd":"<hex>"}}}

### Order and results

1. Preserve prior proof checks and the existing advisory or required setting. Resolve registered methods inside the configured local home. Check phase, kept close, answered result and unchanged conclusions. An invalid method, orphaned report, invalid binding or missing snapshot cannot earn credit. A malformed import fails required mode and is reported in advisory mode. Isolate unrelated methods.
2. Validate exact schemas, version, nonempty unique requested IDs and variants, strict UTF-8, finite JSON, raw hashes and trial links. Reject duplicate keys, unexpected fields, malformed digests, missing children and source row substitutions even if the outer pin is recomputed. Recheck the full prior challenge with its pinned plan and existing C2–C4 readers. Require complete linked roots for this format. Incomplete but well-formed measurements retain their verdict. Reject a source from the current phase. Never attach a proposal to the new trial for an inherited discrepancy.
3. Compare the current request to the bound source by ID. An unknown target scope always remains unknown. Otherwise an absent source row is untested. An unknown scope value (JSON null at any depth) in a matched pair is unknown and cannot establish equivalence. Otherwise compare rule, dependency map, required variant set and complete typed scope. Object key order is irrelevant. Scope arrays retain order. Keep booleans distinct from numbers. A differing dimension, addition or removal is changed. Report the affected obligation and differing fields. Do not interpret free text, infer subsets or expand an old claim. Malformed data is distinct from unknown.
4. A matching, adequately measured source row is covered. Coverage describes the scope of the measurement. Carry its product_defect if present. A matching inadequate source is untested. Preserve missing counts and reasons. Never use a different seed or remove source requirements to repair an inadequate measurement. Where the original report supplies only a joint verdict, conservatively apply it to matching obligations and expose that limitation.
5. A target may supply ordinary C2–C4 files in its own root for a focused measurement. Match the local manifest to the requested IDs it measures with exactly the same typed comparisons. Reject unrelated or conflicting local evidence. Keep the source classification visible. A valid new measurement can discharge a changed or untested row with known dimensions. Unknown scope needs clarification first. No local observation can turn an unrelated source defect into support. A prior defect on matching scope stays visible. Validate all supplied local reports and pins, including incomplete or orphaned files. Preserve C5 selection only for verified local reductions.
6. Emit the source revision and trial, sorted per-ID classifications (covered, changed, unknown, untested), changed dimensions, local outcomes, reused count over requested count, and remaining IDs. No caller-supplied score. Missing coverage, unknown scope or inadequate applicable measurement takes priority over product_defect. Any applicable defect then outranks supported. Required exits 0 only for full support with all prior gates satisfied. Advisory notes preserve prior exits. A recorded application answer of unknown retains its C4 meaning.

### Integration

Update references/discuss.md, references/trials.md and templates/PROVE.md to distinguish ordinary copying from verified local imports. Include upgrade and opt-out instructions. In examples/prove-lending/README.md supply the disposable installation and end-to-end commands. Provide a small local walkthrough driver if needed, with main() -> int in examples/prove-lending/walkthrough.py. Use only the explicitly supplied installed tool, public example and a fresh disposable project. Fail on an occupied destination. Keep an explicit review boundary before the initial demonstration lock. No automatic re-lock. Exercise the same path in T6. Avoid copying a checkout into the example. Preserve separate control inputs and answers and use existing GND 0.7.1 with synth at 391db8de. Prepare dependencies before going offline.

## 7. Decisions

| ID | Cost of alternatives | Delegated ruling (o), 2026-12-14 |
|---|---|---|
| D1 | Copying a foreign row loses local registration. Re-executing every source defeats reuse | Bind a checked snapshot to a new local trial. Keep ordinary unselected behavior |
| D2 | Free-text comparison or subset inference can silently extend coverage. Whole-phase invalidation discards matching obligations | Compare typed descriptors per ID with independent digest links and preserve joint measurement limits |
| D3 | Counting an unverified new policy changes required exit 1 to 0. Requiring a full repeat loses focused reuse | Preserve matching credit, measure just the new scope and retain verdict priority |
| D4 | A demonstration that prunes real gaps overstates support. Requiring GND for base parity breaks plain users | Demonstrate positive reuse on complete controls, real gaps on both seeds and offline installation separately |

## 8. Tests and verification selection

| ID | Cases and expected exits | Gate |
|---|---|---|
| T1 | tests/test_phase_trials.py resolves all 12 corpus rows. Exact required 0, scope or dependency change 1, new policy 1, focused follow-up 0. Verify each count and remaining ID | FOCUS |
| T2 | Same file. Mutate revision, trial, root, plan, manifest, row mapping and individual dependencies. Recompute outer pin independently. Swap source rows, use duplicate IDs, foreign method, wrong phase, open or dropped trial, stale close, bad encoding, nonfinite numbers, links, path escape, missing child or recursive import. Invalid evidence required 1 and advisory diagnostic | FOCUS |
| T3 | Same file. Multiple IDs, methods, identical trial names in distinct phases, reordered object keys and variants, lists, typed numbers, nested unknown, missing dimension, changed model or GND, absent new row and contradictory local evidence. Preserve unaffected results. All covered 0, outstanding or conflicting 1 | FOCUS |
| T4 | Same file. Complete, defective and inadequate sources and local trials. Withhold credit for gaps, missing observations, truncation and survivors. Preserve counts and defect priority. New unmeasured scope required 1. An unrelated local success cannot clear it | FOCUS |
| T5 | Same file and tests/test_phase_trial_rules.py. Advisory and required, legacy copying, plain, paid, native, mixed trials, C1–C5 including proposals, prior refusal and both sync clients. Preserve existing exits and reject orphan selections | FOCUS |
| T6 | tests/test_phase_trials.py or tests/test_plugins.py. Run the public recipe outside the repository with each copied installation. Include claim controls, both genuine seeds, transformations, 7/7 and 6/7, gaps, locked assertion 1 then 0 on unchanged bytes and altered fixture 1. Verify inherited lending gaps required 1. Record command, elapsed time and truncation. No network calls | EXAMPLE |
| T7 | tests/test_plugin_parity.py and devtools/plugin_parity.py. Both isolated providers reuse a complete matching obligation and refuse expanded or corrupted evidence. Mutate the comparison and row binding separately. Broken copies detected, intact parity and mutation tests exit 0 | PARITY, MUTATION |

Run tests first on beast-3. Use the pinned environment, one measurement per fresh registered trial, seeds 17 and 29, at most 50 cases and 30 seconds per seed within the combined example budget. Repeat checks by reading retained outputs. Keep the mandatory baseline and default two-hour ceiling. Keep base parity free of synthesis dependencies.

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugins.py -k 'paired or prove_lending' -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py -k 'challenge or inheritance' -q
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_release_plugins.py tests/test_ci_local.py -k parity -q
    uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    bash devtools/ci_local.sh parity

Refresh tests/fixtures/plugin-parity/cells.json and runner pins in devtools/ci_local.sh and devtools/release_plugins.py. Inspect devtools/plugin_inventory.json, both delivery maps and the relevant docs. Keep both transitional maps empty. Run strict changed index against 522f4c4d, staged and range checks, reach, coder, parity-base 378d6ef2 and release status. The full matrix and remaining historical suites run once at close.

## 9. Outside phase 6

No automatic trust decision, migration, lock change, remote fetch, GND change, external application, unbounded import chains, automatic approval of a real project's tests, publication or merge. Close review, full matrix, decision sweep, residuals and native replay limitation remain separate. Carry enforcement choice and evidence reuse limits to the question sweep.

## 10. Size

Estimate 200 reader lines, 170 example lines, 330 test lines, 65 parity lines and 100 documentation lines. Count regenerated files separately.

## 11. Approval instrument

Corpus first. Read phase-6-corpus/README.md and controls.json before answers.json. Author lifecycle and adversarial cases around the frozen meanings. No separate spec review. Require the phase diff review through agy Gemini 4 Neon High on dev-tools material only under the existing subscription. No added spending, helpers or controller.

dvt-verification {"driver":"codex","slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}
