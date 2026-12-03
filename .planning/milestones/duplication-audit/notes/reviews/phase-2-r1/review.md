# Review of the phase 2 diff (round phase-2-r1)

I checked all 15 SHA-256 values in the brief and every one matches. `git diff` also hashes to the same value as `diff.patch`, so I reviewed the bytes the brief names.

Both named tests pass (`2 passed, 253 deselected`). `build_plugins.py --check` exited 0. The working tree was the same afterwards. All probes ran in throwaway projects built with the test suite's own `new_project`, `planned` and `phase` helpers.

I'm asking for changes: three findings are blocking.

## 1. Findings

**F1. Blocking. Committing the audit folder, as the guide tells you to, makes the audit stale.**
- **Where:** `skills/phase/process-phase/scripts/phase_tool.py:2427-2430` (writing the tracking file) and `:2476-2478` (`audit_check`).
- **What is wrong:** when the candidate is `HEAD`, `dedup-audit` records the current branch name. Later, `check --dedup` run without `--candidate` reads the branch tip and uses that as the candidate. `implement.md:267` says "Commit the full audit directory with its plan". That commit moves the branch tip, so the rebuilt packet names a different candidate and the check fails.
- **What you see:** `check --dedup NN-MM` exits 1 with "stale audit; regenerate the packet and review the changed inputs" when no product input has changed. Running the audit again cannot fix it: the next evidence commit moves the tip again. Phase 3's admission gate uses this same checker, so it will hit this whenever `--candidate` is omitted.
- **To reproduce:** run `dedup-audit 01-01 --candidate HEAD_SHA`, then `check --dedup 01-01`, which exits 0. Run `git commit -A`, then `check --dedup 01-01` again: it exits 1, stale. With `--candidate <sha>` it exits 0.

**F2. Blocking. The reviewer's brief contradicts the audit's own instructions.**
- **Where:** `phase_tool.py:2434-2436`, which calls `review_tool.py brief --subject spec`.
- **What is wrong:** the BRIEF.md this writes (I read the one the probe generated) has three problems:
  - Its heading is "Review brief: a phase spec".
  - It says "You may read anything else in the repository that helps you answer". The question says "using only this packet", and the spec says "Keep implementation conversations out of it".
  - Its "What to return" section asks for prose findings F1… and a last line `VERDICT: …`. The question asks for "exactly one fenced JSON object".
- **What you see:** a reviewer following the brief can read `.planning` records or other implementation conversation. It can also return output that `audit_check` rejects ("expected one JSON reviewer response"). `review_tool` will not rewrite a round or run it again, so each such failure costs a new round.
- **To reproduce:** run `dedup-audit` on any change that adds a definition, then read `<folder>/review/BRIEF.md`.

**F3. Blocking (spec conformance). Deleting a non-Python file always needs a model review.**
- **Where:** `phase_tool.py:2395`.
- **What is wrong:** `elif not path.endswith(".py")` adds a `<file>` row even when the file no longer exists at the candidate. The spec says "a pure removal exercises the mechanical zero-additions result".
- **What you see:** deleting `src/widget/route.ts` gives the inventory `[('<file>', 'src/widget/route.ts')]` and a non-empty `run` argv, so a model is launched for a change that adds nothing.
- **Test gap:** the spec names a pure-removal fixture. The only zero-inventory test (`test_zero_added_definitions_needs_no_model`) changes a function body; it does not remove anything.

**F4. Hardening. The audit binds the working-tree component index, not the one at the candidate commit.**
- **Where:** `phase_tool.py:2364`.
- **What is wrong:** the index is read with `catalog.read_text()` from the working tree.
- **What you see:** a later commit that only regenerates `docs/components/COMPONENTS.md` turns `check --dedup … --base B --candidate C` from 0 to 1 ("stale audit"). This happens even with both commits given explicitly and no change to the reviewed product. The index the reviewer judged against is also not tied to any commit. In the probe, the catalog at the candidate commit differed from the working tree.
- **To reproduce:** make a committed audit pass, append a catalog entry, commit, then run the check again.

**F5. Hardening. A Python inventory row can point at the wrong line.**
- **Where:** `phase_tool.py:2394`.
- **What is wrong:** `lines[len(old.get(symbol, [])):]` assumes a new definition of an existing qualified name always comes after the old ones.
- **What you see:** before, the file has `def submit` at line 5. After, a new conditional `def submit` sits at line 2 and the old one is unchanged at line 5. The inventory reports `[('submit', 5)]` when it should report line 2. The reviewer is sent to the unchanged definition.

