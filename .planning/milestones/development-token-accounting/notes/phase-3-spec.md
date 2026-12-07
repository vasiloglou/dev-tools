# Phase 3 specification — Capture new phase usage

**Status:** Delegated approval (auto=true) after the corpus gate. Phase 2 closed at 1610c63. The owner authorized at most two live interactive sessions and one automated review witness per harness.

## Obligations

| Source | Obligation | Gate |
|---|---|---|
| Plan C3 and §9 | One installed interactive path per harness, both automated reviewer paths, correct phase crossing in each interactive session | Named disposable installed-client witnesses or explicit unmet evidence |
| Plan §§0, 2, 5 and 6 | Bind project, worktree, milestone, phase, role and run at the beginning of work, retain provider usage evidence and keep failures visible | Journal, versioned adapters and usage report |
| Plan C3 | Mixed model and role, child sessions, interruption, resume, overlapping history, unrelated concurrent worktrees | Concurrent synthetic state and native retained fixtures |
| Plan §§3 and 5 | Opt-in only, local private journal, backward-compatible review output and digests | Existing review tests plus a capture-enabled synthetic launch for each backend |
| Phase 1 F9 | Retained counters did not demonstrate installed lifecycle capture | Claude Code and Codex hook route, stream-json / JSON review route |

## Named interactive routes

Codex CLI project hooks use the documented UserPromptSubmit and Stop events and carry session_id, cwd, transcript_path and turn_id. Interrupt supplies the interrupted turn ID. Scope an observation to the exact root turn plus its worktree. Count child usage only when native metadata corroborates its parent or a subgroup registration. Claude Code CLI uses installed project UserPromptSubmit and Stop hooks. It supplies session_id, cwd and transcript_path. Since the ordinary hook lacks a stable turn ID, establish an exclusive time window on that exact session. An overlapping or unfinished binding produces an explicit status. Reconfiguring an active phase applies to the next bound turn and leaves the earlier interval intact. Never read prompt or response content into the retained journal.

The operator arms a private journal for an exact Git worktree and named milestone/phase. State is an append-only journal with a private OS lock. A hook must establish cwd equals that worktree's repository root. A phase marker is accepted only for an armed worktree. Use pseudonymous session and identity keys consistent with Phase 2. Record failed, interrupted and incomplete work even when measurements are absent. A bounded native capture may consume the relevant transcript path only underneath the authorized trace root and only for the matching session/worktree. Ingest allowlisted observations as early as feasible. Remain transparent about unverified writer/schema versions and any unsupported usage path.

## Automated reviewer routes

The review helper retains the current default command, review text and run lifecycle when capture is disabled. When explicitly enabled for the named phase and private journal, launcher streams use Codex exec JSONL and Claude Code print-mode stream-json. Preserve review.md as the same human-readable artifact. Store only allowed usage counters, binding metadata and outcomes in the journal. Codex usage is keyed by completed turn and thread. Claude per-model result counters are a new-call summary, which must remain separate from native response observations. Opt-in rows track the measured model and the available evidence basis. Failed or stopped streams with no supported completed usage produce an unavailable run status. Failures in optional capture preserve the review's own result and record a measurement problem.

## Reconciliation

Prefer native response IDs over overlapping snapshots. A completed per-review summary and native historical rows for the exact same explicitly bound session must contribute once. Suppress the overlapping representation only when its boundaries can be shown. The aggregate report retains an overlap count and an unassigned bucket. Review metadata and private usage outputs have separate homes.

## Checks

1. Codable hook payloads cross phases inside one session. Phase reconfiguration does not alter the open Codex or Claude turn. Test exact root-turn attribution, exclusive Claude session windows and unknown phases.
2. Arm two real synthetic Git worktrees at once. Separate their journals and run identities, reject neighboring and nested checkout cwd values, preserve independent windows, and exercise retry under concurrency.
3. Fixture runs cover interrupted, failed and resumed sessions, duplicate callbacks, unmeasured usage, mixed declared/observed models, and child linkage.
4. Fake provider executables exercise the installed review command in both opt-in and legacy modes. Check text output and its digest, counting once, partial terminal and failed outcomes.
5. Verify real synthetic prompts in disposable installed clients only under the owner's explicit witness authorization. Scope limits remain recorded for any path lacking a suitable retained/live witness.

