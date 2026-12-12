The SHA-256 of the plan matches the brief (`dbc66427…0597`), so I reviewed the named bytes. I changed nothing.

## 1. Findings

**F1 (blocking) — the phase workflow's `process-phase` cannot be loaded by the model, and no phase owns changing that.**
- Where: plan line 33 (§2: "a numbered phase uses the selected workflow's `process-phase`"), line 19 (R1), line 91 (Gate D "numbered phase" case), against `skills/phase/process-phase/SKILL.md:5` (`disable-model-invocation: true`) and `:54` on `origin/main` ("Explicit invocation only; ad-hoc fixes do not start a roadmap phase").
- What is wrong: the plan routes ordinary prompts to a skill whose own contract forbids model invocation. No phase's deliverables include changing that frontmatter or sentence.
- Consequence: in a phase-workflow repository under Claude Code, "continue phase 2" cannot produce a model-initiated skill load. Gate D's phase-workflow traces in Claude Code (both delivery paths, since sync copies the same file) fail, or routing degrades to "tell the user to type `/process-phase`", which is what #117 set out to remove.
- Reproduce: `git grep -n "disable-model-invocation\|Explicit invocation only" origin/main -- skills plugins`. I did not run a live session; the effect of the flag is from Claude Code's documented behaviour.
- Required change: name the phase that owns this contract change and its release bump, or scope R1 for the phase workflow to something the flag permits.

**F2 (blocking) — the baseline is stale and moved during this review.**
- Where: plan line 9 ("origin/main at `ca13fca2`", "current checkout at `31449902`", "dvtm 0.1.67").
- What is wrong: `origin/main` was `9dcf832c` when I started and `476b7f00` when I finished. It is now 10 commits past `ca13fca2` and 185 past the checkout. `devtools/PLUGIN_VERSION` is 0.1.54 at HEAD and 0.1.86 on main, and `.codex/hooks.json` runs 0.1.85. The new commits change `phase_tool.py` (plan registration, wave adoption), which is the `phase.state` reader §3 line 46 depends on.
- Consequence: `coders.capture` (line 47) does not exist in this checkout's component index, so the plan's dependency table cannot be checked from the tree the brief pins. A spec written from this checkout would cite readers that have since changed.
- Reproduce: `git rev-parse --short origin/main; git rev-list --count HEAD..origin/main; grep -c coders.capture .devtools/components/COMPONENTS.md`.
- Required change: re-inspect §3 at current main and restate the baseline before the plan gate, not "before the first phase".

**F3 (blocking) — R6 depends on a capability nobody has shown exists, with no decision rule if it does not.**
- Where: line 24 (R6), line 47, line 89 ("Establish how the harness proves skill loading or mark replay blocked"), line 91.
- What is wrong: "mark replay blocked" leaves Gate D unable to exit 0, and line 7 makes Gate D a completion condition. The feasibility question is settled only in phase 2, after phase 1 has shipped.
- Evidence, read from the hook docs the plan links (through a fetch that covered only part of each page):
  - Claude Code: `PreToolUse` on the `Skill` tool fires only when the model calls it; a typed `/skill` bypasses it and shows up under `UserPromptExpansion`.
  - Codex: no skill-load event or documented trace turned up in the sections read.
- Consequence: the milestone can reach phase 4 with phases 1–3 delivered and no way to close in Codex.
- Required change: a short observability check in both harnesses before the plan gate or as the first item of phase 1, plus a stated owner decision for the "not observable in Codex" outcome.

**F4 (blocking) — hook-entry install, upgrade and idempotence have no gate before phase 4.**
- Where: line 57 (phase 2 delivers "install and upgrade reconciliation of hook entries"), line 89 (Gate B), line 88 (Gate A); phase-1 spec line 66 keeps hook configuration out of its mutation set.
- What is wrong: Gate B tests event execution, isolation and coexistence. It has no case for reapply adding no duplicate entry, a malformed or hand-edited settings file, or an upgrade replacing a stale path. #117's acceptance asks for exactly "no duplicate instructions or hooks".
- Consequence: the riskiest adopter-file mutation is first checked in the live rehearsal. This repository already shows the failure: `.codex/hooks.json` hard-codes `plugins/cache/dvt/dvtm/0.1.85/…`, and the uncommitted `.claude/settings.json` diff shows a tool reordering keys.
- Required change: extend Gate B with Gate A's preview, reapply and conflict cases for hook files, including a version-pinned-path fixture.

