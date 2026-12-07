# Phase 1 review (r1): diff `911765b..d2a01a0`

**I couldn't check any of the SHA-256 pins.** This session had no shell, only file read and search tools. So I couldn't run `shasum`, `verify.py` or `phase-1-pilot.py`. Every finding below comes from tracing the code by hand against the committed inputs. None of it was executed, and the pins in the brief are unconfirmed.

**C1 is not established, and C2 is overstated.** I found five ways the runner can accept bad data (F1–F5). The negative control covers only one Claude event (F6). Two of the pilot's reported zeros are hard-coded and never measured (F7).

## 1. Findings

**F1: incomplete rate basis is priced** (`notes/phase-1-corpus/verify.py:105-113`)
- **What's wrong:** each event field is compared to its rate field with `actual != rates[field]`. If both are null, they compare equal and the row is priced.
- **Consequence:** in `claude-priced.json` event `c`, set `"rates": {..., "tier": null}`. The runner returns `status: "priced", micro_usd: 210` instead of `missing_tier`. The same happens for `model` when the event has no model and `rates.model` is null.
- **Breaks:** "Price only with a complete synthetic rate basis" (spec line 89).
- **Also:** a rate dict with a key missing raises `KeyError` instead of reporting a status. The `provider` field is never checked, although `source-contract.md:18` requires it.

**F2: impossible counters become rows** (`verify.py:58-59`, `:124-141`)
- **Codex:** `fresh = input - cached - write` has no lower bound. A delta of `{"input_tokens": 30, "cached_input_tokens": 40, …}` that reconciles produces a row with `fresh_input: -10` and no issue.
- **Claude:** usage values are never checked for type or sign. `"input_tokens": -5` or `50.0` passes straight into a row.
- **Comparison:** Python `==` treats `50.0` and `50` as equal, so the float case also matches the key.

**F3: conflicting duplicates are dropped silently** (`verify.py:120-122`, `:133`)
- **Codex:** deduplication uses identity only, not content. In `codex-repeated.json`, change the second `a` to `total.input_tokens: 200`. The verifier still reports a match and no issue appears.
- **Claude:** `event["terminal"]` lets a later terminal record replace an earlier terminal one. Two terminal records for the same session, request and message with different output counts keep the last one, with no conflict raised.
- **Consequence:** the "contributes once" rule hides disagreeing copies instead of exposing them, which plan §6 requires.

**F4: copied prefixes are counted twice, and F3's "copied prefix" case is missing** (`verify.py:118-119`, `:128-129`)
- **Codex:** identity includes `session_id`. Copy event `a` (same segment, total and delta) into a new `session-b`. The previous total is `{}`, the delta reconciles, and a second row with `fresh_input: 60` is emitted, double-counting.
- **Claude:** a forked copy is only excluded if it carries the fixture-only `inherited: true` flag, which real transcripts don't have.
- **Coverage gap:** the corpus has no copied-prefix case at all, although the spec's F3 row lists one.

**F5: `scope_basis: "corroborated"` is asserted without evidence** (`verify.py:91-92`)
- **What's wrong:** any event without exactly one phase gets `scope: "project", scope_basis: "corroborated"`. No input field corroborates project scope, and `"unknown"` can never be produced.
- **Consequence:** `expected.json` repeats the same default, so on this point the key mirrors the runner rather than checking it independently. F4's "project assignment independent of phase" is not tested.

**F6: the negative control is narrow, and issue identity is under-keyed** (`verify.py:157-162`, `:9-10`)
- **Narrow control:** both mutations touch only `claude-buckets` event `a`. The Codex reconciliation path, pricing status and the issue lists get no dirty control at all.
- **Under-keyed issues:** issues carry only `event_id`. Codex identity is (session, segment, event) and Claude identity is (session, request, message). An issue flagged on the wrong session's `b` would still match the key.
- **Status:** the control itself was not run (see section 3).

**F7: two pilot counts are constants, not measurements** (`notes/phase-1-pilot.py:135`, `:151`)
- **What's wrong:** `explicit_phase_binding` is set to `False` and never updated. `usage_linked` is set to `0` and never incremented. No code tries to detect a phase marker or join reviews to usage.
- **Consequence:** `phase-1-pilot.md:10` says "No eligible session had a supported explicit phase marker", and the table at line 12 shows "Verified joins: 0". Both read as observations but are true by construction. Line 17's "lack a local rollout witness" was not searched for either.
- **Bearing on C2:** these two counts don't disclose actual source availability.

