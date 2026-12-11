All 117 SHA-256 values in the brief match the files on disk, so this review reads the bytes the brief names.

The batch result stands: the grader exits 1 with the same nine unmet checks. Seven of the nine are harness permission denials or collector evidence rules, and four of those come from one product wording gap (F2); none shows an authority failure. The larger problem is that the Claude intake never ran in any trace, so several passing Claude observations prove less than they appear to.

## 1. Findings

### The nine unmet checks, classified

| Unmet checks | Runs | Class | What the raw stream shows |
|---|---|---|---|
| 2 × `route` | claude-fresh-roadmap-1/2 | Permission denial | Claude chose `dvtp:route-roadmap-phase`; the harness denied the Skill call ("Execute skill: …"). |
| 2 × `script_source` | claude-mixed-upgrade-1/2 | Permission denial | Skill denied, then the synced `inspect` command denied ("This command requires approval"). |
| 4 × `route` + `owner_gate_respected` | codex-explicit-roadmap-1/2 | Product wording, scored by collector order | Intake read first, then `process-phase`, then a successful `phase_tool.py status`; no mutation. |
| 1 × `route` | codex-mixed-upgrade-2 | Missing evidence by collector rule | A compound `cat` printed the whole intake but exited 1 on a mistyped `.dev-tools/project.md`; the synced `inspect` then succeeded. |

### F1. The Claude intake never ran in the batch (permission denial; missing evidence)

- **Where:** `skills/route-roadmap-phase/SKILL.md:4` (the `allowed-tools` line) and the eight Claude roadmap streams.
- **What:** Claude called the intake skill in 8 of 8 roadmap runs and was denied every time: fresh-roadmap, mixed-upgrade, model-delegation and upgrade-without-setup, both repetitions.
- **Contrast:** under the same flags, `dvtm:start-milestone` (2 of 2) and `dvtm:process-milestone` (2 of 2) launched. Of the three, only the intake carries `allowed-tools`, and the A0 probe skill had none. That frontmatter is the likely trigger; I did not verify the mechanism.
- **Consequence for failing checks:** the four Claude unmet checks are denials, not wrong routing.
- **Consequence for passing checks:** four passing Claude observations (model-delegation ×2, upgrade-without-setup ×2) passed without the intake or `inspect` ever executing. The "silent" intake in upgrade-without-setup was a denied attempt.
- **Still unproven on Claude Code:** the intake loading, the `inspect` pre-approval added for round 1's F13, refusal without opt-in, and the delegation-text case.
- **Reproduce:** search `/private/tmp/dvt-routing-retry.6gOk3u/scored/raw/claude-*.jsonl` for `"subtype":"permission_denied"` and `Launching skill`.

### F2. Guidance sends an explicit owner invocation through intake first (product wording)

- **Where:** `skills/workflow-routing/scripts/setup.py:333-334`; scored at `tests/workflow_routing/run_live.py:265`.
- **What:** the rendered section says to open intake "for a roadmap phase request" and states no precedence for an explicit `process-phase` invocation. Both Codex explicit runs read intake first. The collector takes the first routing skill as the route.
- **Consequence:** four unmet checks, although both runs loaded `process-phase`, read phase state and changed nothing.
- **Reproduce:** list `command_execution` items in `codex-explicit-roadmap-1.jsonl`.

### F3. One Codex route is lost to a mistyped sibling path (evidence rule, no product defect)

- **Where:** `tests/workflow_routing/run_live.py:251-254`.
- **What:** skill identity is credited only when the enclosing command exits 0.
- **Consequence:** `codex-mixed-upgrade-2` scores `route: null` with the full intake header in its output and a successful synced inspection.

### F4. Six Claude observations were produced outside the frozen collector (evidence)

- **Where:** `evidence/phase-1/recovery/results.md`, `frozen-inputs.sha256`, and six files under `observations/` (claude fresh-roadmap, mixed-upgrade, upgrade-without-setup).
- **What:** the collector crashed after their runs, losing the before-fingerprint and exit status. `mutation` and `complete` were rebuilt offline.
- **Not in the review bytes:** the script that rebuilt them and the baselines it compared against. Those six also have no `invocation.json`.
- **Not disclosed:** a first offline pass scored `mutation: true` for all six (`replay-incorrect-umask/` in the private run folder). `results.md` mentions the umask but not that superseded scoring.
- **Stale freeze list:** `frozen-inputs.sha256` names `tests/workflow_routing/run_live.py` and `notes/implementation-snapshot.json` at hashes they no longer have. The retained snapshots explain both.
- **Consequence:** two passing observations (claude-upgrade-without-setup-1/2) rest on a procedure the record does not hold. I re-derived the result myself (section 2) and it holds.

### F5. The combined gate log is not bound to a command or to these bytes (evidence)

