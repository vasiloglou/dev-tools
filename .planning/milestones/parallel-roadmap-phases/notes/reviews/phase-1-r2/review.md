All 55 digests in the brief match, and nothing was executed: every finding below is a trace by reading and needs reproduction on beast-3 before it is believed.

The four r1 reproductions trace as fixed and I found no false grant, effect or routing change. Two residuals of the same class as r1 remain (a wrong refusal and a permanent proof hold on legal input), plus one regression from the F3 repair.

Line numbers are in `skills/milestone/process-roadmap/scripts/roadmap.py`; both plugin copies share its digest `30d967f6…`. Reproductions use the helpers in `tests/test_process_roadmap.py` (`numbered`, `phase_save`, `phase_call`, `phase_rows`, `write`).

## 1. Findings

F1.
**The prose-heading exemption still fits its fixtures (line 1044; residual of r1 F2b).**
- **What is wrong:** the exemption applies only when the title starts with an ASCII letter. Any other non-numbered `## Phase …` heading falls through to `require(heading …)`.
- **Reproduce:** `s = numbered(); body = s.roadmap.read_text(); s.roadmap.write_text(body + "\n## Phase-out plan\n"); phase_save(s, "prose"); phase_call(s, host=s.host)`. Also try `## Phase Überblick`, `## Phase à venir`, `## Phase (optional) hardening` and a bare `## Phase`.
- **Expected:** exit 0 with 17.1 `slot=1`, as in the committed `prose` case; the shipped `PHASE_HEADING` ignores all of these.
- **Predicted:** exit 2 `error invalid-roadmap`.
- **Same class, unchanged line 1017:** a quoted top-level STATE key such as `"note": x` is refused at HEAD, though the shipped reader accepts it.

F2.
**An unrelated historical heading still holds a valid proof forever (lines 1049–1054; residual of r1 F1).**
- **What is wrong:** history mode skips another phase's heading only when the text before the first colon is dotted decimals. Anything else is appended and then fails `require(heading …)`, and `phase_proof` swallows that as `None`.
- **Reproduce:**
  1. `s = numbered(); body = s.roadmap.read_text(); t = s.head`
  2. `s.roadmap.write_text(body + "\n## Phase 18.1 - Draft\n\n- **Status:** not_started\n- **Depends on:** none\n"); phase_save(s, "draft")`
  3. `phase_call(s, host=s.host, error="invalid-roadmap")`
  4. `s.roadmap.write_text(body); phase_save(s, "remove draft")`
  5. `phase_rows(phase_call(s, host=s.host))["17.1"]`
- **Expected:** `verified=16.5@t slot=1`, as in the committed `draft` case.
- **Predicted:** `verified=- holds=proof slot=-`, which no verifier can clear.
- **Other inputs:** every F1 heading committed and later removed, and `## Phase 18a: Draft`.
- **Arguable sibling:** a transient `completed_phases: "16.5, 17.x"` has the same effect, though that field is the witness itself.

F3.
**The F3 repair now ignores link siblings that the existing reader refuses (lines 1150–1151; hardening).**
- **What is wrong:** the filter keeps mode `040000` only. `_exposure_plans` (`phase_tool.py:5951–5953`) counts `120000` and `160000` as candidates and stops with "expected one phase directory". `phase_dir` (`phase_tool.py:450–453`) follows a symlink that sorts first.
- **Reproduce:** the `notes` case, replacing the `17.1-NOTES.md` write with `os.symlink("17.1-example-1", s.roadmap.parent / "phases/17.1-alias")`.
- **Expected:** `scope=? holds=scope next=declare-scope`, as before the repair.
- **Predicted:** `scope=src/p1/ slot=1`.
- **Consequence:** a slot can be offered on plans from a folder the phase workflow may not use. The r1 wording ("directories only") led here; the existing reader is stricter.

F4.
**The committed gate record does not cover the repaired bytes (completeness).**
- **What is wrong:** `evidence/phase-1/verification.json` was added in `ef1f3e27` but records `head` `c90673af`, and its reader-audit output is `a87c5b8f…`. The consumer is now `30d967f6…`.
- **Consequence:** the r1 ledger shows only the pytest selections rerun after the repair. Nothing committed shows G1-reader, route, parity, legacy, build or index exiting 0 on `ef1f3e27`.
- **To close:** rerun the spec §8 reader-audit and `build_plugins.py --check --parity-base origin/main` commands on beast-3.

Style, no finding:
- History mode adds a backtick-balance check (lines 1083–1084) that HEAD lacks, so ``` ``complete`` ``` is complete at HEAD but never provable.
- Moving `gate_clear` into `phase_inputs_ready` yields `holds=model` with a clear gate, because that rule is decided before the gate fact is bound.

## 2. What I checked and found true

- **r1 F1 fixed.** The `draft` case traces to `16.5@transition`. History mode reads only `completed_phases`, the key's heading and its Status line. The `reopened`, `alias` and `duplicate-status` controls still hold the proof.
- **No false grant from the narrower history check.**
  - Tried a second key heading as `016.05`, fullwidth digits, lowercase, double space, indented, and split by `\x0b`.
  - Tried a hidden Status via `* **Status:**`, `- ** Status:**`, `Status (a:b)`, and after an indented phase heading.
  - Tried reopening by roadmap only, by state only, with a duplicate or padded `completed_phases`, and by removing the phase.
  - Each is held or refused. The one gap is a key heading preceded by `\x0b` with no newline, which history accepts and the shipped reader does not see; too contrived to class.
- **r1 F2a fixed.** Unindented `- reason:` items, `-\t`, a bare `-` and `- "reason": x` are skipped. A list item cannot shadow `completed_phases`.
- **r1 F2b fixed for its input.** `## Phase notes: draft` is skipped. The malformed controls in `test_selected_phase_graph_headers` still reach the refusal.
- **r1 F3 fixed for its input.** A regular file beside the folder is ignored. `17.10-x` does not match key `17.1`. Two real directories still hold as ambiguous.
- **r1 F4 fixed.** `slot_available` added to `phase_inputs_ready` gives `holds=model next=inspect-model`. Dependency and proof holds keep their order, and complete rows carry no holds.
- **C1 and C3.** Explicit selection, routing, `delivery`, the Git environment and rendering are untouched since `c90673af`. The repair changes only `phase_records`, `phase_history`, `phase_folder`, two `phase_proof` call sites and the hold labels.
- **Generated copies and evidence.** The source and both plugin copies of `roadmap.py`, `model.orm.json` and `preview.md` match by digest. `model-results.json` binds consumer `30d967f6…`. The plugin version is 0.2.104 against 0.2.103 on `main`.

## 3. What I could not check, and why

- Every prediction above and every gate exit code: the brief allows no execution on this Mac and no SSH.
- Whether the test harness's `feature_snapshot` and audit hook tolerate the symlink in the F3 reproduction.
- The GND conformance and transition files, which are kept on beast-3 outside Git.
- The cost of the proof walk on a long history. It now parses per revision and key.

VERDICT: CHANGES_REQUESTED
