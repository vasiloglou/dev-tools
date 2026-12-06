**Review phase-1-r1: the inspector against the phase 1 contract**

All 21 files match the SHA-256 digests in the brief. I reproduced every finding below in throwaway Git projects in temp folders, using copies of the plugin folders. Nothing in the repository was edited.

## Findings

**F1, blocking (reports ready when the gate will refuse).** `skills/commit-checks/scripts/reach_upgrade.py:190,224`, together with `policy_for` at lines 63–89.
- **What's wrong:** the policy check says `present` as soon as the policy file is committed. The candidate report does notice when a configured root doesn't resolve, but the overall state ignores that.
- **Reproduce:** use the full install from `test_installation_inventory`, then change the policy so it fails in one of three ways:
  - the root path is `src/demo/gone.py`, which doesn't exist;
  - the root names a callable `nope`, which doesn't exist;
  - `source_dirs=["lib"]`, which doesn't contain the root.
- **What happens:** each case reports `state: "ready"`. The candidate rows say `missing path`, `missing top-level callable` and `expected exactly one analysis source directory`.
- **Observable consequence:** I added one more commit and ran the real gate (`reach_gate.py pr --target <policy commit>`). It refused with `missing mandatory base root demo`. So "ready" here means every later pull request is refused.

**F2, blocking (ready with no phase choice).** `reach_upgrade.py:207-208`.
- **What's wrong:** when no phase tool is committed and neither the sync settings nor `.claude/settings.json` mention a phase workflow, the phase check is set to `inapplicable`. The overall state then becomes `ready`.
- **Why that breaks the contract:** the spec allows `inapplicable` only for a project that explicitly takes standalone checks only.
- **Reproduce:** a full install with no phase choice reports `ready`. It still reports `ready` when:
  - `dvt-phase@dvt` is enabled only in `.claude/settings.local.json`;
  - `AGENTS.md` tells agents to use process-phase.
- The test `test_installation_inventory` only reaches `ready` this way.

**F3, blocking (the two plugins give different reports).** `reach_upgrade.py:198-201`.
- **What's wrong:** the reference copy of the phase tool is looked up in two places, and the dvt-milestone plugin ships neither. Its `skills/process-phase/scripts/` folder holds only `review_tool.py`.
- **Reproduce:** a full install plus the dvt-phase `phase_tool.py`, committed at `.claude/skills/process-phase/scripts/phase_tool.py`.
  - Run from dvt-phase: phase `present`, overall `ready`.
  - Run from dvt-milestone: phase `manual` ("independent release reference unavailable"), overall `partial`.
- This breaks spec test H, which expects the same report from both plugins. The existing test only covers a project with no phase tool.

**F4, completeness (errors don't name the bad file).** `reach_upgrade.py:50,53,127`. The spec says exit 2 must name the offending input. These three cases exit 2 without naming it:
- an invalid `.devtools.toml` gives `Expected ']]' at the end of an array declaration (at line 1, column 7)`;
- an invalid committed `pyproject.toml` gives `Expected ']' at the end of a table declaration …`;
- a sync entry with no `dest` gives just `'dest'`.

No test covers invalid TOML.

**F5, completeness (CI scripts missed; the regex only fits the test's examples).** `reach_upgrade.py:146-150` reads workflow YAML one line at a time with a regex. I ran it on a workflow that calls four tracked scripts:

| Workflow step | Result |
|---|---|
| `- run: \|` with `python tools/a.py` on the next line | Silently missed: no candidate, no diagnostic |
| `- run: 'python tools/b.py'` | Silently missed: no candidate, no diagnostic |
| `run: python tools/d.py  # comment` | Reported as an unsupported invocation, though it is a plain call |
| `run: python3 -I tools/c.py` | Reported as unsupported; acceptable under the spec |

The multi-line `run: |` form is the usual one, and the shipped template itself uses it.

**F6, hardening (a pre-reachability install reads as partial).** `reach_upgrade.py:191,225`.
- **What's wrong:** a project with the commit-checks unit from `plugins-v0.1.41` and no policy reports the verifier as `stale`, so the overall state is `partial`. That unit holds only `check.py` and `install.py`, with no reachability code.
- **What the spec says:** report `missing` when no reachability-specific capability is configured or delivered.
- Spec test A is only run against a project with no unit at all.

## Checked and found true
- **Committed bytes:** the inspector compares committed regular files, and rejects symlinks and other modes. An uncommitted edit gives `manual`; a committed edit gives `stale`.
- **No self-reference:** run from an adopter's own copy, it returns `manual` rather than trusting itself.
- **Project left untouched:** on dev-tools itself and on every test project, `git status`, `write-tree` and `show-ref` were the same before and after.
- **No project code run:** the test file's code that raises if imported never ran.
- **Same bytes in both plugins:** `reach_upgrade.py`, `reach_gate.py` and `components-check.yml` are identical in both.
- **Refactor keeps the order:** the `pinned_locations` / `pinned_verifier` split resolves the unit and worker in the same order as before.
- **Target handling:** a stale remote target is refused, and a full commit SHA works offline.
- **Policy rules match the verifier:** they agree with `reach_evidence.py:301-307`. The checking code is duplicated rather than reused, which is style only.
- **PR workflow check:** the workflow template is compared byte for byte, and a non-default runner location gives `manual`.

## Concerns for phases 2 and 3, not phase-1 findings
- **Head only:** the installation is checked at head only. The real gate pins the verifier at the merge base, and in its adoption-trial mode it always returns ok. Phase 3's live trial has to cover this.
- **Network access:** `--target remote/branch` runs `git ls-remote`, which goes to the network and may call credential helpers.
- **Source-tree runs:** run from the dev-tools source tree, the "release" reference is that working tree, uncommitted edits included.

## Not checked
- Whether a workflow has been disabled on GitHub; that can't be seen offline.
- The capture in `docs/adopt.html` against real output.
- The full test suite. I ran only my own test projects, not the test file or the full suite.

The same review is saved at `~/.claude/plans/read-users-nikolaosvasiloglou-codex-work-harmonic-duckling.md`.

VERDICT: CHANGES_REQUESTED
