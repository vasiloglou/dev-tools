# Plan review plan-r2: the amended reachability-evidence plan and phase-1 spec

Both files match the SHA-256 values in the brief at `c4776d7`. I changed nothing in the repository. The only things I wrote were a scratch note outside the repository and the uv package cache, which filled when I ran the released CLI with the pinned GND (`391db8de`, the same pin `gates.yml:37` uses).

**Plan-gate recommendation: changes requested, but the changes are small.** The four rulings are carried into §2 faithfully and the spec follows them. Three gaps remain where the gate's result for common real cases is either undefined or cannot be reached (F1–F3). Each needs a sentence or two in the plan. F4–F6 can be settled at the phase specs.

## 1. Findings

### Decisions the plan still has to make

**F1. The owner-ruling fallback depends on an "owner-controlled approval channel" that this repository does not have.** Blocking.
- **Where:** plan `:33` ("needs an owner ruling … through an owner-controlled approval channel. An author-supplied approval string cannot pass"), plan `:69` ("a forged owner ruling").
- **What is wrong:** The plan never names the channel, and the observed workflow leaves no channel an agent cannot write to.
  - The last five merged PRs (#71–#78) were all opened by the owner's own account (`vasiloglou`) and merged with `reviewDecision: REVIEW_REQUIRED`. Checked with `gh pr list --state merged`.
  - GitHub does not let an author approve their own PR, so a PR approval cannot serve as the channel.
  - Assistants commit and use `gh` under the owner's identity (git user here is the owner). So a record, a commit or a PR comment cannot tell the owner from an author.
- **Consequence:** Either the "source inspection plus owner ruling" route can never pass, or the verifier accepts an author-written string, which plan `:33` forbids. The route matters: round one found that every real subject was a method or nested function, which can only be settled by a fallback.
- **The §9 test:** The "forged ruling" control has no genuine counterpart that could pass, so it does not measure anything.
- **Needed:** Name the channel (for example a GPG-signed tag or file under a key only the owner holds, or a separate approving account). Otherwise drop owner rulings as a way to discharge evidence and leave only reproducible behavioral evidence.

**F2. If a PR moves or deletes a configured root, the gate fails with an infrastructure error that nobody can waive.** Blocking.
- **Where:** plan `:25` (base entry points and policy "throughout"), `:29` (scope changes apply only after merge), `:33` (roots must run a control; an infrastructure failure is a gate error; owner judgment "cannot waive missing infrastructure"), `:55` ("verify under base policy").
- **Reproduced with the released CLI:**
  - `reach reverse --script devtools/build_plugins.py --target devtools.build_plugins:build_plugin` returned `complete` and exited 0.
  - The same query with a root that does not exist in the tree (`--script devtools/build_plugins_moved.py`) returned `{"status":"incomplete","reason":"'devtools/build_plugins_moved.py'"}` and exited 2.
- **Consequence:** Take a PR that renames or removes an entry-point script named in base policy and has any head-side subject (or runs a head-side control). The head query fails as infrastructure.
  - The PR cannot fix this by updating roots, because it is verified under the base policy.
  - The owner cannot waive it.
  - The policy cannot change until after the merge.
  
  No remedy inside the PR satisfies plan `:69`'s "each refusal must identify the subject and remedy".
- **Needed:** A rule for how base roots resolve at head: for example, follow an exact rename, use head roots only when base roots are missing and the owner rules on it, or treat a missing base root as its own reviewable policy change.

**F3. The plan does not say whether an "unproved" result with only general gaps is enough evidence, and on dev-tools every unproved result is one.** Blocking because the outcome cannot be measured.
- **Where:** plan `:33` ("Apply the same disposition rule when gaps or incomplete inference prevent answering the question") against spec `:47` A1 ("reachable and unproved investigations can both satisfy evidence").
- **Reproduced:**
  - `--target devtools.release_plugins:main` from the `build_plugins.py` root returned `complete`, exit 0, with 0 results and `unproved: [("only general gaps", 226)]`.
  - A `:<module>` target gave the same result.
  - The pilot's own `dev.json` records 226 gaps for this root.
- **Consequence:** Under the plan's reading, every unproved subject needs behavioral evidence or an owner ruling (and the owner ruling is blocked by F1). Under the spec's reading, an unproved result with 226 gaps passes on its own. Phase 2 could build either and both would claim to follow the plan.
- **Needed:** State which unproved reasons (`no modeled path`, `only general gaps`, `target-linked gap`) count as evidence on their own and which need a fallback. Either answer keeps dead-code findings advisory.

### Details for the phase specs (not plan blockers)

**F4. Receipt reuse is tied to a snapshot digest of the whole tree, so earlier evidence goes stale at every later phase.** Hardening.
- **Where:** plan `:27` (reuse requires the same "analyzed source snapshot"), `:33` (a ruling is tied to the "snapshot").
- **Shipped behavior:** `python_reach.py:34-49` digests every `*.py` under the source directories. The default is `['.']`, as in the pilot's commands. That covers `tests/`, `plugins/` and `.planning/`, and on a working tree it also covers untracked files (`rglob`).
- **Consequence:** Any later commit that touches a `.py` file makes every earlier receipt stale. Each phase's cumulative gate raises earlier subjects again, and any owner ruling has to be re-issued at each phase and again at the PR.
- **Needed:** Either bind receipts to something narrower (spans plus the files a witness uses), or say in the plan that every receipt is recomputed at each gate, so nobody expects reuse.

**F5. "At identical cumulative endpoints the two gates must agree" is not true when a phase removes code that existed only within the milestone.** Completeness.
- **Where:** plan `:27`, `:67`.
- **Consequence:** Plan `:69` has phase 1 add a function and phase 2 delete it. The phase gate requires evidence for that removal and the PR gate, by design, does not. A phase-3 black-box test written to "agree" literally would fail.
- **Needed:** Say "agree on cumulative obligations" and add this case to the agreement test as an expected difference.

**F6. R4 covers only removals inside functions that survive.** Completeness. Found by reading; the classifier does not exist yet.
- **Where:** plan `:35`, spec `:37-38`.
- **Consequence:** Removing code at module level or inside a class body creates no obligation unless someone declares it. One example is deleting `if __name__ == "__main__": sys.exit(main())`, which turns a script into a no-op. Another is a top-level registration call.
- **Needed:** The owner either accepts this at the phase-1 spec gate or treats module and class scope as surviving units for arms and removed lines.

**Spec-gate trade-off (no defect):** spec `:36` matches renames only when the content is identical. A rename with a one-line edit therefore produces a `deleted_module` row plus a `deleted_definition` row for every definition in the file. This is conservative and deterministic, but the phase-1 tests should record the expected count.

## 2. What I checked and found true

- **R1:** Both gates use the cumulative merge base. Merge bases that are missing or ambiguous are refused, and a merge base that changes forces recomputation. The phase-local comparison produces only deletion rows (spec `:33`). PR verification works without a milestone. CI already checks out with `fetch-depth: 0` and has `base.sha` available, so the merge base can be computed (`gates.yml:24-28,45-47`).
- **R2:** The include list `devtools/` and `skills/` holds 17 tracked `.py` files. It leaves out `plugins/` (20 files), `.planning/` (23), `tests/` and the directories with no Python. Exclusions take precedence, and moving code out of scope triggers a check.
- **Analysis scope is kept separate from obligation scope:** plan `:29` handles this, and it needs to, because the analyzer has no way to exclude files.
- **R3:** A readiness control is required, and exit 2 alone never grants a fallback. Both are justified by the shipped behavior: an unknown target, a missing root and missing GND all return `incomplete` with exit 2 (`components_index.py:2787-2800`; probes B and E). Method targets are still rejected (probe E: `unknown target: …Extraction.statement`), so the fallback is needed.
- **R4:** Arm removal at any size, the 30-line aggregate, and any removed definition or module all trigger without a declaration. Declared smaller removals also trigger. The spec lists the arm families, the pairing rule and a negative control.
- **Advisory boundary:** dead-code findings remain advisory. Nothing turns a candidate label into a block. The gate judges evidence, the owner decides on keeping or deleting code, and `candidates` output carries `advisory: True` (`python_reach.py:1078`). The pilot record D4 and its residuals exist as cited (`006-close.md:11-15`).
- **Threshold and rollout:** the threshold must be a positive integer, the 30 is inclusive, and 29/30/31 plus an override of 10 are tested. Precedence of the base policy and the trial on the enabling PR resolve round one's F7.

## 3. What I could not check

- Phase 2's evidence format, how behavioral evidence is re-run, and phase 3's wiring are not specified yet, and no classifier exists to run. F5 and F6 come from the written contract.
- I did not check branch protection settings beyond the review state of merged PRs.
- I measured gap counts only for the dev-tools `build_plugins.py` root, not for other roots or projects.

VERDICT: CHANGES_REQUESTED
