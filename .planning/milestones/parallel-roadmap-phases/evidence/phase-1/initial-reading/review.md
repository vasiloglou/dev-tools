The SHA-256 of every file in the brief's table matches. I executed nothing (no tests, project code or SSH), so every outcome below is predicted from the code and needs a run on beast-3, except F1, which is a diff of delivered bytes.

Base fixture for the repros: the committed `phase-1-cases/ROADMAP.md` and `STATE.md` under `.planning` in a disposable project on the phase workflow, with `--phases 17.1,17.2,17.3,17.4,17.5,17.6 preview --harness codex`. "Observer A" is the one in the cases README. Line numbers are in `skills/milestone/process-roadmap/scripts/roadmap.py` unless another file is named.

## 1. Findings

**F1. The installed sync instructions are wrong in both plugins (demonstrated).**
- **Where:** `plugins/dvtm/skills/process-roadmap/references/preview.md:167` and `:174`, byte-identical in dvtp. The cause is the rewrite rules at `devtools/build_plugins.py:133-134` applied to the new sync paragraph.
- **What:** the source says `process-phase/scripts/phase_tool.settings.json` and `.devtools/bin/dvt-python`. The installed copy says `process-phase/.devtools/phase_tool.settings.json` and `${CLAUDE_PLUGIN_ROOT}/bin/dvt-python -I -B .agents/skills/... --harness codex`.
- **Consequence:** `delivery()` (lines 903-908) reads only `<skills>/process-phase/scripts/phase_tool.settings.json`, so the documented settings path is never read. The installed SKILL.md itself says Codex leaves `${CLAUDE_PLUGIN_ROOT}` empty, so the Codex sync example resolves to `/bin/dvt-python`. `tests/fixtures/plugin-parity/cells.json` pins this digest (`21ad4e19…`) as reviewed. O6 "Document sync" fails for a reader of the installed copy.
- **Repro:** `diff skills/milestone/process-roadmap/references/preview.md plugins/dvtp/skills/process-roadmap/references/preview.md` shows exactly those two lines (I ran this). On beast-3, in the `test_synced_phase_preview` project, run line 174 verbatim with `CLAUDE_PLUGIN_ROOT` unset; expect exit 127.

**F2. A completed ID outside the selected closure is refused as `unknown-phase` (predicted).**
- **Where:** line 1087, `definitions_known=(edges.keys() | done) <= rows.keys()`.
- **What:** spec §6 step 3 rejects unknown IDs "in the selected closure", and the model reads the fact as "known phase definitions throughout its closure". The code also requires every ID in `completed_phases` to have a heading. `phase_records` deliberately tolerates this case two lines earlier (`done & rows.keys()`, line 1070), and the shipped `check` tolerates it too (`phase_tool.py:1664-1667`). P10 does not need `| done`: the removed 16.5 heading is already in the closure.
- **Consequence:** a project that pruned an old finished phase from ROADMAP.md but kept it in STATE gets exit 2 for every selection.
- **Repro:** change STATE to `completed_phases: "15, 16.5"` with no `## Phase 15` heading, and commit. Expected: the `ordinary.txt` rows, exit 0. Predicted: exit 2, `error unknown-phase`.

**F3. The raw pre-scan refuses documents the existing grammar accepts, and applies that to history (predicted; fitted-to-examples check).**
- **Where:** lines 1010-1017 (STATE lines), 1038-1041 (headings), 1047-1056 (field prefix), 1059 (status), 1141 (history).
- **What:** these are second matchers beside `parse_frontmatter`, `PHASE_HEADING` and `FIELD_LINE`. They match every committed example and fail on legal variants.
- **Repro:** each is one committed change to the base fixture; expected ordinary rows, predicted exit 2 `error invalid-roadmap`.
  - a. Add `blocked_on:` and an indented `  - vendor reply` line to the STATE frontmatter. `parse_frontmatter` skips indented and colon-less lines (`phase_tool.py:361`).
  - b. Append a `## Phase notes` section to ROADMAP.md. `parse_roadmap` ignores it.
  - c. In the 17.1 block add `- **Delivers:**` followed by `  - **Status page:** uptime`. `FIELD_LINE` never matches an indented bullet.
  - d. Write 16.5's status as `` `complete` ``. `parse_roadmap` strips backticks (`phase_tool.py:490`).
  - e. With Observer A: commit (b), then commit its removal, and refresh A's head. Predicted: `holds=proof` on 17.1, 17.2, 17.4 and 17.5 although HEAD is valid and the verifier approves. Line 1141 re-parses every later revision strictly; history cannot be repaired, so the hold is permanent.

**F4. A completion that lands as a merge commit or in the root commit can never be verified (uncovered risk, fail-closed).**
- **Where:** line 1132, `landing, parent = ...split()` requires exactly one parent; line 1140 requires the transition on the first-parent chain.
- **Consequence:** every dependent stays on `holds=proof next=verify`, which no host action can satisfy. This repository's own history has `Merge pull request` commits.
- **Repro:** complete 16.5 on a branch and land it with `git merge --no-ff`. Run Observer A with `transition` set to the merge commit, then to the branch commit. Expected: P02's four slots. Predicted: four proof holds in both runs. Same with 16.5 already complete in the first commit.

