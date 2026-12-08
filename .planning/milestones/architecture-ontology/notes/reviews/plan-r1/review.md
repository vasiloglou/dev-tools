# Review: architecture-ontology milestone plan and phase-1 spec

Both SHA-256 values match the brief, so I read the bytes it names. Paths below are under `.planning/milestones/architecture-ontology/notes/`.

## 1. Findings

**F1. Gate C's threshold cannot distinguish an improvement from one authored alias.** Blocking.
- Where: `architecture-ontology-plan.md:66`, `:64`, `:29`; `phase-1-spec.md:44`.
- What is wrong: The primary metric is "at least one additional case" among four ownership queries. The plan also says "adding an alias should improve retrieval". Nothing stops the vocabulary's aliases being written by someone who has read the frozen prompts; the spec only separates development examples from evaluation prompts (`phase-1-spec.md:36`).
- Consequence: Gate C exits 0 after one alias is added for one frozen prompt, and the milestone's "paired retrieval improvement" is met without showing anything general.
- Change:
  - Have someone who does not author the vocabulary write the frozen prompts, or freeze the vocabulary before the prompts are unsealed.
  - Raise the ownership set (for example to 12 or more) or state the result as descriptive only.
  - Record in the key which vocabulary entries were added after the freeze.
- Reproduce: read only.

**F2. The baseline comparator is underdefined, and its ranking changes with an unpinned option.** Blocking.
- Where: `phase-1-spec.md:36` ("Rank distinct component hits in printed order"), `:50` (A1), `:32`.
- What is wrong: Search prints components, subsystems, modules and symbols in one list, cut by `--limit` (default 5). The spec does not pin `--limit`, say whether a module hit counts for its owning component, or say how subsystem hits count.
- Consequence: Two honest runs of A1 can give different baseline top-three results, and Gate C's "zero lost baseline hits" depends on which reading was used.
- Reproduce:
  - `components_index.py search --limit 3 publish the plugin` prints three module hits and no component.
  - The same query at the default limit also prints `subsystem subsystem.release`, the labelled owner family in the plan's own example (`plan:29`), after three modules.
- Change: Fix the exact command line, the limit and the hit-to-component mapping rule in the spec before the baseline is captured.

**F3. The case schema cannot express the related-but-distinct cases, and two of Gate C's three conditions are unpaired.** Blocking.
- Where: `phase-1-spec.md:36` (fields `id, question, kind, expected_component_ids, evidence`); `architecture-ontology-plan.md:66`.
- What is wrong:
  - "No related-only pair receives an equivalence decision" needs a pair and an expected relation; the schema has only an owner list.
  - Existing search never issues an equivalence decision, so that condition holds trivially at baseline.
  - Existing search already abstains: two off-topic queries each printed `no component matched`. If the four unsupported prompts are that easy, the abstention condition is saturated too.
- Consequence: Eight of the 12 cases can pass without the ontology doing anything, so the gate rests on the four ownership cases in F1.
- Change:
  - Add fields for the related component and the expected relation or disposition.
  - Require the unsupported prompts to share vocabulary with real components (hard negatives).
  - Record the baseline result for all three kinds.

**F4. Gate B asks for byte-identical reruns of a step that an author performs.** Blocking for the GND integration.
- Where: `architecture-ontology-plan.md:65`, `:38`, `:33`, `:21`.
- What is wrong:
  - By the milestone's own research note (`research_notes/.../gnd.md`), the pinned GND route is `gnd recovery inventory`, then an author-written model, verbalization and report, then `gnd recovery verify`. The note also says it is a one-time procedure.
  - The plan calls this "replayed extraction" and tests "second identical run produces byte-identical output" and "extractor-unavailable".
  - It does not say which artifact is deterministic (inventory, verifier, adapter) and which is a retained authored proposal.
  - It does not say what "extractor" means when the extractor is an agent.
- Consequence: Phase 2 either fails Gate B on the authored step, or passes it by replaying retained output, which does not test maintenance after a code change.
- Change:
  - Split the gate. Determinism applies to inventory, verify, the adapter and reconciliation over a retained model.
  - Re-extraction after add, rename, move and delete is measured separately: agreement with the key, review effort and cost.
  - State that incremental reconciliation is dev-tools' to build, since GND does not provide it.
- Reproduce: read only. `gnd` is not installed on this machine.

**F5. Phase 1 claims gates that exit 0 and also zero lines of code.** Hardening.
- Where: `phase-1-spec.md:26`, `:50`, `:58`, `:22`.
- What is wrong:
  - A1 to A4 "exit 0", and a malformed fixture "exits nonzero", but no command exists.
  - "Exact comparison commands are due in the pilot record before phase 2", which is after the gate they define.
  - A3 (endpoint resolution, dangling endpoint refused) needs a validator, yet the spec estimates zero product or test-code lines and declares "A script change comes with a test" inapplicable.
- Consequence: Gate A's record cannot say "exited 0" for a command, which this project's definition of a gate requires. Otherwise an untested throwaway script decides the gate.
- Change: Name the commands in the spec. Either scope a small tested checker into phase 1, or restate A2 and A3 as manual inspections with a named reader and no exit code.

