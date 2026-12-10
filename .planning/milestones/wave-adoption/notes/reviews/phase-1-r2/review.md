All 23 SHA-256 values match the brief. By reading and in-memory probes, the repair does the three things the question asks; I did not execute the test suite because this session is restricted to read-only actions.

## 1. Findings

None is blocking.

**F1 (completeness) — `tests/test_tools.py:4572-4579`.** No test exercises the digest comparison that makes the retained receipt "exact".
- The two new refusals fire elsewhere: Verify before the commit trips `committed` being empty, and Complete after `unlink()` trips `dedup_read`'s "missing or changed tracked evidence".
- The `dedup_digest(path.read_bytes()) == pointer["sha256"]`, `phase` and `audits_run` clauses at `skills/phase/process-phase/scripts/phase_tool.py:3363-3364` could be deleted and the test would still exit 0.
- To reproduce: remove those clauses and run `test_wave_adopt_recovers_phase_13_5_without_wave_audits`.
- The missing case is a receipt that is altered and then committed between `implemented` and `verified`, or between `verified` and `complete`. By reading, the code refuses it.

**F2 (hardening, read only, not run) — `phase_tool.py:3352-3365`.** Verify and Complete check that the receipt file is committed and byte-identical, but not that the commits it names are still in `HEAD`'s history.
- A branch rewritten after `implemented` that carries the same receipt file and STATE pointer would exit 0 at both gates.
- There is no `merge-base --is-ancestor <approval_head> HEAD` check, and the DEC row is not replayed after `implemented`.
- The spec only promises "committed and intact", and the ordinary wave path has no check at Verify either, so this is not a regression.

**F3 (style) — `phase_tool.py:3354`, `:3850`.** A hand-edited `dedup_wave_adoptions: []` raises `AttributeError`, which is outside the caught tuple. It surfaces as `INTERNAL … report this as a phase_tool bug` with exit 1 instead of `GATE_BLOCKED`. It still fails closed.

## 2. Checked and found true

- **Receipt retention.**
  - `advance --to implemented` records `{approval_head, sha256(receipt bytes)}` only after `wave_adoption` replays and `adoption == current` (`:3748-3753`, `:3846-3853`).
  - Verify adds a `dedup:` problem, which is hard and cannot be waived by `--override` (`:3770-3774`).
  - Complete raises `GATE_BLOCKED` (`:4202-4205`).
  - By reading, each of these receipt states is refused: untracked, staged only, modified in the working tree, deleted, removed from `HEAD`, and changed then committed.
- **Stale DEC.** The marker hashes phase, ref, reviewed head and plan set. The new case at `tests/test_tools.py:4539-4548` (old marker, different head) reaches `approval_markers(...) == [marker]` and is refused. The struck-through, missing-DEC and extra-product-change controls now assert their specific messages.
- **Reviewer authority.**
  - `require_reviewer` (`ontology_admission.py:83-93`) refuses an expired window and a same-harness reviewer; the new test cases match its two messages.
  - The cached receipt cannot hide expiry, because `inputs` carries `policy_sha256` and `review_day`.
  - I recomputed all 20 committed rulings: each binds its mapping, and every evidence digest matches current source, including the refreshed `components.ontology-3` and `phase.state-3`.
- **Ordinary wave path.** With no pointer for the phase, `require_retained_adoption` returns at once. `accepted` is filled at `implemented` only by an adoption, so no pointer is written for ordinary phases.
- **Generated copies.** `skills/` and `plugins/dvtp` `phase_tool.py` are identical, and both `phase_tool.sha256` files hold its digest. The three `ontology_admission.py` copies are identical.
- **Standing check, matchers tried.**
  - `[0-9a-f]{40}|[0-9a-f]{64}` with `fullmatch`: accepts 40 and 64 hex; rejects a trailing newline, uppercase, 41 hex, `../…` and the empty string. It is a flat-token grammar and the right tool.
  - STATE round trip of the nested JSON pointer through `parse_frontmatter`'s partition and quote-strip logic: correct for `13.5`, `01`, `2.1.3.4` and two phases at once.
  - Pointer shapes `[]`, `"x"`, `{}`, a non-string head, non-JSON and `null`: all fail closed except `null`, which skips the check like an absent key.
  - No example-fitted matcher found.

## 3. Could not check

- **pytest, `build_plugins.py --check` and the F2 scenario.** Not run: they create temporary repositories and caches, and this session was read-only. The claims about test behaviour above come from reading the code and fixture.
- **The live consumer phase 13.5.** It is outside the repository.

VERDICT: APPROVE
