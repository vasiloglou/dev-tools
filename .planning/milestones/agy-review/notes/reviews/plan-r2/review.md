**Findings**

- **F1 (`phase-1-spec.md:44`; `.devtools/project.md:77`; `phase-1-spec.md:24`)**: Specifying `max_review_effort` accepts only empty/`high` ("Reject any other ceiling") alongside `load_settings` changes breaks other providers and ceiling semantics.
  - *Repro*: `max_review_effort: "medium"` breaks `claude`/`codex`/`auto` in `load_settings`; even agy-only, rejecting `"xhigh"` violates a ceiling.
  - *Repair*: Keep `load_settings` accepting all ceilings; on `agy` dispatch only, accept empty or `>= high` and reject lower ceilings (exit 2).

- **F2 (`phase-1-spec.md:54`)**: Pre-launch checks use real `$HOME` and reject ambient hooks, MCP config, custom agents, plugins, and instructions under "active agy config roots" while permitting "stock built-ins," without naming paths, files, or built-ins.
  - *Repro*: Guessing roots/schemas causes missed ambient state or false refusals on OAuth/stock files.
  - *Repair*: Enumerate exact `agy 1.5.29` roots, inspected files/keys, and stock built-ins; bind marker tests to them.

- **F3 (`phase-1-spec.md:50-54,61-68,72,92`)**: `panel_cli_recipe` emits `--agent dvt-review`, but §6 omits how panel launchers obtain `.agents/agents/dvt-review.md` and its frontmatter; §8 replays only `plan-r1` while `dvt-review.md` (`only finish in tools`) had only a no-input probe.
  - *Repro*: Panel argv in scratch fails without `dvt-review.md`; if `agy` invokes `finish` or rejects `--settings DENY`/frontmatter, fakes and `plan-r1` replay still pass.
  - *Repair*: Specify `panel_cli_recipe` agent-file delivery and frontmatter schema; replay one stream captured with line-52 argv plus `dvt-review.md`.

- **F4 (`phase-1-spec.md:92-93`; `.devtools/project.md:55,64-67`)**: Stream and branch gates run bare `python`.
  - *Repro*: Fails where `python` is absent or not 3.11.
  - *Repair*: Use `uv run --no-project --python 3.11 python`.

**Verified**: Plan/spec alignment on scope, standing rules, `0.1.93` bump, and legacy `status`.

**Could not check**: Unsupplied `review_tool.py` (whether `0.1.91` `brief`/`bound_packet`/`status` reject `agy_model` during diff/close reviews), `release_plugins.py status` exit code, `reach_gate.py`, and `agy 1.5.29` runtime behavior.

VERDICT: CHANGES_REQUESTED
