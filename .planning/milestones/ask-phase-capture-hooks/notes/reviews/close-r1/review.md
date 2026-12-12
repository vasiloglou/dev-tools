All nine SHA-256 values in the brief match the files on disk, and `HEAD` is `544e31a93998`, so I read the bytes the brief names.

The committed evidence supports the five exit predicates to the extent the close evidence claims them, and I found no blocker to a local delegated close of the 0.1.82 candidate. Native firing, CI and publication are represented accurately. Four findings follow, none blocking; F1 and F2 are corrections to carry into the close record.

I kept this read-only: no network, no Git writes, no tests (they write temp files and temp Git objects), and no private settings, journal or traces opened. `git status --short` listed the same two untracked entries before and after.

## 1. Findings

### F1. The question sweep omits one recorded open question and the round inventory

- **Where:** `notes/close-evidence.md:15-23`, against `001-plan.md:44` and `notes/reviews/plan-r3/FINDINGS.md:18-25`.
- **What is wrong:**
  - `001-plan.md:44` raises "Phase 1 owes the scenario and verification refinements in the round-three findings ledger." No sweep row dispositions it.
  - The plan-r3 ledger still shows all eight rows as `deferred`, and nothing in the close evidence closes them.
  - Row F5 of that ledger (`:22`) says "The close rechecks the round inventory." The close evidence has no round inventory.
- **Consequence:** the record format makes the sweep required and says a question in no sweep row was missed (`skills/milestone/process-phase/references/milestone-record-format.md:193-197`). A close record built from this table would carry that omission.
- **In substance the items are discharged**, by reading:
  - F1: scenario inputs H and I, and spec V10.
  - F2: spec `:59` and V7, and the coders text on literal paths.
  - F3: the separate inputs file; round one replayed A to I before the outcomes ledger existed.
  - F4: spec V9, with 130 passed in the record.
  - F5: `notes/unrun-briefs/`.
  - F6: spec `:94` and sweep row 6.
  - F7: Skip setup in the product text.
  - F8: the spec's selection table.
- **Reproduce:** `grep -n "round-three" 001-plan.md` under the milestone folder, then read the sweep rows.
- **Suggested handling:** add one row closing it with those citations, and state the inventory: plan-r1 unrun and kept outside; plan-r2, plan-r3, phase-1-r1, phase-1-r2 and close-r1 run.

### F2. "Resolved" for the worktree-specific source rests on evidence that is not in history

- **Where:** `notes/close-evidence.md:8` and `:18`, against `notes/evidence/capture-checks.json:1-23`.
- **What is wrong:** the rows say three observed turns ran "in the same linked worktree" and mark the question Resolved. The committed file holds only exits, status, observation counts and the driver name. It has no worktree, phase, session, run or arm field.
- **Consequence:** a reader takes the worktree binding as checkable from committed bytes. It is the coordinator's attestation over a private journal. The record format asks such evidence to say it is weaker and checkable only by whoever holds the bytes (`milestone-record-format.md:118`). `close-evidence.md:25` says the journal is private but row `:18` does not qualify its claim.
- **Reproduce:** read `capture-checks.json`; `grep -c worktree` on it prints 0.
- **Suggested handling:** word the row as resolved by attested private evidence, as `002-phase-1.md:104` already does for the driver.

### F3. History cannot show that the spec gate preceded the code

- **Where:** `notes/phase-1-ruling.md` (first committed in `b84a1f9`) and `notes/phase-1-spec.md` (approved bytes first committed in `544e31a`).
- **What is wrong:**
  - The product commit `6b649f1` still carries the round-three spec (`c7804221…`), not the approved one (`0c0894e6…`).
  - The ruling enters history after the product commit.
  - The ruling's digest differs between the round-one brief, the round-two brief and the record. It was untracked in both rounds, so its earlier bytes are not kept.
- **Consequence:** nobody can check from Git that the delegated spec approval came before the edits, or what the ruling said when it was made. The only supporting fact is that round one's `brief.json` names the approved spec digest, so those bytes existed unchanged before the first phase review.
- **Reproduce:** `git show 6b649f1:<milestone>/notes/phase-1-spec.md | shasum -a 256`, and `git log --oneline -- <milestone>/notes/phase-1-ruling.md`.
- **Suggested handling:** state this as a boundary in the close record.

### F4. "The original phase anchor is retained" holds only in this checkout

