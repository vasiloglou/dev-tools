# Review: phase-2-r1

All 47 SHA-256 values in the brief matched. While I worked, four untracked files appeared under `evidence/phase-2/` (`gates.md`, `reach-initial.json`, `reach.json`, `turns.md`); they are not in the brief, I did not create them, and I did not review them.

I found no path to an unauthorized launch, a write before entry, or a success without a matching observed completion. The findings below concern a stale checkout check at the write boundary and states the controller cannot leave.

## 1. Findings

All reproductions used the test file's own `case` fixture and synthetic server, from a temporary directory outside the repository.

**F1. A dispatched turn that ends in anything but a matching terminal leaves the state directory permanently unusable, with no supported way out.**
- Where: `skills/coders/scripts/usage_controller.py:181-184` (ledger refuses any status outside qualified/completed/gap/refused), `:367`, `:416` (statuses `starting` and `uncertain`), `:535-539` (only `reserved` becomes `refused`). Guidance at `skills/coders/SKILL.md:106` says only "Reconcile uncertain dispatch privately".
- What is wrong: a denied `dvt_write`, a controller timeout, a disconnect and an early terminal all leave the row `uncertain`. A thread refusal before any turn leaves it `starting`. No operation, documented procedure or schema reconciles either.
- Consequence: every later `drive`, including `purpose="recovery"`, returns "Reconcile the uncertain launch before dispatch." The supervisor must hand-edit private `controller.json` or start a new state directory, which resets the local cap the spec says must never reset. The pilot record shows the second route was taken. A model asking once for a file outside the list is enough to trigger it.
- Reproduced: after a qualified turn, an implementation turn with each fault, then recovery and qualification:

| Fault | First refusal | Row | Recovery |
|---|---|---|---|
| edit to unlisted `other.txt` | Edit outside the approved files. | `uncertain` | blocked |
| timeout (2 s) | Controller deadline reached. | `uncertain` | blocked |
| disconnect | Controller stream unavailable. | `uncertain` | blocked |
| early-stop | Unexpected lifecycle before response. | `uncertain` | blocked |
| invalid-session (0 `turn/start` sent) | Inspect private controller state and the approved route. | `starting` | blocked |
| failed | Reverify interrupted work… | `gap` | completed |
| no-observation | Completion evidence unavailable… | `gap` | completed |

- Spec tension: §6 says a timeout should "retain gaps", and a known interruption is "a retained gap requiring a new authorized recovery". A timeout the controller itself enforces, and a thread refusal with no turn sent, are known outcomes, not unknown ones.

**F2. The "file in the approved checkout" check at each write reads a process-lifetime cache, so it is not current.**
- Where: `skills/coders/scripts/usage_controller.py:112` and `:53`, both calling `history.git_owner`, which is `@lru_cache(maxsize=512)` at `skills/coders/scripts/usage_accounting.py:79-80`.
- What is wrong: once a directory's owner has been looked up in a supervisor process, later writes reuse the answer even if the directory has since become another repository or worktree.
- Consequence: an approved `dvt_write` lands in a different repository's working tree and `drive` returns `completed`. The documented use is a long-lived supervisor making several `drive` calls.
- Reproduced:
  1. Qualify, then implement with `files=["sub/note.txt"]`; it completes.
  2. Restore the file and run `git init B/sub`; `git -C B/sub rev-parse --show-toplevel` now returns `B/sub`.
  3. Implement again in the same process: returns `completed` and `sub/note.txt` holds "approved change".
  4. Call `history.git_owner.cache_clear()` and repeat: "Select a file in the approved checkout.", bytes intact.
- Read only, not reproduced: `at_checkout` (`:53`) uses the same cache, so its root comparison inside every authority recheck is also the first answer; only the cwd and branch name are live.

**F3. Wrong route inputs that `validate` could refuse statically reach a real launch and are charged.**
- Where: `skills/coders/scripts/usage_controller.py:66-71`, `:79-80`, against the string comparisons at `:378` and `:344`.
- What is wrong: `repo` is compared as a `Path` in validation but as a raw string against the server's reply. The model is checked against the shared `MODEL` pattern, which also admits other providers' names.
- Consequence: an attempt is consumed from the cap, the App Server is started and a persisted thread is created for an input that was never valid. No turn is sent.
- Reproduced: `route["repo"] = str(B) + "/"` gives "Unconfirmed model, checkout or read-only sandbox." with 1 launch, 1 `thread/start`, 0 `turn/start` and a `refused` row.
- Reproduced for acceptance only: `validate` accepts `claude-fable-5-2`, `openai/gpt-6.2-astra` and `o3`. The synthetic server echoes the model, so I did not observe the server-side refusal.

