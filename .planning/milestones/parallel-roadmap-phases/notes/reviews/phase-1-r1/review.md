# Review: phase-1-r1 (#248 Phase 1 diff, `585e0b33` → `c90673af`)

All 48 digests in the brief match. Nothing was executed: every finding below is a trace by reading and still needs reproduction on beast-3 before it is believed.

I found no false grant, no effect and no routing error. I found four cases where a legal input gets a wrong refusal or a wrong hold.

Line numbers are in `skills/milestone/process-roadmap/scripts/roadmap.py`; both plugin copies share its digest `a87c5b8f…`. Reproduction inputs use the helpers in `tests/test_process_roadmap.py` (`numbered`, `phase_save`, `phase_call`, `phase_rows`, observer `s.host`).

## 1. Findings

F1. A valid, current proof is held forever after one transient roadmap defect in history (lines 1105–1112, 1140–1141, 1153, 1202–1204).
- **What is wrong:** `phase_proof` runs the strict `phase_records` grammar over the whole ROADMAP and STATE of every revision from the transition to HEAD, and of the transition's first parent. Any `Invalid` raised for an unrelated block is swallowed by `except Exception` and the proof becomes `None`.
- **Consequence:** every dependent shows `verified=- holds=proof next=verify`, and no verifier can clear it, because the bad commit stays on the ancestry path. Spec §6.4 allows a proof hold only for an absent or stale proof, and `preview.md` promises the proof stands "if the phase stays complete along every ancestry path".
- **Reproduce:**
  1. `s = numbered(); body = s.roadmap.read_text()`
  2. `s.roadmap.write_text(body + "\n## Phase 18.1: Draft\n\n- **Slug:** draft\n- **Status:** not_started\n- **Depends on:** 17.1 through 17.5\n"); phase_save(s, "draft")`
  3. `s.roadmap.write_text(body); phase_save(s, "remove draft")`
  4. `phase_rows(phase_call(s, host=s.host))["17.1"]`
- **Expected:** `slot=1` and `verified=16.5@<transition>`, as in the existing `history` compat case. **Predicted:** `verified=- holds=proof slot=-`.
- The range prose is the input the spec's own measured premise says the shipped reader tolerates.

F2. Legal STATE and ROADMAP text that the shipped reader accepts is refused with `invalid-roadmap` (lines 1011–1017, 1038–1043).
- **What is wrong (a):** the frontmatter duplicate-key check treats every unindented line containing `:` as a top-level key. Two unindented list items with the same text before the colon count as a duplicate; one item with a quote before the colon also fails.
- **Reproduce (a):** `s.state.write_text(s.state.read_text().replace("base_branch:", "blocked_on:\n- reason: vendor reply\n- reason: legal review\nbase_branch:")); phase_save(s, "list"); phase_call(s, host=s.host)`
- **Expected:** exit 0 with 17.1 `slot=1`, as in the indented `state` compat case. **Predicted:** exit 2 `error invalid-roadmap`.
- **What is wrong (b):** the prose-heading exemption only covers headings without a colon.
- **Reproduce (b):** `s.roadmap.write_text(body + "\n## Phase notes: draft\n"); phase_save(...)`.
- **Expected:** the same rows as the committed `## Phase notes` case. **Predicted:** `error invalid-roadmap`.
- Both are matchers fitted to their fixtures. Either defect, once committed and later fixed, also triggers F1.

F3. A stray file beside the phase folder hides an approved plan scope (lines 1121–1124, used at 1240 and 1168).
- **What is wrong:** `phase_folder` matches any child of `phases/` starting with `KEY-`. The existing readers take directories only (`phase_tool.py:450` `phase_dir`, `phase_tool.py:5950` `_exposure_plans`). This is a second matcher for something an existing helper already does.
- **Reproduce:** use the `checkpoint` compat setup (17.1 `plan_approved`, plan `phases/17.1-example-1/17.1-01-PLAN.md` with `- **files:** src/p1/`), add `write(s.roadmap.parent, "phases/17.1-NOTES.md", "x")`, `phase_save`, then `rows()["17.1"]`.
- **Expected:** `scope=src/p1/ slot=1`. **Predicted:** `scope=? holds=scope next=declare-scope`.
- The same lookup at line 1168 would fail a native proof for that phase.

