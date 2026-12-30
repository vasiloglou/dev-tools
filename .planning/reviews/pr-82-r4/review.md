# Review pr-82-r4: PR #82 at `22d6298`

**SHA-256 check:** `.planning/reviews/pr-82-r4/diff.patch` hashes to `f094a5c4…f1fff4`, as the brief names. The checkout is at `22d6298b0bd333cf4693111029620a0c9ee469ec`.

Running `git diff ad0331a6 22d6298` gives a different hash (`f5db26b1…`). The only differences are in the function-context text of 5 hunk headers (`@@ … @@ <context>`). The added and removed lines are identical, so I'm reading the same change.

## 1. Findings

There are no new blocking findings. Both items below are completeness or style, and neither is in the code the last commit changed.

- **F1 (completeness, in the class of owner-deferred original F3; not a blocker).**
  - **Where:** `skills/commit-checks/scripts/reach_upgrade.py:171-191`, in `python_invocations`.
  - **What's wrong:** it reads workflow YAML with a line regex, so legal forms beyond those round 3 recorded are dropped without a diagnostic. I ran it under Python 3.14 with these inputs:

    | Input | Returned | Should return |
    |---|---|---|
    | `steps:\n  - {name: a, run: python tools/x.py}` (flow mapping) | `[]` | `['python tools/x.py']` |
    | `steps:\n  - "run": python tools/x.py` (quoted key) | `[]` | `['python tools/x.py']` |
    | `>+` block | `[]` | `['python tools/x.py']` |

  - **Consequence:** that workflow entry point is never offered as a root candidate, and nothing tells the user. This is the same class as the original F3 ("some valid workflow invocations … have no diagnostic") and round 3's F1. Commit 22d6298 does not touch this code.
- **F2 (style, no observable defect).**
  - **Where:** `.devtools/reach-evidence.json`.
  - **What:** the file now holds 52 rows, and only 8 match a current obligation. The other 44 are bound to earlier blob sets, for example the 8 rows `a6301f2e…` to `9f351bca…` for 4784c1a.
  - **Why it's style:** the gate ignores rows that match nothing (it exited 0), so the stale rows change no result. They only make the file harder to audit.

## 2. What I checked and found true

**The change since the approved head is evidence only.**
- `git diff --stat 7e73a40 22d6298` shows one file, `.devtools/reach-evidence.json`, with 136 lines added.
- That is 8 new rows. Each has a disposition, and `base` and `head` scenarios of `argv ["--check"]`, `expect 0`, `stdout ""`.
- No code, `plugins/` or skill bytes changed, so round 3's V1 and F4 conclusions about the code still hold.

**The base-pinned gate (I ran it).** The command was `reach_gate.py pr --target ad0331a6… --head <h> --summary`, under Python 3.14 with the CI-pinned `get-nick-done[synth]@391db8de`, taken from the local uv cache.

| Head | Exit | Obligations | Missing |
|---|---|---|---|
| `22d6298` | 0 | 8 | 0 |
| `7e73a40` | 1 | 8 | 8 (all 8 now added) |
| `4784c1a` | 0 | 8 | 0 (matched by the older rows) |

- The run used the verifier pinned at the base: `status: enforced`, `policy_change: false`.

**The IDs are matched one by one.** Comparing the obligations at `4784c1a` and at `22d6298`, each new ID matches exactly one old row. The root (`build`), target, path and base span are the same, and so are the observations (`value 0`, `stdout ""`) at both ends. `base_span_observed` is false in both.

| Path and base span | Target | New ID | Old ID |
|---|---|---|---|
| `devtools/sync.py` [497] | `sync:cmd_apply` | `9e7cdbf4` | `a6301f2e` |
| `devtools/sync.py` [515–519] | `sync:cmd_apply` | `dd4a8e07` | `d6b67d7b` |
| `install.py` [72–79] | `install:deliver` | `98cf0b32` | `732ad506` |
| `install.py` [77] | `install:deliver` | `f192a321` | `eefe6d95` |
| `install.py` [79] | `install:deliver` | `c313ecd5` | `067cf9a8` |
| `reach_gate.py` [74–77] | `reach_gate:pinned_verifier` | `47fb69f8` | `33a30082` |
| `reach_gate.py` [75] | `reach_gate:pinned_verifier` | `ea2f3431` | `f593df3e` |
| `reach_gate.py` [77] | `reach_gate:pinned_verifier` | `b5612c5c` | `9f351bca` |

- The IDs changed only because 7e73a40 changed bound blobs. `reach_evidence.py:340,394` puts the policy, the bindings and the old and new blob bindings into the ID's digest.

**The disposition wording is accurate (from reading the base blobs).**
- The `install.py` and `reach_gate.py` spans are the bodies that the PR moves into `delivery_sources` and `pinned_locations`.
- The `sync.py` spans are loops in `cmd_apply`, which changed only by the added `advise_reachability` call.
- The build root reaches none of these: hits are empty at both ends and the static result is `unproved`, with only general gaps. So "does not exercise the marked guards" is true.

**Other gates (I ran them).**
- `python3 devtools/build_plugins.py --check` exited 0.
- `test_reach_upgrade`, `test_reach_gate`, `test_commit_install` and `test_own_index`: 48 passed.
- `test_sync`, `test_reach_evidence` and `test_reach_changes`: 189 passed.
- The working tree is unchanged apart from the untracked review folders that were already there.

**Standing check (code fitted to its examples).**
- The last commit adds no matcher.
- I probed `python_invocations` with:
  - flow mapping: dropped (F1);
  - quoted `"run"` key: dropped (F1);
  - `>+` block: dropped (F1);
  - CRLF line endings: correct;
  - a tab after `python`: correct;
  - an `env:` sibling after a `|` block containing `python foo.py`: correctly not matched;
  - a plain scalar continued onto a second line: correctly not matched, since YAML folds it into one command.
- I didn't re-probe the `python3? [\w./-]+\.py` filter at line 164, which states a flat token grammar. Anything it rejects gets a diagnostic.

**Current blockers versus recorded hardening.**
- Current blockers: none.
- Earlier rounds: V1 and F4 were fixed at 7e73a40, and the bytes are unchanged since. F1–F3 and F5–F7 from the original review, and round 3's F1–F3, remain hardening or completeness items, as recorded or deferred by the owner.

## 3. What I couldn't check

- **The published witness** (`notes/pr-82-witness.json`): it was produced against a separate project (target `bafa0151…`) that isn't in this checkout, so I couldn't re-run it. I relied on the delta changing no shipped bytes.
- **The exact set of 160 focused tests:** I ran the related test files instead (237 tests in total).
- **The gate under the CI interpreter matrix:** I ran it only under Python 3.14 on macOS.
- **Scratch file:** my first, failed gate run wrote an empty `/tmp/claude-r4-gate.json`. Nothing in the repository was written.

VERDICT: APPROVE
