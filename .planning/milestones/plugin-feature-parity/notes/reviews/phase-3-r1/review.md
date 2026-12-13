Brief hashes: all 51 listed files match their SHA-256, and the tree is at `9086d6b5905a`. This session is read-only (plan mode), so I created no disposable projects. Reproductions are in-process calls on the installed copies under `plugins/`, with file contents supplied in memory, plus read-only `preview` runs against this worktree. No finding was run end to end through `apply`.

## 1. Findings

**F1. A provider that owns one client can remove the other provider's client, hooks and guard (C4, C2).**
- **Where:** `skills/workflow-routing/scripts/setup.py:624-626` and `:635-639` (`check_invoking_plugin`), same lines in both plugin copies.
- **What is wrong:** the check passes if the invoking script matches any one active route, or owns any one client being disabled. It does not require ownership of every client whose state changes. `active_routes` skips disabled clients at `:577` before any provider check.
- **Consequence:** with codex bound to dvtp and claude bound to dvtm with the write guard on, dvtp's `apply --workflow phase --codex disabled --claude disabled` is authorised. It removes Claude's `UserPromptSubmit` and `PreToolUse` entries and the claude binding.
- **Variants:**
  - Take-over: with claude bound to the other provider, `--codex plugin --codex-plugin-root <own> --claude disabled` is also authorised.
  - Sync: a plugin that owns codex can disable a sync-delivered claude.
  - No check at all: `:624` returns early when the script is not inside a plugin layout, so a synced or source copy is never checked.
- **Reproduced:**
  - `check_invoking_plugin` on the real `plugins/dvtp` and `plugins/dvtm` entries, with `saved_route` stubbed, returned without `Conflict` for all three shapes, in both directions.
  - The control (the invoker owns nothing being disabled) raised "the invoking plugin is not a selected installation".
  - `hook_setup.plan` on in-memory files for the first shape returned `.claude/settings.json` with `"hooks": {}` and a final receipt with empty handlers and guards.
- **Coverage gap:** `test_paired_opt_out` covers only a single-client project.

**F2. Listing only the other plugin in project settings silently turns off the bound provider's callback and guard (C3).**
- **Where:** `skills/workflow-routing/scripts/prompt.py:231` (`provider_active`), reached from `opt_in` at `:253` and `write_guard` at `:542-544`.
- **What is wrong:** `not enabled or bound in enabled` treats a non-empty project list as the complete set of enabled plugins. A project bound to dvtp while no project entry exists becomes inactive as soon as someone adds `"dvtm@dvt": true`.
- **Consequence:** both handlers print nothing and exit 0. A pending gate stops denying writes, with no diagnostic. Only a later `doctor` reports it, through the same rule at `setup.py:218`.
- **Reproduced:** `opt_in(guard=True)` with claude bound to dvtp and the guard on:

  | Project `enabledPlugins` | Result |
  |---|---|
  | no entries | `('phase', '.planning')` |
  | dvtp and dvtm both true | `('phase', '.planning')` |
  | only `dvtm@dvt: true` | `None` (same with `guard=False`) |

- **Live evidence:** this worktree's `.claude/settings.json` lists only `dvtm@dvt: true`, yet this session has both `dvtp:*` and `dvtm:*` skills loaded. Running `preview --workflow milestone --claude plugin --claude-plugin-root plugins/dvtp` here exited 1 with "wrong provider dvtp; use the selected provider dvtm".
- **Related limit:** two plugins enabled only at user scope are invisible to setup, so the "multiple enabled providers" refusal of 3D never fires for them.

**F3. A legacy config without `providers` has three different implied owners (hardening).**
- **Where:** `setup.py:588-590` against `:591` and `:637`; `prompt.py:226-230`.
- **What is wrong:**
  - Opt-out (`:637`) and old companions (`:591`) treat the owner as the workflow's default plugin.
  - Apply with a current companion treats the project as unbound and binds whichever verified root is supplied.
  - The callback uses the sole enabled provider.
- **Consequence:**
  - A legacy dvtp phase project with no project entries is rebound to dvtm by dvtm's ordinary `apply`, with no provider flag. I read this path; I did not run it end to end.
  - With `dvtp@dvt: false` and `dvtm@dvt: true`, the dvtp-installed callback and guard stay active.
  - dvtm cannot opt that project out, but dvtp can.
- **Reproduced:**
  - `selected_provider(root, "claude", None, "dvtm")` returned `dvtm` with no flags, and again with dvtp false and dvtm true.
  - `opt_in` on the legacy config with dvtp false and dvtm true returned an active binding.
  - `check_invoking_plugin` for a legacy both-off opt-out allowed dvtp and refused dvtm.

