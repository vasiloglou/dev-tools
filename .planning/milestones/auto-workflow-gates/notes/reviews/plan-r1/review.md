# Plan review r1: auto-workflow-gates

Both files match the hashes in the brief: the plan is `c83aba8f…`, the spec is `0c8f7730…`, and HEAD is `2ea1e2fdedb1`. I only read files and ran read-only commands. I edited nothing.

**Answer:** Mostly yes, but not as written. The intake, delegation and blocked-state idea fits the existing skill text. But the sources the plan says it will change miss one place where the shipped coordinator still grants an external action by default. The plan also doesn't say where the intake is stored. And editing the references, as planned, would change the dvt-phase plugin too, which the plan says this change leaves alone.

## 1. Findings

**F1 (blocking): changing the references also changes dvt-phase, which the plan says is out of scope.**
- **Where:** plan:17 and plan:34; spec:40.
- **What's wrong:** Plan:17 puts "process-phase review and delegation references" in scope. Plan:34 says the dvt-phase workflow "is outside this change". But `devtools/build_plugins.py:76-84` copies `review-tool.md`, `review-convergence.md`, `agent-delegation.md`, `milestone-record-format.md`, `review-and-record.md` and `standing-rules.md` from `skills/milestone/process-phase/` into the dvt-phase plugin.
- **Consequence:** dvt-phase works in guided and fast modes, not `auto=true`, but it would ship the new auto and intake wording anyway. For example, `agent-delegation.md:27-29` already mentions `auto=true`. dvt-phase would also need its own version bump, which neither document mentions.
- **How to reproduce:** `sed -n 74,85p devtools/build_plugins.py`. I read this; I didn't run a build.
- **Fix:** Either say the shared references affect dvt-phase, and check and bump it, or put the intake wording only in files that dvt-milestone alone ships.

**F2 (blocking): the coordinator still opens pull requests without being asked, and the plan doesn't list that line.**
- **Where:** plan:13-18, the table of sources and obligations.
- **What's wrong:** `skills/milestone/process-milestone/SKILL.md:133-135` tells the coordinator to "Submit/attach PRs for changes" whenever it runs. Opening a pull request means pushing and acting on GitHub. Nothing in the plan's sources or obligations covers that sentence.
- **Consequence:** Plan:22 says to "Skip unselected optional actions". Yet any project that doesn't have this repository's `AGENTS.md` rule ("push … only when the owner asks") would still push and open a PR under `auto=true`. That is exactly the external authority by default that the question asks about. This run avoids it only because plan:46 says so ("No remote branch, PR or tag"), and that holds for this milestone only, not for the product.
- **How to reproduce:** Read `process-milestone/SKILL.md:133`. In `.devtools/project.md`, "What needs the owner each time" lists merge, tag and posting, but not pushing or opening a PR.

**F3 (blocking): the plan never says where the intake decision is stored.**
- **Where:** plan:26 ("Use the existing milestone plan, spec and records") and spec:28 ("Keep … in existing milestone artifacts").
- **What's wrong:** No file or field is named. Each choice has a problem:
  - **The plan:** the reviewed plan has a fixed hash, so writing the intake there changes those bytes and invalidates the plan gate.
  - **A spec:** each phase has its own spec, so later phases can't find the intake there.
  - **A record:** records can't be edited after their commit, and none of the record types in `milestone-record-format.md` has a field for an intake.
- **Consequence:** The resume check "with and without recorded intake" (plan:50, spec:36) has nowhere fixed to look. A direct `process-phase` call on phase 2 could miss an intake taken at phase 1 and ask again, or miss a revocation and keep going. Those are the failures the plan itself names at plan:38 ("A new phase can silently lose an earlier choice").
- **Fix:** Name one home, one format and one rule for finding it, including revocation and a changed choice.

**F4 (blocking): "explicit current authorization" is never defined, so the default reviewer could count as permission to make a paid call.**
- **Where:** plan:22 ("Reuse explicit current authorization") and spec:32 ("Owner-authorized Claude reviews use the configured tool").
- **What's wrong:** Two pieces of existing text pull in opposite directions:
  - `.devtools/project.md` (Review instrument) sets the default reviewer to "the other tool", and `review-tool.md:74` sets `reviewer = "auto"`.
  - `review-tool.md:14` says "Using the helper is not consent to a review", and `process-milestone/SKILL.md:37` and :102 say "auto is not a tool selection".