F4. A model denial on `phase_inputs_ready` is reported as a proof hold (lines 1355–1358).
- **What is wrong:** any missing input other than `dependencies_recorded` is labelled `proof`.
- **Reproduce:** in `test_selected_phase_model`, append `{"fact_type":"slot_available","bind":{"phase":"$phase"}}` to `phase_inputs_ready`'s `require`.
- **Consequence:** the row reads `recorded=02 verified=02@H … holds=proof next=verify`, telling the reader to verify what is already verified. Expected `holds=model next=inspect-model`.
- The committed test asserts this output at line 3180, so it is deliberate. It is the same class as the earlier F7, and needs a changed model to appear.

Style, no observable wrong result:
- `PHASE_INPUTS` (lines 925–930, enforced at 972) restates the three conjunctions in code as a floor. Decisions still come from the model alone, but the rule now lives in two places and a legitimately relaxed model exits `invalid-model`.
- `holds=model` and `next=inspect-model` are not in the spec's §6 field table; they came from the initial reading.
- The proof walk at line 1153 spawns roughly one `git ls-tree` per commit since the transition, on every observed preview.

## 2. What I checked and found true

- **C1 routing and legacy.**
  - The `--phases` branch is positional and rejects mixed forms, repeated options, `run`, `resume` and workers with `invalid-option`.
  - `delivery(..., requested="phase")` turns `Conflict` into `workflow-conflict`. The legacy `delivery` default and `preview()` are unchanged.
  - `WORKFLOWS` has one consumer. The `process-phase` rewrite changes nothing in the new text: source and installed SKILL.md differ only by the note and the two-form guard.
  - `process-roadmap-phase/scripts/phase_tool.py` exists in both plugins with the source's digest.
- **C2 rejection and no grant.**
  - A slot is assigned only when `phase_decide` asserts `slot_available`.
  - A stale or wrong `head` replaces the whole host, including proofs and gates.
  - A Boolean or negative `free`, duplicate or overlapping owners, and paths without owners make live unavailable.
  - A scope mismatch holds the phase.
  - Ordinary proof is never accepted where the verification marker or governed policy is witnessed; the marker path matches `phase_tool.py:8346`.
  - Reopen-and-restore and reappearing deletions fail the proof.
- **C3 effects.** Git calls are read-only with optional locks off, documents come from HEAD blobs, bytecode writes are off, and nothing is launched.
- **Matchers tried without a break:**
  - `phase_ids`: `017.01`, `17.1,`, `1.2.3.4.5`, fullwidth digits, trailing newline.
  - Field label: `* **Status:**`, `- ** Status:**`, `- **Depends on :**`, `(a) b (c)` annotations, `- **Status**:`.
  - Heading: NBSP, tab, double space, lowercase, `\x0b`-split lines.
  - Wildcard scope: `app/[slug]/page.tsx` widens to `app/`, which is conservative.
  - Completed-list quoting: mixed quotes are rejected.
- **Evidence.** `model-results.json` binds the current model `c043803a…` and consumer `a87c5b8f…`. `ToolError` is not a `ValueError`, but no reachable preview path raises it.

## 3. What I could not check, and why

- Every finding above and every test or gate exit code: read-only by the brief, with no execution on this Mac and no SSH.
- The GND conformance and transition files, which are kept on beast-3 outside Git.
- The cost of the proof walk on a long history (needs timing).
- Live Codex and Claude plugin-root resolution.
- A synced project that keeps a leftover `.devtools/phase_tool.settings.json` with no companion settings file. That lookup predates this diff.

VERDICT: CHANGES_REQUESTED