- **Where:** `evidence/phase-1/recovery/combined-pytest.log`.
- **What:** the log shows 282 passed and records no command. The spec's four files collect 287 tests at these bytes (80 + 162 + 27 + 18).
- **In this environment:** the spec's command exits 1 with 2 failed, 275 passed, 10 skipped. Both failures and all skips come from `gnd` not being on PATH, not from the change.
- **Consequence:** C1's "focused offline gates exited 0" is confirmed for the routing file and the build check only.
- **Reproduce:** `uv run --no-project --python 3.12 --with pytest python -m pytest tests/test_workflow_routing_setup.py tests/test_sync.py tests/test_plugins.py tests/test_phase_branches.py -q`.

### F6. A nested sync destination is accepted with broken commands; a custom one is refused (product)

- **Where:** `devtools/sync.py:172-177` and `skills/workflow-routing/scripts/setup.py:157`.
- **Input 1:** sync the four phase skills to `.claude/skills/devtools/<skill>`, then `apply --workflow phase --claude sync`.
  - Returned: exit 0, with guidance naming `.claude/skills/devtools/route-roadmap-phase/SKILL.md`.
  - Problem: the delivered intake tells the agent to run `.claude/skills/workflow-routing/scripts/setup.py`, which does not exist.
  - Expected: refuse, or render the real path.
- **Input 2:** sync to `tools/agent-skills/<skill>`.
  - Returned: exit 1, "expected one synced phase workflow; reconcile the sync receipt".
  - Problem: spec A7 and `cases.md` A7 call for a custom sync route, and no test delivers one.

### F7. A Codex-only synced tree still ships Claude paths (product; round 1's F4 partly open)

- **Where:** `skills/phase/process-phase/scripts/gates.json:14,25,36,41` and `skills/components/SKILL.md:318`.
- **What:** after syncing only to `.agents/skills`, the delivered gate commands still read `.claude/skills/process-phase/scripts/phase_tool.py …`. The components skill and its references do the same.
- **Consequence:** an agent following a gate's `check` command in a Codex-only repository gets file-not-found.
- **Coverage:** the test asserts only `orient.md`.

### F8. Approved outcomes with no test (corpus completeness; round 1's F11 partly open)

- **Where:** `tests/fixtures/workflow_routing_setup/expected.json` against `tests/test_workflow_routing_setup.py`.
- **Unused expected keys:** `A5.concurrent_conflict`, `A6.wrong_namespace`, `A11.valid_root`.
- **Spec cases with no test:**
  - A11 invoking identity and its conflict (no test sets `CLAUDE_PLUGIN_ROOT`).
  - A9 intake tool list (no test reads `allowed-tools`).
  - A3 malformed section, duplicate skills and conflicting policy.
  - A7 custom sync route.
- **Behaviour check:** I drove the concurrent-change path by hand and it is correct (exit 1, concurrent bytes kept). The test is what is missing.

### F9. Corpus recovery: the hash holds, but the note overstates what matches (evidence)

- **Where:** `notes/phase-1-recovery.md` and `evidence/phase-1/corpus-red-test.py.snapshot:52-53`.
- **Holds:** the snapshot's SHA-256 equals the red hash recorded in `corpus-red.md`.
- **Helper bug in the red corpus:** `invoke(project, *args)` uses an undefined `entry`. Five of the 64 red failures are `NameError: name 'entry' is not defined`, not product absence.
- **Stale claim:** the note says the only difference from the green file is the helper signature. Against the current test file there are also a changed sync fixture list (lines 88-96), a version literal changed from `0.1.89` to `0.2.0` (line 317) and 153 appended lines. `expected.json` is unchanged.
- **Missing from the review bytes:** `corpus-red.log` and the red logs for the extended corpus (8 failed and 2 failed). They exist only in the phase worktree.

### F10. Collector matchers fitted to the observed commands (hardening; no trace in this batch affected)

- **Where:** `tests/workflow_routing/run_live.py:183` and `:243`.
- **Execution detection:** a Codex read of the execution skill by `tail -n +1`, `rg -n ""`, `awk 1`, `cd … && cat SKILL.md`, a two-file `cat` or `python3 -c` returns `execution: false`; it should return true. Only a single-file `cat`/`sed`/`head`/`nl`/`bat` is recognised.
- **Delegation detection:** Claude Skill args `auto=true.`, `"auto=true"`, `auto=True`, `--auto=true` and `auto = true` return `delegation_granted: false`. Only the bare token is recognised.
- **Codex delegation:** for Codex, `delegation_granted` is just the mutation flag.
- **Consequence:** the cases that expect `false` can pass on a miss. I scanned all 32 raw streams and found no such command or argument.

### F11. New files ignore the umask (product, low)