- **Where:** `notes/close-evidence.md:20` and `002-phase-1.md:95`.
- **What is wrong:** `0fd67a3` is not an ancestor of `HEAD`. Only the local `refs/devtools/retained/ask-phase-capture-hooks-plan` and `refs/stash` hold it. Committed files that still name it are `reach-start.json`, `evidence/reachability.json`, `phase-1-spec.md:7` and `:110`, `phase-1-ruling.md:3`, `auto-intake.md:31` and both receipts.
- **Consequence:** on another clone the recorded phase reach gate cannot be re-run from the committed state file, because `plugins/dvtm/skills/commit-checks/scripts/reach_gate.py:189` resolves the start commit. I read this and did not run it. The ruling (`:15`) does map `0fd67a3` to `4227dac`, and I confirmed the milestone folder is byte-identical in both.
- **Reproduce:** `git merge-base --is-ancestor 0fd67a3 HEAD` exits 1; `git for-each-ref --contains 0fd67a3` lists the two local refs.
- **Suggested handling:** say "retained in the originating checkout" in the close record.

## 2. What I checked and found true

- **Commit claims in `close-evidence.md:3`:**
  - `544e31a` adds `002-phase-1.md`.
  - `6b649f1` is the only commit touching product files, and its `devtools/PLUGIN_VERSION` is `0.1.82`.
  - `2e40466` is the local `origin/main`, the merge base, and carries `0.1.81`.
  - The plan at `4227dac` hashes to `d9b7b331…`, the digest in `plan-r3/brief.json` and `001-plan.md`.
- **Record digests:** all 15 evidence digests in `002-phase-1.md` and all three in `001-plan.md` match current bytes. Every cited file is committed.
- **Round two read the committed candidate:** all 15 product files changed since `2e40466` are in the round-two brief with digests equal to current bytes. Only planning files changed after it.
- **Reachability evidence:** `evidence/reachability.json` names head tree `f3b6d6e`, which is the tree of `6b649f1`, with merge base and target `2e40466` and zero obligations.
- **`b84a1f9` repairs:**
  - `plan-r2/FINDINGS.md` now names `4227dac` on all ten rows.
  - The ruling records the comparison base `2e40466`.
  - The commit does not touch the spec.
- **Ledgers:** `review_tool.py status` over the milestone's rounds reports no ledger problem in plan-r2, plan-r3, phase-1-r1 or phase-1-r2. It exited 1 only because this round is still running.
- **Generated parity:** `python3.12 -B devtools/build_plugins.py --check` exited 0. The dvtm and dvtp coders copies differ only in the plugin name.
- **Predicates 1 to 3 in the product text:**
  - Consent before settings changes or a controller launch, including in auto mode: `skills/milestone/process-phase/SKILL.md:38-40`, `skills/milestone/process-milestone/SKILL.md:132-140`, `skills/coders/SKILL.md:69`.
  - Reuse on a fresh entry exit 0 with the completed check kept: `process-phase/SKILL.md:34` and `:42`.
  - Refusal and the recovery path for a completed turn with no usage: `:42-44`.
- **Predicates 4 and 5:** the close evidence claims them only at the level of text and documentation, and says native support still needs client verification. All three site pages state consent, reuse of matching approval and skipping setup.
- **Native firing:** `close-evidence.md:19`, `002-phase-1.md:96` and `:104`, and `phase-1-ruling.md:11` agree that neither client's native hook firing was observed and the App Server driver supplied the measured turns.
- **CI and publication:** `.github/workflows/gates.yml:15` triggers the full matrix on a numbered close record reaching `main`, as row 7 says. The most recent close record (`review-panel/007-close.md`) also closed locally on focused gates. No local `plugins-v0.1.82` tag exists, and no other local branch carries 0.1.82.
- **Site overlap:** the sibling `codex/enforce-token-tracking-close` branch rewrites the same list item in `docs/milestone.html`, so row 6 is accurate that an integrator must reconcile it.

## 3. What I could not check, and why

- **Tests on the 0.1.82 bytes** (16 capture tests, 130 coders and plugin tests): they write temp files and temp Git objects, which the brief excludes.
- **The GND gates** (`changed --base origin/main --strict`, `check.py --staged`) and the commit-range check a pull request will run: GND is not on PATH.
- **The capture runs themselves:** the journal is private. I cannot tie the 39, 8 and 9 observations to this phase. Round one finished at 18:53:28Z and the round-two brief was created at 18:55:38Z, so the rebase, the 0.1.82 regeneration and three text repairs fall in a 130-second window; I cannot confirm they ran under the two later measured turns.
- **Owner statements:** the setup authorization, the driver authorization and the trust confirmation are recorded from a chat I cannot see.
- **Remote state:** whether `origin/main` has moved or 0.1.82 is taken on the remote. No network.
- **Native hook firing and the local `.codex/` settings:** not opened.

VERDICT: APPROVE
