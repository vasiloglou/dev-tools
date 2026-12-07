# Review phase-2-r1: phase 2 diff

All 31 files in the brief match their SHA-256 values. This review only read the repository and ran it; nothing in it was edited.

The phase's claims hold in the default synced layout and the dvtp plugin layout. They fail in a custom synced layout (F1) and for a project that upgraded after installing its hook (F2). In both cases a working hook is reported as missing and the first advance is refused.

## 1. Findings

**F1 — blocking. A custom sync destination refuses phase entry even though the hook works.**
- **Where:** `skills/phase/process-phase/scripts/phase_tool.py:574-583` (and the generated dvtp copy).
- **What is wrong:** `phase_readiness` looks for the inspector in only four places: `source.parents[2:4]`, `.devtools/commit-checks` and `skills/commit-checks`. It ignores the sync receipt and the `.devtools.toml` destination, which `install.py:unit_location` already reads. The installer supports custom destinations (`tests/test_commit_install.py:74` uses `dest="automation/commit checks"`), and spec R1 asks for the custom synced layout to be exercised.
- **What you would see:** in a synced project whose commit-checks destination is `automation/commit checks`, with the hook installed:
  - the inspector run directly (`install.py --phase-readiness --target main`) exits 0 and reports `managed`;
  - `phase_tool status` reports `{"state":"missing","detail":"commit-checks inspector not installed"}`;
  - `advance --to context_approved` exits 1 with `HOOK_REQUIRED`.
  The hook works, yet the owner is pushed into an exception (C1 fails). The suggested fix ("install the commit-checks skill") does not help.
- **Reproduce:** run `/tmp/p2r1/exp1.py <repo>` with `DVT_PYTHON` set to Python 3.12. It builds the example config in two variants, the default destination and the custom one, with `phase_branch_check = false`. The default destination admits the advance with exit 0; the custom one refuses it as above.

**F2 — hardening. An older delivered hook is reported as "not installed", and the suggested fix fails.**
- **Where:** `skills/commit-checks/scripts/install.py:147-149` and `:150-152`.
- **What is wrong:** in readiness mode, a managed hook counts only if its bytes equal the running copy's `UNIT/hooks/pre-commit`. On a normal plugin upgrade the delivered hook is older (`hooks/pre-commit` changed in 58f5c0a). That hook is then reported `missing` with the detail "not installed in this clone". The fix offered is to rerun the installer, and the installer refuses because the delivered unit differs.
- **What you would see:** install through the dvtp plugin, then put back the hook from before 58f5c0a:
  - `--doctor` reports `ok: true, "active"`;
  - `--phase-readiness` exits 1 with `missing / not installed in this clone`;
  - running its `fix` exits 2 with `pre-commit differs from the delivered file; update the unit before installing`.
  The first advance is refused, and the remedy it names fails.
- **Reproduce:** `/tmp/p2r1/exp3.py <repo>`.
- **Expected:** a distinct `outdated` state, with the unit-update command as the fix, or a decision that a stale hook is effective.

**F3 — completeness (documentation only).**
- **Where:** `skills/milestone/process-phase/SKILL.md:32-40` and `skills/phase/process-phase/SKILL.md:52-60`.
- **What is wrong:** the rule that every project must check its hook before phase entry sits under the heading "Reachability evidence for enabled projects". Step 0 (Harvest in dvtm, Orient in dvtp) never mentions it.
- **What you would see:** an agent following the steps in a project without reachability can skip the dvtm pre-entry check. This affects only dvtm, because dvtp enforces the check in code. I found this by reading, not by running.

**Style (no observable consequence on the normal routes):**
- `install.py:119`: on an unborn branch the target matcher accepts `main`, `refs/heads/main` and `HEAD`, but rejects the legal spelling `heads/main` with exit 2. `phase_tool` always passes a plain branch name, so the normal route is not affected.
- `phase_tool.py:587`: the readiness subprocess has no timeout. `status`, `advance`, `wave-start` and `complete` now all wait on it.
- `phase_hook_exception` stays in `STATE.md` after the phase completes, and nothing reads it.

## 2. Checked and found true

- **Default synced layout:** `status` reports `managed`, and `advance` admits the phase with exit 0 when the hook is effective.
- **dvtp plugin layout** (plugin copies of `phase_tool` and `install.py`):
  - `status` reports `missing`, `managed` and `manual` correctly;
  - the manual hook is recognised.
- **Inspector exit codes:** 0 for a managed or manual hook, 1 for a missing one, 2 for a bad target or a broken policy. `.git/config` is unchanged; the existing tests check this.
- **Refusal comes before any state change:**
  - `HOOK_REQUIRED` and `READINESS_ERROR` are raised before `phase_reach_evidence begin` and before `STATE.md` is written;
  - `require_phase_branches` writes nothing;
  - `--allow-missing-hook` uses the existing `require_dec`, and it is rejected with exit 2 outside a phase's first advance.
- **Phases already in progress:**
  - `wave-start` only adds `readiness` to its result and does not gate on it;
  - an exit 2 from the inspector becomes an `error` entry, not a refusal;
  - later `advance` calls ignore the readiness exit.
- **Reachability selection and the trusted base:**
  - `reachability_status` checks the enabled base first, so a decline never overrides an enabled base;
  - in range mode, the revisions checked (`[*common, stop]`) are the same as before;
  - the new `if not common` branch can never run, because `git merge-base` already raises.
- **Upgrade and release files:**
  - the added `upgrade-prior.json` hashes are the a17e799 versions of `install.py`, `check.py` and `phase_tool.py`, plus `plugin.json`;
  - `phase_tool.sha256` equals the new `phase_tool.py`;
  - `build_plugins.py --check` exited 0.
- **Staged check:** it prints a skip line when project rules are installed but not configured, and `check_view` still enforces `required`.
- **Doctor output:** the row format (`name`, `ok`, `detail`, `fix` as strings) still satisfies `handoff.py:1050`. Only the fix text changed, to an absolute path to the installer.
- **Tests:** `tests/test_commit_install.py` and `tests/test_phase_branches.py` exited 0 (21 passed, 8 skipped).
- **Matchers tried (standing check):**

| Matcher | Input tried | Result |
|---|---|---|
| `parents[2:4]` inspector paths | custom destination `automation/commit checks` | breaks: F1 |
| hook byte comparison | an older delivered hook | breaks: F2 |
| unborn-branch target set | `main`, `refs/heads/main`, `heads/main`, `HEAD` | only `heads/main` fails: style |
| `require_dec` row regex | — | already existed, not new |

## 3. Could not check

- **GND-dependent tests in `tests/test_tools.py`:** 8 of the 12 I selected fail here, including the wave admission test that asserts `readiness.hook.state == "missing"`. The failure is that `gnd` is not installed, so the branch check fails (`BRANCH_JUDGE` in my own runs, exit 2 in the tests) before the new code runs. I could not run those tests to the end. They could run on beast-3 with GND installed, which I did not set up.
- **dvtm pre-entry check:** dvtm has only documentation for it and no script that enforces it, so I checked it by reading.
- **Nested project root:** where the project root differs from the Git top-level, readiness reads `<root>/.devtools/reachability.json` while the range check reads it at the top-level. I did not reproduce this.

My scratch scripts are in `/tmp/p2r1/`. Each test project was made in a temporary directory that was deleted afterwards.

VERDICT: CHANGES_REQUESTED