- **Consequence:** An implementer could read the reviewer the project file names as "explicit current authorization". Then any project with a default instrument would run paid reviewer calls with no intake. That would grant external authority by default.
- **Fix:** Say which sources count, such as the owner's words in this request or a recorded intake for this milestone, and state that project defaults and settings do not.

**F5 (hardening): the planned checks list scenarios but not the expected result of each, so they can't fail.**
- **Where:** spec:34-36 and plan:50.
- **What's wrong:** The spec lists seven walkthroughs and plan:50 says "Compare expected prompts, actions and records". But neither document writes down which prompts, actions or records each scenario should produce. There's no verification-selection ledger with expected exits, as `process-phase/SKILL.md:146-150` and `spec-note-contract.md` require. No test in `tests/` checks the `auto=true` wording (`grep -rln "auto=true" tests` finds nothing).
- **Consequence:** A wording change that brings back a second prompt would still pass every check. That breaks the rule at `process-phase/SKILL.md:236-237` ("a declared branch that has no case which can fail it does not ship").

**F6 (hardening): what a failed gate does under `auto=true` is undefined.**
- **Where:** spec:24 ("zero further workflow approval prompts") against spec:28 ("Technical failures remain real failures").
- **What's wrong:** `milestone-record-format.md:18` requires a separate stop when "a selected gate … exited non-zero". The spec doesn't say whether that stop counts as a workflow approval prompt (which would break the goal) or becomes a recorded blocked state.
- **Consequence:** The failed-gate scenario (plan:50) has no correct outcome written down.

**F7 (hardening): the standing rules aren't each discharged by name.**
- **Where:** spec:20.
- **What's wrong:** `.devtools/project.md` (Standing design rules) says "A spec discharges each one by name". Spec:20 covers several rules in one paragraph and doesn't name:
  - which skill files change, for "both agents read the same file";
  - which pages of `docs/`, beyond the plan's mention of `docs/milestone.html`. For example, `docs/milestone.html:296` says "Four approvals per phase", which would become false;
  - which scripts might change;
  - which captures were checked.

**F8 (hardening): the authorization behind this run's delegation isn't cited.**
- **Where:** plan:11 ("The owner delegated the workflow rulings of this milestone") and plan:54.
- **What's wrong:** Neither line gives a date, quotation or path for the authorization. `process-milestone/SKILL.md:47` and `milestone-record-format.md:115` require "authorization source" on a delegated ruling.
- **Consequence:** The delegated plan ruling will have nothing to cite.

**F9 (style, no observable consequence): the stated reason for the wording change is only partly accurate.**
- **Where:** spec:20.
- **What's wrong:** It says step 2 "says to stop again despite delegated auto approval". `process-phase/SKILL.md:91-92` already limits the STOP rows to `auto=false`. The wording that still conflicts is the unconditional text at :158, :205 and :393-394. The spec should quote those lines, not imply the whole step is affected.

## 2. What I checked and found true

- Both hashes match the brief, and HEAD is `2ea1e2f`.
- The existing skills already have the pieces the plan builds on:
  - delegated approval with hash and authorization fields: `process-milestone:44-51`, `process-phase:80-89`;
  - delegation that lasts across phases and resumed turns: `process-milestone:50`, `process-phase:99`;
  - auto does not cover paid calls, publication or opt-in gates: `process-milestone:53-55`;
  - the reviewer check stops before anything launches if its conditions fail: `review-tool.md` "Preconditions first".
- The other prompts the plan targets do exist:
  - the coders version prompt: `process-milestone:8-14`, `process-phase:8-14`;
  - the fan-out go-ahead, which auto explicitly doesn't cover: `agent-delegation.md:25-31`;
  - the unconditional "Then stop again": `process-phase:205`.
- Plan:10 ("Keep optional external actions off when omitted") and plan:54 ("Retain a blocked state") don't grant anything by default.
- Using Claude as the reviewer in this repository is consistent: Codex is driving, and `.devtools/project.md` names the other tool.
- `.devtools/project.md` keeps the owner's say over merge, tag and posting under `auto=true`, and the plan doesn't change that.

## 3. What I couldn't check

- I didn't run `build_plugins.py`, the tests or the index gates, because this review was read-only and they write build output.
- I didn't install a plugin or check how Claude Code or Codex actually behave when given the skill text.
- I didn't read `spec-note-contract.md`, `standing-rules.md` or `start-milestone` in full.
- I didn't check whether Codex's `agents/openai.yaml` changes how `auto` is parsed.

VERDICT: CHANGES_REQUESTED