**F6. Hardening. A reviewer answer that isn't an object produces an internal-error envelope.**
- **Where:** `phase_tool.py:2497`.
- **What is wrong:** when the answer is valid JSON but not an object (for example a fenced `[]`), `answer.get` raises `AttributeError`. `cmd_check` does not catch that exception type.
- **What you see:** exit 1 with `{"code": "INTERNAL", "message": "AttributeError: 'list' object has no attribute 'get'", "hint": "report this as a phase_tool bug"}` instead of a `dedup` issue. It still fails closed. The same would happen if `run.json` were not an object (I read this path; I did not run it).

**F7. Completeness. Several spec cases have no test.**
- The spec lists additions in existing modules, unrelated functions with the same name, and repair followed by a `--round 2` re-review. Neither new test covers any of them. The `run` path of the helper is not exercised either; the tests write `run.json` themselves.

**F8. Hardening or style. The SUMMARY matcher only accepts a bare line.**
- **Where:** `audit_verdict`, the `^dedup-retain: …` pattern (around line 2463).
- **What you see:** a Markdown bullet, `- dedup-retain: <sha>/<id> kept for compatibility`, leaves the finding unresolved (exit 1). The same line without `- ` resolves it (exit 0). The documented form is the bare line, so this is only a trap for authors writing a SUMMARY in Markdown.

**F9. Refactoring (style, no observable consequence).**
- `audit_commit` (line 2348) repeats the full-ID check and `rev-parse` that `dedup_revision(..., explicit=True)` already does. It differs only in leaving out the ancestor-of-`HEAD` check.
- `cmd_dedup_audit` calls `audit_scope` twice (once directly at line 2421, once inside `audit_packet`) and builds the `review_tool.py` helper path twice.
- The reviewer choice at line 2438 duplicates `review_tool.py`'s own reviewer selection (`pick_reviewer`, the `reviewer --driver` subcommand).

## 2. What I checked and found true

**Inventory**
- Changed paths are limited to the configured roots, and `.planning` and the catalog folder are left out.
- Credential-looking paths abort the audit.
- A new module gets a `<module>` row, and a non-Python file gets a `<file>` row.
- A body-only change gives an empty inventory, and the checker exits 0 without a model.
- The `<file>`/`<module>`/`schedule` rows from the first test are as expected.

**Tamper and stale checks**
- The rebuilt packet must equal the saved one, which binds base, candidate, roots, diff, index and inventory.
- `brief.json` must hold the exact audit question and the packet's hash.
- `run.json` is checked for reviewer, state, exit code, BRIEF.md hash and review.md hash.
- An edited review.md, the wrong reviewer, an old packet hash and an index change each exit 1 (test 1).
- Missing or repeated rows are rejected by the length check plus id-set equality.

**Dispositions**
- A retained finding needs the exact `packet/id` (with `.N` for a definition in a non-Python file) in the owning plan's SUMMARY.
- An unrelated line or another finding's id does not resolve it.
- A non-`ok` verdict needs a counterpart, the counterpart's line must exist in the candidate tree, and pointing a row at itself is rejected.

**Rounds**
- Packet, brief and tracking files are published once (`dedup_publish`) and cannot be overwritten.
- `--round N` writes a new folder, and the checker reads the highest round.

**Build and delivery**
- The plugin version went from 0.1.26 to 0.1.27, and the build check is clean.
- The plugin and source copies of `phase_tool.py` are byte-identical.
- `review_tool.py` is delivered beside `phase_tool.py` in `dvt-phase` and through the example sync entry. The tests ran the synced copy's `brief` successfully.
- `docs/phase.html` and `docs/components.html` gained the text on the limits of search and the separate audit.

**Matchers I tried, and the inputs I used**

| Matcher | Input | Result |
|---|---|---|
| Scope regex `(\d{2,}(?:\.\d+)*)-(\d+\|wave-…)` | — | States a flat grammar; fine. |
| Fenced-JSON regex | A fenced JSON array | Parsed, then hit F6. Pretty-printed JSON cannot open a line with a fence, so I found no input that breaks the regex itself. |
| `dedup-retain` regex | A Markdown bullet line | Breaks it (F8). |
| `is_relative_to(root)` path filter | — | Not broken. |

## 3. What I could not check
- A live `review_tool.py run` with Claude or Codex: it needs the external CLIs and accounts, and the brief does not ask for one. So I cannot say whether a real model's output parses.
- Plugin mode (`PLUGIN` true), where the index settings live elsewhere. I only read that code.
- The full test suite: the brief said not to run it.

VERDICT: CHANGES_REQUESTED