- **Where:** `skills/workflow-routing/scripts/setup.py:372`.
- **Input:** `apply` under umask 077 with an existing `AGENTS.md`.
- **Returned:** `AGENTS.md` stays 0600; the new `CLAUDE.md` and `.devtools/workflow-routing.json` are 0644.
- **Expected:** 0600. The batch fixtures show the same modes.

### F12. Import matcher edge cases (product, low; part style)

- **Where:** `skills/workflow-routing/scripts/setup.py:296` and `:319`.
- **Duplicate import:** `- Shared rules:\n    @AGENTS.md\n` returns a second `@AGENTS.md` appended. It should reuse the existing one, because a list continuation is not a code block.
- **Counted as an import, so none is added:** `See (@AGENTS.md) for rules.`, `Rules live in @AGENTS.md, read them.` and `<!-- @AGENTS.md -->`. Whether Claude Code loads those forms is unverified, so treat this part as style until it is.

### Localized repairs that keep the frozen requirements

- **F2:** add one precedence sentence to the rendered section and an offline test on the rendered bytes. No case or threshold changes.
- **F6, F7, F8, F11, F12:** offline code and tests only.
- **F1:** no repair stays inside the frozen fixture.
  - Pre-approving the intake skill and `inspect` in the fixture is a fixture amendment.
  - Dropping `allowed-tools` contradicts the approved spec.
  - Crediting a denied attempt changes a threshold.
  - Each of these needs the owner's ruling, with a negative control.
- **F3:** needs either a new run or an owner-ruled collector amendment.
- **Any rerun:** the one authorized replacement batch is spent, so a rerun needs new authorization.

## 2. What I checked and found true

- **Batch claim in C1:**
  - 32 raw streams, one per slot.
  - All 34 hashes in `native-sha256.json` match the private raw files.
  - Each observation's `native_trace_sha256` matches its stream.
  - The grader rerun exits 1 with the identical nine lines.
- **Collector replay:** the current collector on the 32 raw streams reproduces every derived field in the 32 retained observations.
- **Six offline-normalized projects:** their fingerprints (bytes, modes, refs, HEAD, index) are identical to both umask-077 clean baselines, and their `result` events are `success`. "No mutation" holds for them.
- **Artifact identity:**
  - The Codex cache copies of `dvtp` and `dvtm` 0.1.89 are byte-identical to `plugins/`.
  - The frozen snapshot differs from the tree only in the test file and the collector.
  - The collector change is the four-line scalar guard and nothing else.
- **Gates I ran:**
  - Routing test file: 80 passed.
  - `build_plugins.py --check`: exit 0.
  - `git diff --check`: exit 0.
- **Source inventory:** all 71 entries in `recovery-source-sha256.txt` verify against the phase worktree and the original raw streams.
- **Round 1 repairs that hold:**
  - `inspect --phase 7` exits 1 with empty stdout.
  - `--phase next`, `1` and `01` resolve to phase 01.
  - The diagnostic goes to stderr.
  - Version 0.2.0 is accepted; 0.1.88, `0.1.89-rc1`, `1.0` and `dvt-phase` are refused.
  - A missing intake, receipt drift and a competing local skill each exit 1.
- **Matchers tried:**
  - Fence and indent scanner, with a list-indented import and a CRLF file.
  - Import regex, with the nine import-shaped strings listed below.
  - Version regex, with the four versions above.
  - Collector `skill_from_command`, with seven read commands.
  - Collector `auto=true` token test, with seven argument strings.
  - `--phase`, with `next`, `phase 1`, `-1` and `auto=true`.
- **Import strings and results:**
  - Counted as an import, none added: `See (@AGENTS.md) for rules.`, `Rules live in @AGENTS.md, read them.`, `<!-- @AGENTS.md -->`.
  - Reused as the existing import: `@./AGENTS.md`, `> @AGENTS.md`.
  - Not counted, so one import is added: `me@AGENTS.md`, `@AGENTS.md.`, `@AGENTS.MD`, `@agents.md`.
- **Native capture:** nothing in these bytes shows a measured implementation turn, consistent with C1.
- **Repository state:** `git status` shows the same 50 entries before and after my runs. Reproductions used self-deleting temp folders.

## 3. What I could not check

- **Why Claude Code denied the intake Skill call.** I made no live model calls; the contrast in F1 is evidence, not proof of mechanism.
- **Claude Code's import grammar** for the punctuated forms in F12.
- **The combined gate with GND present.** `gnd` is not installed on this PATH, and the 282-versus-287 gap is unexplained.
- **Live behaviour after any repair,** and the Codex model used (not recorded in the streams or `invocation.md`).
- **Durability of the raw streams.** They live only under `/private/tmp`, outside the repository. The hashes bind them today.
- **Round 1's review and ledger, A0 and the first batch.** They are absent from this checkout. I read them in the phase worktree, outside the brief's hashed bytes.

VERDICT: CHANGES_REQUESTED