**F5 (hardening) — one `delivery` value cannot describe a documented configuration.**
- Where: lines 31 and 88 ("four workflow × delivery combinations"); phase-1 spec lines 51–61.
- What is wrong: README on main (lines 239–241) recommends sync when the project "wants Codex to take the skills for that project only". That is plugin delivery in Claude Code and sync in Codex in one repository.
- Consequence: setup either refuses a documented adopter as a conflict or resolves the wrong skill location in one harness. The four-cell matrix never exercises it.
- Required change: make delivery per harness, or state the mixed case as unsupported with a diagnostic and a test.

**F6 (hardening) — Gates B, C and D have no command and no pass rule for non-deterministic runs.**
- Where: lines 7, 89–91, 93.
- What is wrong: the project defines a gate as a command and its exit code. Only Gate A has a proposed command. Gate D grades live model sessions but fixes no run count per case and no rule for a case that passes on one run and fails on another.
- Consequence: "Gates A–D exit 0" is not falsifiable for D as written; one lucky run per case would satisfy it.
- Required change: state in the plan that D is a grader command over retained traces, with runs per case and the pass threshold frozen with the corpus.

**F7 (hardening) — the hook's failure direction is never stated, and "narrow write refusal" covers less than it reads.**
- Where: lines 37, 58, 74, 90 ("the declared disabled-hook behavior").
- What is wrong: per the linked docs, both harnesses let the tool call proceed when a `PreToolUse` hook errors or times out (Claude Code needs `onFailure: "block"` to do otherwise). Codex skips an untrusted or changed hook until re-trusted, and nothing I read exposes trust state to a script.
- Consequence: after any upgrade that changes the hook definition, the Codex guard is silently off until the user re-trusts it, and doctor cannot report that. The plan's wording on limits (lines 73–74) is honest, but Gate C has no case for it.
- Required change: add "hook definition changed, not re-trusted" and "hook errors" as Gate C cases with the expected (allowing) outcome published.

**F8 (completeness) — two #117 items have no row.**
- Where: lines 20 and 50.
- What is wrong: #117 asks to diagnose "obsolete plugin names" and to document "required PR check configuration". Neither appears in R2 or §5. Also, `phase_tool.py setup` on main already writes `AGENTS.md` (lines 766–768) and checks for a pointer in it (3602–3604). §3 does not list it as an existing home.
- Consequence: a second writer of the same file with no stated ownership rule between them.

**F9 (style)** — lines 3 and 82 say no reviewer has been launched; `notes/reviews/` holds `plan-r1`, `plan-r1-retry` and this round. I did not read the other two.

## 2. Checked and found true

- The plan has sections 0–10, and R1–R7 each name a phase and gate (line 17–25).
- #117's text matches the plan's paraphrase of proposed behaviours 1–4 (read with `gh issue view 117`).
- On `origin/main` every component named in §3 exists: `sync.copies`, `commits.install`, `commits.check`, `plugins.build`, `plugins.release`, `phase.state`, `coders.capture`, `review.rounds`, `coders.attribution`.
- Both linked plans exist, as do the two sync examples and the seven standing design rules.
- The Codex install is user-wide (README on main), so the repository opt-in in §2 is necessary.
- Both harnesses document `UserPromptSubmit` context injection, and both accept plugin-shipped hooks, per the linked pages.
- The commit-range check exists as a gate in `.devtools/project.md`, so Gate C's independent demonstration has a command to run.
- `ca13fca2` and `31449902` are real commits; the checkout is an ancestor of main.

## 3. Could not check

- Whether Codex honours `disable-model-invocation`, or namespaces two plugins' `process-phase`: no Codex session run, and not in the doc sections read.
- Codex's "Tool coverage" section word for word: the fetch returned only a summary of it, and about half of the Claude Code page was not read.
- Any live behaviour of either harness: no sessions were run, and nothing of this milestone is implemented.
- Whether the milestone workflow's spec-approval mark is machine-readable enough for phase 3: I read only that it is "recorded in the spec with a mark" and found no JSON state for it in `skills/milestone`.

VERDICT: CHANGES_REQUESTED
