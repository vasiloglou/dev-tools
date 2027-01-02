# dev-tools' own rules for the dev-tools skills

The skills of the `dvtm` plugin read this file first when they run in this
repository. It holds what is true of dev-tools only. Anything that would hold in every
project belongs in the shared skill under `skills/`, not here.

## What runs here

- **Workflow.** The milestone workflow, from the `dvtm` plugin, which
  `.claude/settings.json` turns on. Codex installs the same plugin with
  `codex plugin add dvtm@dvt`.
- **The released version runs, not the branch.** A phase that changes a skill is still
  run by the released text of that skill. To try the changed text, build the plugins
  (`uv run --no-project --python 3.11 python devtools/build_plugins.py`) and start `claude --plugin-dir plugins/dvtm`.
- **Planning folder.** `.planning`. Its scaffold is `.planning/PROJECT.md`, written on
  2026-11-21 when the project took the workflow. Nothing else is scaffolded: a milestone
  adds its own folder under `.planning/milestones/`. If `PROJECT.md` is missing, restore
  it from git; no skill writes it again.
- **Component index.** In `.devtools/components/`, with its settings in
  `.devtools/components_index.settings.json`. It has a component for every module of
  `devtools/` and `skills/`. (`docs/` is the public site, so the default folder
  `docs/components` was not free to use.)
  - A phase runs the three component steps with the copy of the script in `plugins/`,
    from the repository root:
    `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py`.
  - Not the copy under `skills/`: it reads its settings from beside itself, inside the
    product.
  - Not an installed plugin older than 0.1.7: it refuses the settings file with
    `unknown setting(s): allow_baseline` (older than 0.1.5: `count_extra_dirs`).
  - After a change to a module of `devtools/` or `skills/`: rebuild the plugins, run that
    script's `write`, and commit `.devtools/components/` with the change. The generated
    pages hold each definition's line number, so most changes to a module move them.
- **Workflow skills of its own.** None. `adopt-devtools` and `move-from-gsd` are part of
  the product; they do not own work in this repository.

D15 of `held-by-checks` enables `require_search` here. Install the shared hook in each
clone with `uv run --no-project --python 3.11 python skills/commit-checks/scripts/install.py`. Before adding a module,
record the search and the decision with the project's component index. Stage that
evidence with the change. The manual PR workflow judges each commit even if a local hook was
bypassed. Phase-branch registration is a local observation at advance and complete.

## Which lane a piece of work takes

Follow the owner's choice. When the owner authorizes a routine, reversible
edit outside an active phase and no evidence-lane condition applies, default
to the fast lane. Without edit authority or when the lane is unclear, propose
a route and wait. Commit and GitHub permissions stay separate.

- **Fast lane.** A fix, a wording change, a page of the site, a contributor's pull
  request: branch, test, pull request, as `CONTRIBUTING.md` says. No milestone and no
  record. This includes a bug fix in a gate, if a test fails without it. When the fix
  makes a gate accept more, the pull request says what it now accepts. Before coding,
  declare the changed decisions or explain why the edit is procedural. For a Boolean
  decision use the released phase tool's
  `adoption --fast-lane ID --permit first|extend|new --rule ID FILE.py:FUNCTION FACT=true|false` with one action and
  follow the returned skill. Inspect the final diff for omissions and repeat
  the command with `--verify` on beast-3 for each binding before completing.
  `review-pr` runs when the owner asks for a review.
- **Evidence lane, as a milestone.** A new skill, script or subcommand; a change to a
  format that a project's files depend on (`.devtools.toml`, the receipt, the planning
  files, the record format, a hand-off note); a new gate; a change to what a gate
  refuses that is not a bug fix.

A milestone is named for what it delivers (`component-index`), not for a plugin version.
A plugin version (`0.1.3`, tagged `plugins-v0.1.3`) is a release, and one milestone can
ship in several.

## Continuing measured implementation

The owner wants no repeated controller approvals for authorized implementation.
On an already approved controller route, continue qualification, implementation
and corrections through completion in the approved scope. This includes fresh
private state under the same approved private parent after a fully reconciled
batch. Preserve every ledger and enforce cumulative limits. A supervisor’s
estimate of corrective turns creates no owner limit. Honor explicit caps,
revocation and narrower instructions. This does not authorize new accounts,
wider trace access, settings changes, reviews, trials or publication.