**F4. Standing check: the grant matcher misses a field the repository's own reader accepts.**
- **Where:** `setup.py:443-446` (`check_plugin_skill`).
- **What is wrong:** it uses `line.startswith("allowed-tools:")`. `devtools/build_plugins.py:535` reads the same header with `([a-z][a-z-]*) *:`.
- **Breaking input:** `allowed-tools : Write` added to `plugins/dvtp/skills/process-phase/SKILL.md`. `check_plugin_skill` returned accepted; it should raise "incompatible invocation policy", as it does for `allowed-tools: Write`. `skill_fields` on the same header returned `allowed-tools='Write'`.
- **Second input:** `"allowed-tools": Write` (quoted key) was also accepted by setup; the build reader rejects that header outright.
- **Consequence:** the "wrong grant" control in `test_paired_refusal` is fitted to one spelling.

**F5. The intake command is now quoted but its grant is not (completeness; read only, matcher behaviour not verified).**
- **Where:** `skills/route-roadmap-phase/SKILL.md:4` against `:10`, both plugin copies, and the `--allowedTools` example in `README.md`.
- **What is wrong:** the diff quoted the launcher and script in the command. The `allowed-tools` pattern and the README example still name the unquoted form, and `tests/test_workflow_routing_setup.py:756-758` pins the unquoted grant.
- **Consequence if Claude Code matches the command text literally:** the documented intake command no longer matches its own grant. It would prompt, or be denied under `claude -p`. This fails closed.

**Style (no observable consequence shown):**
- `setup.py:412` compares `openai.yaml` by whitespace tokens. A trailing comment, flow style or `False` is refused. This fails closed on a file the build renders.
- `test_paired_providers` and `test_paired_opt_out` accept any stderr containing "provider". Spec §8 asks for the specific diagnostic.
- `devtools/plugin_parity.py` uses `assert` for its checks, so `python -O` would skip them. It also repeats setup's entry and provider names.

## 2. Checked and found true

- **Copies:** the three copies of `setup.py`, `hook_setup.py` and `prompt.py` are byte-identical.
- **C1, preview only:** read-only previews from the installed copies against this worktree:
  - dvtp × milestone × codex, dvtm × milestone × codex and dvtm × milestone × claude exited 0.
  - Guidance named `dvtp:` or `dvtm:` with `start-milestone`, `process-milestone` and `process-milestone-phase`, and the config carried `providers`.
  - `git status` was unchanged.
- **C2:**
  - All four `--workflow phase` previews exited 1 with "requested phase conflicts with the existing milestone workflow".
  - dvtm's script with dvtp's root exited 1.
  - By reading, every installation check in `plugin_install` and `active_routes` runs before the first write in `configure`.
- **C4, direct paths:** a saved binding refuses the other provider's root at `selected_provider`, and a foreign root with no owned client is refused (control in F1).
- **C3:**
  - `opt_in` requires the project-local script, a valid config, a matching receipt and digest, and the client in `handlers`.
  - An explicit `dvtp@dvt: false` returned `None`.
  - A legacy config with both plugins listed returned `None`.
  - By reading, `inspect` writes nothing and names `<provider>:process-roadmap-phase`.
- **Interrupted apply (read):** `saved_route(editing=True)` returns the prior state only when settings equal it, doctor refuses a pending receipt, and `plan` requires the retry to equal the in-flight target.
- **Plugin layout:**
  - Both plugins ship all 18 skills, including both phase entries.
  - The four `phase_tool.py` copies are identical.
  - Both manifests are at 0.2.3.
- **Test matrix:** by reading, it has the 8 cells and the 12 dual-provider controls.
- **Matchers tried:**
  - Companion marker: LF and CRLF are accepted. A trailing space or a marker on line 3 is refused.
  - `openai.yaml`: four spellings, listed under style.
  - `check_plugin_skill`: four headers, in F4.
  - Provider keys are read through `json` and `tomllib`, not patterns.

## 3. Could not check

- **Gates and tests:** none of the test modules or §8 gates were run, because they write temporary projects. `apply`, `doctor`, repeat apply and `inspect` were not run end to end, and `phase` workflow previews could not succeed in this milestone-history worktree.
- **Live client behaviour:**
  - How Claude Code and Codex merge plugin enablement across scopes.
  - Whether `enabledPlugins` values are always booleans.
  - The Codex `[plugins]` schema.
  - `onFailure: "block"`.
  - The permission matcher in F5.
- **Hash-only files:** `.devtools/reach-evidence.json`, the component receipts and decisions, and the index pages were hash-checked, not reviewed for content.

VERDICT: CHANGES_REQUESTED