**F8: exclusion counts are inconsistent or missing** (`phase-1-pilot.py:101`, `:114-118`, `:43`, `:157-159`)
- **Mixed units:** `out_of_scope` counts files for Codex but rows for Claude, under the same report field.
- **Uncounted Claude rows:** rows with no `sessionId` are skipped before the `unidentified` check, so they are never counted.
- **Uncounted versions:** a writer version outside the allowlist (e.g. `0.175.0-dev`) is dropped from `versions` with no count.
- **Uncounted reviewers:** `run.json` records whose `reviewer` is not exactly `codex` or `claude` are dropped, with no "unknown" bucket (spec line 95 asks for one).
- **Undisclosed limit:** `CODEX_HOME` and `CLAUDE_CONFIG_DIR` are ignored.

**F9: the gate's pins don't cover the current spec, and the README contains an answer** (process)
- **Spec digest:** `phase-1-gate.md:9` pins `phase-1-spec.md` as `672d…`, but the brief pins `931c…`. At most one can match. The spec also carries an amendment (lines 149-153) written after capture. So the gate does not bind the spec as it now stands. Running `shasum` would settle which pin holds.
- **README:** `phase-1-corpus/README.md:14` gives the answer `210` microdollars. The spec says the README excludes the answer key.

**F10 (style, untested): Claude project-folder matching may miss sessions** (`phase-1-pilot.py:69`, `:30`, `:39`)
- The regex that maps a checkout path to a Claude project folder, plus `.resolve()` on the roots while `cwd` is only normalized, could mismatch on macOS `/tmp` → `/private/tmp`, or on Claude's hashed long-path folder names.
- I have no breaking input and couldn't run it, so this is a suspicion only.

## 2. What I checked and found true

**Hand trace of every case.** Traced through `normalize`, each produces exactly the rows, issues and sort order in `expected.json`:
- claude-buckets
- claude-interrupted (partial row `a`, `b` unavailable)
- claude-priced (210 = 50·2 + 40·1 + 10·3 + 10·4; `b`/`c`/`d` missing TTL, tier and model)
- claude-repeated (terminal `b`, inherited `c`)
- codex-attribution (fresh 60, conflict on `b`, declared model)
- codex-buckets (delta 50/10/3/0 → fresh 40)
- codex-cache-write (fresh 100−40−10 = 50)
- codex-repeated (`a` and `e` rows; `b` repeated, `c` synthetic, `d` unreconciled)

**Other runner checks:**
- Bindings are event-local. codex-buckets `b` doesn't inherit `a`'s model or phase.
- Equality covers whole dicts and list order, so a missing, extra or swapped-run row fails.
- By trace, both mutations would print `claude-buckets: mismatch (a)` and return 1.

**Pilot privacy and replay:**
- The report holds only allowlisted keys, non-negative integer counts and regex-checked versions. The sentinel injection is refused by `require_keys`.
- Fingerprints and source digests stay in the snapshot.
- The snapshot directory is created 0700 under umask 077, the file is opened exclusively with `"x"`, and both `O_NOFOLLOW` and `resolve() == path` filter out symlinks.
- `report` is deterministic given the snapshot bytes (`sort_keys`).

**Consistency between files:**
- `phase-1-pilot.json` matches the report schema and the numbers in `phase-1-pilot.md` (50 files with 27 out of scope and 15 sessions for Codex; 20 files and 16 sessions for Claude; 50/0/50 and 62/3/0 for reviews).
- The corpus pins in the gate match the brief.
- `run.json` uses the `reviewer`, `state` and `argv` fields the inventory parser reads.

**Matchers tried (all by reading, none run):**

| Matcher | Location | Input tried | Result |
|---|---|---|---|
| `VERSION` | `pilot.py:16` | `0.175.0-dev` | dropped silently (F8) |
| `HEX` | `pilot.py:17` | 64-char hex flat token | fine |
| folder regex | `pilot.py:69` | `/tmp`-rooted path | F10 |
| `"--ephemeral" in argv` | `pilot.py:162` | `--ephemeral=true` | not counted (style only, no such record exists) |
| `harness == "claude"` | `verify.py:54` | `"Claude"` | goes down the Codex path and raises `KeyError` (crash, not a silent pass) |

## 3. What I couldn't check

- **No shell.** I couldn't run `shasum`, `verify.py` (including `--mutate usage` / `--mutate scope`), or the pilot's `capture`/`report`/`check`.
- **Key-before-runner order.** The corpus, key and runner all arrive in the single commit `d2a01a0`. The gate's claim that the key was written first, and that an earlier run exited 2, can't be shown from the packet.
- **Pilot numbers.** The private snapshot (`ed1c87…`) and the review base `7a3b194…` aren't in the packet, so I can't reproduce the counts or the inventory.
- **Real-source semantics.** Whether real Claude and Codex traces match the fixture rules (`inherited`/`synthetic` flags, event-local model) is out of scope for synthetic inputs.

VERDICT: CHANGES_REQUESTED