**F6. Independence of the labels is asserted but not arranged.** Hardening.
- Where: `phase-1-spec.md:36` ("Key authors label from source before inspecting retrieval results"); `architecture-ontology-plan.md:64`.
- What is wrong:
  - The spec's own Design table (`:30-34`) already reports six search results, and the plan reports index review output, so the drafting party is exposed.
  - The second reader is not named: owner, other tool or other person.
  - No rule says what happens to a case the two readers disagree on: dropped, or kept with the adjudicated label.
- Consequence: A reader cannot tell from the pilot record whether the key was blind.
- Change: Name the two labellers, state each one's exposure, and fix the disagreement rule before labelling.

**F7. "Pin Git tree" is not enough for provenance on this checkout.** Hardening.
- Where: `phase-1-spec.md:36`, `:7`; `architecture-ontology-plan.md:27` ("input identity").
- What is wrong: The reviewed state is `314499028d90` with uncommitted changes, and the pilot folder is untracked. The research note records that the fact export identifies HEAD even when the working tree contributes changed bytes.
- Consequence: A baseline captured now would carry an identity that does not match the bytes searched, and A1's rerun "at the pinned inputs" could differ with no visible cause.
- Change: Require a clean tree or an explicit tree hash plus per-file digests for the catalogue and settings. Have A1 refuse a dirty tree.
- Reproduce: `git status --short` shows 22 entries, including modified `.devtools/project.md`. I did not confirm the HEAD-labelling claim in the export itself.

**F8. The first obligation's source does not say what the table attributes to it.** Completeness.
- Where: `architecture-ontology-plan.md:19` against `:15`.
- What is wrong: The row cites `component-index/007-close.md` for "Give overlapping responsibilities names". That record's residual (lines 271-273) only says the test does not check what an entry says. The same paragraph of the plan says no prior close assigns a new implementation here.
- Consequence: A harvest for phase 1 finds no such obligation in the cited record. The same doubt applies to `reachability-evidence/005-close.md` at `:22`, whose residuals I read and found no maintenance obligation for this milestone.
- Change: Cite the owner alone as the source and list the closes as boundaries retained.

**F9. Gate D enforces refusal before any evidence that refusing is cheap enough.** Completeness.
- Where: `architecture-ontology-plan.md:67`, `:73`, `:50`.
- What is wrong: "Omitting consultation or leaving stale touched evidence refuses in enabled mode" is fixed in the plan. The recurring review budget is deferred to phase 1, and no gate sets a ceiling on false refusals or on maintenance effort per change.
- Consequence: The milestone can close with a gate that blocks commits on stale assertions at an unmeasured cost to the adopter.
- Change: Add to Gate B or D a measured bound (stale-assertion count and minutes per change in the rehearsal), with an advisory mode as the fallback if it is exceeded.

**F10. Style.** `architecture-ontology-plan.md:33` calls it "GND's extract-model-from-code workflow"; the research note names it `gnd-model-from-code`, with commands `gnd recovery inventory` and `gnd recovery verify`. Use the real names and the pinned commit `391db8de`.

## 2. What I checked and found true

- **Hashes:** both files match the brief.
- **Coverage:** search prints `coverage: 24/24 devtools, skills modules assigned to components` (`plan:15`).
- **Leads:** `components_index.py review` prints 65 leads from 17 components. The breakdown is 26 repeated public names, 17 unreadable run-time loads, 1 description older than its code, plus 15 stated loads the code does not show and 6 unimported components.
- **Fact stream:** `facts --modules` emits `component_runs` rows with a `stated` flag, as `plan:15` says.
- **component-index close:** `007-close.md:271-273` limits its check on description truth.
- **duplication-audit close:** `007-close.md:85` leaves semantic duplication judgments to the independent reviewer.
- **Spec searches:** "find existing capability" and "component graph" return `components.index`; "guarded join" and "reachability evidence" return `components.rules` and `components.reach`; "reuse decision" and "plan component" return the receipt and plan surfaces (`spec:32-34`).
- **Standing rules:** `.devtools/project.md` lists seven, and the spec names all seven.
- **GND pin:** `.github/workflows/gates.yml:37` and `:84` pin commit `391db8de…`.
- **Plan shape:** sections 0 to 10 are present, with a 1 → 2 → 3 → 4 order.
- **Read-only:** `git status --short` had 22 entries before and after my commands.

## 3. What I could not check, and why

- **GND recovery behaviour, cost and output vocabulary:** `gnd` is not installed here, and I did not fetch the upstream repository. F4 rests on the milestone's own research note.
- **The HEAD-labelling claim in F7:** I did not locate the identity field in the export; it is taken from the research note.
- **The process-phase spec template:** I did not compare the spec's section list against it.
- **Adopter and plugin-delivery behaviour (Gate D):** nothing is built yet.
- **`literature.md` and `packages.md`:** not read.

VERDICT: CHANGES_REQUESTED
