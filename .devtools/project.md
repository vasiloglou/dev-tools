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

The owner says which. Where the owner has not said, propose one of these and wait:

- **Fast lane.** A fix, a wording change, a page of the site, a contributor's pull
  request: branch, test, pull request, as `CONTRIBUTING.md` says. No milestone and no
  record. `review-pr` runs when the owner asks for a review.
- **Evidence lane, as a milestone.** A new skill, script or subcommand; a change to a
  format that a project's files depend on (`.devtools.toml`, the receipt, the planning
  files, the record format, a hand-off note); a change to what a gate refuses.

A milestone is named for what it delivers (`component-index`), not for a plugin version.
A plugin version (`0.1.3`, tagged `plugins-v0.1.3`) is a release, and one milestone can
ship in several.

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
   trials. Respect narrower lists and caps. Never expand local consent.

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
2. Alternate the primary between Codex and Claude across sampled phases,
   starting with Codex. At intake use the opposite of the most recent
   sampled phase's driver in committed history. Arrange that harness as
   driver before approval. If the driver is fixed, honor it and record a
   missed rotation. Use a separate worker of the driving harness as primary
   and reserve the other harness for independent review.
3. Fix the primary IDs before sampling. Set `JOB` to `NAME/phase-N/PRIMARY_ID`,
   `P` to the released plugin root and `PRIMARY` to the exact tool/model.
   Run the installed selector below for each eligible job. An empty list
   skips the job. On a configuration error, stop selection and report it.
   The approved interval of 5 selects about 20% by SHA-256.
   Milestone admission treats `trial_of` as an explicit request and skips
   sampling, so select here and preserve the result on resume.

   ```sh
   "$P/bin/dvt-python" "$P/skills/process-phase/scripts/coder_pool.py" show --json |
     "$P/bin/dvt-python" -I -B -c '
   import json, runpy, sys
   policy = json.load(sys.stdin).get("trials")
   select = runpy.run_path(sys.argv[1])["trial_candidates"]
   if policy and policy["every"] not in (0, 5):
       sys.exit("dev-tools trials require every = 5 or every = 0 to pause")
   enabled = policy and policy["max_runs_per_phase"]
   print(select(policy, sys.argv[2], sys.argv[3], False) if enabled else [])
   ' "$P/skills/coders/scripts/coders_tool.py" "$JOB" "$PRIMARY"
   ```

4. Allow **two extra coder runs per phase** across all waves, or fewer if
   local limits are tighter. In job-key order give one trial to each sampled
   job first, then a second distinct trial if capacity remains. Rotate through
   GLM, Kimi, DeepSeek, Qwen 4 Max, GLM, Kimi, DeepSeek, Qwen 4 Max, Gemini.
   Start at GLM and advance once per prior admitted trial track. Count
   committed `phase-N-wave-K-start.json` assignments with `trial_of` once,
   including failures. Choose only from the selector's returned identities.
   Before approval verify availability, provider, account and isolated home
   for each track. Qwen Code lists every account for every model. Match GLM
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
7. After the audit packet is committed, run
   `coders report --wave PATH/packet.json --json` per the coders skill. In the
   phase record show selected and skipped jobs, reasons, primary and trial,
   test outcomes, time, line changes, observed tokens and reproduced findings.
   Keep missing data unknown and show excluded pairs. Never auto-adopt a trial.

## Gates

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
