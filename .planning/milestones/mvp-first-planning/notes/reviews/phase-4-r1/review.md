### Findings (Shared Sources)

- **F1 (`skills/phase/process-phase/scripts/phase_tool.py:1151-1156`, standing check — substring matcher)**: `roadmap_premises` gates adapter loading and validation on raw substring `b"dvt-premises" in decision` rather than an actual declaration line.
  - **Counterexample**: An independent roadmap phase created from `skills/phase/process-phase/templates/CONTEXT.md:19` (whose HTML comment contains `dvt-premises`) with no declaration, run in a partial sync (missing `milestone_state.py`) or with a draft/invalid `dvt-observations` entry in `prove.md`.
  - **Actual vs expected**: Enters the branch, calls `native_adapter()`/`premise_binding`, and fails with a `premise` error instead of returning `None`.

- **F2 (`skills/phase/process-phase/scripts/phase_tool.py:1152`, standing check — path check)**: `context.resolve() == context and proof.resolve() == proof` compares resolved paths against unresolved `Planning.root` (`phase_tool.py:391-392`).
  - **Counterexample**: A valid measured premise (or untouched `templates/CONTEXT.md:19` comment) in a project opened via a relative root (`Path(".")`) or symlinked ancestor directory (e.g., `/tmp/proj` → `/private/tmp/proj` on macOS).
  - **Actual vs expected**: Raises `ValueError("unsafe premise notes")` (`BAD_PREMISE`), refusing a valid check/lock instead of verifying non-symlink containment relative to `pl.root.resolve()` and returning `premises_sha256`.

### Optional Extensions (Style / Non-Blocking)

- `skills/phase/process-phase/scripts/milestone_state.py:155-158`: `premise_asset` does not check `isinstance(asset["path"], str)` before calling `safe`/`literal_path` (unverified whether those helpers reject non-strings with `Refusal`/`ValueError` rather than `TypeError`).
- `phase_tool.py:1149,1152`: reads `context.read_bytes()` before symlink validation and omits `st_nlink == 1` (unlike `premise_asset`).

### Verified (Static Inspection & Matchers Tried)

- `phase_tool.py:1151` (`b"dvt-premises" in decision`): tried `templates/CONTEXT.md:19` comment → **F1**.
- `phase_tool.py:1152` (`resolve() ==`): tried `/tmp/proj` symlinked ancestor → **F2**.
- `milestone_state.py:171-176` (`re.fullmatch` 40/64-hex + `git merge-base`): tried short/uppercase SHA, trailing `\n`, future/unrelated commit, tag OID → rejected; no declaration command is executed.
- `milestone_state.py:180-207` & `phase_tool.py:1159-1161,4340`: tried `authorized=1`, missing LF, extra keys, assumption in `depends`, dropped/replaced premise on `--relock` → rejected; `depends: []` proceeds.
- `phase_tool.py:3849-3856` (`gap_prototype` `rglob` over `admitted.json`, `accepted.json`, `integrations/*.json`): tried changed wave-1 plan with surviving acceptance/integration/retry evidence vs unstarted wave → matches C3.

### Coverage Limits

- Read-only review; no tests executed.
- Packet truncated (`4,132,321` bytes omitted) and lacked `phase-4-corpus/`, `phase-4-answers.json`, and existing helpers (`declaration`, `NAME`, `SHA`, `safe`, `literal_path`, `encode`, `self.git.read`/`historical`, `native_adapter`, full `gate_problems`/`prototype_proof`).

VERDICT: CHANGES_REQUESTED
