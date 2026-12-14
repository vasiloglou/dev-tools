### Findings

**F1 (Blocking · actual failure): Codex `main` outside `terms["worktrees"]` bypasses `main`'s local denials and allows out-of-grant edits to `main/.codex/hooks.json`**
- **Locations:** `skills/milestone/process-phase/scripts/milestone_grants.py` lines 604–616 (`Host.live`), lines 1101–1113 (`project_sources`), lines 1334–1336 (`capture_plan`).
- **Reproducible legal input:** Provision `host.json` with `worktrees=[main, a]` (`host.projects={main, a}`), and sign a valid Codex milestone grant whose `terms["worktrees"]` authorizes only linked checkout `[a]` (omitting `main`). Put a valid stale capture pair in `main/.codex/hooks.json`, routing-only hooks in `a/.codex/hooks.json`, and `{"version":1,"denied":["capture","setup"]}` in `main/.devtools/milestone-grants.json`. Supply a complete quiescent `capture-inventory.json` for `repo=a` listing both `.codex/hooks.json` files, then run `capture-preview` and signed `capture-apply`.
- **Reasoned outcome & consequence:**
  1. `Host.live` (lines 604–615) iterates only over `trees = tree_map(terms["worktrees"])` (`{a}`), enforces `require(not denied.intersection(...))` on line 613, and then for `common.parent not in trees` calls only `route(..., common.parent, ...)` (line 615). It never runs `local_denials(common.parent)` or checks `attached(...)` on `main`.
  2. `project_sources` (lines 1101–1113) adds `host.common.parent` to `roots`, so `roots == host.projects` and `registered == admins` both succeed (`main` is not in `.git/worktrees/`).
  3. `capture_plan` (lines 1334–1336) sets `inherited = True` without requiring `host.common.parent in tree_map(terms["worktrees"])`.
  4. Consequently, `capture-preview` proposes and `capture-apply` replaces `main/.codex/hooks.json` even though `main` is outside the signed grant's worktree scope and `main/.devtools/milestone-grants.json` explicitly denies `capture` and `setup`. This refutes Claim 1 ("other scopes ... refuse") and Claim 2 ("retains the original grant, restrictions and counters"). Fix: merge `local_denials(common.parent)` before the denial check in `Host.live`, and refuse (or classify as `foreign`) an inherited `main` edit when `host.common.parent` is absent from `terms["worktrees"]`.

### Verified repairs, claims, and standing check

- **Previous r2 repairs:**
  - Local vs. inherited Codex producers (`inspect_sources:1242,1255-1257`): `main` is inspected first regardless of inventory order; sibling local pairs are ignored when `main` supplies no producer, while `main` edits still detect sibling conflicts.
  - Safe literal POSIX quoting (`literal_command:1126-1147`, `replacement_command:1293-1294`): accepts single quotes, literal double quotes, `shlex.join` apostrophe splits, Unicode paths, and repeated spaces; rejects shell expansions, redirections, escapes, and mixed flags; retains per-event original spelling in `plan["old"]`.
  - Attested synchronous groups (`check_unrelated:1164-1185`, `capture_handlers:1200-1205`): preserves owner-attested `matcher`/`timeout`/`PATH` commands byte-for-byte while rejecting non-synchronous fields, shell substitutions, and hidden capture candidates.
  - Nonprivate journal parent (`replacement_command:1283-1286`): emits `journal-directory-not-private` / `review-journal-permissions` on preview and refuses on apply.
  - Signed impact, live recheck & parity: `publish_capture`/`capture_apply` revalidate state, preimages, inodes, and post-replace `current` status under lock; `devtools/plugin_parity.py` and `tests/test_plugin_parity.py` cover positive, unsigned-refusal, and permissive-mutation probes on both `dvtm` and `dvtp`; `exercise_driver` uses synthetic turns only.
- **Standing check (matchers inspected, no breaking inputs found):**
  - `LITERAL_PART` (`milestone_grants.py:1123`): checked with `'/tmp/owner'"'"'s cache/p'`, `"/tmp/a b/p"`, unquoted `東京`, `FOO=bar cmd` (blocked by `argv[0]` checks), `~/x`, `$(id)`, `a\ b`.
  - `check_unrelated` regexes (`milestone_grants.py:1178,1181`): checked with `git commit -m "fix hook"`, `sh -c 'python usage_""capture.py'`, `pre-commit`, `/opt/my tools/notify`.
  - `replace_commands` JSON string scan (`milestone_grants.py:1299`): checked with escaped quotes/backslashes (`"a\\\"b\\\\"`), `\u` escapes, UTF-8, duplicate non-handler strings, and `1.25000000000000000001`.

### Limits

Packet-only static review without tool execution. Unshown helpers in `milestone_grants.py` (`reader`, `decode`, `path_value`, `safe_mode`, `main` exception handling), pin SHA-256 digests (`ci_local.sh`, `release_plugins.py`, `plugin_parity.py`, `cells.json`), generated plugin outputs, and test execution could not be checked directly.

VERDICT: CHANGES_REQUESTED