## Standing design rules and implementation constraints

Use one private journal component and reuse the Phase 2 normalization path and the existing review helper rather than parallel review machinery. Pin component receipts before adding code. Version the new local format, keep previous snapshots and existing review records readable, and run focused native adapters and both existing review suites. Document exact project opt-in and how to disable the hooks. Regenerate the component index and both plugin copies through the repository release commands.

## Pinned implementation contract

Component receipt c1217b23ecf54c3bb65932abae2cb816 adapts coders.usage. Receipt 877a405ac515428bb9c3a8c4cf560142 adapts review.rounds. Add skills/coders/scripts/usage_capture.py. Its arm --journal FILE --repo DIR --milestone NAME --phase phase-N [--role ROLE] command selects an exact Git worktree and phase. Its hook --journal FILE --harness codex|claude [--trace-root DIR] command consumes one provider input object on stdin. The review helper gains optional --usage-journal FILE. usage_accounting import gains optional --journal FILE for merging captured and historical observations, preserving historical output when omitted.

Journal schema 1 contains worktrees and runs. Safe run fields include id, exact worktree hash, phase, milestone, role, tool, pseudonymous session and turn, start and end, status, and normalized observations. An open turn keeps the configuration captured at its own start. Review roles are explicit. A journal update is serialized with a private lock and atomic replace. Match native Codex observations to an exact root turn and native Claude observations to the exclusive session interval. Filter hook-supplied trace paths to the authorized root. Meaningful failures are statuses, not zero counters.

Run python3.12 -m unittest discover -s tests -p test_usage_capture.py -v for the executable corpus, along with tests/test_review_tool.py, tests/test_usage_accounting.py and the focused plugin tests through pytest. The configured full matrix stays at close. A captured review stores the same text shape in review.md and preserves the existing default path and reader. Any separate live failure or missing session capability remains a Phase 3 acceptance item.

## Decisions and standing rules

Reuse the Phase 2 provider and local-evidence rules. A model label requires provenance and an unavailable phase remains explicit. Review stream usage from a run with an exact verified session start may suppress overlapping historical rows for that session; a missing summary does not. Each new script has focused tests. Build and bump the shared plugin sources, update the coders site page and keep examples tied to executed fixtures. The code stays general, and both plugins ship the same collector and review helper bytes. The independent Claude Code diff review uses one round and at most one authorized follow-up. The separately authorized live trials use synthetic prompts and fixtures only.

## Installed witness amendment

The native terminal launches never reached a model turn because startup and directory trust blocked the prepared fixtures. The installed native routes that exercised the gate are the Codex App Server stdio protocol and Claude Code's bidirectional stream protocol. Each controller sends the installed lifecycle evidence to the same public capture command. Each exercised two phases in one authenticated synthetic session and recorded both measurements. The retained controller and allowlisted result record those routes. The automated reviewer witnesses used the installed generated helper, with one synthetic launch per provider. Terminal-specific lifecycle hooks remain available as an opt-in interface whose local TUI setup was not verified. Failure, interruption, resume, child role and simultaneous worktree boundaries run in the synthetic acceptance corpus.

The later authorized invocation for each streaming client resumed the same recorded synthetic session and captured a turn under phase 3. The synthetic suite covers the interrupted and failed active-run paths. A further opt-in regression established that an unarmed hook creates no private state.

The initial review found false child attribution, vacated worktree scope, missing failure reasons and optional-capture setup behavior. The delegated repairs require independent child path or turn evidence, bind a private Git project digest, preserve old active-worktree journal compatibility, emit safe reason labels, and retain the default reviewer behavior when capture setup cannot start. Claude overlapping starts without a stable timer event identity are superseded and marked ambiguous. Eight focused cases exercise these routes and the original live witnesses remain within their separate budget.

The follow-up fixes reconcile verified failed-review summaries with only the matching historical interval, refuse a parent-as-child event, and retain late or unmatched lifecycle reasons. The review-stream parser now identifies its actual stream contract instead of assigning a transcript writer version. The added counterexamples failed before repair and exited 0 afterward.