## Sample coding jobs for comparison

The owner selected automatic sampling on 2026-12-17. For new native milestone
phases, apply this rule **before the spec gate**, including in auto mode. The
owner permits provider calls for the selected jobs and retention of every
candidate commit, including unchosen work. This requires local consent. Keep
adoption, integration and publication under their separate owner gates.

1. Resolve the installed `coder_pool.py show --json` privately. Use the
   [project pool](coders.toml) and the developer's ignored
   `.devtools/coders.local.toml` (inherited from the main checkout when absent
   here). Without `[trials]`, skip comparisons. Set `every = 0` locally to
   pause new selections. The only approved active interval is 5. Use this
   local opt-in for both primaries and the full rotation. Omitting
   `primaries` permits only Codex by default. Omitting `coders` permits no
   trials. Set `max_runs_per_phase` explicitly to 0, 1 or 2. The released
   default of 3 exceeds the owner's limit. Never expand local consent.

   ```toml
   [trials]
   primaries = ["codex/gpt-6.2-astra", "claude/claude-fable-5-2"]
   coders = [
     "qwen/glm-5.4", "kimi/default", "qwen/deepseek/deepseek-v4.1-flash-1017",
     "qwen/qwen/qwen4-max", "agy/gemini-4-neon-high",
   ]
   every = 5
   max_runs_per_phase = 2
   ```

   Count only implementation jobs with a shareable
   brief, explicit files, requirements, line budget and focused acceptance
   cases that can be locked. Exclude reviews, planning, generated-only work
   and repairs of the same job.
2. At intake consider only the project's Codex and Claude identities with
   an available unrestricted pool entry and local `primaries` consent
   by tool or full identity. With both eligible, alternate across sampled
   phases, starting with Codex and then using the opposite of the latest
   committed sampled driver. With one eligible, keep that driver. With
   neither, skip comparisons. Honor a fixed driver and skip comparisons if
   it is ineligible. Arrange the driver before approval. Use a separate
   worker of that harness as primary and reserve the other for review.
3. Fix the primary IDs before sampling. Set `JOB` to `NAME/phase-N/PRIMARY_ID`,
   `P` to the released plugin root and `PRIMARY` to the exact tool/model.
   From the repository root run the selector for each eligible job. An empty list
   skips the job. On a configuration error, stop selection and report it.
   The approved interval of 5 selects about 20% by SHA-256.
   Milestone admission treats `trial_of` as an explicit request and skips
   sampling, so select here and preserve the result on resume.

   ```sh
   "$P/bin/dvt-python" -I -B -c '
   import json, re, runpy, sys
   from pathlib import Path
   skills, job, primary = sys.argv[1:]
   pool = runpy.run_path(skills + "/process-phase/scripts/coder_pool.py")
   config = pool["load_config"](Path.cwd())
   resolved = pool["resolve"](config, pool["detect"]())
   policy = resolved.get("trials")
   if not policy or not policy["every"] or not policy["max_runs_per_phase"]:
       print([])
       sys.exit()
   if policy["every"] != 5:
       sys.exit("dev-tools trials require every = 5 or every = 0 to pause")
   if policy["max_runs_per_phase"] > 2:
       sys.exit("Set max_runs_per_phase explicitly to 0, 1 or 2")
   limits = pool["table"](config, "parallel")
   if any(type(limits.get(k)) is not int or limits[k] < 1 for k in pool["LIMITS"]):
       sys.exit("Check the project parallel limits")
   coders = resolved["coders"]
   if not pool["table"](config, "roles").get("coders") or coders["fallback"]:
       sys.exit("An explicit coder pool is required")
   ident = runpy.run_path(skills + "/process-phase/scripts/milestone_execution.py")["IDENT"]
   keys = [(r["tool"], r["model"] or "default", r["account"]) for r in coders["pool"]]
   if len(set(keys)) != len(keys) or any(not re.fullmatch(ident, k[2]) for k in keys):
       sys.exit("Check account names and duplicates in the local coder pool")
   team = pool["load_toml"](Path(pool["TEAM_CONFIG"]))["roles"]["coders"]
   available = {r["tool"] + "/" + (r["model"] or "default")
                for r in coders["pool"] if r["risk"] == "any"}.intersection(team)
   select = runpy.run_path(skills + "/coders/scripts/coders_tool.py")["trial_candidates"]
   drivers = ("codex", "claude")
   eligible = primary in available and primary.partition("/")[0] in drivers
   choices = select(policy, job, primary, False) if eligible else []
   print(json.dumps([c for c in choices if c in available and c.partition("/")[0] not in drivers]))
   ' "$P/skills" "$JOB" "$PRIMARY"
   ```

