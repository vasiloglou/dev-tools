# Findings ledger: close-r1

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Plan §9 amended in the working tree with no recorded ruling | yes (git diff) | completeness | fixed | close commit | Amendment keeps the prior wording, cites auto-intake.md and 004-phase-3.md; it falls under the close ruling, which cites the amended plan's SHA-256. |
| F2 | The shipped quoted directive never ran live | yes, live: evidence/close/denied-declarations.tsv | blocking | fixed | close F2 commit | Live check at close: Claude Code refused the directive's command quoted or unquoted under a matching allow rule (a command starting with a shell expansion is not admitted by a prefix rule); phase 3's routed turns came from the model's fallback to plain python3. Owner chose to fix before close: the directive names .devtools/bin/dvt-python when the synced launcher is a regular executable file, else the quoted form. test_close_f2_directive_prefers_synced_launcher red on 4ebaa98b (2 failed), green after; live: 3 Claude turns all routed with the allow rule Bash(.devtools/bin/dvt-python .devtools/workflow-routing/prompt.py:*) (evidence/close/report-launcher.txt). Plugin delivery without the launcher keeps the quoted form: residual. |
| F3 | Codex live evidence does not show routing working | yes (read, 004 and evidence/phase-3) | completeness | deferred | -- | Residual in the close record: default workspace-write sandbox gives unrouted; explicit-request and read-only turns never passed in Codex. Owner: maintainer. Target: open question codex-declare-approval. |
| F4 | C1 (installed-plugin slots) has no check | yes (grep of 004) | completeness | deferred | -- | Named in the close record: the rehearsal used sync delivery only. Owner: maintainer. Target: next routing milestone. |
| F5 | Codex skills.read reports mismatch, not unobservable | yes (in-memory and test) | hardening | fixed | close commit | test_close_r1_f5_codex_other_tool_unobservable red on 8da45d41, green after; test_p2_r1_f6 updated. |
| F6 | A missed receipt after a session's first turn is invisible and rewrites the previous verdict | yes (reviewer's in-memory run, read) | hardening | deferred | -- | Residual in the close record. Owner: maintainer. Target: follow-up issue. |
| F7 | A Claude read-only turn that reads with Bash reports mismatch | yes (reviewer's in-memory run, read) | hardening | deferred | -- | Residual; live run 2 turn 4 shows read-only with Bash allowed only for the declaration. Owner: maintainer. Target: follow-up issue (class read-only shell commands). |
| F8 | Verdicts undocumented; link check and check.py --range not run; bare python3 in the report example | yes (grep; python3 3.9 run) | completeness | fixed | close commit | docs/adopt.html verdict table and "${DVT_PYTHON:-python3}" report command; link check and check.py --range in the close record. |
| F9 | Live evidence is the record's paraphrase only | yes (evidence/ held phase 1 only) | completeness | fixed | close commit | evidence/phase-3/ holds the three journals and their reports; transcripts not kept (local paths). |
| F10 | Continuation breaks after one short reply; holds indefinitely on claims | yes (in-memory) | blocking | fixed (first half); deferred (second half) | close commit | test_close_r1_f10_follow_up_keeps_active_skill_across_no_skill_turns red on 8da45d41, green after. Second half (continue: claims alone keep routed) is a residual. Docs no longer claim the directive names read-only and none. |
| F11 | phase-1-r2 ledger shows six open rows | yes (read) | completeness | fixed | close commit | Ledger now carries the round 2 dispositions. |
| F12 | One unparsable journal line stops tokens silently | yes (read only) | hardening | deferred | -- | Residual. Owner: maintainer. Target: follow-up issue. |