**F4. `inspect` exits 0 from a place where `drive` refuses.**
- Where: `skills/coders/scripts/usage_controller.py:559` (owner of cwd) against `:53` (cwd must equal the root).
- Consequence: the passive signal says "Codex checkout available. Qualification pending." and the launch then says "Reopen the approved checkout and branch." `skills/coders/SKILL.md:74` says exit 0 means the checkout is available.
- Reproduced: cwd `B/sub`, `inspect --repo B --client codex` exits 0; `drive` from the same cwd is blocked. No state was created and nothing launched.

**F5. A pending gap plus any route change leaves no permitted purpose.**
- Where: `skills/coders/scripts/usage_controller.py:511-513`.
- What is wrong: recovery requires the gap row's fingerprint; qualification requires no gap.
- Consequence: after an interrupted turn, a CLI reinstall or account switch (the changes the spec says must invalidate qualification) blocks both, and the state directory is dead as in F1.
- Reproduced: interrupted qualification, then the executable symlink retargeted to an identical copy. Recovery and qualification both return "Reconcile the pending unit with an authorized recovery."; launches stay at 1.

**F6 (style). Direct `python -I` invocation of `inspect` ends in a traceback.**
- Where: `skills/coders/SKILL.md:74-76`. `python3 -I -B …/usage_controller.py inspect …` exits 1 with `ModuleNotFoundError: No module named 'usage_capture'`; `-E -s -B` exits 0. The pilot record notes this, the skill text does not. No safety consequence.

## 2. What I checked and found true

**Gates I ran, each exited 0**
- `pytest tests/test_usage_controller.py -q`: 103 passed.
- `build_plugins.py --check`.
- `components_index.py --check --strict`.
- `python -I -S -B devtools/plugin_parity.py`: "8 solo, 12 dual, 177 paths, 43 executable pairs, 0 skipped".
- `pytest tests/test_plugin_parity.py -k "t10 or independent_cases"`: 8 passed.

**C1 (authority, checkout, scope, CLI identity, capacity before effect)**
- The order in `drive` is: validation, authority, version check, lock, cap, authority again, reservation written, then the transport.
- Unknown keys (including a monetary ceiling), bool counts, non-`True` authority, an API-key account and a held lock all refuse before any `turn/start`.
- The cap counts refused rows and uses the smaller of the stored and requested limit. A truncated ledger is caught by the journal cross-check.

**C2 (fresh entry before write, matching terminal)**
- A tool request before the `turn/start` reply is refused in `Peer.call`.
- Each write rechecks the single open run, the trace header, live authority and the exact listed path.
- The loop returns at the terminal, so a late request is never serviced.
- Success requires a matching thread and turn, status completed, a non-empty observed run with no trace issues, and the approved model on every row.
- Qualification gets no dynamic tool; recovering a qualification gap forces an empty file list.
- Symlinked parents and leaves, hard links, the `.git` file, traversal and absolute names are refused by descriptor-anchored opens with `O_NOFOLLOW`.

**C3 (both copies, probes, consumers, docs, privacy)**
- The dvtp and dvtm controller copies are byte-identical to the source.
- The inventory, `ADDITIONS`, counts, `CASE_SHA256` and both pins in `ci_local.sh` and `release_plugins.py` agree with the brief's hashes.
- Every `Blocked` message is a fixed literal and other exceptions are replaced by one.
- A scan of added lines for home paths, addresses, UUIDs and key shapes found only fixtures.
- The pilot names controller `b215f1cb…`, which is the current file.

**Standing check: matchers tried**
- `safe_name`: `a//b`, `./a`, `a/`, `..`, `a/../b`, `.GIT/config` and `sub/.Git` are refused; `" a"`, `a\b`, `a\nb` and `é.txt` are accepted as legal POSIX names. `.g\u200cit/config` is accepted, but on this APFS volume that name does not alias `.git`, so I have no breaking input: style.
- Rollout filename pattern and UUID check: a full grammar of a flat token. The `invalid-session` fault refuses, with the F1 side effect.
- `MODEL` pattern: see F3.
- `PINNED_STAGES`: eight literal feature names fitted to what 0.177.4 reported in the pilot. It is documented and version-pinned: style.
- Structured text is read with `json` throughout; I found no second parser.

## 3. What I could not check

- Anything against a real Codex 0.177.4 App Server (no live launches): the feature names, the MCP override shape, whether `agents` and `web_search` config take effect, and real terminal events.
- The pilot's private observations; the record itself says the public artifact cannot authenticate them.
- Whether a real rollout can show a half-written last line when the controller reads it at the terminal. If it can, that would produce a `malformed_rows` issue and turn a good turn into a gap.
- Not run: the full suite, `tests/test_usage_capture.py`, `tests/test_tools.py -k verified_native`, `tests/test_ci_local.py` and `tests/test_release_plugins.py -k parity_behavior`, `bash devtools/ci_local.sh parity`, the `--parity-base` build check, and `check.py --staged` (nothing is staged in a read-only review).

VERDICT: CHANGES_REQUESTED