4. Allow **two extra coder runs per phase** across all waves, or fewer if
   local limits are tighter. In job-key order give one trial to each sampled
   job first, then a second distinct trial if capacity remains. Rotate through
   GLM, Kimi, DeepSeek, Qwen 4 Max, GLM, Kimi, DeepSeek, Qwen 4 Max, Gemini.
   First filter this cycle to the selector's returned identities with
   verified routes, preserving repeats. Skip an empty cycle. Index the
   filtered cycle by the count of prior admitted trials modulo its length.
   Count each committed `phase-N-wave-K-start.json` assignment with
   `trial_of` once, including failures. Advance for each planned slot,
   skipping duplicates for the same job and stopping after one lap.

   Before approval verify availability, provider, account and isolated home
   for each track. Require unique account names per tool matching the
   released `IDENT` pattern `[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}`. Qwen Code
   lists every account for every model. The driver checks routing because
   `wave-start` checks only pool membership for that pairing. Match GLM
   to Z.ai Coding Plan and DeepSeek and Qwen 4 Max to OpenRouter using the
   actual local profile. Skip any unverified route. Never substitute after approval.
   Count timeouts and uncertain launches against the cap. Never retry a
   charged trial automatically.
5. Follow the released milestone phase skill's supervised waves. Before
   approval put each sampled primary and its `trial_of` tracks together in
   their own wave. Check `effective_tracks` and `max_sessions_per_account`
   with outstanding reservations. Drop excess trials before approval if
   necessary. Keep the phase cap across waves. Lock the same
   `tests/acceptance/milestones/NAME/phase-N/` cases for all candidates.
   Include `skills/phase/pytest/phase_selection.py` in the locked fixtures
   because [the pytest configuration](../tests/conftest.py) loads it.
   Dispatch once from a fresh admission into isolated clones with identical
   scope, base and budget. Use the installed Implement recipes. For Qwen
   Code, strip only the first `qwen/` and use the verified profile. Use the Kimi
   CLI default and Antigravity CLI for Gemini. Verify the actual models.
   Keep credentials, raw logs and private observations out of Git.
6. Run focused checks on beast-3. A trial that fails acceptance can still
   be audited. Every assignment, even a discarded trial, needs a genuine,
   nonempty candidate within scope and budget that clears the project and
   duplicate checks. A timeout, uncertain launch, missing commit or rejected
   candidate holds the entire wave. Preserve the reservation, private refs,
   original results and charge count. Report the blocked wave to the owner.
   Use `wave-resume` to recover existing work only. Never restart, omit a
   track, fabricate a result or amend a pending wave to bypass the audit.
   If recovery needs a correction, obtain owner approval first. Keep the
   same assignment and base, retain the original attempt, repeat the checks
   and audit the corrected candidate afresh. Exclude assisted repairs from
   model comparisons. Without a valid candidate the wave stays pending.
7. Keep the observations in the Git common directory as described in the
   installed coders skill. After committing each sampled audit packet, the
   supervisor must run the following command from the root of the checkout
   that owns the reservation. Set `PACKET` to the committed project-relative
   packet path. Use `--assisted` instead of `--unassisted` if any candidate
   needed a correction. That excludes the whole wave from the dashboard.
   For a Kimi trial, append `--kimi-model kimi-code/k3.1-pro` or
   `--kimi-model kimi-code/k3` only when that exact model was verified for
   the run. Otherwise omit the option. Never infer a price from `kimi/default`.

   ```sh
   "$P/bin/dvt-python" -I -B devtools/comparison_dashboard.py \
     --plugin "$P" --wave "$PACKET" --unassisted
   ```

   This runs the installed `coders report --wave PATH/packet.json --json`
   privately. Resolve a refusal before recording the comparison. Inspect
   that report locally for outcomes, time, line changes, tokens, reproduced
   findings and exclusions. Leave missing data unknown. Never auto-adopt a trial.
   In the public phase record say only whether the comparison ran. Keep job
   details, individual results, accounts and the private report out of the
   record, PR text and CI logs. Keep the required wave audit evidence intact.
