# Milestone plan: held-by-checks

**Goal.** The four issues open on 2026-11-28 are addressed, each by a check with an exit
code and a test that fails without it:

- the component index sees one script running another (39);
- `takeover` decides whether a checkout is ready from an inventory it parses, not from
  bullets written for a person (40);
- in a project that turns it on, a commit cannot add a module with no recorded search of
  the index, and a brief for a coder cannot leave the search out (54);
- in a project that declares its paid entry points, a paid run is refused without a
  rehearsal of the same request and code, and phase work on a branch the phase does not
  know is refused at the gates (55);
- the prove step of Discuss organizes a phase's trials instead of allowing one: each
  trial has a home, a row in a log and a command that reruns it, and the method record
  names the trial that held (the owner's request of 2026-11-28; issue 55, part 4);
- those checks are installed in a project by the sync and by `adopt-devtools`, on the
  paths the work has to take: a commit, a pull request, a paid launch (54, 55);
- the judgements phases 2 to 5 add are rules a project can read and amend, judged by
  GND over facts the scripts gather, and a trial is a GND experiment (the owner's
  direction of 2026-11-29).

**Status.** Approved by the owner at the plan gate on 2026-11-29, with every open
decision of section 10 ruled as its row proposes (record `001-plan.md`). The repairs made
after review round 3 were approved without a round having read them. No phase's spec is
approved. No code is written. Nothing is committed.

- Written 2026-11-28 with `start-milestone`, on branch `claude/open-issues-bf5deb` at
  `d878631`, which is `origin/main`. The branch was 22 commits behind `origin/main` when
  the session started and held no commit of its own; it was fast-forwarded before any
  file was read for this plan.
- The skill text followed is the installed `dvt-milestone` 0.1.7. The released version is
  0.1.9 (`plugins-v0.1.9`), which is also the tree's. The scripts run for this plan are
  the built copies under `plugins/`, at 0.1.9.
- **Two owner rulings so far (o).** 2026-11-28, the request that started this plan: "can we
  plan a milestone to address them", said of the four open issues. It rules the lane (D2)
  and that the four are in one plan (D1). 2026-11-28, while the plan was being written:
  "I also feel that the process with the prove.md does not work as intended. Shouldn't
  the prove phase encourage more for experiments and use that skill to organize all the
  trials we do. Loop that into the milestone". It puts the prove step in scope (D16) and
  asks a question the plan answers as a proposal (D17). Which skill "that skill" is was
  not said: dev-tools ships none for experiments (section 3), and D16 asks.
- **A third owner ruling (o).** 2026-11-28, after the first draft: "when we are in
  process-phase and we are in the prove phase everytime we suggest a trial it should be
  registered as an experiment, I am not sure if we want to be explicit with a skill or
  the local Agent.md file should be aware of that and prompt the user to do it. Right now
  it when you ask for trying something it leans toward creating separate branches here
  and there". Ruled: every trial suggested in the prove step is registered. Left open,
  with a proposal: where the rule lives and who registers (D16). Reported, and answered
  as a proposal: a request to try something ends in stray branches (D18). The plan's word
  for the owner's "experiment" is a trial; one unit, one word.
- **A fourth owner ruling (o).** 2026-11-28: "Yes, as proposed", said of D16 and D18.
  Both are ruled as their rows propose.
- **Plan review: one round, and these bytes are not the ones it read.** The owner asked
  for it on 2026-11-28 ("Run the review"). Round `notes/reviews/plan-r1`: the review
  helper, Codex, read-only, over the plan at SHA-256 `133d3326901c0694…` and the phase 1
  spec at `dff2d824a704bcdd…` (whole digests in the round's `brief.json`). Verdict:
  changes requested, 20 findings, each reproduced against the files and answered in the
  round's `FINDINGS.md`. The plan and the spec were amended after it. Round
  `notes/reviews/plan-r2` read the amended plan at `c5f32479d27cbb0b…` and returned changes
  requested again, with 17 findings, each reproduced and answered in its `FINDINGS.md`;
  the plan and the spec were amended a second time. **The declared budget of two rounds
  is spent, and the bytes as they stand now carry no review opinion.** Whether a third
  round runs, or the plan gate is held over unreviewed amendments, is the owner's.
- **Review budget** (declared before any round, section 8): at most r1 and r2.
- **A fifth owner ruling (o), and what led to it.** 2026-11-28, at the plan gate, the
  owner asked what would be built and then said: "it looks like that all this constraint
  workflow can be implemented in gnd". The agent answered that GND judges facts and does
  not gather them; the owner corrected it: "this is not right, GND can gather facts from
  text", and asked for a trial. The correction holds: GND's `gnd-extract` skill has an
  agent read a document into facts, and `gnd verify` checks the result and binds it to
  the document's bytes. Three trials ran, at no cost, on hand-made facts and a throwaway
  checkout, with GND 0.5.1 (section 3, "Trials of 2026-11-28 and 2026-11-29"). After
  them, 2026-11-29: "amend the plan and post an issue for" the gaps of `gnd exp`. Ruled:
  the plan is amended to build the judgements of phases 2 to 5 on GND. Left open, each
  with a proposal: what GND is required for (D22), what `takeover` needs (D23), what is
  read from a note's prose (D24), and how a trial sits in a GND experiment (D25).
- **The issue the owner asked for is posted.** `GR-D13`, vasiloglou/gnd-public issue 357,
  2026-11-29: an experiment's disposition, branch and cost, and a command that lists
  experiments. Nothing else was posted.
- **A sixth owner ruling (o).** 2026-11-29, while round 3 ran: "we should use the latest
  gnd tagged on github". Ruled (D26): the GND a phase pins is the latest tag of
  vasiloglou/gnd-public when its spec is written, installed from the tag. Today that is
  `v0.5.2` (the newest GitHub release is v0.5.0; 0.5.1 and 0.5.2 are tags and not on
  PyPI). The three trials were run again at 0.5.2 with the same results (section 3).
- **The plan gate (o).** 2026-11-29. Asked "Do you approve the plan with all twenty-one
  as proposed, or do you want to change any of them?", after the choice "Go to plan
  gate" over "Run round 4", the owner answered "approve". Ruled as proposed: D3 to D15,
  D17 and D19 to D25. The ruling covers the plan and those decisions. It does not cover
  the phase 1 spec and its decisions D1 to D8, starting a phase, committing, pushing, a
  pull request, merging, tagging, or anything posted to GitHub.
- **Plan review: a third round, and these bytes are not the ones it read.** The owner
  asked for it on 2026-11-29 ("Run round 3"). Round `notes/reviews/plan-r3`: the review
  helper, Codex, read-only, over the amended plan at SHA-256 `53f9bf2f9b9f64bc…` and the
  phase 1 spec at `8abfa3d42d985d69…` (whole digests in the round's `brief.json`), with
  the question narrowed to the amendment. Verdict: changes requested, 16 findings, each
  reproduced (eight by a run, eight by reading the criteria they name) and answered in
  the round's `FINDINGS.md`. The plan and the spec were amended after it. **The bytes as
  they stand carry no review opinion.**

**Done when** (the completion predicates; each is a gate with an exit code, or a ruling):

- C1. In a new project where one module loads or runs a sibling by a path built from
  `__file__` and literals, `components_index.py write` exits 0 and the catalog, the graph
  page, `show` and `facts` each hold the edge, marked as a run-time load; `review` does not list
  the sibling's component as imported by nothing. A load whose path comes from a setting
  gives no edge and is named by `review` with its file and line. In dev-tools' own index,
  `review` prints the heading "Flow steps that no earlier step imports or runs" and 0 rows
  under it (issue 39).
- C2. `handoff.py takeover` decides `missing_ignored`, `missing_keys` and
  `unlisted_ignored` from the note's facts file, which `write` wrote as data, and from
  nothing in the snapshot's text. For every path git can hold, what git reports is what
  `takeover` reads back, shown by a test that starts from files in a repository and from
  git's own output, not from a list built in the test. A note with no facts file reads as
  not ready and says so, with the count where the note states one (D11); a facts file
  whose digest is not the one the note names reads as not ready (D12). Those three
  lists and `ready` are the same with and without GND. Where GND and the rule check are
  there, the shipped hand-off rules are judged over those facts and over what a verified
  extraction read from the note's prose, and a missing path the prose waves off is also
  listed under `waived_ignored`, which is shown and changes neither `missing_ignored`
  nor `ready` (D24); where they are not, or cannot judge, `takeover` says in one line
  that the rules did not run (D23) (issue 40).
- C3. With the requirement turned on in a project's settings: a staged change that adds a
  module with no decision record exits 1 and names the module; with a decision record and
  receipts that do not list the module among the modules of the checkout the search ran
  in it exits 0; with receipts that list it, it exits 1 (D19: what is promised is that
  observation, not who wrote what first); with a recorded override it exits 0 and prints the override. A
  brief that names no recorded search exits 1. With default settings every command exits
  as it does at `d878631` (issue 54).
- C4. With a paid entry point declared: the spend check exits 1 where there is no
  rehearsal receipt for the request and the code, 0 where there is one, and 1 again after
  the code the receipt names has changed, and 1 for a rehearsal on fewer assets than the
  declared minimum, as the minimum stands when the launch asks, or in a mode the receipt
  does not cover; a refusal for want of a receipt yields only to D8's override record,
  which the check prints; before Verify, a launch with a matching receipt also needs a
  decision id that exists in `DECISIONS.md`. With no paid entry point declared, the spend
  check refuses nothing and the commands that existed at `d878631` print no line about
  spend (issue 55).
- C3b. The verdicts of C3, C4, C4b and C5 are GND's, over facts a script gathered, by
  rules that ship as data with the examples each must fail and pass on
  (the rule gate of section 9 exits 0 over them, and exits non-zero when GND is absent,
  when an expected rule is missing, or when a rule lacks either example). In a project
  that turned a requirement on, a check that could not run (no GND, one that writes a
  report the rule check does not read, a script the requirement needs that the project
  did not take) is a refusal at every caller, and its output names the cause as a check
  that did not run, apart from a broken rule: `rules_check.py` exits 2 for it; the phase
  tool, whose exit 2 already means other things (`NEEDS_DEC`), keeps its codes and names
  the cause in its first line. A check that did not run is never a pass (D22).
- C4b. In a phase with trials: `phase_tool.py check --prove` exits 1 for a method record
  whose row names no trial of the log, for a trial whose folder is outside the home
  CONTEXT names, and for a trial marked paid that has no decision id; it exits 0 for a
  log of several trials of which one held. `phase_tool.py trial --new` registers a trial
  (a GND experiment folder under the home, with the question it asks, and a row of the
  log) and creates no branch; a branch a trial
  asked for is in its row, and a trial branch with no row is named by `status` and fails
  `check --prove`. `trial --close` refuses a trial whose experiment `gnd exp close` does
  not close: a declared question with no answer, or an answer that cites no file of the
  trial (D25). A phase
  whose `prove.md` was approved before this change is judged as at `d878631` (the owner's
  requests; issue 55, part 4).
- C5. In a project that turns the branch check on (D21): a branch that holds commits of
  its own to the phase's paths and is not registered to the phase is named by `phase_tool.py status`, and `advance` exits 1 while it stands; once
  registered, `advance` exits as it does today. With the setting off, the branch check
  names no branch and refuses nothing. The naming of trial branches (C4b) belongs to a
  phase with a trial log and does not depend on this setting (issue 55).
- C6. In a new clone of a project that takes the hooks, after the one install command:
  `git commit` of a module with no component exits non-zero and names the module; the
  machine check reports a clone that has not run the install command; the pull-request
  check exits 1 over a range that was committed with `--no-verify`, also where a later
  commit of the range repaired it. This holds in a new adoption from each of the two
  example configs with nothing run by hand after `sync.py apply`, shown by a test for
  each that uses the commands the delivered files hold (issues 54, 55).
- C7. `uv run --no-project --with pytest python -m pytest tests -q` exits 0,
  `python3 devtools/build_plugins.py --check` exits 0,
  `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict`
  exits 0, and the full CI matrix exits 0 once at milestone close.
- C8. Every page and skill that describes a changed behaviour says the new one
  (section 5), with captures from real runs.
- C9. A close record, after the close review, that names for each numbered part of each
  of the four issues (the O rows of section 10) what became of it.

## 0. Binding design rules

Every spec discharges each rule below by name, or argues in one sentence that it does not
apply. The rules are the project's seven standing design rules (`.devtools/project.md`,
"Standing design rules"), the four the `issue-sweep` plan added and its phases ran under
(S0.1 to S0.4, restated here because a plan's section 0 binds its own milestone only),
and four new ones (S0.5 to S0.8).

- **S0.1 With default settings, today's lines and exits stay.** A project that changes no
  setting, takes no new unit and passes no new option sees the lines and the exit it sees
  at `d878631`, except where a decision of section 10 or of a spec says otherwise and
  names the line.
  - *Prevents:* a project's gate changing its verdict on an update of dev-tools.
  - *Discharged by:* naming, for each changed command, the test that runs it with the
    default settings and compares its exit and lines.
- **S0.2 A shipped script stands alone.** No script under `skills/` imports another. A
  function two scripts need is written in each. (`devtools/` scripts run from a checkout
  and may load one another by path.) GND is an installed program a script starts by the
  command a setting names, as `rules_check.py` does today. `rules_check.py` also reaches
  two scripts by a path from a setting today: it starts the index script, and it loads
  the phase tool to read its vocabulary (`vocabulary`, line 821, `exec_module`), leaving
  it out where the file is absent. A phase that adds such a reach names it, and says
  what happens where the other script was not taken.
  - *Prevents:* a synced copy that fails for want of a file the project did not take.
  - *Discharged by:* naming every import or load the phase adds, and where it is.
- **S0.3 A new test is seen to fail.** A test of a change is run against the code before
  the change and its failure is pasted into the record.
  - *Prevents:* a test that cannot fail (`standing-rules.md`, "A declared branch with no
    case that can fail it").
  - *Discharged by:* naming, for each new test, the run that showed it red.
- **S0.4 An issue is closed by the owner's merge.** A pull request's description names
  the issues it closes. No comment, label or close is posted without the owner's word.
  - *Prevents:* an issue closed before its fix is on `main`.
  - *Discharged by:* the record listing the issues the phase's commits fix, and saying
    that nothing was posted.
- **S0.5 A check hangs on a path the work has to take.** A rule this milestone adds is
  held at an enforcement point: a commit (a git hook), a pull request (the CI job), a
  launch (the command that starts a paid run or a coder), or a transition of the phase
  tool. A sentence that tells an agent to run a command is not an enforcement point.
  Where no enforcement point exists for a rule, the spec says so and calls the rule
  advice. A refusal whose remedy can be out of reach has one recorded override, which the
  check prints every time it lets something through; D20 names the refusals that have
  none and why.
  - *Prevents:* the defect both issue 54 and issue 55 report: a rule in prose, skipped
    when the work moves fast.
  - *Discharged by:* naming, for each rule the phase adds, its enforcement point, the
    exit it gives there, its override, and the test that takes the path without the
    command being asked for.
- **S0.6 A format that other checkouts hold is read both ways.** For each file format the
  phase changes (a hand-off note, the catalog, the facts document, a settings file, a
  receipt), the spec states what the new reader does with an old file and what an old
  reader does with a new file, and neither is a silent pass.
  - *Prevents:* the cut list of 0.1.3, which an older note satisfied by having nothing to
    check (issue 40; `component-index`, `002-phase-1.md`).
  - *Discharged by:* a test for each direction that can be run (the old reader is the
    script at `plugins-v0.1.9`, read from git), and a sentence for each that cannot.
- **S0.7 What a script writes for itself, it reads back as data.** A value a script
  renders into a file and later reads is written in a form with a parser (one JSON line),
  and the reader uses that parser. The rendered text for a person is never matched back.
  This applies `standing-rules.md`, "Code fitted to its examples", which is that rule's
  home; nothing here restates it.
  - *Prevents:* eight review rounds that each found one more path the bullet format could
    not carry (issue 40).
  - *Discharged by:* naming each value the phase writes and reads back, its one-line
    form, and the round-trip test over generated values.
- **S0.8 A judgement is a rule in data; a script gathers, GND judges.** A check phases 2
  to 5 add is one or more rules in GND's constraint language, shipped as data with a
  remedy and with examples it must fail and pass on. The script's part is the facts.
  A fact a script can compute (from git, the file system, a file a script wrote) is
  written by that script as data. A fact that exists only in prose a person or an agent
  wrote is gathered by an extraction (`gnd-extract`), verified and bound to the prose's
  bytes (`gnd verify`). What a script rendered is never extracted back: that is S0.7.
  Added 2026-11-29, on the owner's direction.
  - *Prevents:* a rule a project cannot read or amend, buried in a script; and an agent
    reading back, with an agent's error rate, what a parser reads exactly.
  - *Discharged by:* naming, for each check, its rule ids, each fact type it reads and
    who gathers it (which script, or which extraction), the examples, and what the
    enforcement point does when GND cannot run (D22). Phase 1 adds no judgement: it adds
    fact types a rule can read, and its spec says so in one line.

## 1. Scope, sources and authority

**Scope:** issues 39, 40, 54 and 55 of vasiloglou/dev-tools, the four open on 2026-11-28.

**Sources** (read for this plan):

| Source | What it gives |
|---|---|
| Owner, 2026-11-28, this session | "can we plan a milestone to address them": the lane, and the four issues in one plan |
| Owner, 2026-11-28, this session, second message | The prove step does not work as intended: it should encourage experiments and organize the trials. In scope, in phase 4 |
| Owner, 2026-11-28 and 2026-11-29, this session | "it looks like that all this constraint workflow can be implemented in gnd"; "GND can gather facts from text"; "amend the plan and post an issue for" the gaps of `gnd exp`. The judgements of phases 2 to 5 on GND; S0.8; D22 to D25 |
| GND 0.5.1 as installed (`gnd --help`, `gnd exp`, `gnd extract`, `gnd verify`), and in the checkout of vasiloglou/gnd-public at `6560f440`: `README.md`, the `gnd-extract` skill and its extraction contract, `gnd-orm-core/references/representation-format.md` ("Guarded constraints", "Antecedent filters", "Disjunctive consequents"), `docs/guides/experiments.md`, `docs/release-notes.md` | What GND judges, gathers and records; which release has what (section 3) |
| The four issues, read with `gh issue view` on 2026-11-28 and kept as read in `notes/issues-2026-11-28.md`; none has a comment or a label | What is wrong, what is asked for, and each issue's own list of proposed changes |
| `.planning/milestones/issue-sweep/006-close.md`, question sweep and residuals | Q1 (which of 39 and 40 comes next) is carried to the owner, and this plan answers it as a proposal (section 4). J4, J7 and K6 are carried to the owner; this plan takes the part of J7 that phase 2 touches and no other |
| `.planning/milestones/issue-sweep/notes/issue-sweep-plan.md`, section 7 | Why 39 and 40 were left out: each has a format change and a design to settle first |
| `.planning/milestones/component-index/007-close.md` and `008-close-correction.md` | Issues 39 and 40 are its proposed issues P1 and P2. Its residual "a note written before 0.1.4 whose ignored path holds a newline … can still read as ready" is closed by phase 2 if D11 is ruled as proposed |
| `.planning/milestones/sync-reports/004-close.md`, question sweep | Q1 to Q4 are residuals or deferred to the owner. This plan takes none |
| `.devtools/project.md` | Lanes, gates, the review instrument, the standing rules, what needs the owner |
| `.planning/PROJECT.md`, `AGENTS.md`, `CONTRIBUTING.md` | "Each of those is held by a check that can refuse, not by a sentence in a prompt"; the words; how a change reaches `main` |
| The code at `d878631`: `skills/components/scripts/components_index.py`, `skills/dev-handoff/scripts/handoff.py`, `skills/phase/process-phase/scripts/phase_tool.py` and `codex_gate.py`, `devtools/sync.py`, the phase workflow's `references/discuss.md` and `implement.md` and its `CONTEXT.md` and `PROVE.md` templates, the milestone workflow's `references/agent-delegation.md`, `skills/components/SKILL.md`, `skills/adopt-devtools/SKILL.md`, `examples/` | Whether each issue still holds, and what a fix touches (section 3, "Baseline") |
| `.devtools/components/`, searched twelve times and reviewed once with the built `components_index.py` | What exists (section 3, "What the index says") |

**Authority.** This plan is a proposal written by the agent. The owner asked for a
milestone over the four issues, which rules D1 and D2, ruled D16 and D18 on
2026-11-28, and on 2026-11-29 ruled that the plan be amended to build on GND, which this
text does: how it does so is D22 to D25. On 2026-11-29 the owner approved the plan at the
plan gate and ruled every row of section 10 that was open as proposed. No code is written before a phase's owner gate. Committing, pushing, a pull request,
a merge, a release tag and anything posted to GitHub need the owner each time.

**Conflicts between the sources**, each with a proposed resolution and the ruling it
needs. None is resolved by this plan.

| # | The clauses | Proposed resolution | Ruling |
|---|---|---|---|
| X1 | Issue 39's table lists five loads the index should see. Its own rule is "a path that is a literal or built from literals"; "a path computed at run time (a setting …) stays invisible". At `d878631`, three of its five rows build the path from a setting (section 3) | The rule as written sees two of the five, and a sixth added since. For a load through a setting, the entry states it and the script checks the statement against the code as far as it can | Phase 1 spec, D1 |
| X2 | Issue 54 asks for "a hook or wrapper for delegation (Agent tool, `codex exec`, etc.)". The standing rule "Both agents read the same file" holds a skill to being right in both tools. A hook of the Agent tool is one tool's | The brief is checked by a command that is part of the coder's command line, in either tool, and the commit check holds when that line is not used. A Claude Code hook is offered as a reading, at its cost | D6 |
| X3 | Issue 54: "install these hooks by default". S0.1 and the sync's contract: a project takes what its `.devtools.toml` names, and an update changes no verdict | New adoptions get the hooks by default, through the example configs and `adopt-devtools`. A project that already synced is told of the new unit by the report it already prints, and takes it by adding the entry | D9 |
| X4 | Issue 55: "A paid run must reference a rehearsal receipt". `PROJECT.md`: held by a check that can refuse. dev-tools does not start the adopter's paid runs, so it cannot refuse one whose launcher never asks | The phase tool gives the check; the adopter's launcher calls it; and a second check starts each declared launcher with no receipt and expects the refusal, so wiring that does not refuse is itself a finding | D10 |
| X5 | Issue 55: hooks run "the dataset-specific, architecture and component checks". "Shared skills stay general": a dataset-specific check is one project's | dev-tools ships the component and rules checks and a slot for the project's own commands. The dataset-specific check stays the adopter's and is named in its settings | Phase 6 spec |
| X7 | The owner: the prove step should "encourage more for experiments". `discuss.md` section 5 at `d878631`: "measure the same metrics once", "An untried alternative is a deferral (item 6), not a second prototype round", "The prototype measures once. It is not a validation campaign", a default timebox of 2 hours. `PROVE.md` has one prototype section and no place for a second trial | The rule against a validation campaign was written against paid and repeated full replays. Trials at no cost are what the step wants more of: any number, each logged. A paid trial stays out of the prove step without a decision id. Which sentences yield is D17 | D17 |
| X8 | The owner: the constraint workflow on GND. S0.1, and this plan before the amendment: "No phase adds a dependency". `README.md` calls the rule check "optional and a trial" | Nothing changes for a project that turns nothing on. A project that turns a requirement on needs GND where its checks run, and a check that cannot run refuses there (C3b). The rule check stops being a trial in the pages that describe it | D22 |
| X9 | The agent's outline of 2026-11-29: "no new inventory format. The leaving side extracts the note". S0.7, and issue 40 itself: eight rounds each found one more path a rendered bullet could not carry | The inventory is written by the script that computed it, as GND facts, and read with a parser. Extraction is for the note's prose, which no script wrote. The outline was wrong on this point and S0.8 says why | D24 |
| X10 | D16 and D18 as ruled: registration is a phase-tool command; a trial's branch is written in its row. `gnd exp` at 0.5.1 has no disposition, no branch, no cost and no listing, and refuses unknown keys in its files | The phase tool wraps `gnd exp`: the experiment holds the question, the answers and the evidence; the log's row holds what GND has no place for, until GND does (GR-D13) | D25 |
| X11 | `handoff.py` needs Python 3.9 and git and is sent to another host over ssh. GND needs Python 3.11 and an install | `takeover` reaches its own verdict from the facts file with the standard library. The rules are judged where GND is there, and their absence is said | D23 |
| X6 | Issue 40: a note from an older version "should read as not ready". Today such a note with 25 or fewer ignored paths reads as ready. Branches of other projects hold such notes now | As the issue asks. `write` on the leaving side regenerates the snapshot; where the leaving machine is gone, the report says how many paths it could not check and the bullets are still there to read | D11 |

## 2. Contract proposal and product behaviour

What each issue's fix does, as proposed. A phase's spec fixes the wording and the exact
surface; the decisions are in section 10 and in each spec.

**How a check is built, from phase 2 on (S0.8).** Three parts, and GND is the middle one:

| Part | Who | What |
|---|---|---|
| Gather | `components_index.py` (the index, a change, receipts, decision records, overrides), `phase_tool.py` (trials, rehearsal receipts, branches, the phase's step), `handoff.py` (the inventory, the checkout); an extraction, for prose | Facts, in the facts document the index script already writes (`devtools-facts/1`) or in GND's population format |
| Judge | `rules_check.py`, which builds a GND model from the fact types and the rules and starts `gnd check`, as it does today for a project's own rules | A verdict per rule and binding, each with the rule's remedy, and against a base each marked new or standing |
| Hold | The commit hook, the pull-request job, the phase tool's transitions, the launcher's call (phase 6 and S0.5) | An exit: 0, 1 for a broken rule, 2 for a check that did not run |

The rules ship with `rules_check.py` as starter rules a project can read, switch and
amend. Where a row below says a command "fails" or "exits 1", the verdict behind it is a
rule's; the spec of the phase names the rule ids.

### Phase 1: the index sees a script that runs another (issue 39)

| Today | After |
|---|---|
| The graph is built from `import` statements alone. A script that loads another with `importlib.util.spec_from_file_location`, runs it with `runpy.run_path`, or starts it with `subprocess` has no edge to it | The script reads those three kinds of call from the source without running anything. Where the path is built from `__file__` and literals and names a module the index holds, the edge is recorded as a run-time load |
| `uses` and `used_by` are `(none)` for every entry of dev-tools' own index | Two generated lines beside them name what a component runs and what runs it. `uses` and `used_by` keep meaning imports |
| `review` lists every component under "Components nothing in the package imports", and four flow steps under "no earlier step imports" | A component another one runs is not listed. A flow step an earlier step runs is not listed. A load whose path the script cannot read is listed, with its file and line |
| `facts` holds `component_uses` | It also holds the run-time loads, as a fact type of their own. `component_uses` and the cycle facts keep meaning imports, so a rule a project wrote judges what it judged |
| A load through a setting is described in a subsystem's `notes:`, which nothing checks | The entry states it in a field, and the script refuses the statement when no module of the component has a load it could not read (phase 1 spec, D1) |

### Phase 2: a hand-off note's inventory is data (issue 40)

| Today | After |
|---|---|
| `write` prints the first 25 ignored paths as bullets and the rest as one JSON line, `<!-- ignored-rest: [...] -->` | `write` also writes the inventory as facts, in a file beside the note: every ignored path with its kind and its file count, in GND's population format, which is JSON. The bullets stay, for the reader, and so does the `ignored-rest` line for a note with more than 25 paths, so the reader of 0.1.9 judges a new note as it judges one of its own. The note names the facts file and its SHA-256 on one line, placed where that reader does not count it: run against the script at `plugins-v0.1.9`, a new line inside the ignored-path section gave `unlisted_ignored=1` and not ready for a note that was ready (review `plan-r2`, F7), so the phase 2 spec names a place outside it and P2.5 tests it |
| `takeover` reads the bullets back with a pattern, unescapes the ones marked as escaped, counts the lines it cannot read, and joins the JSON line when there is one | `takeover` reads the facts file with the JSON parser and nothing of the snapshot's text. It does not read a bullet. This part needs no GND (D23) |
| A hand-edited bullet changes what `takeover` checks | A hand-edited bullet changes nothing. A facts file that is not the one the note names, by its digest, reads as not ready (D12) |
| A note from before 0.1.4 with more than 25 paths reads as not ready, with the count; one with 25 or fewer reads as ready | A note with no facts file reads as not ready and says the inventory cannot be checked; it gives a count only where the old note states one itself (its `ignored-rest` line and its "and N smaller paths" line), never by counting bullets (D11) |
| "Outside git" is prose. It may say a listed path is not needed (`handoff.md`: paths stay reported "until they are sent or 'Outside git' says they are not needed"), and nothing reads it: `takeover` reports the path as missing all the same | On the leaving side the agent reads the note's prose into facts with `gnd-extract` (a path the note says is not needed; a job still running, with its host and folder), and `gnd verify` binds them to the note's bytes. On the receiving side `takeover` first checks, itself, that the extraction's sidecar names the note it opened and that note's SHA-256 (`gnd verify` checks the document the sidecar names, which need not be the branch's note: review `plan-r3`, F5), then builds the extraction bundle again from the shipped model with `gnd extract`, which is deterministic and whose digest the sidecar holds, and runs `gnd verify`. A note edited since the extraction does not bind, and its prose facts are not used (D24) |
| What "arrived" means is in `takeover`'s code | Where GND is installed, shipped rules are judged over the inventory, the prose facts and what the checkout holds: a listed path the prose does not wave off is there; a listed folder holds the number of files the note counted; a path the prose waves off is a listed path. A broken rule prints its remedy. The rules add lines and the `waived_ignored` list; `missing_ignored`, `missing_keys`, `unlisted_ignored` and `ready` come from `takeover`'s own reading and are the same on a machine with no GND. `takeover` still refuses nothing (P2.7) |

What the extraction establishes: that an agent read those facts from those bytes and that
the result has the model's shape. It does not establish that the agent read them right;
`gnd fidelity` measures that over committed cases, and the phase 2 spec says whether such
cases are built (Q7). Tried on 2026-11-29 on one note the agent itself had written prose
into (section 3).

### Phase 3: a search leaves a receipt, and a commit and a brief are judged against it (issue 54)

Everything in this table is inert until a project sets `require_search` (S0.1). With it
set, the project needs GND where the check runs (D22).

| Part of the issue | Today | After |
|---|---|---|
| Search receipts | `search` prints its hits and writes no receipt (it does write the index's cache, as today) | `search --record` also writes a receipt: the words, the ids and modules it printed, the commit it ran at, the modules the index counted at that moment, and the time. It prints the receipt's id |
| A decision ties code to a search | The phase workflow's `## Reuse` section must hold some text after `searched:`; any text is accepted. Outside a phase plan nothing is recorded | A decision record names the files it is about, what was decided (`reuse`, `adapt`, or `new` with a reason) and the receipts behind it. In a phase plan, `searched:` names receipt ids and `check --plan` looks them up |
| The commit and the pull request ask for it | `--check --strict` and `changed --strict` ask that a new module has a component. Nothing asks whether the index was searched | `changed` fails for a module the change adds, and for one that grew by more than a set number of lines, unless a decision record names it and its receipts were written at a commit the change descends from or sits on. For an added module the receipt must also not list it among the modules that existed when the search ran, which is the one order a check can see (D19) |
| A check at commit time | `changed` compares `HEAD` with a base | Three views, each with its own spelling in the spec: what is staged against `HEAD` (the commit hook), the working tree with its untracked files against a base (what `changed --base` does today, observed: `changed --base HEAD` reports the 9 untracked and changed files of this checkout; the round check of phase 5 uses it), and each commit of a range against its parent (the pull-request check). Phase 6 hangs the first and the third |
| A brief | A brief is prose; nothing reads it | A brief carries one data line, written by a command, that names its decision records and the files the coder may change; the rest stays prose and is not read (S0.7, S0.8: the line is data a script wrote, so nothing is extracted). A command reads that line and exits 1 when it names no decision record, a record that does not exist, a record that cites no receipt or a receipt that does not exist, or a record that names none of the files the line allows. It prints the brief's digest, and the coder command lines of `implement.md` pass that same file to the coder (D6). A coder started another way is not seen by this command: see O54.A |
| A duplicate, before the commit lands | `review` prints same-name leads when asked | The staged check prints one lead for each public name the change adds that another component already defines, and for each whose words match another component's `verbs:` (the spec fixes the match). A lead never fails a commit: a name match is a place to look |
| An override | None | A committed override names the files and a reason, and in a project with the phase workflow a decision id that exists. The check prints it each time it excuses something (D8) |
| Who judges | Not applicable | The receipts, the decision records, the overrides and what the change adds are facts `components_index.py facts` writes for the view asked for. Two rules judge them, tried on 2026-11-28 (section 3): a module has a decision that cites a receipt, or an override; and the cited receipt does not list the module. The rule for a grown module and the rule for a brief are the spec's to write. `rules_check.py` gains the three views of `changed`. New and standing are GND's, and GND can only call standing a binding that is in both populations (review `plan-r3`, F8), so the first rule is over the modules of the tree, not over what a change adds: the head population holds every module the index holds at the head of the view, the base population every module at its base (`HEAD` for the staged view, the base for the working-tree view, the parent for each commit of a range). A module with no decision that was already there is standing and is not refused; one the view adds is new and is. That a module "grew" is a fact of the change alone, so it is always new |

What a receipt establishes, said before it is built: that a search with those words ran
at that commit and printed those hits. It does not establish that anyone read them. The
decision record is what a reviewer reads. For a module that grew, no check can tell
whether the search came before the lines; the plan claims order for an added module only.

### Phase 4: trials are organized, and a paid run needs a rehearsal (the owner's request; issue 55, parts 1 and 4)

The prove step, for every phase-workflow project (a phase whose `prove.md` is already
approved is judged as today):

| Today | After |
|---|---|
| One prototype, measured once, in a 2-hour timebox. A second attempt is a deferral. What was tried and dropped along the way is in no file | Any number of trials at no cost. Each is a GND experiment: a folder under one home with a `SPEC.md` that declares the question the trial asks, and when it ends a `CONCLUSIONS.md` that answers each question and cites a file of the folder (`gnd exp init`, `validate`, `close`). Beside the experiments the phase tool keeps a trial log, one JSON line per trial, for what GND has no place for at 0.5.1: the asset, the command that reruns it, kept or dropped and why, a branch, whether it spent money and under which decision (D25; GR-D13 asks GND for these). The table in `prove.md` is printed from the two for the reader and never read back (S0.7) |
| Prototype scripts go "under `NN-EVIDENCE/`"; issue 55 found them in personal folders and in `src/` | CONTEXT names the home of the phase's trials. `check --prove` fails a trial, or a method record's evidence folder, outside it |
| The method record says what the run that met the target used | Each row also names the trial of the log it came from, and `check --prove` looks it up: the trial exists, was kept, and has a rerun command |
| "A paid pipeline run is never the prototype" is a sentence | A trial row says whether it spent money. A paid one needs a decision id that exists, and `check --prove` asks for it |
| A trial starts when someone says "let's try". Nothing is written until it worked, if then | A trial is registered before its first file: `phase_tool.py trial --new "<what is tried>"` starts `gnd exp init` under the home with the question and an explicit kind (the default kind, `codegen`, cannot close without a conformance file: review `plan-r3`, F11; the spec names the kind), appends the row with the trial's id and prints both. The agent runs it when it or the owner suggests a trial, and says so in one line; it does not ask first (D16). Without GND: as D25 rules; proposed, the row and a plain folder are written, the row says no experiment was started, and the command says so in one line, so a phase-workflow project that never installed GND can still run the prove step after an update (S0.1; review `plan-r3`, F10) |
| A trial ends when attention moves on | `trial --close <id>` runs `gnd exp close` and records kept or dropped only when it exits 0, with the SHA-256 of the conclusions it closed on. Exit 14 (a question nobody answered) and exit 3 (a file `gnd exp` cannot read) each refuse, with their own line. A question may be closed as unanswered, with a reason and a cited file; a trial whose every answer is `unanswered` can be closed as dropped and not as kept, and the method record cannot cite it |
| Asked to try something, the agent tends to make a branch, and the branches are left behind (the owner, 2026-11-28) | A trial is a folder, not a branch. `trial --new` creates none. A trial that has to change tracked source asks for one (`--branch`): one name pattern, cut from the phase's branch, written in the trial's row. `trial --close <id>` records the result and kept or dropped; `status` names a trial branch with no row, and a dropped trial's branch for as long as the branch exists, whatever commits it holds (D18) |
| The rule for trials is in no file an agent reads when asked to try something | The prove step's text (`discuss.md` section 5, and a reference it points to) says how a trial is laid out so it can be rerun, what a row holds and when a trial becomes a rehearsal. One line in the project's instruction file points there, because a request to try something also arrives outside Discuss (D16) |

The spend check. Everything in this table is inert until a project declares a paid entry
point (S0.1). The verdict of `rehearsal --check` and of `check --prove` is GND's, over
facts the phase tool writes (the receipts, the request, the digest of the declared paths
as they are, the phase's step, the trial log, the decision ids that exist); with a paid
entry point declared, the project needs GND where the launcher runs (D22).

| Part of the issue | Today | After |
|---|---|---|
| Paid entry points | The phase tool knows nothing of spend. "A paid pipeline run is never the prototype" is a sentence of `discuss.md` | The settings name each paid entry point, the command that rehearses it at no cost, the paths whose content a rehearsal is tied to, the modes it has (a first run, a resume) and the smallest number of assets a rehearsal must cover |
| A rehearsal receipt | None | `phase_tool.py rehearsal --record` runs the declared rehearsal for a request and, when it exits 0, writes a receipt: the phase and step, the request, the assets, the modes it covered (a first run, a resume), and a digest of the declared paths |
| The check a launcher calls | None | `phase_tool.py rehearsal --check` exits 0 when a receipt matches the request, the mode and the paths as they are now, and the phase is at Verify; earlier it also needs a decision id that exists. Otherwise it exits 1 and says which of these failed |
| Wiring that does not refuse | Not applicable | On request (`check --probe`, never as part of a plain `check`), the phase tool starts each declared entry point's probe once per declared mode with no receipt in place. The probe passes only when the spend check saw the call (under the probe it writes a marker the phase tool named and always refuses) and the launcher exits with the check's own refusal code, passed on. A launcher that calls the check, ignores the answer, goes on and exits with some other code does not pass. A pass is recorded with a digest of the launcher's declared paths and the modes declared when it ran, so declaring a new mode leaves no pass for it, and the transition into Verify, where a paid run is first allowed without a decision id, refuses while a declared entry point has no pass for its paths as they are: that transition is the enforcement point (S0.5). What a probe cannot see is a launcher that passes the code on and dispatches anyway. The command prints what it is about to start, because the probe of a launcher that does not ask is a real launch: the adopter's probe command has to be one that is safe to start (D10) |
| A rehearsal is a trial | Not applicable | A rehearsal is recorded from a trial of the log: the same home, the same rerun command |

What a receipt establishes: that the declared rehearsal command exited 0, for that
request, on those assets, with the declared paths as they were. Whether the rehearsal is
free, and whether it replays recorded provider replies, is what the adopter's command
does; the phase tool cannot see it.

### Phase 5: phase work on a branch the phase does not know (issue 55, parts 2 and 5)

| Part of the issue | Today | After |
|---|---|---|
| Registration | `branch --set` writes one name to `STATE.md`. No command compares it with the branch that is checked out | `branch --register <branch> --phase NN` adds a branch to the phase's list; `branch --set` keeps working and registers the name it sets |
| What `status` says | The branch that is checked out, and whether it is dirty | Where the project turns the branch check on (D21): also every local branch that holds commits of its own (on neither the base branch nor any other registered branch of the phase; a branch is never subtracted from itself) to the phase's folder or to a file a plan of the phase names, and whether each is registered |
| The gates | `advance` and `complete` judge the checkout they run in | With the check on, they exit 1 while such a branch is unregistered. A registered branch is listed and does not block. Registering is the remedy and the record; the refusal has no other override (D20). Finding the branches is the phase tool's (git); "a branch with commits to the phase's paths is registered, or a trial names it" is a rule |
| Supervisor review | `implement.md` says the supervisor coordinates scope and commits | The round check the supervisor already runs after every coder round (`codex_gate.py`) also runs the checks over the round's diff as it stands in the working tree, untracked files included, since it runs before anything is staged (`implement.md`, section 2.3, then 2.6). It prints one line that says so and appends it to a round log in the phase's evidence folder; `implement.md` asks for the diff to be read before a delegated fix is accepted |

### Phase 6: the checks are installed (issue 54, part 5; issue 55, part 3)

| Today | After |
|---|---|
| dev-tools ships no hook. The only check outside a session is the optional pull-request job, `examples/components-check.yml` | A hook unit: a commit hook that runs the staged index check, the search requirement, the branch check where the phase workflow is there, the rules check where the project has rules and says to run it at a commit, and the commands the project lists as its own |
| Nothing is installed in a clone | One command points the clone's hooks at the delivered folder. It refuses to replace hooks the clone already has, and prints the line to add to them instead |
| A clone without the hooks looks like any other | `handoff.py doctor` (and so `takeover`) reports it |
| A commit made with `--no-verify` is not seen again | The pull-request job runs, over the range, the checks a range can be judged by: the index check, the search requirement, the project's rules, the project's own commands. The branch check is not one of them: it is about branches a clone holds and has not pushed, which a pull-request runner cannot see (review `plan-r3`, F14). It is held where it can be, at `advance` and `complete` in that clone |
| GND is something a project installs if it wants the optional rule check | The hook's install command, `handoff.py doctor` and the machine check each say whether GND is there and recent enough for the requirements the project turned on, with the install line. `adopt-devtools` installs it as a step the user can decline; a project that declines keeps the requirements off (D22) |
| `adopt-devtools` and the example configs do not mention hooks | Both deliver the hook unit and the pull-request job, and the milestone example takes the component index, which it declines today (`examples/milestone-project.devtools.toml`, line 22): a hook with no index to check holds nothing. `adopt-devtools` runs the install command and turns `require_search` on, each as a step the user can decline (D9) |

## 3. Dependencies and artifact homes

### Baseline, observed on 2026-11-28 at `d878631`

Observed on this machine (macOS, Python 3.14.4).

| Issue | Command, or what was read | Observed |
|---|---|---|
| all | `uv run --no-project --with pytest python -m pytest tests -q` | `605 passed, 3 skipped in 303.59s (0:05:03)`, exit 0. The output lives outside history |
| all | `python3 devtools/build_plugins.py --check` | exit 0 |
| all | `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict` | exit 0 |
| all | `python3 devtools/release_plugins.py status` | `version in the tree: 0.1.9`, `released: 0.1.9 (plugins-v0.1.9)`, `no change since the last release`, exit 0 |
| 39 | `components_index.py review` | 12 rows under "Components nothing in the package imports", which is every component. 4 rows under "Flow steps that no earlier step imports": `subsystem.release` (1), `subsystem.rule_check` (2), `subsystem.phase_status` (1) |
| 39 | `components_index.py show components.index` | `- uses: (none)`, `- used_by: (none)` |
| 39 | `git grep -n -E "spec_from_file_location\|runpy\.run_path"` and the `subprocess` calls that start a Python script, over `devtools` and `skills` | Seven loads of another file, and one script that starts itself (`skills/milestone/process-phase/scripts/review_tool.py:560`, found by review `plan-r1`; a load of the file itself is no edge and no lead). Three build the path from `__file__` and literals: `devtools/release_plugins.py:35` to `build_plugins.py`, `devtools/from_gsd.py:49` to `sync.py` (added by `issue-sweep`, after the issue was written), `skills/phase/process-phase/scripts/phase_tool.py:1064` to `coder_pool.py` (through `script`, a name bound once inside the function `track_cap` from `SCRIPT_DIR`, itself bound once at module level). Three build it from a setting: `skills/components/scripts/rules_check.py:416` (`SETTINGS['index_script']`), `:692` and `:818` (`SETTINGS['phase_script']`). The first two reach `subprocess.run` through the file's own wrapper `run()` (line 405), so a reader of calls by name sees them only if it follows such a wrapper (phase 1 spec, D8). One runs a project's own file named by a setting: `phase_tool.py:1299` |
| 40 | `handoff.py`, `_snapshot_text` (lines 718 to 757) and `takeover` (lines 1042 to 1143), read | As issue 40 says: bullets for the first 25, the `ignored-rest` line for the others; `takeover` matches each bullet with `_BULLET`, reads the cut line with `_CUT`, and counts what it cannot read. Not run for this plan |
| 40 | `grep -c "^def test_" tests/test_handoff.py` | 83 |
| 54 | `git grep -n -i -E "pre-commit\|PreToolUse"` over `skills`, `devtools`, `examples`, `agents` | No line. dev-tools ships no hook of git or of either tool |
| 54 | `grep -n receipt skills/components/scripts/components_index.py` | No line. `search` writes no receipt. It does write the index's cache |
| 54 | `phase_tool.py`, `check_plan_reuse` (line 917), read | `searched:` and `external:` each need some text; `reuse:` needs an id the catalog has, or a `new_component:` line. Nothing ties the text of `searched:` to a search that ran |
| 54 | `examples/components-check.yml`, read | One job, on `pull_request`: `components_index.py changed --base … --strict` |
| 54 | `skills/milestone/process-phase/references/spec-note-contract.md`, section 6, read | The milestone workflow's reuse table is prose in a spec. No script reads it |
| 55 | `grep -n -E "paid\|spend\|rehears" skills/phase/process-phase/scripts/phase_tool.py` | No line |
| 55 | `grep -n phase_branch` in the same file | Lines 1703 to 1718 only: `cmd_branch` writes and prints it. No other command reads it, so nothing compares it with the branch that is checked out |
| 55 | `references/discuss.md` section 5, `references/implement.md` section 1, the `CONTEXT.md` and `PROVE.md` templates, read | "A paid pipeline run is never the prototype", the 3x stop rule and "Spend beyond codex and review runs … is a `checkpoint:decision` task" are sentences. The CONTEXT template has no field for where prototypes live. `check_prove` (line 1454) checks the cells of the method record and nothing about where its evidence is |

### Trials of 2026-11-28 and 2026-11-29

Three trials, at no cost, with GND 0.5.1 as installed on this machine. Each ran on
hand-made facts or on a throwaway checkout in the session's scratch folder; nothing of
them is in the repository, and they are not evidence a phase may cite. Each phase's spec
reruns what it relies on.

| Trial | What ran | Observed |
|---|---|---|
| The phase 3 check as rules | Two guarded rules (an added module has a decision that cites a receipt, or an override; the cited receipt does not list the module), built into a model and judged through `rules_check.py`'s own `model`, `population`, `judge` and `findings`, unchanged, over seven hand-made cases | All seven as expected: accepted for a search before the module, for nothing added and for an override; violated, with the right rule and remedy, for no decision, for a decision that cites no receipt and for a receipt that lists the module; against a base, one binding marked standing and one new. One `gnd check` took about 0.6 seconds |
| A hand-off note read into facts | `handoff.py write` on a throwaway checkout with ignored files; prose written into "Outside git"; `gnd extract` for the bundle; the agent wrote the population and the sidecar by the `gnd-extract` skill; `gnd verify`; the same after editing a count in the note; three rules judged over the extracted facts and what a receiving folder held | `gnd verify` exit 0 (three paths, three counts, one path "not needed", one running job). After the edit: exit 3, `extraction:binding-mismatch`. A complete folder: accepted. A folder missing `data/` and one of two run folders: two violations, naming `data/` and `runs/` (3 counted, 2 there), each with its remedy; the path the prose waved off was not reported |
| A trial as a GND experiment | `gnd exp init` with three questions; `validate`; `close` with no conclusions; `close` with two of three answered; `close` with all three, each citing a file of the folder | Exits 0, 0, 14, 14 (`forgotten-question` names the third), 0 |

Run again on 2026-11-29 with GND `v0.5.2`, installed from its tag: the same results for
all three.

What review `plan-r3` showed the first trial did not: it went through `judge` without
diagnostics. `rules_check.py check` and `test` ask for `--guarded-diagnostics` where GND
offers it, and for a model with an `any_of` rule GND 0.5.1 and 0.5.2 then write report
version 17, which the script refuses ("gnd wrote report version 17; this script reads
version 16 here"; reproduced with both versions). So the override rule, as tried, does
not yet run through either shipped command. And `gnd exp init` was given
`--kind analysis`; with its default kind, `codegen`, the same conclusions do not close
(exit 14, `unmet-conformance`; reproduced).

What they do not show: how well another agent extracts (the agent wrote the prose it then
read); `gnd compose`, which GND offers for joining populations and was not used (a script
merged the facts); any of this at a GND older than 0.5.1. `docs/release-notes.md` puts
`negate`, `where` and `any_of` under 0.4.0, the release dev-tools' CI installs; that was
read, not run. `skills/components/references/rules.md` still says an antecedent "has no
'not' and no 'or'", which was true of the release it was written against.

**Inherited claims, not observed.** What happened in the downstream repository of issues
54 and 55 (the 370-line scorer, the two side branches, about $150 over five paid runs, 20
integration defects, the later audit's 7 critical and 10 major findings). Issue 40's "516
in-memory scenarios". The eight review rounds issue 40 lists are in the records of
`component-index` and were not reread line by line for this plan.

**What the adopter of issue 55 already had** (an `experiments/` folder with replay entry
points, an offline stress runner, advisory pull-request checks) is that project's own.
dev-tools ships none of it, and this plan ships the slots that name it, not the tools.

### What the index says

- Searches (the words, and what came first):
  - "import graph edges uses used_by": `components.index`, with `module_graph`,
    `component_graph`, `direct_edges`, `facts`.
  - "run another script subprocess runpy": nothing that reads such a call; the hits are
    the scripts that make one.
  - "ignored paths hand-off note inventory" and "takeover ready check ignored":
    `handoff.notes`, with `ignored_inventory`, `takeover`, `check_note`, `_one_line`.
  - "git hook pre-commit install" and "write settings.json hooks claude": nothing that
    installs a hook. `devtools.from_gsd.hook_files` finds another tool's hooks in a
    settings file, to report them.
  - "search receipt record": the sync's receipt (`sync.copies`), which records what an
    apply delivered. A different thing with the same word; phase 3 names its file
    otherwise.
  - "delegation brief coder": `phase.coder_pool`, `review.rounds` (a review brief with a
    digest of every file, which is the nearest thing to a checked brief).
  - "register branch phase": `phase.state` (`branch`), `handoff.notes` (`default_base`).
  - "paid run spend budget rehearsal": `phase.codex_gate`, which holds a coding round to
    an allowlist and a line budget. Nothing about spend.
  - "prototype prove method record evidence": `phase.state`, with `check_prove`,
    `evidence_problems`, `check_plan_reuse`.
  - `git grep -n -i experiment -- skills agents`: no skill, reference or script about
    experiments or trials. The milestone workflow's spec contract has a section "An
    experiment, recorded before it runs"; the phase workflow has the prove step alone.
    GND has one (`gnd exp`), which is likely the skill the owner's second message meant.
  - "rules gnd check facts": `components.rules` (`rules_check.py`): `model`, `population`,
    `judge`, `findings`, `check --phase`, `test`. It is the judge phases 2 to 5 use.
  - "duplicate detector same name": `components.index`; the same-name group of `review`.
- **What exists and is adapted, not rebuilt:** `rules_check.py`, the facts document and
  the rules file, which carry every judgement of phases 2 to 5; GND's own `gnd exp`,
  `gnd extract` and `gnd verify`, which are used and not rebuilt; the import reader and the graph (phase 1);
  the inventory and the `ignored-rest` line, which already is the form phase 2 extends
  (phase 2); `changed`, its base snapshot and the same-name group of `review` (phase 3);
  `require_dec`, `check_prove`, `merge_base` and `changed_paths` of the phase tool
  (phases 4 and 5); `codex_gate.py` (phase 5); the sync's units, `after_apply` and its
  report of units a project has not taken, and `handoff.py doctor` (phase 6).
- **What is new:** a reader of run-time loads; receipts and decision records; the
  rehearsal commands; branch registration; the hook unit and its install command; the
  fact types and the starter rules of phases 2 to 5; the hand-off note's facts file and
  the model its prose is read against.
- **The index is current for most of what this plan relies on.** `review` lists 2 of 12
  entries as older than their code: `handoff.notes` (6 commits) and `sync.copies` (5).
  Phase 2 changes `handoff.py` and rereads its entry. This plan relies on the code it
  read, not on those two entries. A review of the whole index (the components skill's
  Review mode) stays offered, as `issue-sweep` left it (J7); it is the owner's to accept.

### What the code depends on

The standard library, `git`, and for `rules_check.py` an installed GND, as today.

**GND becomes a dependency of every requirement phases 2 to 5 add** (X8, D22). A project
that turns none on needs nothing new. The version each phase needs is fixed by its spec
from a run, not from the release notes, and is the latest tag on GitHub when the spec is
written (D26, ruled): today `v0.5.2`, a tag and not on PyPI, so every install line names
the tag. dev-tools' CI and `ci_local.sh` pin 0.4.0; phase 2, the first to need GND,
moves both pins and `.devtools/project.md`'s gate table to the tag it ran, and makes
`rules_check.py` read the reports that tag writes (version 17 with diagnostics). `gnd exp`, `gnd
extract` and `gnd verify` need no extra; `rules_check.py test` uses the `synth` extra for
its generated cases, as today. GND needs Python 3.11; `handoff.py` keeps running on 3.9
(D23). Phase 6 adds a use of git's `core.hooksPath`.

**What dev-tools asks of GND.** GR-D13 (gnd-public issue 357), for phase 4. No phase
waits for it: D25 says what the phase tool keeps until GND has the fields.

### Artifact homes

| Artifact | Home |
|---|---|
| Plan, specs, the issues as read, review rounds | `.planning/milestones/held-by-checks/notes/` |
| Records | `.planning/milestones/held-by-checks/NNN-<scope>.md` |
| A pull request's review rounds | `.planning/reviews/pr-<number>-r<round>/` |
| Tests | `tests/test_tools.py` (the index tool, the phase tool), `tests/test_index_cache.py`, `tests/test_handoff.py`, `tests/test_own_index.py`, `tests/test_sync.py`, `tests/test_plugins.py`; a new file where a phase's spec says so |
| The component entries | `.devtools/components/`, edited and regenerated with `write` in each phase |
| Pages and skills | Section 5 |

### Phase dependencies

| Phase | Depends on | Why |
|---|---|---|
| 1 (run-time loads) | the plan gate | |
| 2 (the note's inventory) | phase 1 recorded; D11, D12, D20, D22, D23, D24 ruled (D26 is) | No code of phase 1. Both rebuild `plugins/` and regenerate the index pages |
| 3 (receipts, the staged check, the brief check) | phases 1 and 2 recorded; D6, D7, D8, D13, D19, D20, D22 ruled | The same script as phase 1; one phase is open at a time (K10) |
| 4 (trials, rehearsal receipts) | phase 3 recorded; D8, D10, D17, D20, D22, D25 ruled (D16 and D18 are) | Phase 3 edits `check_plan_reuse` in the same script; the override form is shared |
| 5 (branch registration) | phases 3 and 4 recorded; D20, D21, D22 ruled | The same script; the round check uses phase 3's working-tree view |
| 6 (the hooks) | phases 3 and 5 recorded; D9, D15, D20, D22 ruled | It hangs their commands on the commit |
| Close | phase 6 | |

No cycle. Phase 1 needs no ruling beyond the plan gate and its own spec, and is not touched by the amendment of 2026-11-29; phase 2 needs D11, D12, D20 and D22 to D24. Each row names every ruling the phase uses itself, also one an earlier phase needed. A
ruling that is still open blocks only the phases this table names for it.

## 4. Phases, deliverables, named criteria and inherited residuals

Seven parts: six phases and the close (eight if the phase 4 spec splits it). The order answers Q1 of the `issue-sweep` close as
a proposal: 39 first, then 40.

### Phase 1: the index sees a script that runs another

*Issue:* 39. *Outcome:* a run-time load between two modules of the index is an edge the
graph, `facts` and `review` hold.

*Deliverables:*

- `skills/components/scripts/components_index.py`: a reader of run-time loads from the
  source; the edges in the generated lines, the graph page, `show`, `facts`, `review` and
  `changed`; the cache holds what the reader found;
- tests in `tests/test_tools.py`, `tests/test_index_cache.py` and `tests/test_own_index.py`;
- `.devtools/components/`: the entry of `components.rules` states, in the new field, the
  two loads the code does not show; the three subsystems' `notes:` are corrected;
  regenerated;
- `skills/components/SKILL.md`, `references/build.md`, `references/review.md`,
  `references/rules.md`; `docs/components.html`, `docs/rules.html`;
- the plugins rebuilt under a new version.

*Criteria:*

- P1.1. Each of the three kinds of call, with a path built from `__file__` and literals,
  gives the edge (C1).
- P1.2. A path the script cannot read (a setting, an argument, a name bound twice) gives
  no edge and one lead in `review`, with file and line.
- P1.3. `facts` holds the loads as their own fact type. The type is declared in every
  project, with no rows where there is no load, so a rule about it can be tested after
  the last load is gone; that one declaration is the only difference from the document
  written at `d878631`, and it is an exception to S0.1 the spec's D2 names.
- P1.9. A list handed to a program that is not Python (`["cat", path]`) gives no edge and
  no lead; a module that starts itself gives neither; `search` and `write` run over a
  cache holding the new rows.
- P1.4. In a project with no load, the catalog, the graph page and every module page are
  byte for byte what `write` gives at `d878631` (S0.1).
- P1.5. A component another one runs is not listed as imported by nothing; a flow step an
  earlier step runs is not listed.
- P1.6. A statement of a load in an entry is refused when its target is unknown, or when
  no module of the component has a load the script could not read.
- P1.7. A cache written before this change is not read.
- P1.8. dev-tools' own index: three edges read from the code, among them `phase.state`
  to `phase.coder_pool` through a name bound inside a function; two stated; 0 rows under
  "Flow steps that no earlier step imports or runs", a heading that must be there.

*Spec:* `notes/phase-1-spec.md` (draft, with its own decisions D1 to D8).

### Phase 2: a hand-off note's inventory is data

*Issue:* 40. *Outcome:* `takeover` cannot be made to read as ready by anything written
in a bullet.

*Deliverables:*

- `skills/dev-handoff/scripts/handoff.py`: the facts file `write` produces and the line
  of the snapshot that names it with its digest; its reader, which replaces the bullet
  reading in `takeover`; the functions that only the bullet reading used are removed; the
  facts of the receiving checkout; the call to the rule check where GND is there, and
  the line that says it did not run where it is not;
- the hand-off model (the fact types a note's prose is read against) and the starter
  rules about a hand-off, with their examples; where they live is the spec's (a unit both
  `handoff.py` and `rules_check.py` can find without importing one another, S0.2);
- `skills/components/scripts/rules_check.py`, in this phase and not left to phase 3
  (review `plan-r3`, F2): a way to judge a population it is handed, with its vocabulary
  and the rules of one kind, where today `check` reads the index's facts and
  `check --phase` a phase's plans and a rule may be `about` components or plans only
  (line 318); `test` over the hand-off rules with no phase tool there; the report
  versions the pinned GND writes, with and without diagnostics (F1). `handoff.py` starts
  it by a path from a setting. A project that took the hand-off skills and not the
  components skill has no rule check: `takeover` says the rules did not run;
- `.github/workflows/gates.yml`, `devtools/ci_local.sh`, `.devtools/project.md`: GND at
  the tag the phase ran (D26);
- `skills/dev-handoff/SKILL.md` and `skills/dev-takeover/SKILL.md`: the extraction step on
  the leaving side and the verification on the receiving side, by GND's own skill;
- tests in `tests/test_handoff.py`: each case of the eight rounds issue 40 lists, kept as
  a regression case; the round trip over generated paths; the old-note cases;
- `skills/dev-handoff/references/handoff.md`, `skills/dev-handoff/SKILL.md`,
  `skills/dev-takeover/SKILL.md`, `docs/handoff.html`;
- `.devtools/components/`: `handoff.notes` reread and regenerated;
- the plugins rebuilt under a new version.

*Criteria:*

- P2.1. The facts file holds every ignored path with its kind and file count, for a
  path that holds a backtick, a line break, a Unicode line separator, `-->`, the text of
  a snapshot marker, or bytes that are not UTF-8 (a JSON string cannot hold such bytes
  as they are; the spec fixes the encoding and the round trip tests it). `write` itself
  must get such a path into the note: today a path that is not UTF-8 reaches the note's
  text as a surrogate and encoding it raises `UnicodeEncodeError` (reproduced through
  `_one_line`; review `plan-r3`, F6), so the case has such a path among the first 25
  bullets, and `write` exits 0 and prints it escaped.
- P2.2. `takeover` reads the facts file with the JSON parser. With the bullets deleted,
  edited, reordered or forged, `missing_ignored`, `missing_keys`, `unlisted_ignored` and
  `ready` are the same. Such an edit changes the note's bytes, so prose facts extracted
  before it no longer bind: a `waived_ignored` entry shown before is gone, and the
  report says the prose facts do not bind (P2.9).
- P2.3. Round trip, from git's output: files with generated names are created in a
  repository, and what `takeover` reads is what git reported, byte for byte. The helper
  that reads git today strips its output and decodes it as text (`_git`, line 173:
  a leading space is lost, a carriage return becomes a newline, a byte that is not UTF-8
  raises), so the inventory is read from git as bytes, NUL-separated and unstripped, and
  the test includes a leading space, a carriage return and such a byte where the
  filesystem can hold them (C2).
- P2.4. A note with no facts file: not ready. Two old notes that differ only in
  their bullets give the same report, with the count the note states or none (D11). A
  facts file whose digest is not the one the note names, and a note that names none: not
  ready (D12).
- P2.8. One fixture, asserted three ways: with no GND on the path, with a GND whose
  report the rule check does not read, and with no rule check in the project,
  `takeover` reaches the same `missing_ignored`, `missing_keys`, `unlisted_ignored` and
  `ready` as with a working GND, prints one line saying the rules did not run and why,
  and runs on Python 3.9 (D23).
- P2.9. With GND, in the same fixture: the hand-off rules are judged, and each of the
  three has an example it fails on and one it passes on. A listed path that is absent
  and that verified prose facts wave off is in `missing_ignored` and also in
  `waived_ignored`; `ready` is what it is without the waiver. Prose facts whose sidecar
  does not bind to the note as it is (the note was edited, the sidecar is absent) are
  not used, and the report says so (D24).
- P2.11. In a new clone: a valid extraction whose sidecar names another document (an
  older copy of the note beside it) is not used, though `gnd verify` exits 0 on it; an
  extraction with no bundle beside it is verified against a bundle `takeover` builds
  from the shipped model, and one whose projection digest is not that bundle's is not
  used. Each case says why in the report (review `plan-r3`, F5).
- P2.12. `rules_check.py` judges a hand-off population through its command, not through
  its helper functions, with diagnostics on, at the pinned GND, for a rule set that
  holds a `negate` and an `any_of` (F1, F2).
- P2.10. `check` on the leaving side reports a note at level 3 whose prose was not
  extracted, as a finding of the severity the spec fixes; `write` exits as today either
  way. Extracting is the agent's act: under S0.5 it is advice, and what a check holds is
  that unverified prose excuses nothing.
- P2.5. An older `takeover` (the script at `plugins-v0.1.9`) reading a new note does not
  read it as ready when a carried path is missing. A missing key file alone stays ready,
  in both versions, as `tests/test_handoff.py` asserts today; the case runs the old
  script over a new note with 3 paths and with 30 (S0.6).
- P2.7. `takeover` refuses nothing: "not ready" is a report a person acts on, with the
  bullets in front of them. Where the leaving machine is gone and an old note cannot be
  written again, that report is the whole of it, so S0.5's override does not apply.
- P2.6. The uncommitted list of a note, written escaped since `22d6258`, has a test that
  names a file with a line break (the `component-index` close's residual, Q11): it is in
  the function this phase rewrites.

*Spec:* an outline until phase 1 is recorded and D11, D12, D20 and D22 to D24 are ruled.

### Phase 3: a search leaves a receipt, and a commit and a brief are judged against it

*Issue:* 54, parts 1 to 4. *Outcome:* in a project that sets `require_search`, new code
with no recorded search fails the same command at a commit and at a pull request.

*Deliverables:*

- `components_index.py`: `search --record`; the decision record and its reader; the
  three views; `facts` for a view, with the fact types of a change, the receipts, the
  decision records and the overrides; the brief's facts; the same-name lead for what a
  change adds; two settings (the requirement, and the number of added lines from which a
  grown module needs a decision). `changed` keeps its own checks as they are and, with
  the requirement on, exits by the rule check's verdict as well;
- `rules_check.py`: the three views; the starter rules of the search requirement and of
  the brief, each with its examples; exit 2 kept apart from exit 1 for every caller;
- `skills/components/references/rules.md`: the fact types, the starter rules, and its
  account of what an antecedent can say, corrected against the GND the phase pins;
  `README.md` and `docs/rules.html`, where the rule check is called optional and a trial;
- `.github/workflows/gates.yml`, `devtools/ci_local.sh` and `.devtools/project.md`, if
  the phase needs a later GND than 0.4.0;
- `phase_tool.py`: `check_plan_reuse` looks up the receipt ids of `searched:` where the
  requirement is on;
- tests in `tests/test_tools.py`;
- `skills/components/SKILL.md` (Consult step 7 and "Record the decision"), the phase
  workflow's `references/implement.md` (the brief and the coder command lines) and
  `references/plan.md`, the milestone workflow's `references/spec-note-contract.md`
  (the reuse table names receipts) and `references/agent-delegation.md`;
  `examples/components-check.yml`; `docs/components.html`;
- the plugins rebuilt; the index regenerated.

*Criteria:*

- P3.1. `search --record` writes one receipt and prints its id; without the option
  `search` writes no receipt (S0.1).
- P3.2. With the requirement on, `changed --staged` and `changed --base` exit 1 for an
  added module with no decision record, and for a module grown past the setting; 0 with a
  decision record whose receipts exist and were written at an ancestor commit, or the
  commit the change sits on (C3). Each of the three views of section 2 has its own case:
  staged, working tree, and a range judged commit by commit. A module that grew past
  the setting and has no component fails for the missing component even with a decision
  record and receipts (O54.3).
- P3.3. For an added module, a receipt that lists the module among those of the
  checkout the search ran in does not satisfy the check; one that does not list it
  does. Not seen, and said so in the skill text: a module staged and then removed from
  the working tree before the search, and a search run in a second checkout. For a
  grown module no order is claimed (D19).
- P3.4. An override excuses the files it names and is printed; an override that names a
  decision id `DECISIONS.md` does not hold is refused where that file exists.
- P3.5. The brief check exits 1 for a brief with no data line, for one that names no
  decision record, for one that names a record that does not exist, for one whose record
  cites no receipt or a receipt that does not exist (review `plan-r3`, F7: C3's "a brief
  that names no recorded search"), and for one whose record names none of the files
  the line allows; 0 otherwise, printing the brief's digest; and 0 with one `skip:` line
  where the requirement is off. Each coder command line of `implement.md`, the first
  send and the resume, is run with a stand-in coder that prints the digest of what it
  received, and that digest is the checked one.
- P3.6. The staged check prints a lead for an added public name another component
  defines, and for an added name with a different spelling whose words match another
  component's `verbs:`; its exit does not depend on leads.
- P3.7. `changed --staged` in dev-tools' own repository runs in under two seconds with a
  warm cache, the start of GND included (a commit hook that is slow gets skipped; the
  figure is measured, and reported as measured; one `gnd check` took about 0.6 seconds in
  the trial).
- P3.8. Each starter rule carries an example it must fail on and one it must pass on,
  and `rules_check.py test` exits 0 over them and 1 with a rule's consequent removed.
- P3.9. With the requirement on and no GND on the path, or one without what the rules
  use, the check exits 2 and names what to install; with the requirement off it prints
  nothing about GND and exits as at `d878631` (S0.1, C3b).
- P3.10. Built in git, not in hand-made populations, and run through the staged view
  and the per-commit view: a commit holds a module with no decision; the next adds a
  second. Judged against its parent, the second commit is refused for the second module
  alone, and the first is standing, because both populations hold it (section 2). The
  first commit, judged against its own parent, is refused for the first: a range that
  holds both fails on it, whatever a later commit does.
- P3.12. The starter rules run through `rules_check.py check` and `test`, with
  diagnostics, at the pinned GND: the override rule, which is an `any_of`, among them.
- P3.11. A project that amends a starter rule's remedy, or switches a rule to `should`,
  sees its own text and a warning in place of a failure; a project that deletes a
  starter rule is told so by the check, once per run, while the requirement is on.

*Spec:* an outline until phases 1 and 2 are recorded and D6 to D8, D13, D19, D20 and D22 are ruled.

### Phase 4: trials are organized, and a paid run needs a rehearsal

*Sources:* the owner's request; issue 55, parts 1 and 4. *Outcome:* a phase's trials are
in one home with a log `check --prove` reads, and in a project that declares a paid entry
point the launcher's one call refuses a run that was not rehearsed on this code. The spec
may split this into two phases (the prove step, then the spend check); the plan keeps
them together because a rehearsal is a trial.

*Deliverables:*

- the trials of the prove step: `templates/PROVE.md` (the trial log, and the trial each
  method-record row names), `templates/CONTEXT.md` (the home), `references/discuss.md`
  section 5 rewritten where D17 rules, `check_prove` in `phase_tool.py`, `trial --new`
  and `trial --close` in `phase_tool.py`, which start `gnd exp init` and `gnd exp close`
  (D25), the trial log's file, the phase tool's facts for the rule check (trials,
  receipts, the step, decision ids), the starter rules of the prove step and of the
  spend check with their examples, the text D16 rules (a
  reference of `process-phase`), the phase workflow's `process-phase/SKILL.md`, whose
  Step 1 says today "The prototype measures once" and is the first file an agent reads,
  and the line for the project's instruction file that `adopt-devtools` and the example
  configuration carry;

- `phase_tool.py`: the settings for paid entry points; `rehearsal --record` and
  `rehearsal --check`; the probe in `check`; the prototype-home field in `check --prove`;
- `templates/CONTEXT.md` (the field), `references/discuss.md` section 5,
  `references/implement.md` (the 3x stop rule and the spend line cite the check),
  `references/verify.md`; `examples/phase-project.devtools.toml`; `docs/phase.html`;
- tests in `tests/test_tools.py`, with a paid entry point that is a script of the test;
- the plugins rebuilt; the index regenerated.

*Criteria:*

- P4.1. `rehearsal --record` writes a receipt only when the rehearsal exits 0, and
  refuses a checkout with uncommitted changes to the declared paths, a rehearsal on
  fewer assets than the declared minimum, and one that names no trial of the log.
- P4.2. `rehearsal --check`: 0 with a matching receipt at Verify; 1 with none; 1 after a
  declared path changed; 1 for a mode the receipt does not cover; 1 before Verify without
  a decision id that exists; 0 before Verify with one; 1 for a receipt that covered
  fewer assets than the minimum now declared; 0 with no receipt and D8's override
  record, printed (C4, D20). Each refusal says which.
- P4.3. The probe, once per declared mode: an entry point that asks on a first run and
  not on a resume is an issue; one that exits non-zero for another reason, without the
  check having seen the call, is an issue; one that asks, ignores the refusal and exits
  with a code that is not the check's is an issue; one that asks and passes the
  refusal on in every mode is not. One that asks, goes on, dispatches and then exits
  with the check's own code looks the same to the probe as one that stopped (section 2
  says so; review `plan-r3`, F13): the criterion's fixture shows the probe passing it,
  and the phase's record names it as what a probe cannot see. A plain `check` starts
  nothing. The transition into Verify exits 1 while a declared entry point has no
  recorded pass for its paths and for each mode now declared: a mode added to the
  settings after a pass leaves that mode without one.
- P4.4. `check --prove` fails a method record whose evidence folder, or a trial whose
  folder, is outside the home CONTEXT names.
- P4.6. `check --prove`: 0 for a log of three trials of which one held and is named by
  the method record; 1 for a row that names no trial of the log; 1 for a trial marked
  paid with no decision id that exists; 1 for a trial with no rerun command; 1 for a
  method-record row that names a dropped trial (C4b).
- P4.7. The boundary between the two forms is in the file, not in the phase's status: a
  `prove.md` written from the new template carries a format line, and one without it is
  judged by the rules of `d878631`, against the old header kept in the script (today the
  expected header is read from whichever template is installed, `phase_tool.py` line
  1461, so a new template would misread an old record). Fixtures on both sides: an old
  record in a phase at `context_approved` and in one past it; a new record whose log was
  removed, which fails. A phase whose CONTEXT names a home for trials, as the new
  template does, needs the new form: an old-form `prove.md` copied into it fails. An
  old-form record is accepted only where CONTEXT names no home, which is every phase
  begun before the update and, knowingly, a new phase that someone begins from the old
  CONTEXT too (S0.1, S0.6).
- P4.8. The rewritten sentences of `discuss.md` each name what prompted them: the
  owner's request, or the run issue 55 describes.
- P4.5. With no paid entry point declared, `check --all`, `check --prove` and `advance`
  print and exit as at `d878631` for the fixtures the suite has (S0.1).
- P4.9. `trial --new` makes the folder under the home CONTEXT names and appends one row
  with the next id; it refuses where CONTEXT names no home; the branch that is checked
  out and the list of local branches are the same before and after (C4b).
- P4.10. `trial --new --branch` creates one branch, named by the one pattern, from the
  phase's branch, and writes it in the row; `trial --close` writes the result and kept
  or dropped, and refuses an id the log does not have.
- P4.11. `check --prove` exits 1 for a trial row with a branch that does not exist and
  no result, and for a local branch of the trial pattern for this phase that no row
  names.
- P4.12. `status` names the branch of a dropped trial while the branch exists, with its
  row in place and no commit of its own to the phase's paths, and names an empty branch
  of the trial pattern that no row holds. Both with the branch check of phase 5 off.
- P4.14. `phase_tool.py check --all` prints a note, and exits as it did, for a project
  none of whose instruction files holds the pointer line; a new project made from the
  phase example has it. The note is a new line with default settings: a named exception
  to S0.1.
- P4.19. An upgrade, tested: a phase-workflow project synced at 0.1.9, no setting
  changed, no paid entry point, no GND installed, begins its next phase from the updated
  templates. `check --all`, `check --prove` and `advance` exit as at `d878631`;
  `trial --new` does what D25 rules for a machine with no GND, and nothing in the phase
  is refused for want of GND (review `plan-r3`, F10).
- P4.13. The log round-trips a description and a rerun command that hold a pipe, a
  backtick and a line break (S0.7).
- P4.15. `trial --new` leaves a folder `gnd exp validate` accepts, with the question as
  given and the kind the spec names, and `gnd exp close` exits 0 on it once its
  questions are answered (with the default kind it would not). With no GND: as D25
  rules; proposed, a row marked as having no experiment, a plain folder, and one line.
  If the command stops between the folder and the row, the next `trial --new` and
  `status` name the folder with no row.
- P4.16. `trial --close` records nothing and exits non-zero while `gnd exp close` exits
  14 (no conclusions; a question with no resolution; an answer citing a file outside the
  folder) or 3 (a file it cannot read), each with its own line; it records kept or
  dropped, and the SHA-256 of the conclusions, when it exits 0. What the row's "closed"
  means is that past act. `check --prove` fails: a closed row whose experiment does not
  close now; a closed row whose conclusions are not the ones it closed on; an experiment
  folder under the home with no row; a row marked kept whose every answer is
  `unanswered`; a method-record row citing a trial that is open, dropped, or kept with
  no answered question. An open row whose conclusions are complete is not a failure: it
  is a trial nobody closed yet, and it cannot be cited (review `plan-r3`, F12).
- P4.17. Each rule of the prove step and of the spend check has an example it fails on
  and one it passes on; the refusals of P4.2 and P4.6 are those rules' verdicts, and
  each prints its rule's remedy.
- P4.18. If GND gains the fields GR-D13 asks for before the phase's spec is approved,
  the spec says which of the row's columns move into the experiment; if not, the row
  keeps them and the close record carries the request as open (Q6).

What the checks cannot see: a trial that was suggested and never registered, left
nothing in the repository and is cited by no method-record row. Running `trial --new`
when a trial is suggested is the agent's act: under S0.5 that half of the owner's ruling
is advice, in the prove step's text and the instruction file. What a check holds is that
nothing unregistered can be cited as evidence, and that a branch made for one is named.

*Spec:* an outline until phase 3 is recorded and D8, D10, D17, D20, D22 and D25 are ruled (D16 and D18 are).

### Phase 5: phase work on a branch the phase does not know

*Issue:* 55, parts 2 and 5. *Outcome:* work for a phase cannot sit on a side branch
without `status` naming it and `advance` refusing.

*Deliverables:*

- `phase_tool.py`: `branch --register`; the list in `STATE.md`; the branches `status`
  reports; the refusal in `advance` and `complete`;
- `codex_gate.py`: the commit checks after a round, and the line that says they ran;
- `references/implement.md` (section 2.3 and the supervisor's acceptance of a fix),
  `references/orient.md`, `templates/planning/STATE.md`, `templates/SUMMARY.md`;
  `docs/phase.html`;
- tests in `tests/test_tools.py`;
- the plugins rebuilt; the index regenerated.

*Criteria:*

- P5.1. `branch --register` adds a branch and refuses one that does not exist; a
  `STATE.md` written before this change, with one `phase_branch`, reads as that one
  branch registered (S0.6).
- P5.2. With the branch check on, `status` names each local branch with commits of its
  own to the phase's folder or a plan's files, and says whether it is registered: the
  same branch is listed before `branch --register` as unregistered and after it as
  registered (C5).
- P5.3. With it on, `advance` and `complete` exit 1 while one is unregistered, and name
  it; with it off, `status`, `advance` and `complete` print and exit as at `d878631`
  with such a branch present (S0.1, D21). A branch
  a trial row names (phase 4, D18) reads as registered.
- P5.4. A branch that only merged the base branch, that touches none of the phase's
  paths, or that was cut from the phase's branch and has no commit of its own, is not
  named.
- P5.5. In a repository with 200 local branches `status` returns in under five seconds
  (measured, and reported as measured).
- P5.6. `codex_gate.py` runs the checks that exist in the project over the round's
  working-tree diff and exits 1 when one does: the fixture is a coder's round that added
  a module with no component and staged nothing. With none there, it prints and exits as
  at `d878631`.
- P5.8. The refusal of P5.3 is a rule's verdict over facts the phase tool writes (each
  local branch with commits of its own to the phase's paths; the registered branches;
  the branches trial rows name), with an example it fails on and one it passes on.
  With the check on and no GND, `advance` and `complete` each refuse, name the cause as
  a check that did not run and what to install, and change nothing in `STATE.md`.
- P5.7. The line saying the checks ran is appended to the round log in the phase's
  evidence folder. No transition reads that log in this plan, so a supervisor who never
  runs the round command leaves no line and is not stopped: recording before acceptance
  is advice, as reading the diff is (O55.5). What a check holds is the coder's commit.

*Spec:* an outline until phases 3 and 4 are recorded and D20, D21 and D22 are ruled.

### Phase 6: the checks are installed

*Issue:* 54, parts 3 and 5; 55, part 3. *Outcome:* a project gets the checks of phases 3
to 5 on its commits and pull requests by taking one unit, and dev-tools takes it too.

*Deliverables:*

- a hook unit under `skills/` or `examples/` (the spec says which, since it decides what
  each plugin carries): the commit hook and the install command;
- `devtools/sync.py`: the unit among `shipped_units`, delivered with its executable mode;
- `handoff.py doctor`: the row for a clone without the hooks, and the row for GND where
  the project turned a requirement on;
- `examples/phase-project.devtools.toml` and `examples/milestone-project.devtools.toml`;
  `examples/components-check.yml` (the range check); `skills/adopt-devtools/SKILL.md`;
- `docs/adopt.html`, `docs/components.html`, `docs/phase.html`, `docs/index.html` where
  it lists what a project takes;
- dev-tools' own use of it (D15): `.devtools/`, `.github/workflows/gates.yml`,
  `.devtools/project.md`'s gate table, `CONTRIBUTING.md`;
- tests in `tests/test_sync.py`, `tests/test_handoff.py` and a new file for the hook;
- the plugins rebuilt; the index regenerated.

*Criteria:*

- P6.1. In a clone with no hooks, the install command sets the hooks path and exits 0;
  in a clone that has hooks of its own it changes nothing, exits 1 and prints the line to
  add.
- P6.2. With the hook installed, `git commit` of a module with no component is refused
  and names it; the same commit passes once the module has a component (C6).
- P6.3. A check whose script the project did not take is left out with one line, not
  failed, unless a requirement the project turned on needs it: then its absence is a
  check that did not run, and refuses. The index check is not left out in an example:
  both examples take the index.
- P6.4. The project's own commands, listed in a setting, run at the commit, and a
  non-zero exit of one refuses it, short of D8's override record naming the command
  (D20, as amended after `plan-r3`, F14: issue 55 asks that such a finding block "unless
  a decision id is given").
- P6.11. A judge that did not run, at every caller, with a stand-in that exits 2: the
  commit hook, the pull-request command read from the delivered workflow, the launcher's
  `rehearsal --check`, `advance`, `complete`. Each refuses, names the cause apart from a
  broken rule, and leaves no commit, no dispatch and no state change behind. `takeover`
  with the same stand-in, and with a GND whose report is not read, reports as P2.8 says.
  A missing decision id keeps the phase tool's own code and words (`NEEDS_DEC`).
- P6.12. What the pull-request job does not replay is said in the delivered workflow and
  on the page: the branch check. Two clones at one commit, one with an unpushed side
  branch on a phase path, give different `status` reports and the same pull-request
  result.
- P6.5. The override is D8's committed record, staged with the commit it excuses: the
  hook runs before git has the message (`githooks(5)`: `pre-commit` gets no message), so
  an id in the message cannot be what lets a commit through. The test makes a real
  commit with the record staged, sees it accepted and the override printed, and sees the
  pull-request check print the same override. `--no-verify` is not an override, and the
  range check fails on what it let in.
- P6.8. For each example config, with nothing run by hand: `sync.py apply` into a new
  project runs the install command through the example's own `after_apply`, and
  `git commit` of a module with no component is then refused; the command the delivered
  pull-request workflow holds, read from that file, fails the range of P6.9. A second
  clone, where `after_apply` has not run, is what `doctor` reports (P6.6). That
  `adopt-devtools`, a skill an agent follows, runs the install step is advice.
- P6.9. A range of two commits, the first adding an unassigned module with
  `--no-verify` and the second assigning it, fails the pull-request check, which judges
  each commit against its parent.
- P6.6. `doctor` reports a clone where the hooks path is not set, only in a project that
  delivers the hook unit.
- P6.7. A sync from this dev-tools into a project synced at 0.1.9 names the hook unit as
  new and changes no file the project did not ask for (S0.1).
- P6.10. In a clone with the hook installed and no GND, `git commit` of any change is
  refused in a project with a requirement on, with the install line, and is not refused
  in a project with none on. `doctor` reports GND as missing or too old only in the
  first. The pull-request job installs the GND version the delivered workflow pins.

*Spec:* an outline until phases 3 and 5 are recorded and D9, D15, D20 and D22 are ruled.

### Close

The close review (the review helper with `--subject close`), the question sweep, plan
repairs and the close record (C9), which says for each O row of section 10: done by which
commit, or left and why.

**Inherited residuals.** Taken: the `component-index` close's residual on a pre-0.1.4
note with a newline in a path (phase 2, through D11) and its Q11 (P2.6); the part of J7
that is `handoff.notes` being older than its code (phase 2 rereads it). Not taken: the
rest of J7 (15 same-name leads, `sync.copies`), J4 and K6 of the `issue-sweep` close, and
Q1 to Q4 of `sync-reports`. They stay where those closes left them (section 7).

## 5. Documentation, skill and compatibility surfaces

| Surface | Phase | Note |
|---|---|---|
| The catalog: two generated lines, and one authored field for a load the code does not show | 1 | A project with no run-time load sees no change. One with a load sees `--check` exit 1 after the update until `write` is run; the message already names the command, and a synced project's `after_apply` runs it |
| The facts document | 1 | One more fact type, and one more under `--modules`. The format stays `devtools-facts/1`; whether `rules_check.py` at 0.1.9 reads a document with a type it does not know is tested in phase 1, not assumed |
| The index's cache | 1 | Its stamp changes, so an older cache is rebuilt once |
| `review`'s groups | 1 | Two groups' titles change and two groups are new (phase 1 spec, D4). `review` prints a heading for an empty group, so every project sees the four headings: a named exception to S0.1. `review` always exits 0 |
| The hand-off note | 2 | A new line in the snapshot, and a facts file beside the note. New reader, old note: not ready, with a count (D11). Old reader, new note: tested (P2.5). The note's "Delete this file before the branch merges" covers the facts file and the extraction's two files; the spec says where each is written so one removal takes them all |
| GND, as something a project needs | 2 to 6 | Only where a requirement is on (D22). The pages that call the rule check optional and a trial (`README.md`, `docs/rules.html`, `skills/components/SKILL.md`) say what it is now. Each pinned version is one a phase ran |
| The facts document and the rules file | 2 to 5 | New fact types and starter rules. The format stays `devtools-facts/1`. A project's own `rules.json` is not rewritten by an update: a starter rule the project has not got is named by the check (P3.11) |
| A trial's folder | 4 | GND's experiment layout (`SPEC.md`, `CONCLUSIONS.md`), owned by GND and read by `gnd exp`; the trial log beside it is the phase tool's |
| `components_index.settings.json`: two new keys | 3 | A script older than this change refuses an unknown key, loudly, as it did for `allow_baseline` |
| The receipts and decision records | 3 | New files in a project's repository, under the index's folder (D7) |
| `## Reuse` of a phase plan | 3 | `searched:` names receipt ids only where the requirement is on. A plan written before stays valid where it is off |
| `phase_tool.settings.json`: the paid entry points | 4 | New and optional. An older phase tool refuses an unknown key? To check in the phase 4 spec: `load_settings` is read there, not here |
| The CONTEXT and PROVE templates | 4 | A new field and a new table. A phase whose `prove.md` was approved before is not failed for lacking them |
| The prove step's rule text (`discuss.md` section 5) | 4 | A rule of the process changes: "measures once" and "no second prototype round" (D17). In a project that synced, `check --all` asks for a decision row when process-phase rule text changes; the phase's record says so for adopters |
| `STATE.md`: the registered branches | 5 | New reader, old file: the one `phase_branch` is the list. Old reader, new file: stated in the phase 5 spec |
| `codex_gate.py` | 5 | New lines and a new reason to exit 1, only where the commit checks are there |
| The hook unit, `core.hooksPath` | 6 | A project takes it by a `[[sync]]` entry. A plugin install holds no project files, so the install command writes the hook into the project; the spec says where |
| `examples/*.devtools.toml`, `examples/components-check.yml` | 3, 4, 6 | The examples are what a new adoption copies |
| `skills/components/SKILL.md` and references; the phase workflow's `discuss.md`, `implement.md`, `plan.md`, `verify.md`, `orient.md` and templates; the milestone workflow's `spec-note-contract.md` and `agent-delegation.md`; `skills/dev-handoff`, `skills/dev-takeover`, `skills/adopt-devtools` | 1 to 6 | Each changed sentence names the issue behind it ("A wording change says what prompted it") |
| `docs/components.html`, `docs/rules.html`, `docs/handoff.html`, `docs/phase.html`, `docs/adopt.html`, `docs/index.html` | 1 to 6 | A capture is replaced only by a real run |
| `.devtools/project.md`, `CONTRIBUTING.md`, `.github/workflows/gates.yml` | 6 | dev-tools' own gates, if D15 is ruled so |
| The plugins | 1 to 6 | Rebuilt in each phase; a version per pull request (D5) |
| Both agents | 1 to 6 | Every enforcement point is git's, the CI's or a command line: none belongs to one tool (D6). Each spec says what was checked for Claude Code and for Codex |

## 6. Risks and required controls

| Risk | Control |
|---|---|
| K1. The reader of run-time loads is fitted to dev-tools' seven call sites | The spec states the grammar of a path it reads, production by production, and the tests walk the grammar, not the seven sites. Anything outside it is a lead, never an edge |
| K2. A wrong edge is worse than a missing one: a project's rule or review would act on it | A path is an edge only when it resolves to a module the index holds. A literal not anchored on `__file__` is not read (phase 1 spec, D5) |
| K3. Phase 2 removes a reader that eight rounds hardened, and the new one has a gap of its own | The eight rounds' cases stay as tests. The round trip runs over generated paths, not chosen ones. The old-reader direction is tested against the script at `plugins-v0.1.9` |
| K4. A receipt is taken for more than it is | Sections 2 and each spec say what a receipt establishes before it is built. The records repeat it in their boundary sections |
| K5. A check at every commit is slow, so it is skipped with `--no-verify` | P3.7 and P5.5 are measured, with GND's start in the figure (about 0.6 seconds for one check in the trial). A project's own rules run at a commit only where it says so; the starter rules of a requirement that is on always do. The range check on the pull request does not depend on any clone |
| K6. Installing hooks replaces hooks a project already has | The install command refuses and prints the line to add (P6.1) |
| K7. The override becomes the normal path | It is a committed file or a cited decision id, printed at every run it excuses, and the close of a phase lists the overrides in force |
| K8. The spend check gives comfort where the launcher does not call it | D10's probe, per mode, passing only when the check saw the call. The probe of a launcher that does not ask is a launch, so it runs only on request and prints what it starts. Where the owner rules against the probe, the phase 4 record's boundary says the wiring is trusted, in those words |
| K9. Scanning every branch misnames one (a merged branch, a branch of another phase) | P5.4. A branch is judged by its own commits since the base, and only against the phase's folder and its plans' files |
| K10. Six phases share three scripts and the generated index pages | One phase at a time, in the order of section 3. No two phases are open at once |
| K11. `main` moves while the milestone runs | With a pull request per phase (D4) each phase starts from `main` as merged. `main` is merged into a branch, never rebased over; the gates are run again |
| K12. A phase finds a defect outside its issue | It is written into the record as a finding. A fix of one function goes in with a test; anything larger is a draft issue for the owner (S0.4) |
| K14. "More experiments" becomes the validation campaign the prove step was written to stop | Trials are at no cost, or carry a decision id. The log is one row per trial; no review rounds on `prove.md`, as today. What D17 keeps of the old sentences is named there |
| K15. A check that needs GND silently stops running where GND is not installed, which is the defect issue 54 reports in another form | Exit 2 is kept apart from 0 and 1 at every caller, and every enforcement point treats it as a refusal where a requirement is on (C3b, P3.9, P5.8, P6.10). `doctor` and the install command report it before the first commit |
| K16. GND moves: a release changes a report's shape, and every check of an adopter stops | `rules_check.py` already refuses a report version it does not read, with exit 2 and the version. Each phase pins the version it ran, in dev-tools' CI and in the delivered pull-request workflow. 0.5.1 and 0.5.2 are tags and not on PyPI: an install line names the git tag, as `rules.md` does today for 0.3.1 |
| K17. An extraction is an agent's reading, and is taken for a parser's | Nothing a script wrote is extracted (S0.8, X9). Prose facts only ever excuse a report line or add one; they never make a missing path present. Their fidelity is said to be unmeasured until cases exist (Q7) |
| K18. The rules move the logic out of sight: a project deletes or weakens a starter rule and the requirement means nothing | P3.11: a missing starter rule is named at every run while the requirement is on; a rule switched to `should` prints a warning each time it would have refused. The examples run in `rules_check.py test`, which the project's own gate can run |
| K19. Two records of one trial (GND's experiment, the phase tool's row) disagree | P4.16. GR-D13 asks GND for the fields that would make the row unnecessary |
| K20. This amendment rewrote four phases after the two review rounds | Said in the status and in section 8. Phase 1, which the amendment does not touch, can go to its spec's owner gate without waiting for a round on the rest |
| K13. The milestone is large: about six pull requests, and D6 to D10 are rulings on designs nobody has built | Phases 1 and 2 need none of those rulings and close their issues on their own. The plan review is asked to refute the partition before anything else |

## 7. Out of scope

- The adopter's own tools of issue 55: replay entry points, a stress runner, checks for
  dataset-specific code. dev-tools ships the settings that name them.
- A hook of Claude Code's Agent tool or of Codex, unless D6 is ruled that way.
- Run-time loads made from test files (phase 1 spec, section 9), and loads in languages
  other than Python.
- Judging whether a rehearsal is free or replays recorded replies.
- Remote branches in the branch scan, unless the phase 5 spec's decision says otherwise.
- The rest of J7 (a review of dev-tools' index: 15 same-name leads, `sync.copies`), J4
  and K6 of the `issue-sweep` close; Q1 to Q4 of `sync-reports`.
- Splitting the three largest scripts (S0.2).
- A linter for this repository. Changes to GND itself: dev-tools asks by an issue
  (GR-D13) and waits for no answer.
- `gnd compose`, `gnd codegen`, the review panel and the other parts of GND no check of
  this plan uses. Rewriting the checks dev-tools already has (the index's own `--check`
  and `changed`, `check_plan_reuse`, `check_note`) as rules: they stay as they are.
- Measuring how well an agent extracts a note's prose, unless the phase 2 spec builds
  the cases (Q7).

## 8. Execution, approval and review protocol

- **Workflow.** `process-milestone held-by-checks`, phase by phase with `process-phase`.
  `auto=false` unless the owner says otherwise: the plan gate, each spec's owner gate and
  the close stop for the owner.
- **Branches and pull requests** (D4, proposed). The plan, the phase 1 spec and phase 1
  on `claude/open-issues-bf5deb`, where this plan is. Each later phase on a branch of its
  own from `main` as merged, and one pull request per phase, opened when the owner asks.
  Its description names the issue or the parts it closes (S0.4). An issue with parts in
  two phases (54, 55) is closed by the last of them.
- **Reviews.** The review helper (`review_tool.py`), with Codex as reviewer:
  `--subject plan` before the plan gate, `--subject phase` over each phase's diff,
  `--subject close` at the close. Rounds follow `review-convergence.md`. A repaired file
  is unreviewed until a later round reads it. A review of a pull request (`review-pr`)
  runs when the owner asks for one.
- **Review budget for this plan.** At most two rounds (r1, r2), declared here before
  either has run. Both ran before the amendment of 2026-11-29. Round r3 ran on the
  owner's word on 2026-11-29, with the question narrowed to what the amendment changed.
  No further round is declared; a fourth is the owner's (Q10).
- **Records.** `001-plan.md` at the plan gate, one per phase, and the close record.
- **Owner actions no delegation covers.** Committing and pushing are asked for each
  time unless the owner says otherwise; merging; a release tag; anything posted to
  GitHub.

## 9. Per-phase verification story, expected results and affected consumers

Commands run from the repository root. A command this milestone adds has no fixed
spelling yet: it is marked **unresolved** and its phase's spec fixes it.

| Phase | Gate command | Expected | Affected consumers |
|---|---|---|---|
| milestone close | `uv run --no-project --with pytest python -m pytest tests -q` | exits 0 | Contributors |
| every | `python3 devtools/build_plugins.py --check` | exits 0 | Plugin users |
| every | `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py --check --strict` | exits 0 | dev-tools' own sessions |
| every, before a pull request | `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py changed --base origin/main`, after `git fetch origin` | exits 0 | Same |
| close, when the numbered close record reaches main | Full matrix in the `gates` workflow | exits 0 | Three platforms; phase PRs run focused command gates |
| 1 | `uv run --no-project --with pytest python -m pytest tests/test_tools.py tests/test_index_cache.py tests/test_own_index.py -q` | exits 0 | Every project that keeps an index |
| 1 | `python3 plugins/dvt-milestone/skills/components/scripts/components_index.py review` | The heading "Flow steps that no earlier step imports or runs" is printed, with 0 rows under it; the group of loads the script cannot read names `rules_check.py` three times and `phase_tool.py:1299` once | dev-tools' own index |
| 2 | `uv run --no-project --with pytest python -m pytest tests/test_handoff.py -q` | exits 0 | Every branch that holds a hand-off note |
| 2 | By hand: in a scratch repository with 30 ignored paths, among them names with a line break, a backtick and `-->`: `handoff.py write`, a clone, `handoff.py takeover --json` there | `missing_ignored` and `missing_keys` together name the 30, and `unlisted_ignored` is 0 | A receiving machine |
| 2 | By hand, with GND: the same note with a sentence under "Outside git" saying one listed path is not needed; the extraction and `gnd verify`; `takeover` in the clone; then one character of the note changed and `takeover` again. And once with GND off the path | Each time `missing_ignored` and `missing_keys` together name the 30 and `ready` is false. With GND, one of the 30 is also under `waived_ignored`; after the edit, none is, and a line says the prose facts do not bind; without GND, none is, and a line says the rules did not run | Same |
| 2 to 5 | The rule gate, **unresolved** spelling (`rules_check.py test --require`, with the rule ids the phase expects, run from the plugin that holds the scripts the rules need: `dvt-phase` for the rules about a phase). As it is at `d878631` the command cannot be this gate: run here it exits 2 because dev-tools has no rules file, and with GND off the path it prints `skip:` and exits 0 (review `plan-r3`, F3) | exits 0 only when GND ran, every expected rule id is there, and each failed on its failing example and passed on its passing one; exits non-zero with GND off the path | Every project with a requirement on |
| 3 | The focused gate over `tests/test_tools.py` | exits 0 | Projects that set `require_search` |
| 3 | By hand: the first scratch project again with GND off the path | exit 2, with the install line | Same |
| 3 | By hand, **unresolved** spelling: in a scratch project with the requirement on, stage a new module; run the staged check; record a search and a decision; run it again; then unstage and remove the module, record a search, write the module and the decision, stage both, run it | exit 1 naming the module; exit 1 again, saying the module existed when the search ran; exit 0 | Same |
| 4 | The focused gate over `tests/test_tools.py` | exits 0 | Phase-workflow projects that declare a paid entry point |
| 4 | By hand, **unresolved** spelling: a scratch phase project whose paid entry point is a script that calls the check and then prints a line; start it; record a rehearsal; start it; commit a change to a declared path; start it | refused, allowed, refused; the line is printed once. The same three starts in resume mode give the same three answers | Same |
| 5 | The focused gate over `tests/test_tools.py` | exits 0 | Phase-workflow projects |
| 5 | By hand: a scratch phase project with the branch check on and a commit to a plan's file on a second branch; `phase_tool.py status`, `advance`; `branch --register`; `advance` | named and exit 1, then the exit `advance` gives today | Same |
| 6 | The focused gate over `tests/test_sync.py`, `tests/test_handoff.py` and the hook's test file | exits 0 | Every project that takes the hook unit |
| 6 | By hand: `sync.py apply` into a scratch project from the example config, a new clone of it, the install command, `git commit` of a module with no component; then the same commit with `--no-verify`, a second commit that assigns the module, and the range check. Once from each example config | refused; then let in by git and failed by the range check, for both | A new adoption |
| 6 | A workflow run of `gates` on the phase's pull request | cited by its URL | dev-tools' own pull requests |

## 10. Owner decisions and open questions

### Decisions for the plan gate

**All rows are ruled.** D1 and D2 are ruled by the request. D16 and D18 were ruled by the owner on 2026-11-28
("Yes, as proposed"). D26 was ruled on 2026-11-29. Every other row (D3 to D15, D17, D19
to D25) was ruled at the plan gate on 2026-11-29, as its "Proposed" cell says: for
those rows that cell is the ruling. D19 to D21 were added after review
`plan-r1`, and D9, D10 and D11 were amended by it; the row says where. D22 to D25 were
added on 2026-11-29 with the amendment for GND, which also changed D11 and D12 (a facts
file where they said a line); round `plan-r3` read those six rows, and D20, D24 and D25
were amended after it. D26 was ruled by the owner on 2026-11-29. D16 and D18 stand as
ruled: D25 is about what the ruled command writes, and asks again only for that.

| # | Question | Readings and their cost | Proposed |
|---|---|---|---|
| D1 | Which issues are in, and in how many milestones (ruled by the request: the four, in one) (o) | **One milestone, six phases:** one plan and one close for the four; 54 and 55 share the override, the hook and S0.5, so their designs are ruled together; the milestone runs through about six pull requests. **Two milestones** (39 and 40, then 54 and 55): the first closes in two phases; the cut is after phase 2 of this plan and nothing else changes. **Three or four:** a plan gate and a close each | Ruled: one. A cut after phase 2 stays possible at any time |
| D2 | The lane (ruled by the request) (o) | **A milestone:** each issue changes a format a project's files depend on or what a gate refuses, which `.devtools/project.md` puts in the evidence lane | Ruled |
| D3 | The milestone's name | **`held-by-checks`:** what the four deliver, in `PROJECT.md`'s words. **`open-issues-2`** or the like: names nothing. The folder is renamed at no cost before the first commit | `held-by-checks` |
| D4 | Pull requests | **One per phase:** six reviews of a few hundred lines each; 39 and 40 close when their phase merges, whatever becomes of the rest; each phase starts from `main` as merged. **One for the milestone**, as `issue-sweep` did: one merge, a diff of a few thousand lines over six scripts, and no issue closes until the last phase | One per phase |
| D5 | The plugin version | **One per pull request:** each merge can be tagged and each fix reaches projects on its own. **One for the milestone:** follows only from one pull request | One per pull request |
| D6 | Where the brief guard hangs (issue 54, part 1; X2) | **In the coder's command line, with the commit check behind it:** works the same in both tools; a supervisor who types its own command skips it, and the coder's commit is then refused, later than the issue asks. **Also a Claude Code hook on the Agent tool and on a shell command that starts a coder:** refuses at the launch, in Claude Code only; a second mechanism to ship, document and test, and its tests need the `claude` CLI, which the CI skips. **A launcher script both tools must use to start a coder:** one place; every coder command line of `implement.md` changes, and so does each adopter's habit | The command line and the commit check. The Claude Code hook stays a possible later issue |
| D7 | Where receipts and decision records live (issue 54, part 2) | **Committed, under the index's folder:** the pull-request check can read them, and a reviewer can; a project's history gains one small file per recorded search. **Kept outside the repository** (beside the index's cache): no files in history; only the commit hook can check, and the pull-request check cannot, so `--no-verify` is not caught | Committed |
| D8 | The form of an override (issues 54 and 55) | **A committed record that names the files and a reason; with the phase workflow, also a decision id that exists:** one form in every project; the pull-request check can see it. **A decision id alone:** nothing new, and no override exists in a project without the phase workflow. **An option on the command:** leaves no record, which the issues rule out | The committed record |
| D9 | Who gets the hooks (issue 54, part 5; X3) | **New adoptions by default; a synced project by adding the entry the report names:** an update never changes a clone's git configuration unasked. **Every `apply` installs them:** what "by default" reads as; an update of dev-tools then changes what `git commit` does in every project, which S0.1 forbids without a named exception. **Off unless asked, everywhere:** the issue's complaint stands for new adoptions. After `plan-r1` (F19): "by default" also means both example configs take the component index and the pull-request job, which the milestone example declines and the phase example leaves commented out today | New adoptions by default, with the index and the pull-request job in both examples |
| D10 | How the spend check is itself held (issue 55, part 1; X4) | **A probe:** the settings give, for each paid entry point, a command that starts it in a way that must stop at the check; `phase_tool.py check --probe` runs it once per mode with no receipt and passes it only when the check saw the call and the launcher exits with the check's refusal code (after `plan-r1`, F12, and `plan-r2`, F11); a pass is recorded, and the transition into Verify asks for it. A launcher that does not ask is a finding, and its probe is a real launch, so the probe runs on request and never inside a plain `check`. The adopter has to make its launcher ask before anything else. **Trusted wiring:** the adopter adds the call and nothing checks that it did; no cost, and the gap the issue reports stays open for a new entry point. **A text search of the launcher for the command:** cheap, and a test that a string appears in a file cannot fail when the behaviour is wrong (`standing-rules.md`) | The probe |
| D11 | A note with no facts file (issue 40; X6; before 2026-11-29: "no inventory line") | **Not ready, with the count the note itself states, or none:** as the issue asks, as far as it can be had without reading a bullet (after `plan-r1`, F8: an old note with 25 or fewer paths has no count anywhere but its bullets); every note written before this version reads as not ready once the receiver updates, until `write` runs again on the leaving side. **Not ready, counting the bullets for the report only:** always a number; the bullet reader stays, for a count that a forged bullet changes. **Read its bullets with today's reader:** no note changes verdict, and the reader issue 40 is about is kept for good | Not ready; the count where the note states one |
| D12 | A hand-edited inventory (issue 40: "the design question to settle first"; amended 2026-11-29 for the facts file) | **The note's snapshot names the facts file's SHA-256, and a file that does not match, or a note that names none, reads as not ready:** `takeover` says ready only on what the writer wrote; a person who removes a path by hand makes the note read as not ready, and reruns `write` or decides for themselves from the report. It is the binding GND's own extraction uses (the digest is in a second file), so a hand-off has one kind of binding and not two. **Trusted as written, shape checked:** a hand edit is honoured, and a file cut short or mangled in a merge is read as the whole inventory. **The inventory inside the note, as one line with its own count and digest** (the proposal before the amendment): one file; the facts are then not a file GND can be handed as they are. A digest guards against an accident, not against someone who means to forge it: whoever can edit the file can edit the digest | The digest of the facts file, named in the snapshot |
| D13 | The milestone workflow's share of issue 54 | **The component checks, which both workflows use, and wording in its spec and delegation references:** a milestone project gets the commit and pull-request checks; its spec's reuse table names receipts and nothing reads the table. **Also a check of the spec's reuse table:** a new reader of a prose table in the milestone workflow, with its own format to settle | The checks and the wording |
| D16 | Where the rule "every trial is registered" lives, and who registers (ruled 2026-11-28: every trial suggested in the prove step is registered; the owner is not sure between a skill and the instruction file) | **A command of the phase tool, the prove step's own text, and one pointer line in the project's instruction file; the agent registers and says so:** the command is the registration, so there is one way to do it and a check can read what it wrote; the text is read where the prove step is read; the pointer covers a request to try something that arrives outside Discuss; nothing new for a project to take. **A separate skill, `experiments`:** usable outside a phase; a skill is picked by its description when a request seems to match, which is the step that fails today when "try this" becomes a branch; one more unit to take. **The instruction file alone, prompting the owner each time:** no code; it is a sentence, and under S0.5 nothing holds a sentence; a question before every trial makes trials dearer, against the request to encourage them | **Ruled 2026-11-28, as proposed:** the command, the text and the pointer line; the agent registers without asking |
| D18 | A trial and a branch (the owner: a request to try something "leans toward creating separate branches here and there") | **A trial is a folder; a branch only on `--branch`, by one name pattern, written in the row, and named by `status` when it has no row or its trial was dropped:** most trials need no branch, and the ones that do leave a branch someone can account for; the agent can still run `git switch -c` by hand, and what catches that is `status` (here and in phase 5), not the command. **A worktree per trial:** full isolation; heavy for a ten-minute trial, and files git ignores do not follow. **No branches for trials:** simplest; a trial that must change tracked source then runs on the phase's branch, mixed with the phase's work | **Ruled 2026-11-28, as proposed:** a folder; a branch only on request, in the row |
| D17 | How far the prove step opens (X7) | **Any number of trials at no cost, each logged; one measured result per trial; a paid trial only with a decision id; no review rounds on `prove.md`:** what the request asks, and the log is what keeps it from sprawling. The timebox becomes a default per trial, not for the step. **Keep "measures once", add the log:** organizes the one prototype and what led to it, and still calls a second attempt a deferral, which the request says does not work. **Open it fully, paid trials included:** what issue 55 reports going wrong | Any number at no cost, logged |
| D19 | What a receipt must come before (issue 54: "search first"; after `plan-r1`, F10) | **The receipt lists the modules of the checkout the search ran in; an added module must not be among them:** what is promised is that observation, and it is the nearest thing to an order a check can see (`plan-r2`, F8: a module staged and then removed from the working tree, or a search in a second checkout, is not seen), since a commit is its own ancestor and the working tree keeps no times; a late search then needs the override or the module written again; for a module that grew, no order is claimed. **Ancestry alone:** simple; a search run after the module was written passes, which is the case the issue is about. **Trust the receipt's time against the file's:** times are the machine's and a checkout resets them | The module list |
| D20 | Which new refusals have an override (S0.5; after `plan-r1`, F15) | **An override where the remedy can be out of reach, none where it is one command:** a missing search and a missing rehearsal receipt take D8's record, and that one form only (in a phase-workflow project it carries a decision id), printed each time; a launch before Verify with a matching receipt needs a decision id, which is a condition and not an override; an unregistered branch and a false statement of a load take none, because registering the branch or removing the statement is the remedy and is itself recorded; `takeover` refuses nothing, so it has none (P2.7). S0.5 is amended to say so. After `plan-r3` (F14): a project's own command that fails at a commit also takes D8's record, naming the command, since issue 55 asks for a block "unless a decision id is given" and the remedy for a project's own check can be out of reach. **Every refusal has an override:** as S0.5 is written; an override for an unregistered branch is a second way to register it | Overrides for the search, the rehearsal and a project's own command at a commit |
| D21 | Whether the branch check is on without asking (after `plan-r1`, F17) | **A setting, off by default, on in the phase example:** an update changes no project's `status` lines or `advance` exit (S0.1); new adoptions get it. **On for every phase project:** what issue 55 asks; a project with an old side branch sees `advance` exit 1 after an update, which S0.1 allows only as a named exception | The setting, on in the example |
| D22 | What GND is required for (the owner, 2026-11-29; X8) | **Every requirement phases 2 to 5 add is judged by GND, and a project that turns one on needs GND where its checks run; a check that cannot run exits 2 and refuses at its enforcement point:** one judge, rules a project reads and amends, new and standing told apart for a project with history, examples that test each rule; an adopter installs a second tool on every machine and in CI, a commit costs GND's start (about 0.6 seconds measured for one check), and a change in GND can stop an adopter's commits until a pin is moved. **The same rules shipped twice, in Python as the default and as GND rules where GND is there:** no new dependency; two implementations of each check that must agree, which is the kind of drift the plan is against. **The checks in Python only** (the plan before the amendment): no dependency; the logic stays in scripts, and a project's own rules cannot extend it | GND is the judge, required only where a requirement is on |
| D23 | What `takeover` needs on a new machine (X11) | **Its own verdict from the facts file with the standard library, on Python 3.9; the rules and the prose facts where GND is there, and one line saying they did not run where it is not:** a bare machine can take over, which is when `takeover` matters most; the rules about a hand-off are then advice on that machine, and the line says so. **GND required for `takeover`:** one path; a new machine needs Python 3.11 and GND before it can read a note, and `handoff.py`'s remote listing over ssh, which sends the script alone, cannot bring GND with it. **No rules for hand-off at all:** phase 2 as before the amendment, with the facts in GND's format for a project's own rules | Its own verdict without GND; the rules where GND is |
| D24 | What is read from a note's prose (the owner: "GND can gather facts from text"; X9) | **Two kinds of fact from "Outside git", read by the leaving agent with `gnd-extract` and used only when `gnd verify` binds them to the note as it is: a listed path the note says is not needed, and a job still running with its host and folder:** closes a gap the reference already relies on in words; an agent's reading can be wrong, so a prose fact may only turn "missing" into "waved off" or add a line, and how often it is wrong is unmeasured unless cases are built (Q7). **The whole note extracted, the inventory included** (the agent's outline of 2026-11-29): no facts file; an agent reads back paths a script rendered, which S0.7 forbids and issue 40 is about. **No extraction in this milestone:** phase 2 is smaller; the owner's correction changes nothing a project can use. After `plan-r3` (F4): a prose fact changes what is shown (`waived_ignored`) and never `missing_ignored` or `ready`, so the verdict is the same on a machine with no GND; the other reading, a waiver that makes a note ready, lets an agent's reading of a sentence decide readiness | The two kinds, verified and bound, shown and never deciding `ready`; the inventory never extracted |
| D25 | What `trial --new` writes, given `gnd exp` at 0.5.1 (X10; D16 and D18 as ruled) | **A GND experiment for the question, the answers and the evidence, and the phase tool's row for the asset, the rerun command, kept or dropped, the branch, and paid with its decision id; `trial --close` records nothing until `gnd exp close` exits 0:** GND's close gate is stronger than a result cell (a declared question cannot be forgotten), and nothing of it is rebuilt; two records of one trial, held together by P4.16, until GR-D13 is answered; registering a trial needs GND. **The row alone, as ruled before the amendment:** no dependency for the prove step; the close gate is rebuilt or done without. **Wait for GR-D13 and write no row:** one record; phase 4 then waits on another repository's release. After `plan-r3` (F10), what happens with no GND is part of this ruling: **the row and a plain folder, marked as having no experiment** keeps the prove step working after an update for a project that never installed GND, at the price of a second, weaker form of a trial that P4.16 has to tell apart; **refuse** keeps one form and makes GND a condition of the prove step in every phase-workflow project, which S0.1 allows only as a named exception | The experiment and the row; with no GND, the row alone, marked |
| D26 | Which GND (ruled 2026-11-29: "we should use the latest gnd tagged on github") (o) | **The latest tag of vasiloglou/gnd-public when a phase's spec is written, installed from the tag, the same in dev-tools' CI, in `ci_local.sh` and in the workflow a project is delivered:** today `v0.5.2`; 0.5.1 and 0.5.2 are not on PyPI, so no install line can name a PyPI version. A later tag is taken by the next phase's spec after a run at it, not by a floating reference: a check must not change its verdict because GND was tagged overnight | **Ruled:** the latest tag, pinned per phase after a run |
| D14 | Loads made from test files (issue 39) | Ruled in the phase 1 spec (its D7). Named here because it bounds C1 | Left out |
| D15 | Whether dev-tools takes its own hooks and `require_search` in phase 6 | **Yes:** the project is developed with itself, and the first project to meet a slow or wrong hook is this one; every later change here records its searches. **No:** nothing changes for contributors; the checks ship untried by their author | Yes |

### Decisions left to a phase's spec

Named here so the plan gate does not appear to settle them: for phase 1, how a load
through a setting is stated, where the edges are printed, which groups of `review` count
them, and whether a literal path not anchored on `__file__` is read, and whether a wrapper is followed (its D1 to D8); for
phase 3, the receipt's fields, the spelling of the commands, and the number of added
lines from which a grown module needs a decision, the fact types and the rule ids; for
phase 2, where the facts file and the extraction's files are written, the encoding of a
path that is not UTF-8, the hand-off model's fact types, and the severity of a note whose
prose was not extracted; for every phase from 2 on, the GND version it pins; for phase 4, the columns of the trial log, what a request is, what
ties a receipt to the code, and the modes; for phase 5, whether remote branches are
scanned; for phase 6, where the hook unit lives and which checks run at a commit by
default.

### Open questions (carried to the close sweep)

- Q1. Whether the Claude Code hook of D6 is wanted as a later issue.
- Q2. Whether a receipt should be checked by running its search again at its commit. It
  would catch a receipt written by hand; it costs one `search` per receipt at every
  pull-request check. Phase 3's spec decides whether to build it.
- Q3. Whether the review of dev-tools' index, offered since `issue-sweep` (J7), is taken.
- Q4. Answered: the plan review ran twice before the plan gate (`plan-r1`, `plan-r2`),
  which is the declared budget. Both returned changes requested; the count went from 20
  to 17 and the findings from design defects to contracts of phases 3 to 6 that their
  own specs will fix again. Whether a third round runs is the owner's.
- Q10. Whether a fourth round reads these bytes. Round `plan-r3` found no barrier in
  GND's rule language to any check the plan assigns to it (nine rules built and judged
  by the reviewer); its 16 findings are contracts around the rules. Each later phase's
  spec has its own review.
- Q6. What becomes of GR-D13 (gnd-public issue 357). If GND takes the fields, the trial
  log's row shrinks or goes (P4.18).
- Q7. How well an agent extracts a note's prose. Unmeasured. `gnd fidelity` measures it
  over committed cases; the phase 2 spec decides whether to build them, and until then
  the pages say the prose facts are an agent's reading.
- Q8. Whether `gnd compose` should join the facts of several sources, in place of the
  script that merges them. Not tried.
- Q9. Whether the checks dev-tools already has should move to rules later (section 7
  leaves them). A question for the close, after six phases of use.
- Q5. Whether a plan of six phases can be reviewed to "no findings" at all before any
  phase's spec exists, or whether the plan gate should rule the partition, the order and
  the decisions and leave each later phase's criteria to its spec's own review.

### Obligation-to-phase map

Each row is one thing a source asks for. The close record answers each O row (C9).

| # | Obligation (source) | Phase and gate |
|---|---|---|
| O39.1 | Read `spec_from_file_location`, `runpy.run_path` and a `subprocess` call that names a sibling `.py`, where the path is built from literals (issue 39) | 1: P1.1 |
| O39.2 | Record each as an edge marked as a run-time load, counted by `uses`, `used_by` and the flow check, and told apart by `review` (issue 39) | 1: P1.3, P1.5. As the spec's D3 proposes, the edge is in two lines of its own, `runs` and `run_by`, and `uses` and `used_by` stay imports: a narrowing of the issue's wording that D3 rules |
| O39.3 | A path computed at run time stays invisible, and the docs say so (issue 39) | 1: P1.2, P1.6, section 5; X1 |
| O39.4 | A change to the product, for every project that keeps an index (issue 39) | 1: P1.3, P1.4 |
| O40.1 | The whole inventory in a form a parser reads, with each path's kind (issue 40) | 2: P2.1. The form is a facts file beside the note, not a line in it: a narrowing of the issue's wording ("a single machine-readable block in the note") that D12 rules |
| O40.2 | `takeover` reads only that; the bullets stay for the reader (issue 40) | 2: P2.2, P2.3, P2.8 |
| O40.3 | A note from an older version reads as not ready, with a count (issue 40) | 2: P2.4, D11 |
| O40.4 | Settle first whether a hand-edited line is trusted or checked (issue 40) | D12, before the phase 2 spec; P2.4 |
| O40.5 | The evidence lane: the note's format is one other projects' branches hold (issue 40; `.devtools/project.md`) | D2; S0.6; P2.5 |
| O54.1 | A brief guard for delegation (issue 54) | 3: P3.5; D6 |
| O54.2 | Search receipts, and a commit or pull request that asks for one (issue 54) | 3: P3.1 to P3.3; D7 |
| O54.3 | A check before the commit: a new or grown module is assigned in the same commit, and `--check` runs then (issue 54) | 3: P3.2 (the staged form); 6: P6.2 |
| O54.4 | A duplicate detector at commit time (issue 54) | 3: P3.6, as a lead |
| O54.5 | `adopt-devtools` installs the hooks by default (issue 54) | 6: P6.1, P6.7; D9 |
| O54.A | Acceptance: no delegated capability change without a search in the brief, and no committed new module without an assignment and a receipt, short of a recorded override (issue 54) | 3: P3.4; 6: P6.5; C3, C6. Under D6 as proposed, the first half is held at the coder's commit, not at the launch. What a commit can establish is that a decision and its receipts exist for the files; it cannot establish which brief reached a coder. So "no delegated change without a search in the brief" is held only on the command lines of `implement.md` (P3.5, first send and resume), and for a coder started another way it is advice (S0.5), whatever the size of the change. The record of phase 3 says so |
| O55.1 | A spend gate with receipts: declared paid entry points; a rehearsal of the same request and code on declared assets, resume paths included; the phase and step named; allowed at Verify or with a decision id; `rehearsal --record` and `--check` (issue 55) | 4: P4.1 to P4.3 (the minimum of assets, each mode); D10. "At no cost" and "recorded provider replies" are the adopter's command's to honour (section 2) |
| O55.2 | Branch registration; `status` reports branches with commits to the phase's paths; the gates refuse an unregistered one (issue 55) | 5: P5.1 to P5.5; on by a setting (D21) |
| O55.3 | Checks at each commit on a phase branch; a critical finding blocks unless a decision id is given (issue 55) | 6: P6.2 to P6.5, P6.8, P6.9, P6.11; X5. The decision id is D8's override record (D20, P6.4). The branch check is held in the clone and not by the pull-request job (P6.12) |
| O55.4 | Discuss names where prototypes and rehearsals live and how they are rerun at no cost; `check --prove` holds the evidence to it (issue 55) | 4: P4.4, and the rerun command of each trial row |
| OO.1 | The prove step encourages experiments, and a skill organizes all the trials (owner, 2026-11-28) | 4: P4.4, P4.6 to P4.8; D16, D17; C4b |
| OO.2 | Every trial suggested in the prove step is registered (owner, 2026-11-28, ruled) | 4: P4.9, P4.11 for what a check holds; the act of registering a suggested trial is advice (S0.5), in the text D16 rules |
| OO.3 | A request to try something does not end in stray branches (owner, 2026-11-28) | 4: P4.9 to P4.12, P4.14; 5: P5.2, P5.3; D18 |
| OO.4 | The constraint workflow is implemented in GND (owner, 2026-11-28 and 2026-11-29: "amend the plan") | 2 to 5: S0.8; C3b; P2.9, P3.8 to P3.11, P4.17, P5.8; 6: P6.10; D22. Not moved to rules: the checks that exist today (section 7, Q9), and the gathering, which stays in scripts |
| OO.5 | GND gathers facts from text (owner, 2026-11-28) | 2: P2.9, P2.10; D24. Used for prose only (S0.8, X9); its fidelity is unmeasured (Q7) |
| OO.8 | The latest GND tagged on GitHub is used (owner, 2026-11-29, ruled) | D26; 2: the pins of dev-tools' CI and gate table; every phase's spec |
| OO.6 | An issue for the gaps of `gnd exp` (owner, 2026-11-29) | Done: GR-D13, gnd-public issue 357. 4: P4.18; Q6 |
| OO.7 | The trials of the prove step are organized by "that skill" (owner, 2026-11-28, second message) | 4: P4.15, P4.16; D25, if it is ruled that the skill is GND's experiments |
| O55.5 | The supervisor reads the diff of a delegated fix and records that the commit checks ran (issue 55) | 5: P5.6, P5.7, and the wording of `implement.md`. Neither reading a diff nor recording before acceptance has an enforcement point: under S0.5 both are advice. What a check holds is that the round command, when run, fails on the round's diff, and that the coder's commit is checked |
| OS.1 | A script change comes with a test (standing rule) | 1 to 6: each change's test, seen to fail first (S0.3) |
| OS.2 | Rebuild and release under a new version (standing rule) | 1 to 6: D5 |
| OS.3 | A wording change says what prompted it (standing rule) | 1 to 6: the issue, and the baseline row, behind each changed sentence |
| OS.4 | Shared skills stay general (standing rule) | 1 to 6: X5; each added sentence describes a setting or a line of a tool, for any project |
| OS.5 | Both agents read the same file (standing rule) | D6; section 5, last row |
| OS.6 | Captures on the site are real output (standing rule) | 1 to 6: section 5 |
| OS.7 | The page that describes it is updated too (standing rule) | 1 to 6: C8 |
| OS.8 | The component index stays current (`.devtools/project.md`, "Gates") | 1 to 6: C7 |
| OC.1 | Which of 39 and 40 comes next (`issue-sweep` close, Q1) | Section 4: 39, then 40, as a proposal the plan gate rules with the plan |
| OC.2 | A pre-0.1.4 note with a newline in a path can read as ready (`component-index` close, residual) | 2: P2.4, through D11 |
| OC.3 | No test names an uncommitted file with a line break (`component-index` close, Q11) | 2: P2.6 |
| OC.4 | `handoff.notes` is older than its code (`issue-sweep` close, J7, in part) | 2: the entry is reread |

### Close amendments and provenance, 2026-11-29

The original plan wording above remains the record of the plan gate. The close ruling adopts these amendments.

- For Q6 and D25, [record 005](../005-phase-4.md) documents the adoption of native GND experiment metadata after upstream issue 357 closed. The trial reader and closure checks use that evidence. The earlier alternative of maintaining the missing fields separately is retired.
- For C5 and D21, [record 006](../006-phase-5.md) establishes which commits belong to a local branch, including a merge resolution that changes a phase path. A base-only merge supplies no such observation. [Records 007](../007-phase-5-ci.md) and [008](../008-phase-5-integration.md) document the Git-index and integration repairs.
- For C7, D26 and OS.2, [record 009](../009-phase-6.md) records GND 0.6.0 and the owner’s change to CI cadence. The full matrix runs once on the merged close commit. A phase pull request checks its commit range on Linux. The dvt version prepared for the release is 0.1.21, which includes changes since the last published tag, 0.1.9.
- The opening status and the phase outlines describe the plan gate. All six phase specs subsequently received owner gates and merged. Codex reviewed phase 1, and the owner authorized Claude Code for phases 2–6. The phase records and the close review identify the bytes each reviewer saw.
