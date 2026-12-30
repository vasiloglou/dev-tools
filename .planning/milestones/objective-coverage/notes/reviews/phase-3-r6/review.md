All 298 SHA-256 values in the brief match. I executed none of the reviewed code on any host: the statements below come from reading, read-only `git` comparisons and two small analysis scripts of my own.

No findings.

## What I checked and found true

**The merge (7a06a7bd) keeps both sides.**
- **Change sets.** The merge alters no file relative to this branch that upstream did not change, and none relative to upstream that this branch did not change. Seven files differ from both parents, all generated or version files: the two plugin manifests, `PLUGIN_VERSION`, `documents.json` and three component index files.
- **`skills/commit-checks`.** It is byte-identical to upstream at 25e15a31. This branch's `reach_changes.py`, `reach_gate.py`, their two tests and `docs/adopt.html` were already byte-identical to the PR 337 merge (0aeac973), so taking upstream lost nothing. Both plugin copies of the four reach files match the source.
- **`milestone_state.py`, `tests/test_tools.py`, `docs/milestone.html`.** The merge kept this branch's bytes. Every line upstream added since the merge base is present. `unchanged_since`, `test_completion_after_upstream_approval_merge` and the guide paragraph are identical to upstream's.
- **Witness and evidence rules.** `objective_witness.py`, `phase-prerequisite-rules.json`, `rules_check.py`, `phase_tool.py`, `phase_verification.py` and their tests are unchanged by the merge. `phase_reach_evidence` in `phase_tool.py` is identical to upstream's, so the phase consumer of the new gate is the one upstream ships.
- **Component index.** The `reread` notes concatenate both sides, `skills.md` lists upstream's three new reach functions and `unchanged_since`, and `verification.json` keeps all 33 components.
- **Version and copies.** The version is 0.3.27, above upstream's 0.3.26. The `documents.json` hash for `reach_evidence.orm.json` equals the file, and the `phase_tool.sha256` pin equals `phase_tool.py`.

**The approval check (40cb958a, `review_tool.py:4126-4135`).**
- **Exact released form.** `objective_question` at `plugins-v0.3.21`, `plugins-v0.3.24` and main at 0.3.26 is the current function with `include_outcomes=False`, token for token, including the `Declaration SHA-256` line. Only those three versions were compared.
- **A changed declaration is refused.**
  - Line 4128 runs first and compares the full rendering, digest and outcomes included, at the ruled revision and at the reviewed head.
  - The released suffix is rendered from the current draft, so its digest line also catches a change.
  - The working-tree check for roadmap plans at line 4135 is untouched.
- **No wider than the releases.** The new branch accepts what the released live check accepted, on top of the stricter equality test. The legacy unquoted form is still refused live.
- **New briefs carry the outcomes.** `review_tool.py:612` is unchanged, and `launch` calls `brief()` without `historical`, which requires the full suffix. The new test asserts the outcomes line is present in the brief the tool wrote, in both workflows.
- **Callers.** `milestone_state.py:1126` passes live only at the head ruling and `:935` replays historically. `phase_tool.py:9265` is always live. Neither parses the question itself. All six copies of `review_tool.py` share one hash.
- **The real case.** This milestone's `plan-r2` brief has no outcomes line and carries the digest of the declaration at its head. That declaration has outcomes and is unchanged at HEAD. This is the input the old check refused.
- **Test.** `test_released_plan_brief` covers both packages and both workflows: released accepted, altered refused in history, legacy refused with the message only the live branch emits, which shows the live branch is reached.

**Matchers tried, by hand.** All are `latest["question"].endswith(released)`:
- A declaration with no `outcomes` key: both renderings are equal, so behaviour is unchanged.
- Two declarations, one with outcomes: every outcomes line is dropped and the suffix still matches.
- A clause key `Outcomes` with a multi-line excerpt: it renders as a clause line in both forms and matches.
- An excerpt ending in a space: only the user's question is stripped at line 598, so the suffix survives.
- An excerpt with U+2028: it is not printable, so it is JSON-quoted in both forms.
- A legacy brief whose raw multi-line excerpt embeds a fake released suffix: it would need a line containing its own SHA-256.

**Not raised.**
- **Dropped evidence rows.** `.devtools/reach-evidence.json` is upstream's bytes, so the 234 rows this branch added are gone. All were removal rows with a packaging-only replay. Their IDs hash the verifier files and both snapshots, so they are stale after the merge. By my reading of the merged verifier (`reach_evidence.py:485-489`) and upstream's guide text, such removals need no row unless the analyzer proves them reachable from `devtools/build_plugins.py`, which imports none of the changed modules. My own count against main found no existing function with 30 or more added code lines (the largest is 22), so no growth row is owed.
- **Ruling record.** `phase-3-ruling.md` does not yet mention this merge. Four upstream files are outside the 67 approved paths: `.claude/settings.json`, `reach_evidence.py`, `reach_evidence.orm.json` and `tests/test_reach_evidence.py`. The receipt's paths feed only the branch scan (`milestone_state.py:1624-1629`), so no gate refuses. It is a matter for the phase record.
- **Style.** No test pairs a released-form brief with outcomes edited afterwards. Two checks refuse it by construction.

## What I could not check, and why

- **Any execution.** The brief forbids it, so the new test, the focused selector, `build_plugins.py --check` and the reach gate were not run. The committed `evidence/phase-3/verification.json` predates both commits.
- **The reach gate's verdict at this head.** The statement about dropped rows rests on reading plus my approximate growth count. I did not read `reach_evidence.orm.json`, so the claim that unsupplied removals are judged satisfied rests on upstream's guide text rather than the rule itself.
- **Releases 0.3.22, 0.3.23 and 0.3.25.** Those tags are not in this clone. A difference there would refuse, not approve.
- **Hosted checks.** I observed no PR checks.
- **Parts read lightly.** Upstream's PR 338 and 339 logic was reviewed upstream. I read it only as far as the merge and the evidence rows required.

VERDICT: APPROVE