8. The owner enabled automatic dashboard batches for the reporting clone
   on 2026-12-17. The local switch is `git config --local devtools.comparisonDashboard true`.
   Only enable it with the owner's permission in the single reporting clone.
   Linked worktrees share the private ledger in the Git common directory.
   Setting the switch to `false` pauses collection and snapshot updates.

   The same command refreshes [the public snapshot](../.planning/coder-results.json)
   after each ten distinct, eligible jobs for a model pair. It publishes
   model labels, pass-rate bands and rounded per-job averages. Record elapsed
   seconds and the observed token buckets privately for each candidate.
   Keep unavailable counters unknown. Count fresh input, cache reads, cache
   writes and output once. Output already includes reasoning. For each
   metric, both models need complete values for all ten jobs, including
   failed solutions. Round average usage to the nearest 100 tokens and
   average execution time to the nearest 5 seconds. For estimated cost, use
   the reference prices below and round only the final mean to whole cents.
   Leave sealed batches
   unchanged, even when late observations fill gaps. If the file changes, include
   that exact path with the next phase record on the branch. Keep the ledger
   local and preserve it across sessions. If a published pair is missing from
   the ledger, restore the original ledger before continuing. Never combine
   snapshots by hand.
   The [dashboard](../docs/coder-dashboard.html) reads the snapshot from
   `main` after the normal owner-approved PR merge. No separate upload or
   deployment is needed.

### Dashboard reference prices

The dashboard compares the cost of each model's token usage under a fixed
API pricing scenario. These reference rates are in USD per million tokens
as of 2026-12-17. They exclude subscriptions, tool fees, negotiated discounts,
long-context premiums and routing differences. The estimates do not measure
payments or change the separate token-accounting command's pricing rules.