**F5. Approved plans the existing reader accepts yield `scope=?` (predicted).**
- **Where:** line 1197 (`path_name` rejects `*`), line 1229 (`all(t["id"] and t["files"] ...)`).
- **What:** `phase_tool.py:5880` allows patterns in a write scope, and `phase_tool.py:5934-5935` allows a checkpoint task with no files.
- **Consequence:** the row shows `holds=scope next=declare-scope` although the scope is declared. A host scope cannot clear it, because line 1231 is reached only after the plan parses.
- **Repro:** use the P06 plan fixture with 17.1 at `plan_approved`.
  - a. `- **files:** src/p1/*.py`.
  - b. Keep `src/p1/` and add a second task `### confirm` with `- **type:** checkpoint:human-verify`.
  - Expected: a scope and a slot for 17.1. Predicted: `scope=?`, no slot.

**F6. Occupied paths are paired to owners by list position, an undeclared policy (predicted).**
- **Where:** lines 1251-1253.
- **What:** neither the spec nor `preview.md` defines the pairing, and the milestone route reads `live.paths` as an unowned list (line 746).
- **Repro:** start from Observer A.
  - a. `active=["x","y"]`, `paths=["src/p1/a.py","src/p1/b.py","src/p4/c.py"]`. Predicted: `live=unavailable free=?` and `slot=?` on every row.
  - b. `active=["x","y"]`, `paths=["src/p4/a.py","src/p1/b.py"]`, both held by x. Predicted: 17.1 reports `conflict=y:src/p1/b.py`, naming the wrong owner.

**F7. GND-first and D3: missing proof and a second decision owner (missing evidence, not a reproduced failure).**
- **Missing proof.** Spec §4 requires "Verify conformance and application results before credit", and G1-model requires "Bind generated conformance and transition evidence to the same model". The diff has `model.orm.json` and no binding, conformance result or application result from pinned GND `a3d23770`. `phase_model()` (line 934) is a handwritten reader of "the unary, positive, single-assert subset", and `test_selected_phase_model` exercises only that reader.
- **Second owner.** `PHASE_INPUTS` (lines 925-930, enforced at 972) repeats each operation's conjunction in Python. The model can only add requirements; removing one exits `invalid-model`.
- **Public outcomes owned by code.** `graph`, hold labels and `next` are computed outside the model. Line 1327 labels any model-added denial as `capacity` (the test asserts this), so `next=observe-capacity` can appear with a free slot.
- **Input and consumer:** in the P18 fixture, add `acyclic` to `phase_slot_available`'s requirements. Nothing changes. Add `slot_available` instead: 03.2.1 shows `holds=capacity` with `free=1`.

**Style, no finding.**
- `--phases=LIST` or a literal `phases=LIST` falls to the milestone route and prints `error invalid-manifest`.
- An unknown harness is reported before an unsupported operation.
- The new `<h3>` in `docs/phase.html` sits inside `section-head`.

## 2. Checked and found true (by reading)

- **C1, selection and refusals.** P10-P12 codes follow from lines 1073-1088 and the error map. No stdout is written before a refusal. NAME routes are untouched apart from `delivery`'s defaulted parameter. Mixed forms reach `invalid-option`.
- **C2, fail-closed.** I found no fail-open path.
  - A wrong or missing observer head drops all host facts.
  - Proofs need ancestry, a first-parent transition, a verifier decision bound to project, phase, transition and tip, a report digest and Git entries at three revisions.
  - Ordinary proof is refused once the opt-in marker or governed policy appears, by the same test as `phase_tool.py:8346-8349`.
  - Every exception in proof, scope and live reading resolves to a hold.
- **Capacity, conflicts, rows.** Slots are counted in roadmap order and blocked rows are skipped. Overlap uses NFC and case folding per component. `ordinary.txt` matches the render order and hold precedence.
- **Read-only.** Only `rev-parse`, `ls-tree`, `cat-file`, `rev-list`, `merge-base` and `for-each-ref` run, with optional locks off. Bytecode writing is disabled. Importing `phase_tool.py` writes nothing.
- **C3, delivery.** `roadmap.py` and the model are byte-identical in source and both plugins. Inventory, `ADDITIONS`, `cells.json`, `ci_local.sh` and `release_plugins.py` pins agree with the brief's digests. The version is 0.2.104 in both manifests.
- **Matchers tried.**
  - `phase_ids`: `017.01`, `1.2.3.4.5`, empty, trailing comma, Arabic-Indic digits, a 5000-digit segment. All refuse cleanly.
  - Heading scan against `PHASE_HEADING`: form feed, U+2028, lone CR, BOM, five segments. No route to an uncaught `ToolError`.
  - Field scan: parenthetical names, NBSP, `ſtatus`, duplicate bullets. All fail closed.
  - `phase_escape`: U+00A0 and U+2028 are encoded.

## 3. Could not check

- Any execution: the eleven §8 commands, the 208-path parity summary, the reader audit, the first red test.
- Whether GND conformance evidence for the model exists outside this tree.
- Whether closure should traverse a completed prerequisite's own dependencies. Selecting 17.1 when complete 16.5 depends on a reopened 16.4 gives `missing-prerequisite`; the spec's "supplies evidence only" does not settle it.
- The planning folder comes from working-tree settings, not HEAD, as on the milestone route. P15's "local edits cannot change committed rows" does not cover an uncommitted `planning_dir` edit.

VERDICT: CHANGES_REQUESTED