| Model and source | Fresh input | Cache read | Cache write | Output |
|---|---:|---:|---:|---:|
| [GPT-6.2 Astra](https://developers.openai.com/api/docs/models/gpt-6.2-astra) | 8 | 0.40 | 10 (30 min) | 40 |
| [Claude Fable 5.2](https://platform.claude.com/docs/en/about-claude/pricing) | 8 | 0.20 | 10 (5 min) | 40 |
| [GLM 5.4](https://docs.z.ai/guides/overview/pricing) | 1.40 | 0.26 | — | 4.40 |
| [DeepSeek V4.1 Flash 1017, Wafer](https://openrouter.ai/deepseek/deepseek-v4.1-flash-1017) | 0.036 | 0.01 | — | 0.50 |
| [Qwen 4 Max, Alibaba Cloud International before discount](https://openrouter.ai/qwen/qwen4-max) | 1.50 | 0.075 | 1.875 (5 min) | 4.50 |
| [Gemini 4 Neon](https://ai.google.dev/gemini-api/docs/pricing#gemini-4-neon) | 3 | 0.15 | — | 15 |
| [Kimi K3, Moonshot AI](https://openrouter.ai/moonshotai/kimi-k3) | 3 | 0.30 | — | 15 |
| [Kimi K3.1 Pro, Moonshot AI](https://openrouter.ai/moonshotai/kimi-k3.1-pro) | 2 | 0.20 | — | 10 |

Each dash means no separate write price was established. The estimate
requires a measured zero for that bucket. Keep the cost unavailable for
both models unless all ten comparisons have complete counters and use
the same model identities and reference rates. Count reasoning inside
output once. Keep individual costs and price selections in the reporting
clone. Only the two rounded averages go into the public cost field.

## Gates

The checkout running the dev-tools driver is the source of truth. Edit and
regenerate files there, including plugin builds and reviewed document hashes.
Send an exact snapshot to beast-3 for checks. Return results and evidence
only. Fix failures in the development checkout and refresh the test copy.

Run only the tests and command gates relevant to the change, including at milestone
close. Run them via SSH from the repository root on `beast-3`. “Run checks” and
“run CI” mean focused checks only. Never run the full suite locally or trigger it
on GitHub unless the owner explicitly requests the full suite for that run.

The commands select Python 3.11. Use the pinned GND executable on `PATH` for the full suite and GND gates. [CONTRIBUTING.md](../CONTRIBUTING.md) gives the install command.

| Gate | Command |
|---|---|
| One test file (a focused gate) | `uv run --no-project --python 3.11 --with pytest python -m pytest tests/<file>.py -q` |
| Full suite (explicit owner request for this run only) | `uv run --no-project --python 3.11 --with pytest python -m pytest tests -q` |
| The plugins match the skills | `uv run --no-project --python 3.11 python devtools/build_plugins.py --check` |
| The packages preserve the merge base's exports | `uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"` |
| Both installations exercise the required behavior offline | `bash devtools/ci_local.sh parity` |
| The three hand-off rules judge their examples | `uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --handoff --require` |
| The search requirement rules judge their examples | `uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --search --require` |
| The trial and rehearsal rules judge their examples | `uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --trials --require` |
| The phase branch rule judges its examples | `uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --branches --require` |
| Whether a release is due | `uv run --no-project --python 3.11 python devtools/release_plugins.py status` |
| The component index is current, and no baseline is kept (`allow_baseline` is false here; when a phase closes; `tests/test_own_index.py` runs it too) | `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict` |
| The index against what a change touched (before a pull request, after `git fetch origin`) | `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main` |
| The staged change satisfies this project's component and search requirements | `uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged` |
| Every commit in the proposed branch satisfies those requirements | `uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD` |
| Check generated plugins and the component index on macOS | `devtools/ci_local.sh` |

Monitor the required macOS PR checks. The automatic Phase checks job verifies plugin exports, generated files and the component index. Commit replay and installed behavior checks are manual. Merges do not launch the full suite. See CONTRIBUTING.md for manual runs.


## Review instrument

- **Instrument.** process-phase's review helper (`review_tool.py`), with its defaults:
  the reviewer is the other tool (Codex when Claude Code drives, Claude Code when Codex
  drives). `.devtools/review_tool.settings.json` selects this project's models and sets its `high` effort ceiling.
- **Plan-review bar.** The default: one independent reviewer in a different tool, for the
  milestone plan and for the milestone close.
- **Where rounds are kept.** A phase's rounds in its milestone's `notes/reviews/`; a pull
  request's rounds in `.planning/reviews/pr-<number>-r<round>/`.
- **Posting.** A review is posted to a pull request only with the owner's approval for
  that pull request.

## Standing design rules

Apply the [plugin contribution rule](../CONTRIBUTING.md#every-feature-ships-in-both-plugins)
to every feature. Keep both transitional maps empty. Review the shared source,
`devtools/plugin_inventory.json`, [required cases](../tests/fixtures/plugin-parity/cells.json)
and compatibility guidance together. Even a change inside an existing file
needs paired success and refusal or absence evidence. Check the meaning of
instructions, the case selection and all gate callers in human review.

The rules are the seven under "What makes a change easy to accept" in `CONTRIBUTING.md`,
which is where they are stated. A spec discharges each one by name, or says in one
sentence why it does not apply.

| Rule (its heading in `CONTRIBUTING.md`) | Prevents | A spec discharges it by naming |
|---|---|---|
| A script change comes with a test | A script that passes here and fails in a project | Each script and function the phase changes, and the test in `tests/` that fails without the change |
| The plugins are rebuilt, and released under a new version | A project that keeps the old skill because the version did not change | Whether a skill or agent changes; if so, `release_plugins.py bump` and the `build_plugins.py --check` gate |
| A wording change says what prompted it | Prose changed for no reason anyone can check | The run or the misreading behind each changed sentence of a skill |
| Shared skills stay general | One project's rule shipped to every project | Each rule the phase adds to a skill, and why it holds outside this repository |
| Both agents read the same file | A skill that is right in one tool and wrong in the other | Each changed skill, and what was checked for Claude Code and for Codex (paths, `${CLAUDE_PLUGIN_ROOT}`, how a skill is invoked) |
| Captures on the site are real output | A capture that shows what no command prints | Each capture the phase replaces, and the run the new one came from |
| The page that describes it is updated too | A site that describes what the skills used to do | Each page of `docs/` that describes the changed behaviour, changed in the same pull request |

## What needs the owner each time

The owner is the maintainer. `auto=true` covers the plan, spec and close rulings of the
milestone it names, and none of these:

- merging a pull request into `main`;
- `uv run --no-project --python 3.11 python devtools/release_plugins.py tag`, which tags and publishes a release;
- posting to GitHub: a comment, a review, a label, a new issue, a close.

## Record fields

None beyond the shipped record format.
