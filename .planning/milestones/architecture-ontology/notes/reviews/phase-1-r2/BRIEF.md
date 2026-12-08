Follow-up Phase 1 evidence review. Can the repaired reserve baseline satisfy the amended phase criteria, given the authorized agent adjudication, independently discoverable source, and tested custody? Check the original ledger and the neighbours of the repairs. Identify numbered findings with citations, consequence and reproduction where possible. Treat private aggregates as attestations, request no sealed artifacts. Scope is evidence only. Record reviewed claims and limitations. End with APPROVE or CHANGES_REQUESTED.

File 001-plan.md SHA-256 1d3cf99c0d1af310f93448a9757f9db492d82f006c82e172d85d4bab8c181c72
1: ---
2: milestone: architecture-ontology
3: station: plan
4: skill: dvtm:start-milestone
5: scope: plan
6: date: 2026-12-07
7: gate:
8:   command: "ruling: owner approved .planning/milestones/architecture-ontology/notes/architecture-ontology-plan.md sha256 e95cf91a9678cb9d138bdd02b59d542d0d6730727d1a676019b00b5d8c433923"
9:   exit: "n/a -- ruling"
10: evidence:
11:   - path: .planning/milestones/architecture-ontology/notes/architecture-ontology-plan.md
12:     sha256: e95cf91a9678cb9d138bdd02b59d542d0d6730727d1a676019b00b5d8c433923
13:   - path: .planning/milestones/architecture-ontology/notes/phase-1-spec.md
14:     sha256: c42c5832aa8811fa776bd29c71712c39b9d8b48743e2f6bc576088619d10fbe8
15:   - path: .planning/milestones/architecture-ontology/notes/reviews/plan-r5-gnd/review-request.json
16:     sha256: e0e562be5d1b52548ab90209d5c85ba35baa89a9d3e96cc82ea9cb67a27642d0
17:   - path: .planning/milestones/architecture-ontology/notes/reviews/plan-r5-gnd/panel-run/run.json
18:     sha256: 8e1dad3df036ef07d53ade8a2ecf84b0cdf2787c8a86fd6ce298b28a34bd6bac
19:   - path: .planning/milestones/architecture-ontology/notes/reviews/plan-r5-gnd/synthesis.json
20:     sha256: c9a81ae11c5223fef6875123649059a2ffd3218861893de9accda39afa9572ea
21:   - path: .planning/milestones/architecture-ontology/notes/reviews/plan-r5-gnd/PANEL-REVIEW.md
22:     sha256: a110c4232a47081412e056727117b72903d849632cdb5fe34c537d1826d0cdf6
23:   - path: .planning/milestones/architecture-ontology/notes/reviews/plan-r5-gnd/validation-diagnosis.md
24:     sha256: 2a22640d10177343fdb205c9546f855591f1c78d286f1fa16686e5a6d91adc21
25: ---
26: 
27: # Claim
28: 
29: The owner requested closure of planning for execution. This ruling closes the plan gate on the six-phase plan identified above. The reviewed plan retains its original header and digest. This numbered record supersedes its draft status.
30: 
31: ## Gate output (verbatim)
32: 
33: Owner message in this chat on 2026-12-07:
34: 
35: > can we close the plan of the milestone so that I can start the execution?
36: 
37: ## Plan review
38: 
39: Round 4 and round 5 used identical plan bytes. Round 4 exited 16 with two valid seats. Round 5 added final-answer delivery instructions. The panel and finalization commands both exited 0. Claude, Codex, Gemini and Kimi returned complete responses. Qwen lacked its OpenRouter credential and GLM returned HTTP 401. Codex and Gemini recommended approval. Claude and Kimi recommended revision. All 15 concerns had matched evidence. The report groups four of these into two shared issues and retains eleven singletons. For comparison, round 3 had 13 concerns: two supporting one shared issue, and eleven singletons.
40: 
41: ## Boundary
42: 
43: The plan ruling permits entry into phase 1 under the manual milestone workflow. The phase 1 spec, its role appointments and implementation have their own owner gate. The budget and performance criteria are prospective. These records and their digests are local working-tree evidence pending a commit.
44: 
45: ## Open questions and phase handoff
46: 
47: Use the [round 5 report](notes/reviews/plan-r5-gnd/PANEL-REVIEW.md) when harvesting the affected specs. The ranking and pilot-miss policy remains the one in the approved plan unless the owner amends it.
48: 
49: | Owner gate | Findings to disposition |
50: |---|---|
51: | Phase 1 | Confirm holdout families exclude public development controls. Confirm named evaluation roles and the pilot-miss ruling. |
52: | Phase 2 | Assign an independent author and custodian for the mutation key and record its digest before implementation. |
53: | Phases 3–4 | Preserve the owner's decision on ranking misses. Specify identity evidence for semantic rulings and measure regeneration of unaffected assertions. |
54: | Phase 5 | Decide how start records bind to the admitting receipt and how later verification detects omitted or stale receipts. Specify receipt storage, expiry, fresh-clone and CI behavior, independent census authorship and initial scope approval. Exercise old entry points, in-flight completion and review or close while bootstrap is pending. |
55: | Phase 6 | Take an owner ruling on recovery if the required Fable 5.2 authoring route becomes unavailable. |

File 002-amendment.md SHA-256 4804f5147a95a4902de467fa3becbf755f9acf3e1cd54b068fa6b1b46ff28287
1: ---
2: milestone: architecture-ontology
3: station: plan
4: scope: amendment
5: date: 2026-12-07
6: evidence:
7:   - path: notes/architecture-ontology-plan.md
8:     sha256: dcaf66d74bed9c3cb73e8eb391b1f3feacfd992508494e00ed8a1c867eb8094b
9:   - path: notes/reviews/plan-r5-gnd/reviewed-plan.md
10:     sha256: e95cf91a9678cb9d138bdd02b59d542d0d6730727d1a676019b00b5d8c433923
11:   - path: notes/pilot/trial.md
12:     sha256: d87bc04ba14ce79cbd2f6a9a6577c2d816582a1edb01f611c9d9f3226f7a7394
13:   - path: notes/pilot/mapping-review.md
14:     sha256: b777424afd8056319de742f1bd3911de0831530ec47c42da0ad3a824690cedbe
15: ---
16: 
17: # Owner ruling
18: 
19: > I approve the scope amendment. Use existing component facts plus independently reviewed manual mappings, keep Gate B’s census, provenance, invalidation and replay requirements, and continue with auto=true.
20: 
21: Amendment A1 in the canonical plan discharges the pilot-miss decision in §9. The owner approved the route. Codex translated its impact into phase criteria and close predicates under the existing delegation. Record 001 and the original reviewed plan remain the evidence for the earlier ruling. Earlier reviewer opinions cover those earlier bytes.
22: 
23: # Gate evidence and boundary
24: 
25: From the clean pinned pilot checkout, the Python 3.12.13 facts --modules export repeated byte for byte (cmp exited 0). Both public delegation proposals resolve to component endpoints and specific call sites. Independent semantic rulings and the sealed 20-case baseline remain outstanding. Gate B implementation and the phase completion record depend on phase 1 closure. The amended route retains the phase 2 mutation-key freeze and separate diff and close reviews.

File notes/architecture-ontology-plan.md SHA-256 dcaf66d74bed9c3cb73e8eb391b1f3feacfd992508494e00ed8a1c867eb8094b
1: # Architecture ontology
2: 
3: Draft awaiting the owner’s plan ruling. Round 3 reviewed plan SHA-256 `a629da1e3daac9da2426230bb8ded802e44616934fbcdd846e90130aca1cd5aa`. This revision addresses its 13 retained concerns. Round 4 uses the GND advisory panel on the revised plan alone. Manual owner gates remain in force. [Round 3 report](reviews/plan-r3-gnd/PANEL-REVIEW.md)
4: 
5: Give a developer adding a capability a reproducible answer to three questions. Which component already owns this responsibility? Which other components participate, and how? What evidence would change that answer after the edit?
6: 
7: The full proposed scope requires a paired retrieval improvement on frozen cases, reproducible maintenance after a code change, a clean adopter rehearsal from planning through verification, a mandatory first-use build that guards every new milestone and phase, and a verified GitHub Pages guide produced with Fable 5.2. Section 9 specifies the owner ruling required if a pilot misses. All budgets and thresholds are proposals.
8: 
9: ## 0. Binding design rules
10: 
11: Keep component IDs stable and the existing component index authoritative for membership. Separate observed source facts, explicitly maintained responsibilities, and inferred candidates. Preserve provenance, unknowns and revision identity. Semantic similarity alone never authorizes deletion or consolidation. All seven project rules in `.devtools/project.md` bind each spec.
12: 
13: ## 1. Scope, sources and authority
14: 
15: The owner's request and subsequent amendment supply the workflow, admission and documentation obligations. At checkout `314499028d90`, component search reported 24/24 assigned modules. Index review reported 65 leads across 17 components, including 26 repeated public names, 17 unresolved runtime loads and one description older than its code. These are leads, with no measured semantic-overlap precision. The generated graph already distinguishes imports and runtime loads, including stated loads. The component-index close (§ Residuals) expressly limits its checks on description truth. The duplication-audit close leaves semantic duplication judgments to independent review. Retain both boundaries. No prior close assigns a new implementation to this milestone.
16: 
17: | Obligation and source | Existing capability | Phase and evidence |
18: |---|---|---|
19: | Give overlapping responsibilities names (owner) | components.index, handwritten verbs and IDs | 1 fixture key, 3 paired results |
20: | Extract and relate components (owner) | components.index facts, components.reach, components.rules guarded joins, GND extraction workflow | 2 replayed extraction with source mapping |
21: | Consult in planning and during changes (owner) | component search receipts and reuse decisions | 3 ranked answers, 4 end-to-end decision |
22: | Maintain and verify after changes (owner) | commits.check, base/staged/range views | 2 reconciliation, 4 stale-evidence refusal |
23: | Build on next repository use and require a valid ontology before new starts (owner amendment) | shared skill entry, milestone planning, direct and orchestrated phase entry | 5 first-use and admission matrix |
24: | Document the lifecycle with Fable 5.2 on GitHub Pages (owner amendment) | existing docs/ site and real-output captures | 6 adopter walkthrough and Pages publication check |
25: | Preserve the semantic review boundary (duplication-audit/007-close.md) | independent diff review | 3 negative controls, 4 reviewer evidence |
26: 
27: ## 2. Contract proposal and product behavior
28: 
29: A project defines a responsibility once with a stable ID, a preferred name, alternative names, a short scope note and optional broader responsibilities. A component can implement several responsibilities. Many components may implement one responsibility intentionally. A maintained assertion names its subject, relation, object, source and status. The ontology references component IDs and existing evidence locations. Generated observations include extraction method and input identity. A candidate carries its supporting assertions and a disposition with rationale. Reserve “equivalent” for an explicit reviewed decision. Surface superseded IDs and stale support.
30: 
31: For example, “publish the plugin” can involve both release and build. A query should identify the component accountable for publishing, show the build component as a collaborator if supported, and explain the difference. Adding an alias should improve retrieval without making those components duplicates. A planner records reuse, extend, intentional parallel implementation or new capability against the candidates consulted.
32: 
33: When supporting evidence disappears, retire the affected observation from the current view. If an accepted mapping loses its last support, mark it stale and exclude it from current answers pending review. Retain the prior mapping, rationale and evidence identity in history. A verified move can attach new evidence to the same stable responsibility ID. A deleted implementation cannot remain a current owner.
34: 
35: ### First-use admission and recovery
36: 
37: Every repository-scoped entry checks readiness before ordinary work. Build, repair, status, diagnostics, cancellation and recovery of a pending request are callable before verification. For a phase durably started before upgrade, first use still initiates bootstrap. If pending, show the diagnostic and allow the same phase to resume and finish under its recorded entry contract. Bind this exception to the pre-upgrade phase ID and start revision. An advance that allocates a new phase always runs admission. Creating a milestone, a direct phase, or an orchestrated next phase always requires admission before any start artifact is written.
38: 
39: First use initiates inventory and builds all mechanically supported facts. The driving agent prepares any proposed responsibility mappings. The maintainer resolves semantic decisions or names a reviewer in a dated, repository-scoped delegation before adjudication. Bind the ruling to that delegation, author and reviewer identities, mapping, evidence and input digests. A delegate can be a different human or an explicitly authorized separate agent session in a different harness from the author. A self-grant, author-as-reviewer or reused author session refuses. A maintainer who authored a mapping uses an independent delegate. This rule also applies to semantic changes during routine maintenance. Mechanical refresh that preserves the accepted meaning cites the existing ruling. When input, a required tool or a decision is missing, an unattended invocation returns promptly with a pending request ID, a reason and the next recovery action. An interactive caller may complete the same recovery immediately. Neither mode admits its own unreviewed proposals. Store recoverable request state under repository-local dvt state, outside milestone and phase start files. Bind it to the repository, target, operation and input identity. Cancellation retires that request without starting work. Resume rechecks current inputs and consumes a verified request once. Concurrent callers for the same start share that outcome. Phase 5 must test interruption on either side of creating the start artifact.
40: 
41: The verification receipt binds the repository identity, scope and source-content manifest, accepted ontology and evidence digests, dvt release and ontology contract version, extractor identity/version and effective configuration. At upgrade the admission check compares these fields even when sources are unchanged. Reverify a supported compatible change and issue a new receipt; rebuild or migrate an incompatible contract. Unknown compatibility requires repair. For out-of-band source changes, refresh only affected evidence where dependency coverage permits it. Recompute inventory for additions and deletions. Expired receipts never authorize a new start.
42: 
43: Derive a reference census at the selected Git view independently of the bootstrap configuration and extractor. Enumerate tracked files from Git, include staged additions/deletions for a staged view, and classify each path as source or a justified exclusion under the project scope approved before inventory. Treat unclassified files as unresolved. Compare path sets and disposition counts with the generated inventory. An unexplained omission, including one produced by narrowing the generated configuration, keeps admission pending. Freeze the externally enumerated census and exclusions before each Gate E fixture. Every configured source path needs an inventory disposition. For unsupported languages a maintainer may provide evidence-backed manual mappings and record the limits on automated coverage. Populated components need at least one supported or reviewed manual responsibility mapping each before admission. Explicit unknowns can describe remaining relationships. A repository full of unknowns cannot qualify as an empty repository. A truly empty inventory gets a zero-source receipt bound to that inventory. A missing required GND executable leaves construction pending with the pinned installation or repair procedure. An already current receipt may be checked locally without invoking GND when the pinned verifier contract allows it. Gate A determines the dependencies to ship.
44: 
45: ## 3. Dependencies and artifact homes
46: 
47: The existing fact export, `components_index.py facts --modules`, reports 24 component-run edges, zero component-import edges, seven subsystem memberships and 27 component-test links in this checkout. Preserve the existing `distinct_from`, duplicate dispositions, and source-versus-declared evidence. Two public development examples come with evidence: the duplication-audit rehearsal's adjudicated queue duplicate and migration's delegation to `sync.other_plans` despite the sync entry still describing repeated logic. Reserve fresh examples for scoring.
48: 
49: At the CI pin `391db8de`, use `gnd-model`'s code route (`gnd-model-from-code`). Run `gnd recovery inventory` on selected sources, author and review the three-file recovery bundle, then run `gnd recovery verify`. Verification checks evidence and coverage. Maintainers judge whether a recovered term means the same thing across two components. Use a digest of actual inputs in the staged or range view since the fact export's HEAD alone does not identify working-tree bytes. Reuse GND consolidation and change procedures where they preserve the reviewed IDs.
50: 
51: The literature supports comparing an engineer's intended architecture with the evidence recoverable from code (software reflexion models), and giving one concept preferred and alternative labels (SKOS). jQAssistant provides an implementation precedent for concept enrichment followed by constraint checking. FAMIX, EvoOnt and CodeOntology supply structural or evolution vocabularies. Select RDFLib/pySHACL only if a demonstrated interoperability or graph-validation requirement warrants the installation and maintenance cost. Phase 1 records the trade-off against the existing fact export and GND. [Literature and package comparison](<reports/Software architecture ontologies.md>)
52: 
53: First compare the pinned GND code-recovery route and available tooling against the existing fact stream on a pinned, bounded sample. Record invocation, inputs, versions, output vocabulary, unsupported constructs and review effort. Bridge useful entity and fact types to the maintained assertions. Keep extraction reproducible offline from checked-in inputs in verification. Keep project vocabulary versioned alongside its component index, with one authored home and generated views. Phase 1 fixes proposed paths and records the dependency decision before a runtime package is adopted. No mandatory service.
54: 
55: ## 4. Phases
56: 
57: 1. **Measure the gap and freeze the vocabulary contract.** Capture existing search rankings, manually labelled responsibilities, hard negatives, a source-grounded GND extraction trial design and exact comparison rules. Deliver the pilot corpus and dependency decision. Gate A in section 9.
58: 2. **Extract and reconcile.** With an adopt ruling, use the GND workflow on the pilot to extract candidate entities and relations, crosswalk to index IDs and compare with independently labelled source evidence. Implement the smallest deterministic adapter and reconciliation needed by the trial. Apply the current-versus-historical lifecycle in section 2 to declared, observed and unresolved relations. Gate B.
59: 3. **Consult and adjudicate.** Extend existing capability search with responsibility and relationship queries. Show candidate reasons, differing responsibilities, incomplete coverage and an abstention. Carry the decision into the existing reuse receipt. Gate C.
60: 4. **Maintain the ontology during everyday work.** The planner consults the current ontology and records the chosen owner and affected responsibilities. The implementing agent updates authored responsibilities, aliases, relationships and rationale alongside the code, regenerates affected observations and submits both in the same change. The verifier compares staged and cumulative changes against the previous verified snapshot, flags missing or stale mappings, and requires repair before completion. An unrelated edit verifies without regenerating unaffected assertions. Seed the fresh adopter with the explicit phase 2 build before the phase 4 rehearsal. Exercise direct, orchestrated and resumed work there and in dev-tools. Gate D.
61: 5. **Build on next use and enforce admission.** On the first repository-scoped dvt invocation after installation or upgrade, check for a verified project ontology. When missing or invalid, enter the build or repair workflow before continuing. This bootstrap can run outside a milestone or phase. Inventory the repository, initialize a missing component catalogue where needed, build and verify the model, then resume the original request. The shared admission check guards milestone creation and every new phase, including direct phase starts and advances driven by an existing milestone. Run it before writing a plan, spec, phase state or start record. Existing verified repositories use a freshness check. On failure retain recovery information and leave the requested start pending. Gate E includes the adoption and upgrade instructions in `docs/adopt.html` and links at the milestone and phase entry pages in the same release. Bootstrap dev-tools with its delivered phase 5 build before starting phase 6.
62: 6. **Document the workflow with Fable 5.2 on GitHub Pages.** Fable 5.2 authors the first walkthrough draft from verified phase 4 and 5 transcripts, including failure and recovery instructions. The documentation implementer edits it and the independent adopter replays it. Integrate the guide into the existing Pages site. Retain Fable's contribution and the disposition of its feedback. Gate F.
63: 
64: Dependencies are 1 → 2 → 3 → 4 → 5 → 6. Phase 4 owns ongoing maintenance. Phase 5 calls the same build and verification operations at admission. Milestone close is separate.
65: 
66: ## 5. Documentation, delivery and compatibility
67: 
68: Document first use for fresh and upgraded repositories, the routine edit cycle, and recovery from an interrupted build. Phase 6 owns the complete guide in `docs/`, linked from `adopt.html`, `components.html`, `milestone.html` and `phase.html`. The phase 5 guide includes the pinned prerequisites, pending-state diagnostic, cancellation and recovery commands from the actual rehearsal. Phase 6 expands it into the full walkthrough. Keep each contract in one home and link from consumers. Read existing catalogues and historical receipts in place. Repositories that already use dvt enter the same first-use build flow after upgrading. Update both generated plugins through the builder, bump when a skill or agent changes, and capture the real commands in the relevant docs. Pin tooling and record license/runtime cost for any new dependency.
69: 
70: ## 6. Risks and controls
71: 
72: Synonyms may conflate roles. Include same-name/different-purpose, collaborator and deliberately parallel cases. Missing static edges are unknown. Recompute or expire assertions on input changes, including renames and deleted evidence. A generated proposal cannot approve itself. Keep adjudications idempotent and preserve dismissals only while their evidence identity remains current. Record elapsed time, corpus size, missing facts, human decisions and incremental diff size. Use these measurements at phase gates before scaling coverage.
73: 
74: ## 7. Out of scope
75: 
76: Whole-program semantic equivalence, automated refactoring, a hosted graph database, universal language coverage and migration of unrelated milestone records.
77: 
78: ## 8. Execution, approval and review protocol
79: 
80: Round 1 returned CHANGES_REQUESTED. See the [verbatim review](reviews/plan-r1/review.md), [findings ledger](reviews/plan-r1/FINDINGS.md) and preserved packet in the same folder. Selected instrument is the released process-phase review helper, Claude Code with claude-fable-5-2, at most high effort. The owner requested consultation. Retain the exact packet, verbatim opinion, hashes and disposition in notes/reviews. Manual plan and spec rulings precede implementation. Use the released phase workflow, focused gates, diff and refactoring reviews. Close with the question sweep, independent close review, numbered record and full CI under project rules. The owner controls commits and publication.
81: 
82: The owner requested one further advisory round on these amended bytes. Budget one GND run with the same rubric and high profile. Preserve case-by-case disagreements. After this round return findings to the owner before another prose revision or panel run. Round 3 retained one shared concern and eleven individual observations. This round reviews the resulting changes.
83: 
84: ## 9. Verification story
85: 
86: | Gate | Test and proposed outcome |
87: |---|---|
88: | A — baseline | Freeze 20 labelled prompts before tuning: 12 paraphrased ownership queries, four related-but-distinct cases and four unsupported queries with plausible vocabulary matches. The custodian isolates prompts, keys and revealing baseline outputs from both vocabulary and ranking implementers. Retain access and digest evidence through candidate freeze and a single unsealing under the [phase 1 spec](phase-1-spec.md). Reserve at least two scored families disjoint from all development families, including public controls. Freeze the component-ID-to-family key before tuning and verify zero intersection for ownership and related-pair endpoints. Hard negatives are checked for exposure by the custodian. Retain exact input revisions and complete baseline rankings. A second reader can reproduce all 20 classifications and adjudicate disagreements before freeze. Record known fixture exposure. Require the GND trial decision described below before phase 2. |
89: | B — extraction and reconciliation | Compare a small labelled slice under add, rename, move, delete, unchanged rerun and extractor-unavailable scenarios. All expected typed relations and unknowns match the fixture key, invalid endpoints refuse, the deterministic adapter over identical retained inputs produces byte-identical output. Compare inventory contents and verifier verdicts across repeat runs. Separately exercise fresh recovery against changed source for each mutation, requiring all expected active, stale and historical dispositions to match the predeclared key for every mutation, with zero unsupported claims promoted. Record author effort. dev-tools owns incremental reconciliation. An unavailable GND executable or unavailable author diagnoses incomplete refresh and never advances the last successful snapshot. |
90: | C — usefulness | On the frozen ownership queries the top three contain the labelled owner on at least two additional cases out of 12 versus index search, with zero lost baseline hits. On all four related cases return both labelled participants, their expected relationship and its evidence. No related-only pair receives an equivalence decision and all four unsupported queries abstain. Score every case including failures. Record all first-run scores. If the baseline leaves fewer than two possible gains, record the ceiling as an unproven retrieval target and apply the pilot decision below with the original corpus intact. Keep exposed cases for development only in any subsequent experiment. A blinded reader compares the change decision under both tools against each expected disposition. Require two additional correct decisions and zero newly incorrect decisions across the 20 cases. This small pilot supports a local adoption decision. Record top-one and reviewer effort alongside the primary metric. |
91: | D — maintenance | Rehearse new, extended, renamed, moved and removed responsibilities plus an intentional shared implementation. Fill all six cells of dev-tools/fresh adopter × direct/orchestrated/resumed. In every cell show the input snapshot identity, consultation receipt, code-only refusal, corrected code and ontology diff, staged verification and cumulative PR verification. Replay one of the six affected cases and one independently labelled clean control in each cell. A code-only change that leaves a stale claim refuses, the corrected pair exits 0, and a resumed phase picks up the same evidence. Require zero false refusals across six labelled clean changes and at most ten minutes of manual maintenance on each of six affected changes. In each affected cell require the scoped semantic ruling when meaning changes. Try an implementer-authored unreviewed mapping, require refusal, then repeat with an independent ruling. For a mechanical move verify continuity of the existing ruling. Allow one repair and full rerun on six previously sealed affected cases and six sealed clean controls, one pair per cell. The independent custodian freezes both sets before the first run and reveals the reserve set only after the repair digest is frozen. A second miss holds phase 5 pending an explicit owner ruling on the recorded measurements. |
92: | E — first use and admission | Exercise fresh, upgraded, current, stale, incomplete and interrupted repositories through first use, new milestone, direct phase and milestone-driven phase starts. Include manual and automatic execution, both plugins where applicable, and synced delivery. A verified build covers the repository’s configured source inventory, accounts for each in-scope component and unresolved item, resolves accepted mappings and matches current input digests. A marker file, empty model over populated source, foreign or partial snapshot must fail. An empty repository can bootstrap a verified zero-source inventory and must refresh on its first code addition. Successful build resumes the requested action once. Failure creates zero start artifacts. Retry or simultaneous first use yields one verified snapshot and no duplicate start. A current ontology proceeds without rebuilding it. Exercise same-source incompatible and compatible upgrades, out-of-band edits, Python-only, mixed-language, non-Python-only, absent GND and absent reviewer. Verify each admission or pending outcome against section 2. Exercise status, cancel, pre-upgrade resume and failure recovery, including concurrent retries. On the pinned pilot machine record five current-snapshot checks (each ≤5 seconds) and one external-source edit repaired incrementally (≤10 manual minutes). If exceeded, stop for an owner ruling. Publish the phase 5 first-use instructions with enforcement. |
93: | F — GitHub Pages | Fable 5.2 produces the first draft from verified transcripts. Retain the prompt, raw output, draft digest and editorial dispositions. The independent adopter replays the edited guide on fresh and upgraded fixtures, including refusal, repair, successful start and a normal maintenance change. Verify local rendering, captures, navigation and relative links. This pre-merge gate permits the phase 6 record and documentation PR. At owner-authorized merge retain the merged commit and Pages deployment identity. At milestone close fetch the live URL and incoming links, compare the served guide to the merged guide, and record the URL and result in the close record. Pending merge or deployment leaves close pending. |
94: 
95: **Gate A dependency decision.** On the pinned two-family development slice in the phase 1 spec, recover at least one reviewed mapping per family plus one independently witnessed typed relation; all three must resolve to source evidence. Require complete census dispositions, zero unsupported promotions, successful retained-bundle verification and refusal of a changed evidence file. Measure manual authoring and review time against a proposed 60-minute total pilot ceiling. Adopt only when all predicates hold. Reject on reproducible semantic or verification failure; escalate missing prerequisites, incomplete evidence or excess cost. Only adopt unlocks the GND-backed phase 2 as written. Publish the support matrix, pin and adopter recovery instructions with the decision. These are pilot thresholds for the owner to rule on.
96: 
97: **If a pilot misses.** At A, record reject for a reproducible failure or escalate for unavailable evidence or exceeded budget. Stop before phase 2. At C, any missed threshold, unavailable headroom or compromised holdout leaves retrieval improvement unproven. Stop before phase 4. In both cases retain denominators, original results and input digests. At the owner gate choose one of three dispositions: pause; authorize a bounded repair with a new spec, budget and independently sealed evaluation; or approve a written scope amendment preserving mandatory construction and maintenance. For an A miss the proposed amendment uses existing component facts plus independently reviewed manual mappings and must demonstrate the same Gate B census, provenance, invalidation and replay outcomes before phase 4. For a C miss retain explicit responsibility lookup with evidence and the existing component search as fallback; record improved ranking as an unmet residual. The owner must amend the phase criteria, dependencies and close predicates before either alternative can proceed. No fallback admits an unverified start or turns the failed pilot into a success.
98: 
99: **Full bootstrap budget (Gate E).** Freeze machine, installed versions, commit, independently enumerated source census and reviewer availability before timing. Upgrade a populated dev-tools fixture covering at least the planning baseline of 17 components and 24 counted modules, starting with its existing catalogue, zero ontology receipts and no pre-authored ontology mappings. Begin the monotonic clock at the first repository-scoped request for a new phase. End when that exact start is admitted and its single start record exists. Include extraction, missing-dependency setup, all human decision waits, verification, interruption recovery if incurred and resume. Log start/end, phase timings, cumulative active human person-minutes across all participants, and coverage. Proposed limits: **120 elapsed minutes and 60 active human person-minutes**, both inclusive. Timeouts, incomplete coverage and missing reviewers leave the start pending; no partial admission. At 120 elapsed minutes an unfinished build misses. If a further human action would exceed 60 person-minutes, stop before that action and record the required work. A build that has used exactly 60 person-minutes may finish mechanically within the elapsed limit. On a miss hold phase 5 and rollout. The owner may authorize a bounded optimization and a fresh cold fixture or revise the budget prospectively with rationale. Keep the first measurement. Warm-check and incremental-repair limits above are separate.
100: 
101: **Gate E fixture key.** Before implementation the phase 5 owner gate freezes a table of fixture ID, independent census, entry, mode, delivery, starting receipt, expected exit/status, expected receipt identity changes and start count. Exercise every applicable new-start entry on plugin and synced delivery in manual and automatic modes for both current and missing receipts. Rotate other states across those combinations, justify omitted combinations and retain a coverage report. Freeze these minimum outcomes:
102: 
103: | Starting condition and operation | Expected result and count of new starts |
104: |---|---|
105: | Current receipt, including a concurrent duplicate of the same request | Admit once, identical verified receipt, one new start |
106: | Missing, stale, compatible upgrade or incompatible upgrade, with complete inputs and valid rulings | Build, repair, reverify or migrate as appropriate. Issue a current receipt and admit once |
107: | Missing GND when required, missing independent ruling, self-delegation, omitted source, foreign receipt or interrupted build before verification | Pending, zero starts until repair. Preserve or quarantine prior evidence and prevent its use for admission |
108: | Cancel a pending request, or resume a phase already started before upgrade | Zero new starts. Cancellation retires the request. Resume continues the recorded phase with a diagnostic |
109: | Interrupted between verification and start publication or immediately after publication | Retry reuses the verified receipt and operation identity. Exactly one start across both attempts |
110: | Empty source census, non-Python-only or mixed sources | Admit once with the matching zero-source or fully accounted receipt. Inject an omitted source into each populated fixture and require pending with zero starts |
111: 
112: **Accountable roles.** At the phase 1 spec gate the owner records a named custodian, independent label reader and phase 3 blinded decision reader alongside the excluded implementers. Missing appointments hold the freeze. At the phase 4 spec gate appoint the independent custodian for the maintenance reserve set. At the phase 6 spec gate appoint the independent adopter responsible for replay and name the person responsible for the post-deployment close check. Record any replacement before that person receives protected material.
113: 
114: Exact new CLI gates depend on phase 1. Record actual commands and exit codes when implemented. Existing gates include `python3 devtools/build_plugins.py --check`, the strict component check and the full-suite command in AGENTS.md at close.
115: 
116: ## 10. Owner decisions and open questions
117: 
118: The owner requires a built ontology on next use and before every new milestone or phase. This supersedes the earlier opt-in proposal. Overlap candidates still require judgment. Proposed pilot choices are curated responsibility names, Python-backed structural evidence first, and the evaluation and maintenance budgets in section 9. The plan gate decides scope and thresholds. Phase 1 decides the smallest viable GND bridge, vocabulary encoding and recurring review budget against measured pilot evidence. If extraction lacks usable component mappings, return to the owner with the failed trial before building another extractor.
119: 
120: ## Effective amendment A1 — component facts and manual mappings
121: 
122: On 2026-12-07 the owner approved the Gate A scope amendment after the [public trial](pilot/trial.md). The preceding sections retain the wording approved in 001-plan.md. This amendment governs each reference to the GND-backed implementation, including §§2–5 and §§8–10.
123: 
124: **Phase 1.** Retain the original extraction result and measured limits. The dependency decision selects the existing component fact export and independent review of source-grounded manual mappings. Record the four public component endpoints, proposed responsibilities and directed source witnesses. Each accepted mapping needs an independent ruling bound to its evidence. Preserve A1–A3, including custody, independent labels, disjoint families and reproducible baseline rankings. The GND trial and its incomplete evidence stay in the record. The amendment resolves the choice of route only.
125: 
126: **Phase 2 and Gate B.** Once phase 1 closes, use existing component facts for structure and independently reviewed manual mappings for meaning. Freeze the independent mutation key before implementation. Obtain the selected-view census independently of the fact export and reconcile all paths, including unsupported files. Bind source locators, input digests, component IDs, reviewer identity and disposition to each accepted mapping. Reject dangling endpoints and retain unknowns. For add, rename, move, delete and unchanged rerun, reproduce the expected active, stale and historical sets, inventory and verdict. Identical inputs must give byte-identical output. Loss of the fact exporter, required evidence or independent reviewer must leave refresh incomplete and preserve the last verified snapshot. Record author and reviewer effort.
127: 
128: **Dependencies and close.** The six phases retain their execution order. Phase 3 consumes the verified Gate B snapshot. Phase 4 and all later rehearsals require the amended Gate B evidence. First use, upgrades, recovery and the guide must exercise and describe the actual fact exporter and manual review route, including unavailability. Close requires this evidence together with the original retrieval, maintenance, admission, documentation, independent review and publication predicates. The GND experiment remains a historical pilot miss.

File notes/phase-1-spec.md SHA-256 c42c5832aa8811fa776bd29c71712c39b9d8b48743e2f6bc576088619d10fbe8
1: # Phase 1 — Vocabulary and baseline
2: 
3: Status: awaiting owner review.
4: 
5: ## Provenance
6: 
7: Fable 5.2 reviewed the [earlier spec](reviews/plan-r1/reviewed-spec.md), SHA-256 `1e714af096c569709fcc3fab64d99c09a590e2dd3c0f9e4f520829acd7ef4a28`. This revision incorporates F1–F10 and the owner amendment reflected in phases 4–6. The GND panel reviewed the milestone plan in round 2. This spec incorporates its Gate A and custody findings. Round 3 reviewed the earlier plan alone. This amendment binds phase 1 to its findings on pilot failure, independent families, role appointments and cold-build cost. Round 4 again reviews the plan. Drafted against checkout `314499028d90`, from sections 0–4 and 9 of the [milestone plan](architecture-ontology-plan.md). This evidence phase produces the fixed inputs for extraction and retrieval.
8: 
9: ## Obligations
10: 
11: | Source | Obligation | Discharge |
12: |---|---|---|
13: | Plan §§0–2, component-index close | Distinguish responsibility, component, observation and candidate | Vocabulary examples and baseline key |
14: | Plan §§3–4 | Decide the GND integration surface and runtime cost | Bounded extraction trial |
15: | Gate A, inherited semantic-review boundary | Establish independent labels, a comparator, negatives and a reproducible denominator | Tests A1–A5 |
16: | Plan §§5, 6, 8 | Preserve existing delivery and record limits | Read-only inputs, trial record and owner gate |
17: 
18: ## Standing design rules
19: 
20: One home per responsibility and provenance per edge apply to the fixture dictionary. Unsupported facts remain unknown. Human adjudication owns semantic claims. Stable component IDs come from the index.
21: 
22: *A script change comes with a test*, *The plugins are rebuilt, and released under a new version*, *Both agents read the same file*, *Captures on the site are real output* and *The page that describes it is updated too* have no product change in this evidence phase. *A wording change says what prompted it* applies to the trial's vocabulary definitions, each grounded in a case. *Shared skills stay general* places local example terms in this pilot only.
23: 
24: ## Goal
25: 
26: Produce a replayable 20-case baseline and an adopt/reject/escalate decision on the GND bridge. Record the command exits and the two readers’ manual determinations separately.
27: 
28: ## Design
29: 
30: | Capability | Search and evidence | Decision |
31: |---|---|---|
32: | Retrieve a named responsibility | Index searches “find existing capability” and “component graph” returned components.index | Reuse its unmodified search as comparator |
33: | Map structural evidence | Searches “guarded join” and “reachability evidence” surfaced components.rules and components.reach | Reuse typed facts and record gaps |
34: | Record consultation | Searches “reuse decision” and “plan component” identified existing receipt and plan surfaces | Adapt in later phases only |
35: 
36: Keep the vocabulary crosswalk, public development cases, custody manifest and extraction trial record in milestone-local `notes/pilot/`. Before candidate freeze the custodian alone stores the sealed questions, adjudicated key and revealing baseline outputs outside the shared checkout and outside implementer sessions. Publish digests only. Pin Git tree, component catalogue, GND revision, extractor/instructions and invocation. Select two families from canonical components and an explicit relation witness from source. Record aliases, boundary examples and competing assignments. Record `id, question, kind, expected_component_ids, related_pair, expected_relation, expected_disposition, evidence` per case. Off-scope cases must share a real project term and have no valid owner. Use `reuse, extend, keep_distinct, new` as the disposition vocabulary. Keep the exact prompts and answer key in access-controlled pilot custody until the candidate search and vocabulary are frozen. Publish their digests in the pilot record and retain the sealed corpus for replay after unsealing. Record later vocabulary changes. A repeat on disclosed cases is a development result.
37: 
38: Proposed readers are the owner as source labeller and custodian and a separate authorized reader independent of vocabulary and ranking development. Neither sees retrieval results before labelling. Record names, prior exposure, original labels and reasons. At the phase 1 spec gate the owner names the custodian, independent label reader, blinded decision reader and excluded implementers. Freeze requires all appointments. The owner resolves disagreements with a source citation. Keep every disagreement in the denominator. If readers cannot agree on a supported expected answer, block freeze. Record a custody log naming the vocabulary author, ranking implementer, custodian, independent label reader and blinded decision reader and their access. The custodian grants each reader only the material needed for that role. Both implementation roles work from public development cases only. Before unsealing, record separate vocabulary and search implementation digests. The custodian then runs one evaluation against those exact bytes and records the unsealing event. Exposure before freeze invalidates the held-out result; retain the incident and return to the owner. Phase 3 uses a blinded decision reader, hiding tool identity and key, with results presented separately in counterbalanced order. Record that repeat exposure limits inference.
39: 
40: Run in a clean detached checkout of the selected source commit. Capture the tree ID, SHA-256 of catalogue, settings, search implementation and counted sources in a manifest outside that checkout. Save the exact interpreter version. The command gate for a clean input is `test -z "$(git status --porcelain --untracked-files=all)"`. Before replay compare the recorded digests with `shasum -a 256 -c INPUTS.sha256`. Run from the pinned repo root, with the manifest supplied by absolute path. Per prompt run `python3 plugins/dvtm/skills/components/scripts/components_index.py search --limit 20 "$question"`. Count explicit component hits and module hits mapped to their indexed component, deduplicate preserving first occurrence, keep three. A symbol belongs to its enclosing module hit. Retain subsystem results in raw output and exclude them from the component-owner comparison. Apply the same endpoint projection to candidate output. Score relationship and abstention on all relevant cases, marking unavailable relationship explanations in the baseline.
41: 
42: Before execution freeze the development fixture manifest. Use the sync and migration components (`devtools/sync.py` and `devtools/from_gsd.py`) and the plugin release and build components (`devtools/release_plugins.py` and `devtools/build_plugins.py`). Key one mapping in each family and one directed delegation from a source witness before recovery. Include a declared unsupported input case with its expected census disposition. Before tuning, the custodian freezes a family key covering all development components, including the queue control, and selects at least two different scored families. Compare the sets of family IDs for all expected owners and related endpoints and require an empty intersection. Check unsupported prompts against known public examples. A family collision holds freeze until the sealed set is repaired; retain the collision in the custody log. Record path, digest, exact command and elapsed authoring and review minutes for each operation. Use the documented CI pin for the trial. Inventory explicit source paths, retain `model.orm.yaml`, `model.verbalization.txt` and `model.recovery.json`, then run `gnd recovery verify BUNDLE_ROOT model.recovery.json`. Pair resolved mappings with their component IDs from `components_index.py facts --modules`. Use the public sync/migration and queue examples as development controls. Record wall time, input files, accepted/proposed/unresolved claims, and review minutes. Apply the Gate A pilot ceiling in plan section 9. The Gate A 60-minute pilot ceiling covers the two-family experiment. The Gate E full-bootstrap trial starts without an ontology or mappings and includes wait and resume time. Phase 1 records the reference Git census, component and module counts, tool prerequisites and timing fields needed for that later trial. Only phase 5 measures full-bootstrap performance against its separate limits.
43: 
44: Use the same pilot slice for a minimal GND extraction and index fact export. Record whether GND requires an agent, its runtime and input boundaries, which assertions can be replayed locally, and what needs maintainer judgment. Phase 2 extends this pilot across changes. Record which inventory and accepted-mapping evidence can support the phase 5 bootstrap check. Mark the two-family pilot scope explicitly so its bundle cannot be mistaken for a repository-wide verified build. A proposal must name both endpoints and cite evidence before admission to the authored vocabulary.
45: 
46: ## Decisions
47: 
48: | ID | Owner ruling requested | Consequence |
49: |---|---|---|
50: | D1 | Adopt 12 ownership, 4 related, 4 unsupported cases across at least two families | A tiny directional trial. Broader coverage costs extra adjudication. |
51: | D2 | Admit proposals through explicit review, with automated structural checks | Adds review effort and avoids automatic identity decisions. |
52: | D3 | Trial the available GND workflow with bounded local inputs | If execution requires an unselected external runner, pause that trial for authorization and retain the baseline. |
53: 
54: ## Tests
55: 
56: - A1. Run the clean-input, digest and search commands above. Compare the saved and repeated raw outputs per prompt with `cmp BASELINE REPLAY` (exit 0). Retain independent readers’ ranking projections alongside the transcripts.
57: - A2. The custodian manually checks the sealed set contains 12 ownership, four related and four unsupported cases across at least two families. Both readers record their evidence, disagreements and dispositions. This inspection produces a signed checklist with the appointments, sealed manifests, family-disjointness result and exposure log.
58: - A3. The two readers manually resolve each expected endpoint against the pinned component index. Include one deliberately dangling endpoint in a separate development fixture. Record its rejection and the missing ID. The automated endpoint refusal belongs to Gate B.
59: - A4. Record a successful inventory and authored bundle for the selected pilot. Run `gnd recovery verify BUNDLE_ROOT model.recovery.json` twice against the retained bundle (expected exit 0), then against a disposable copy with a changed evidence file (expected nonzero). Record the reason for refusal. An unavailable GND route records escalate and holds phase 2.
60: 
61: - A5. Apply Gate A’s decision table in plan section 9 to the saved results. Record coverage by family, witnessed relation, evidence resolution, unsupported-input disposition, verifier exits, measured effort, pin and prerequisite or recovery steps. Adopt admits the GND-backed phase 2. A reject or escalate holds phase 2 under the current plan. Record the unmet predicates and present the owner with the pause, bounded repair or scope-amendment options in plan section 9. A fallback needs its own approved criteria and the Gate B evidence. The phase 2 fixture must distinguish active from historical assertions; the phase 4 adopter can be seeded using that verified phase 2 build. Later admission rehearsals own upgrade, language coverage and publication.
62: 
63: ## Out of scope
64: 
65: Product code, dependency installation for adopters, changing skill text, tuning retrieval and asserting that observed overlap warrants consolidation.
66: 
67: ## Size
68: 
69: Estimated zero product or test-code lines. Twenty labelled cases, one crosswalk and a trial record. Record observed time and actual artifact sizes.
70: 
71: ## Approval instrument
72: 
73: Owner gates on this spec and the phase-1 trial scope. The independently keyed corpus is the output. Execution awaits the plan and spec rulings.

File notes/phase-1-ruling.md SHA-256 76373ca1f73e3a771de4984e96f0c94717a5ea94c15da4eca2f29c4174ea1f60
1: # Phase 1 spec ruling
2: 
3: Delegated approval (auto=true), 2026-12-07. The owner selected the appointments in the execution chat. This ruling applies to the phase 1 spec at SHA-256 c42c5832aa8811fa776bd29c71712c39b9d8b48743e2f6bc576088619d10fbe8 and the six-phase plan at e95cf91a9678cb9d138bdd02b59d542d0d6730727d1a676019b00b5d8c433923. The plan ruling in 001-plan.md stands.
4: 
5: Approve D1–D3. The prose spec governs this evidence phase. The owner is the source labeller and custodian. One fresh Claude Code session independently labels from source. A separate fresh Claude Code session makes blinded decisions in phase 3. This Codex chat authors public vocabulary and implements ranking. The owner alone routes the private packets and retains original labels, session identifiers, exposure log and revealing outputs. Start the decision session only after candidate freeze. No additional spec review selected.
6: 
7: A1–A3 are feasible with a clean pinned checkout, isolated custody and the appointed readers. A4 uses the available local CI-pinned GND executable on the two public families. A5 requires the independent semantic witness and measured human effort. Apply the 60-minute ceiling and the plan's pilot-miss ruling. Retain competing family assignments, verified endpoints and a public dangling-endpoint control. Freeze the family key before tuning. Broader historical suites have no changed product consumer in this phase. Run focused A1–A5 only. Phase diff and close review remain separate from both reader appointments.

File notes/phase-1-repair-ruling.md SHA-256 30bcc823f7e155e8daecffad25340d328031a5deeda1e75d9832bbb05dfd9103
1: # Phase 1 bounded baseline repair
2: 
3: 2026-12-08. The owner answered “go ahead” to the proposed bounded repair and agent adjudication in the execution chat. This approves one reserve run under auto=true. The original spec and ruling retain their historical bytes. The approved fallback is amendment A1 in the canonical plan, recorded in 002-amendment.md. This ruling changes how the reserve baseline is established and how pilot effort is reported.
4: 
5: ## Reserve baseline criteria
6: 
7: 1. Astra is the source labeller and custodian. Freeze fresh case identities, original labels and the family key privately. Keep the original run and its evidence separate. The 12/4/4 split, disjoint scored families, unsupported controls, all-case denominator and pinned catalogue still apply.
8: 2. Fresh Claude Code Fable independently finds source support in a uniform pinned source set selected without consulting the expected answers. The reader sees the questions and necessary public source, with no labels or rankings. Record how the source set was generated and who had access. Retain original source-cited labels and any disagreements. Agent adjudication may resolve differences against source for this reserve pilot. Unresolved labels hold the freeze. The phase 3 blind decision session remains separate.
9: 3. A1–A3 require the same clean-input, digests, case counts, endpoint checks, complete replay and independent ordered ranking projections. Compare 20 of 20 transcript pairs and retain all verdicts. Share aggregate attestations only.
10: 4. Verify a durable encrypted custody copy outside the checkout against the sealed manifests. The custodian controls access and records the recovery check. A future custodian must be able to retrieve it without disclosing the key or plaintext to the implementer.
11: 5. Report elapsed authoring, labelling, independent review, replay and custody work where measured. Count agent effort separately from human effort. The initial GND trial remains an escalate result with unmeasured human effort. The reserve result measures the amended agent workflow and provides no estimate of human review cost. Phase 2 records actual time on its own Gate B operations. The original Gate E human budget remains binding.
12: 
13: The phase evidence review must distinguish the original curated-label result from the reserve result and verify the initial and repaired disposition. One reviewer is one reviewer.

File notes/phase-1-repair-evidence.md SHA-256 56b6bae06f07f24fc85a57d14c3d24df76e0681161ce32ee704c75710b5d3830
1: # Phase 1 repair evidence
2: 
3: The owner authorized the reserve run and agent adjudication in the chat. See phase-1-repair-ruling.md, SHA-256 30bcc823f7e155e8daecffad25340d328031a5deeda1e75d9832bbb05dfd9103. The effective acceptance criteria are in that ruling, the approved phase 1 spec and amendment A1 in architecture-ontology-plan.md. The repaired reserve receipt is pilot/reserve-custody-20261208.md, SHA-256 de2b4e5ae4ecb38c75cecffed51add4d62de737c2d6be811e60b0f6adf44c03e.
4: 
5: | Review finding | Repair evidence |
6: |---|---|
7: | 1. Effective criteria missing | Include the canonical plan amendment and repair ruling with the spec and approval record in the replacement packet. The Phase 2 dependency is a committed Phase 1 record and the independent mutation key. |
8: | 2. Change in labeller and adjudication | The intake records the owner's appointment of Astra and separate subsequent approval of agent adjudication. The attestation identifies Astra, the independent Fable sessions and their scope. |
9: | 3. Source selected around original labels | Reserve Fable had all 24 counted module paths and the complete catalogue. The 25-file source package used the pinned module inventory without consulting the key. Both readers resolved all four endpoints before retrieval and agreed on all 20 labels. |
10: | 4. Effort | Original GND human effort remains unmeasured and the trial remains escalated. The amended agent run recorded 3.25 minutes wall time and separate operation timings. These figures do not estimate human effort. Gate B keeps its own measurements and Gate E keeps the original human budget. |
11: | 5. Mapping review scope | The independent rulings stand for the narrower marker-based responsibility and delegation, advancing the plugin version, and regeneration delegated during a release bump. Source confirms the migration wrapper passes no planning argument and sync's own caller can pass it. Keep that optional branch outside the reviewed delegation. |
12: | 6. Durability | Both runs are encrypted outside the repo. Astra decrypted the archive on this Mac and verified 136 member digests. The receipt scopes recovery to this Mac and records the same-user limitation. |
13: | 7. Projection | A separate tool-free Fable session independently projected all 20 ordered lists. The receipt binds the raw response and documents canonicalization and the exact comparison. Digests of matching ordered lists are expected to be identical. |
14: | 8. Custody | The implementation chat has only aggregate attestations. The public reference checkout and input manifest paths identify frozen public data. They do not identify private locations. |
15: | 9–12. Public checks and record scope | The GND prerequisite reproduces at the unchanged base. Public digests and the byte-identical fact export matched. Include those manifests in a review packet. Keep the original draft and review bytes as historical evidence. |
16: | 13. Sample size | The reserve sample comprises 20 cases across four scored families, with four unique expected endpoints total. Top-three ownership was 9/12, top one 6/12, related endpoint pairs 0/4, and unsupported abstention 0/4. These are baseline observations. |
17: 
18: The original case results, evidence review and independent manual ranking addendum remain retained. The reserve supersedes the original baseline for candidate evaluation. The blinded decision reader remains reserved for phase 3. A follow-up public review is pending. It should evaluate these findings and the revised evidence without requesting the sealed files.

File notes/auto-intake.md SHA-256 0161a9524401cc293a933162b0f7c841f50457dafeef2f01f309c9bb3bce33dc
1: # Architecture ontology execution intake
2: 
3: 2026-12-07. The owner invoked `/dvtm:process-milestone architecture-ontology auto=true` in the execution chat. This delegates the milestone rulings. Execution is local pending selection of any external instruments and their limits. Earlier panel rounds covered planning. No execution reviewers or evaluation readers were launched.
4: 
5: All seven evidence digests in 001-plan.md matched. The plan contains six sequential phases. Phase 1 has a draft spec. Its gate requires a named custodian, independent label reader, blinded decision reader and excluded implementers. Codex in this chat can serve as the excluded vocabulary and ranking implementer. The owner is proposed as source labeller and custodian. Freeze needs confirmed appointments and isolated storage. Preserve the approved pilot-miss policy and exclude every public control family from the holdout. The current gate is pending those appointments. Phases 2–6 depend on their predecessors.
6: 
7: Use the milestone worktree on branch codex/architecture-ontology for execution. Its base is d87dd092315d492f29704c3336759f6ce2e60a76. Preserve 314499028d906e3ef41633959ef3b7af95fc7f5d as the pilot reference. The clone's project hook was installed locally. The released inspector in the milestone worktree with DVT_PYTHON=/opt/homebrew/bin/python3.12, --phase-readiness --root . --target origin/main returned:
8: 
9: ```json
10: {"hook":{"state":"managed","detail":"active","fix":""},"checks":{"index":{"configured":true,"installed":true},"project_rules":{"configured":false,"installed":true}},"reachability":{"state":"enabled","source":"d87dd092315d492f29704c3336759f6ce2e60a76","detail":"reachability: enabled in d87dd092315d492f29704c3336759f6ce2e60a76"}}
11: ```
12: 
13: 2026-12-07, owner amendment in the execution chat. The owner accepts source labelling and custody, appoints a fresh Claude Code session to label independently and a separate fresh Claude Code session for blinded decisions, and excludes this Codex implementation chat from sealed material. The owner continues auto=true. No sealed materials were requested or opened. Neither reader has received a packet through this chat. See phase-1-ruling.md and pilot/trial.md. Phase readiness exited 0 in the dedicated worktree. Gate A is pending the owner's pilot-miss ruling. The public trial reproduced missing symbol evidence for the sync/migration family; the sealed baseline, independent rulings and measured human effort remain outstanding. No phase completion record is due.
14: 
15: 2026-12-07. Owner approved the scope amendment and continued auto=true. Record 002 binds plan SHA-256 dcaf66d74bed9c3cb73e8eb391b1f3feacfd992508494e00ed8a1c867eb8094b. The remaining phase 1 inputs are independent public mapping dispositions and the custodian's non-revealing baseline receipt. See notes/pilot/mapping-review.md and notes/pilot/custody-receipt.md.
16: 
17: 2026-12-07. The owner authorized a separate fresh Claude Code session to review the four public mappings. All four received dispositions in pilot/public-mapping-review-r1/dispositions.md. The custodian is preparing the sealed baseline receipt. Auto delegation continues.
18: 
19: 2026-12-08. The owner clarified that they had not performed the private baseline and directed Astra or Fable to do that job. This supersedes the owner's earlier personal source-labelling and custody appointment. A fresh Astra session serves as the source labeller and custodian. A separate fresh Claude Code session serves as the independent label reader. The separate blinded decision session remains reserved for phase 3. The Codex implementation chat receives only the aggregate receipt. The public mapping review remains separate.
20: 
21: 2026-12-08. Astra returned the aggregate custody receipt at pilot/custody-receipt-20261208.md, SHA-256 7e4cba245effa4e13524adaff34c713bfbaccde03696de90fda21e62bca4ba26. A2/A3 are supported by the custodian's attestation. A1's commands and 20/20 byte-identical transcript replays are supported. The independent local projector agrees on every ranking. Manual inspection of the actual rankings by an independent reader remains pending. Automatic approval review rejected a transfer of ranking headers and module mappings to a separate fresh Claude projection session because the prior approval covered source labelling. No payload for ranking inspection was sent. Preserve the receipt, public mapping rulings and sealed inputs. Phase 1 completion and phase 2 remain pending.
22: 
23: 2026-12-08. The owner authorized the minimum ranking packet. The fresh projection reviewer matched 20/20 ordered lists. The addendum at pilot/custody-manual-addendum-20261208.md (SHA-256 6ba2625026a648eb8d106953add3f52656fade4abfa4eb2cce8e707ceda1662b) discharges the outstanding A1 projection. The phase evidence is assembled in phase-1-evidence-review.md. A separate independent phase evidence review is required before the phase record. The ranking and public semantic review authorizations cover their own scopes. No phase evidence reviewer has been launched.
24: 
25: 2026-12-08. The owner authorized one independent public Phase 1 evidence review followed by a local commit if it cleared. The scoped fresh Claude Fable 5.2 review exited 0 with CHANGES_REQUESTED. See notes/reviews/phase-1-r1. Phase 1 closure and Phase 2 are pending. The local commit condition has not been reached.
26: 
27: 2026-12-08. The owner replied “go ahead” to the bounded reserve-baseline repair and agent adjudication. The repair criteria and scope are recorded in notes/phase-1-repair-ruling.md. Astra retains both baselines under custody and uses one fresh Fable label reader with independently scoped source access. Phase 1 still awaits reserve evidence and review disposition.
28: 
29: 2026-12-08. The bounded reserve completed. The independent reader used the entire pinned component catalogue and all 24 counted module paths. Twenty labels, twenty transcript pairs and twenty ordered projections agreed. Both runs were archived under authenticated encryption outside the checkout, with tested local decryption and 136 verified members. The aggregate receipt is pilot/reserve-custody-20261208.md, SHA-256 de2b4e5ae4ecb38c75cecffed51add4d62de737c2d6be811e60b0f6adf44c03e. See phase-1-repair-evidence.md for phase review follow-up. The prior authorization selected one public phase review. The phase record and local commit are pending a follow-up ruling on the repaired evidence.

File notes/reviews/phase-1-r1/FINDINGS.md SHA-256 c8a68eeaa1d4a59742d3d3e91ced4e08a1bfcdc6702aba9a95de10a60ef11901
1: # Findings
2: 
3: | ID | Reproduced | Class | Disposition | Evidence |
4: |---|---|---|---|---|
5: | 1 | yes | blocking | open | The bounded brief omitted the canonical plan and its effective amendment. The canonical plan and record 002 bind the criteria for a subsequent review. |
6: | 2 | partial | blocking | open | The chat's Dec 8 owner instruction replaced the personal custody appointment, as recorded in auto-intake.md. The baseline is agent-labelled. Whether this satisfies the human adjudication rule needs an explicit ruling. |
7: | 3 | partial | blocking | open | The independent reader used pinned excerpts and the full catalogue, with tools disabled. Agreement alone cannot establish excerpt leakage. Request case-aggregate excerpt coverage and consider a blind reading over an independently selected source set. |
8: | 4 | yes | blocking | open | The initial route escalated. The approved alternate route records agent review time. Original trial effort was not measured; acceptance criteria need an explicit effort disposition. |
9: | 5 | partial | hardening | open | git grep at 3144990 confirms the second migration call site at from_gsd.py:919 and an optional planning argument passed from sync.py:1031. The effective mapping covers the marker-checking subset. Only that narrower claim received an independent ruling. |
10: | 6 | yes | blocking | open | The custodian has only a restricted temporary copy. Durable protected retention is needed for subsequent replay. |
11: | 7 | partial | hardening | open | The owner separately authorized the opaque manual-ranking packet. The addendum distinguishes the raw response envelope from the parsed, compared result. Ask the custodian to document canonical projection serialization. |
12: | 8 | partial | hardening | open | The public path in the receipt is the reference checkout and input manifest. The sealed directory is elsewhere and remains same-user procedural custody. |
13: | 9 | yes | hardening | rejected | A clean detached clone at d87dd09 with no phase files returned the same exit 2 and GND diagnostic. The pre-existing require_search rule is responsible. With the pinned executable the working-tree gate exited 0. |
14: | 10 | yes | completeness | fixed | The byte-level export comparison was independently repeated at 3144990. SHA-256 fac24a7f64c6ab31b14041adf0fc9161df66c250e2796b25bccf263333c0dc5c matches mapping-review.md. |
15: | 11 | yes | completeness | open | fixture.sha256 and evidence.sha256 exist and verify. Include the manifests and digest-bound reviewed files in the next evidence packet. |
16: | 12 | yes | completeness | deferred | The phase spec's original status and draft provenance are preserved as historical bytes. The spec ruling and records 001 and 002 control current status. |
17: | 13 | yes | completeness | open | Report that the 12 ownership prompts and four related prompts span four distinct endpoints total, across three independently selected families. |
18: 
19: ## Custodian follow-up
20: 
21: The label packet contained the full catalogue of 17 canonical responsibility descriptions and pooled pinned excerpts from four components. Zero of 20 cases had a competing component deliberately selected for source inspection. The excerpts were selected around the custodian's expected evidence lines. This confirms the packet tested agreement on curated evidence. It did not test a reader independently finding evidence in the pinned source. Retain all original labels and outputs if a repair is authorized.
22: 
23: For the ranking check, the custodian parsed the returned JSON, preserved each ranking's order and serialized JSON in the same format as the comparison file. The identical file digests result from that comparison. The exact raw response text has SHA-256 941402ce4f472956d5b36399cba551c5499637b90ce2d423d53db0daafa01171. The full CLI response envelope has SHA-256 e93397dd0da77f74d654be4f68553a085563257b7f80272145cf9f1dda66df13.
24: 
25: The custodian proposed a verified encrypted copy outside the checkout with separate key custody for durable replay. The existing restricted temporary custody continues. There was no further external transmission.

File notes/pilot/reserve-custody-20261208.md SHA-256 de2b4e5ae4ecb38c75cecffed51add4d62de737c2d6be811e60b0f6adf44c03e
1: # Phase 1 reserve baseline custody receipt
2: 
3: Attested by Codex gpt-6.2-astra, 2026-12-08. This reserve run fulfills the owner's bounded repair and authorization for agent adjudication. The original run and its limitations remain sealed and recorded. The implementation chat received only aggregate findings. The phase 3 blinded decision reader has received nothing.
4: 
5: ## Independent source discovery and adjudication
6: 
7: A fresh Claude Fable 5.2 source reader, session `07a946d9-de55-491f-b841-572430bc46ca`, received the reserve questions and response schema. Its isolated, read-only workspace contained the entire committed component catalogue and full contents at **all 24 counted module paths**, selected mechanically from the pinned component-to-module inventory. One tracked symlink was materialized as its pinned target bytes. The same 25-file manifest verified before and after the review. All 17 non-subsystem entries and the subsystem entries were available. No source was selected around the custodian’s expected answers. The reader could search competing implementations with Read, Grep and Glob. No key, prior projections, old prompts or baseline retrieval outputs were supplied. The reader reported no prior exposure. The invocation reported 12 turns and zero permission denials. This establishes availability of all sources, without claiming that the reader read every line.
8: 
9: Astra had seen the previous run, designed the reserve prompts, and labelled them before inspecting Fable’s responses. The same agent authorized for source custody also adjudicated. The readers agreed on all classifications, ordered endpoints, relation labels and dispositions. All 20 retained, zero disagreements and zero unresolved. Both readers independently resolved all four unique expected endpoints. Source citations and both original labels were retained. The development-only negative endpoint `pilot.absent_component` was confirmed absent from the catalogue.
10: 
11: The reserve contains 12 ownership, four related, and four unsupported prompts across four scored responsibility families. Family/endpoint intersection with all three named public control families was zero. All reserve prompts were distinct from the original questions and the checked public examples. Each unsupported prompt shared project terms but asked for a capability absent from the catalogue. Original key and independent labels were frozen before any reserve search. Agent agreement is the pilot’s authorized adjudication mechanism. No human review effort was measured.
12: 
13: ## Baseline and independent rank inspection
14: 
15: Pinned commit `314499028d906e3ef41633959ef3b7af95fc7f5d`, tree `c14d3dc5eb7511086921ee6b780a42d74c82a144`. Shared public INPUTS.sha256 SHA-256 `d00174e4158c3a7d828bc42f26e1699b5a370a8b45ddf0e3b49211bdac478c4b`. Interpreter Python 3.12.13, with its libexec bin directory first on PATH. A private XDG cache and disabled bytecode writes kept the checkout clean. All 40 searches exited 0. Clean-tree and input-manifest checks exited 0 before each run. All 20 transcript pairs compared byte-identically. Clean-tree and retained-manifest checks also exited 0 after replay.
16: 
17: Independent post-freeze rank reviewer Fable 5.2, separate session `d0a46814-217c-4061-bfc0-3a456733de13`, received only opaque case IDs, ordered hit types and identifiers, and module-to-component mappings. The tool-free reader reports projecting by hand. All 20 projected arrays matched in membership and order. The complete raw response envelope is retained. The single fenced JSON object was extracted from response text, then serialized using UTF-8, sorted case keys, two spaces of indentation, unchanged ranking array order and one terminal newline. The normalized comparison exited 0. Raw response text SHA-256 `d902fde558150c6a25827dfc50cd1cc51ec0dc37695bfc7ac8c315db3de44ff1`.
18: 
19: | Baseline measurement | Result |
20: |---|---|
21: | Ownership expected first | 6/12 |
22: | Ownership expected in first three | 9/12 |
23: | Both related endpoints in first three | 0/4 |
24: | Unsupported query with empty projected list | 0/4 |
25: | Typed relationship explanation | Unavailable |
26: 
27: ## Commands and elapsed time
28: 
29: Placeholders below name private shell variables, file descriptors and paths retained in custody. The original absolute plaintext workspace location, ciphertext path and key material are omitted for custody. Source preparation checked all 25 member bytes against the pinned Git revision; an initial check treated the Git symlink blob as source bytes and stopped before any reviewer run. The corrected preparation checked the resolved committed target and exited 0. Review workspace files were read-only. Both reader commands exited 0.
30: 
31: ```sh
32: shasum -a 256 -c "$READER_INPUTS"
33: claude -p --model claude-fable-5-2 --safe-mode --tools Read,Grep,Glob --allowedTools 'Read(./**)' 'Grep(./**)' 'Glob(./**)' --permission-mode dontAsk --permission-prompts none --strict-mcp-config --mcp-config '{"mcpServers":{}}' --setting-sources '' --no-session-persistence --session-id "$LABEL_SESSION" --output-format json < "$LABEL_PACKET" > "$LABEL_ENVELOPE" 2> "$LABEL_STDERR"
34: shasum -a 256 -c source-prelabel.sha256
35: shasum -a 256 -c freeze.sha256
36: test -z "$(git status --porcelain --untracked-files=all)"
37: shasum -a 256 -c /private/tmp/arch-pilot-run/notes/pilot/INPUTS.sha256
38: python3 plugins/dvtm/skills/components/scripts/components_index.py search --limit 20 "$question"
39: cmp "$BASELINE" "$REPLAY"
40: claude -p --model claude-fable-5-2 --safe-mode --tools '' --strict-mcp-config --mcp-config '{"mcpServers":{}}' --setting-sources '' --no-session-persistence --session-id "$PROJECTION_SESSION" --output-format json < "$PROJECTION_PACKET" > "$PROJECTION_ENVELOPE" 2> "$PROJECTION_STDERR"
41: cmp manual-projection.json canonical-custodian-projection.json
42: shasum -a 256 -c baseline.sha256
43: shasum -a 256 -c replay.sha256
44: /opt/homebrew/bin/python3.12 seal.py
45: ```
46: 
47: The first projection parser encountered explanatory prose after the fenced JSON and failed before comparison. Extracting the sole fenced object preserved the original response and produced an exact match. None of the cases was rerun or replaced. Agent/command wall time from private workspace creation to verified durable archive was 3.25 minutes. Question/source preparation through question-file write took 0.82 minutes from workspace creation. Fable source review took 52.43 seconds, freeze through second search manifest 3.57 seconds, and Fable rank inspection 10.75 seconds. Intervals overlap with independent work. Completed archival verification at 2026-12-08T06:07:37+00:00. These timings are agent and wall-clock measurements.
48: 
49: ## Durable custody and replay
50: 
51: Both private runs were retained in a new AES-256-GCM authenticated archive in the owner’s private Application Support storage, outside the shared checkout. A dedicated random 256-bit key was created in the local macOS Keychain with device-only, unlocked accessibility requested. The retained local helper reopened the ciphertext using the Keychain item, compared restored archive bytes to the input, and verified each of 136 private member digests against the enclosed manifest. The operation exited 0. The temporary packed plaintext and its readback were removed. Original private run files remain unchanged. Encrypted archive SHA-256 `142780ea2781a55f4f0cd163008f16470fa2bf0974d7fa57230158ada714233a`. Archive member manifest SHA-256 `98e9bf86f16d30342d1cc0e90fb3a24da32ff1333f837f91c2ff82ccefc46797`. Retained recovery helper SHA-256 `76da3e47b46853c296d6d39fa8d1a64453a0757021202e4e2af168889140bfbb`.
52: 
53: Resumption on this Mac can verify the archive digest, recover the dedicated Keychain key via the retained helper, and validate the internal manifest before replay. Successful local decryption was tested. Cross-device recovery and protection against processes running as the same unlocked OS user are outside the demonstrated custody guarantee. No recovery secret or private artifact location was provided to the implementation chat.
54: 
55: ## Aggregate evidence digests
56: 
57: | Retained evidence | SHA-256 |
58: |---|---|
59: | questions.json | `cd8d183308e71efee7c3c7853748c353fd5d22d7631e0a16799d007d4e54a240` |
60: | families.json | `efe6883259555031c27999ff08f4dd330b5cdef385f2ad72f8f85941e5f39404` |
61: | source-original.json | `806ea5c85d633b9855808edc17b66b34b26db82e40c740140dc5f3364156834b` |
62: | reader-original.json | `6674cc4f37826dd29490f5707af6c3188e7b11214d1a417f1e954e63ac4fc87a` |
63: | adjudicated.json | `21c4d1514b1d38f1c595b012b5adb507fa917a1112dd4e778d4a5d873779e999` |
64: | freeze.sha256 | `8a80cf93fe0da3a79b6983cf14258a720831bbfd09c429030200108162b173e0` |
65: | access-log.txt | `ee899c165985c6d2d73444006e8a6bec49a03f85dd7dc5168deb0e239b4875fe` |
66: | baseline.sha256 | `f7b71b8c53d356365f3c77ec1f8ebc08467e5ca4d6394c993be0357e445ef1cf` |
67: | replay.sha256 | `75d8ac61a9ac43c2d3f3cbec975f02c06f37551da1d3ca600d8f157239b5b4c5` |
68: | reader-inputs.sha256 | `74e0ee0a742392e9f0fbe6105e53d9ce5918109ba8854fa1f73f8d4a5e36c267` |
69: | label-packet.txt | `7c5ba54a807a1bfbbb4d60efe70c3a7cb0a71520c918033420524f8885130636` |
70: | label-envelope.json | `de4d6e8b45c46f8cc7e0481e8945157a6486a91ee29e8a44cbe71056366919e5` |
71: | manual-packet.txt | `f0e4ee8794d4a359546971351684a0840ce712fb21c97973884ad0dd586f6ab0` |
72: | manual-envelope.json | `739008797601649cf012d502b97060d59d4d65ebe63ab4c2dece4e15e1bc3813` |
73: | canonical-custodian-projection.json | `3d1908708af2d74a4eef69640d3944bf535f79efad9c8e92ca7c82342d2db2bd` |
74: | manual-projection.json | `3d1908708af2d74a4eef69640d3944bf535f79efad9c8e92ca7c82342d2db2bd` |
75: | baseline.py | `75eaf1c49ce03b36daf09742a315d54a81f585e34a89039e1b222694258764f9` |
76: | seal.py | `a1194d781f5ef1d0cf29e85fabeab2a0ae9eaef867804fccaf1a60a2a05b7fc6` |

File notes/pilot/custody-receipt-20261208.md SHA-256 7e4cba245effa4e13524adaff34c713bfbaccde03696de90fda21e62bca4ba26
1: # Phase 1 sealed baseline custody receipt
2: 2026-12-08. Attested by Codex gpt-6.2-astra, delegated source labeller and custodian. Fresh independent label reader Claude Code claude-opus-5-5, session `1535839e-df33-45f7-8514-10733828f679`. Separate generic-function author session `36f88a56-b34e-4db6-821b-f9a19b4cfa6f`, same model. The phase 3 blinded decision session has not started. Vocabulary author and ranking implementer are the excluded implementation chat. No case-level information was returned to it. Both label readers inspected pinned source before seeing retrieval results. The independent reader reported no prior exposure. The custodian had seen the public controls and phase spec. The independent reader saw the complete canonical responsibility census, selected numbered source excerpts and questions, without the original labels or ranking output.
3: 
4: ## Source and custody checks
5: 
6: - Commit `314499028d906e3ef41633959ef3b7af95fc7f5d`, detached, tree `c14d3dc5eb7511086921ee6b780a42d74c82a144`. Reference root `/private/tmp/arch-pilot-run/reference`. Input manifest `/private/tmp/arch-pilot-run/notes/pilot/INPUTS.sha256` SHA-256 `d00174e4158c3a7d828bc42f26e1699b5a370a8b45ddf0e3b49211bdac478c4b`. Interpreter Python 3.12.13 with `/opt/homebrew/opt/python@3.12/libexec/bin` first on PATH. Local cache under the private directory. Python bytecode writes disabled.
7: - 20 cases comprising 12 ownership, four related and four unsupported. Three scored families, four unique scored endpoints. The scored families and endpoints had zero intersections with the frozen public family set, including the queue control and its review machinery. The four unsupported questions shared project terms and requested capabilities absent from the complete canonical census. Manual semantic inspection and exact-text checks against public fixture, index search cases and queue rehearsal found no overlap. Both readers resolved all expected endpoints. A public development control, `pilot.absent_component`, was rejected as missing from the pinned catalogue. Both source readers recorded evidence and reasons. All 20 retained, zero disagreements, 20 adjudicated and zero unresolved.
8: - Original labels and family key sealed before any searches. Read-only frozen originals and frozen adjudicated key. Restricted mode-0700 directory outside the checkout, files limited to owner access. Same-user filesystem permissions provide procedural separation; they cannot exclude other processes running as that user. Private inputs and outputs remain in temporary local storage pending future candidate freeze; OS cleanup is a retention limitation.
9: - Two independent baseline implementations of the endpoint projection agreed on 20/20 lists. The second implementation was authored by the same independent Claude reader model from an entirely synthetic example and run locally. No Claude reader manually inspected the actual rankings. The attempted separate fresh projection session was blocked by automatic approval review before transmission. This leaves the literal two-reader ranking-inspection requirement pending owner disposition. Manual external inspection requires explicit authorization to send the fresh Claude projection reader only opaque case identifiers, ordered hit kinds and identifiers, and module-to-component mappings; it requires no questions, source bodies, transcript summaries or answer key.
10: - Ownership top one 6/12, top three 8/12. Related cases with both endpoints in the top three 1/4. Typed relation explanation unavailable in the comparator. Unsupported cases with empty projection 0/4. Abstention is measured as empty endpoint output. These counts describe this small directional corpus.
11: 
12: ## Command exits
13: 
14: Executed from the pinned root using the private working directory for evidence. `question` is the exact JSON string for each opaque case identifier. `BASELINE` and `REPLAY` identify corresponding raw stdout files. stderr was separate.
15: 
16: ```sh
17: test -z "$(git status --porcelain --untracked-files=all)"
18: shasum -a 256 -c /private/tmp/arch-pilot-run/notes/pilot/INPUTS.sha256
19: python3 plugins/dvtm/skills/components/scripts/components_index.py search --limit 20 "$question"
20: cmp "$BASELINE" "$REPLAY"
21: python3 plugins/dvtm/skills/components/scripts/components_index.py facts --modules
22: ```
23: 
24: Clean checks before each search run and after replay exited 0. Input-digest checks before each run exited 0 for all 27 entries. The two search runs exited 0 for all 40 invocations. All 20 byte comparisons exited 0. Fresh facts export exited 0 and matched the saved inventory structurally. Label packet sent with `claude -p --safe-mode --tools '' --strict-mcp-config --mcp-config '{"mcpServers":{}}' --setting-sources '' --no-session-persistence --session-id "$LABEL_SESSION" --output-format json < label-packet.txt`. Initial sandboxed attempt exited 1 with zero API usage; local-login invocation exited 0. Generic function invocation added `--model claude-opus-5-5`, omitted explicit session id, and read synthetic instructions alone. It exited 0. Elapsed times are wall-clock observations, not human effort. No human labelling or review time measured.
25: 
26: Measured wall time from custody-directory creation to original-label write was 0.39 minutes (excludes earlier public source inspection). Claude label invocation reported 0.42 minutes and generic-projector invocation 0.05 minutes. Both complete search runs including gate and comparison processing from label freeze through replay manifest took approximately 0.07 minutes.
27: 
28: ## Frozen and retained evidence
29: 
30: - questions.json  `a5c8a5ec056a25d6e6f896a29070da858b4e86ab83a449bcc4593b36a436739e`
31: - families.json  `b937421166c4f0701df176d2465b8d1868866eadad3dd89c19c31bf4a68ee302`
32: - source-original.json  `29647b2e431b56f99128f612206b866bb7efd300939b3e4c6fd9de69646fbd9d`
33: - reader-original.json  `b4f57f9e38b52ab4c7695d5a9acb4f5cf96a14905999dc9676c07160b0d701dd`
34: - adjudicated.json  `429d0b80ab6e401b107803c1f4464a7823076154bfc999eff597a760c7edae18`
35: - freeze.sha256  `2d8ac509a1a2e2853e048960ef9f5dd9bbafee511b69ad365198ed71dd439ffc`
36: - access-log.txt  `2776ff65276eac654a9aea0bc40528f4ca1b8a466e7147d14cbc2a437d2c9857`
37: - baseline.sha256  `9db19d660b9e9aded03bb168817b85fee880c497dc6c474300784313d9f1b8bb`
38: - replay.sha256  `0b6ca7b43a32e38d5526cc3bb5b264141a23c0ffba678cfbb27ec9ac8f7cd889`
39: - custodian-projections.json  `41f7d96b15d4b944cf81e9d0434951e9b9016067409d1d20c884c3997185f057`
40: - reader-projections-local.json  `41f7d96b15d4b944cf81e9d0434951e9b9016067409d1d20c884c3997185f057`
41: - reader-projector.py  `8e96dc2aa055ccb7f3cf1f80f483bd2e3aa8b6b37ea7ef68bf4345b6abd14d2e`
42: - label-packet.txt  `b8a05126a69af25250d0008244a50d6fdbec370e8e027ab27709f30ebe61f11d`
43: - label-auth-envelope.json  `6585200904552f61741fd5379f600a1d59ed8f3247c0cab7868bb40b5e183547`
44: - baseline.py  `75eaf1c49ce03b36daf09742a315d54a81f585e34a89039e1b222694258764f9`
45: 
46: Electronic attestation by Codex gpt-6.2-astra. The digests identify the retained private artifacts. The custodian supplied only aggregate results to the implementation chat. The private manifest and replay inputs remain sealed.

File notes/pilot/custody-manual-addendum-20261208.md SHA-256 6ba2625026a648eb8d106953add3f52656fade4abfa4eb2cce8e707ceda1662b
1: # Phase 1 independent ranking inspection
2: Addendum to aggregate receipt SHA-256 `7e4cba245effa4e13524adaff34c713bfbaccde03696de90fda21e62bca4ba26`. Attested by Codex gpt-6.2-astra on 2026-12-08.
3: 
4: The owner expressly authorized the minimum external projection packet after the initial approval rejection. The custodian recorded that authorization and verified the packet schema before transmission. A fresh Claude Code claude-opus-5-5 reviewer received only opaque case identifiers, ordered hit types and identifiers, and module-to-component mappings, plus generic projection instructions. Tools, MCP and local session persistence were disabled. The packet contained no questions, answers, source text, raw transcripts, or earlier projections.
5: 
6: Review session `d282d844-d9f6-4631-87b4-df125064bdd7` completed at 2026-12-08T05:20:38.476117+00:00 in 10.9 seconds. The command below exited 0.
7: 
8: ```sh
9: claude -p --model claude-opus-5-5 --safe-mode --tools '' --strict-mcp-config --mcp-config '{"mcpServers":{}}' --setting-sources '' --no-session-persistence --session-id "$MANUAL_SESSION" --output-format json < manual-packet.txt > manual-envelope.json 2> manual-stderr
10: ```
11: 
12: The custodian parsed the returned JSON and compared every ordered list with the original custodian projection. The case-ID sets matched and all 20 lists matched exactly, including order and length. The Python comparison exited 0. The previously pending A1 independent ranking inspection is complete. The original label session and this manual projection session were separate. A different, fresh blinded decision reader remains reserved for phase 3.
13: 
14: The commands `shasum -a 256 -c freeze.sha256`, `shasum -a 256 -c baseline.sha256`, and `shasum -a 256 -c replay.sha256` each exited 0 at resumption. Private custody remains in an owner-only temporary directory outside the checkout. This custodian resumed access successfully and can recheck the same digests upon a future request in this chat while the artifacts and chat remain available. OS cleanup or loss of chat context could prevent resumption. A durable protected custody copy has not been established. No revealing locations or materials have been supplied to the implementation chat.
15: 
16: | Retained artifact | SHA-256 |
17: |---|---|
18: | manual-access.txt | `621f43d4d8ba59913c319f82ea7a5e1a17c3e4ac93ca617a51f3c1d3c6517aab` |
19: | manual-packet.txt | `ae6d3fb742c7ab139c9f7bf5642f490e093cb5d712dae432dec6364f7303d414` |
20: | manual-envelope.json | `e93397dd0da77f74d654be4f68553a085563257b7f80272145cf9f1dda66df13` |
21: | manual-projection.json | `41f7d96b15d4b944cf81e9d0434951e9b9016067409d1d20c884c3997185f057` |
22: | custodian-projections.json | `41f7d96b15d4b944cf81e9d0434951e9b9016067409d1d20c884c3997185f057` |

File notes/pilot/trial.md SHA-256 d87bc04ba14ce79cbd2f6a9a6577c2d816582a1edb01f611c9d9f3226f7a7394
1: # Gate A public extraction trial
2: 
3: **Disposition: escalate for incomplete extraction evidence.** The published pilot requires a reviewed mapping in both families, a witnessed typed relation, complete census, zero unsupported promotions, verification controls and measured effort. The pinned scanner emitted no symbol evidence for either sync/migration component. Repeating inventory reproduced the same evidence and census after excluding the diagnostic absolute root. Only the release version value was modeled. Its structural verification succeeds. Independent semantic review and human effort are unmeasured. Phase 2 stays on hold.
4: 
5: | Path | Census | Mapping or limit |
6: |---|---|---|
7: | devtools/release_plugins.py | parsed | plugins.release, 12 symbol locators. The candidate responsibility is advancing the version. The recovered value is PluginVersion. |
8: | devtools/build_plugins.py | frontier, dynamic namespace | plugins.build resolves in index facts only. |
9: | devtools/sync.py | frontier, dynamic namespace | sync.copies resolves in index facts only. |
10: | devtools/from_gsd.py | frontier, dynamic namespace | migrate.from_gsd resolves in index facts only. |
11: | docs/assets/shots/components.png | frontier, binary | Expected unsupported control. Zero promotions. |
12: 
13: The endpoint query in facts.json found all four component-module pairs. The development-only endpoint pilot.absent_component had no catalogue row. The source witnesses in public-fixture.md remain available for an independent manual ruling. The public trial established zero independently reviewed family mappings. There was no ranking or vocabulary tuning on sealed cases.
14: 
15: ## Reproduction
16: 
17: Use a clean detached checkout of 314499028d906e3ef41633959ef3b7af95fc7f5d. Its Git census is 1,311 tracked paths, 17 indexed components and 24 counted Python modules. From that root, the clean-input test exited 0 and shasum -a 256 -c on INPUTS.sha256 matched every file. Python 3.12.13 ran the unmodified facts --modules command. The GND install's direct_url.json identifies get-nick-done at 391db8dea8f0fd488d1e07fce7fae34d3579bb52. Use this pin to recreate the tool if unavailable. The GND controller runs locally. Authorship requires an interpreter of the source and separate semantic adjudication.
18: 
19: Create an empty trial root and copy exactly the five tracked paths above from the pinned checkout, preserving their relative paths. Individual file arguments to the pinned inventory returned exit 74. Directory selection against the same five-file projection exited 0. Copy the three artifacts in bundle/ into the trial root for verification. From there run:
20: 
21: ```sh
22: gnd recovery inventory "$PWD" --source devtools --docs docs/assets/shots --out inventory.json
23: gnd recovery verify "$PWD" model.recovery.json
24: gnd recovery verify "$PWD" model.recovery.json
25: ```
26: 
27: Both verification commands exited 0 and their JSON outputs compared identically. In a separate copy, appending a comment to devtools/release_plugins.py produced exit 3 and stale-digest. Retained results are verify-1.json, verify-2.json and verify-changed.txt. GND's complete verbalization and the original inventory are retained in the bundle. The 60-minute manual-effort criterion remains unverified. A reviewer has not adjudicated these results.
28: 
29: ## Custody
30: 
31: The source labeller and independent Claude Code label reader each work from source before seeing baseline output. The owner routes questions privately to the fresh label session, retaining original labels, prior exposure, reasons and source-cited adjudication. Keep the independent family key, prompts, adjudicated key and baseline transcripts outside the shared checkout. Only opaque digests, counts, replay result and custody attestations belong here. The separate blinded decision session is reserved for phase 3, after both candidate digests are frozen. Its packet contains anonymized alternatives in counterbalanced order. The decision session receives neither the answer key nor tool identities.

File notes/pilot/public-fixture.md SHA-256 1f5ac5923ca55a37fd5f6e3777f31f42014f1b2e632169273c36d14f88e653a2
1: # Public fixture frozen before recovery
2: 
3: Git commit 314499028d906e3ef41633959ef3b7af95fc7f5d, tree c14d3dc5eb7511086921ee6b780a42d74c82a144. Public development families include sync/migration, release/build and the published queue duplicate control. The custodian excludes every component assigned to these families from the scored owners and relationship endpoints.
4: 
5: | Family | Proposed responsibility or relation | Source witness |
6: |---|---|---|
7: | Sync/migration | sync.copies owns detection of other planning systems. migrate.from_gsd delegates detection to sync.copies. Migration remains responsible for rendering migration-specific output. | devtools/from_gsd.py:495 invokes sync.other_plans in devtools/sync.py |
8: | Release/build | plugins.release owns advancing the version. plugins.build owns regenerating the distributed plugins. A release bump delegates regeneration to plugins.build. | devtools/release_plugins.py:136–141 reads and writes the version and invokes build_plugins.main |
9: | Unsupported | docs/assets/shots/components.png, selected as documentation, should receive a frontier disposition and contribute zero semantic mappings. | Tracked PNG |
10: | Invalid endpoint | pilot.absent_component is absent from the pinned catalogue. Reject a mapping to it. | Inspect the catalogue and exported facts. |
11: 
12: A responsibility describes the work. A component names its indexed owner. A call is an observation. A candidate is a proposed mapping awaiting adjudication. “Rebuild plugins” can be a release subtask while the build component owns regeneration. Shared wording alone leaves the components distinct.

File notes/pilot/public-mapping-review-r1/dispositions.md SHA-256 22001cfaabbf66ae58f9e8ac8582226bc5797945d59874cf58b47d6217c75e07
1: # Public mapping dispositions
2: 
3: 2026-12-07. The owner authorized one fresh Claude Code session for the four public mappings. Claude Fable 5.2 returned its review under session 51721763-c49f-4bbb-a81f-f7e5524be13e. Claude Code reported 76.704 seconds elapsed (1.28 minutes). This is agent review time. The command exited 0. The reviewer received the public packet, pinned excerpts and fact rows in brief.txt, with tools disabled. The independent label and blinded decision sessions remain separate.
4: 
5: | Proposal | Disposition | Effective assertion |
6: |---|---|---|
7: | M1 | Amend | sync.copies owns marker-based detection of other planning tools. |
8: | M2 | Accept | plugins.release owns advancing the plugin version. |
9: | R1 | Amend | migrate.from_gsd delegates marker-based detection of other planning tools to sync.copies. |
10: | R2 | Accept | plugins.release delegates plugin regeneration to plugins.build. |
11: 
12: Codex checked the packet, facts and source-file digests before sending the excerpts. The reviewer assessed those excerpts. Source inspection reproduced the scope correction: from_gsd.py line 645 checks planning files locally, and its wrapper at line 495 delegates the marker scan. A second use at line 919 places the result in the migration output under `elsewhere`; the reviewer's comment on the sole use shown was limited to the brief. The release bump writes the version at release_plugins.py line 140 and calls the build at line 141. The build path computes desired bytes and updates files. The two component_runs rows describe loads. The call sites support the delegation rulings.
13: 
14: The original proposals remain in mapping-review.md. Use the assertions above for the public pilot. The phase 1 sealed baseline is outstanding.
15: 
16: ## Evidence SHA-256
17: 
18: - mapping-review.md — b777424afd8056319de742f1bd3911de0831530ec47c42da0ad3a824690cedbe
19: - brief.txt — e0e6abecec8aad52493d0f7ac034324034255238651e0bbab336feceb301eb6c
20: - review.md — 7553c4f8cdb2221b68d3b94e1a513040d2bb0bc6b2a2a918924fcdfbe58a3a06
21: - run.json — eb34a9c67b50a67e2f1ae45ab8daf16e5642ec7ab3d54335f5d797f150013e4f

File notes/pilot/fixture.sha256 SHA-256 fd0619a8e645ba40695e4671d475d329a0808dd1956f5e0a7c815bcb1408c59a
1: 1f5ac5923ca55a37fd5f6e3777f31f42014f1b2e632169273c36d14f88e653a2  public-fixture.md

File notes/pilot/evidence.sha256 SHA-256 1ff81f286680eb0b7029a941a01d1a5a993ac57511dd7a2ee135617fbb9ddef6
1: 79969fe59e01249ec518ea020111dec9801e288663b10027fa56e2f0bf89c45a  bundle/model.orm.yaml
2: 790e83728025ed7095a57ee0110e0550c3addba36cdb73add5272a98658f024e  bundle/model.recovery.json
3: 73eccf842418129de51a42fabcefbc019b578ea438c4d828131aa8d1683a8759  bundle/model.verbalization.txt
4: fac24a7f64c6ab31b14041adf0fc9161df66c250e2796b25bccf263333c0dc5c  facts.json
5: d00174e4158c3a7d828bc42f26e1699b5a370a8b45ddf0e3b49211bdac478c4b  INPUTS.sha256
6: dde8d4858c3efa5e57dbb1c6580dd25985f3145c521b03c743b31a158691fa2d  tracked-paths.txt
7: def42cfde652bdc501c794bde829693e554016a2ad900a4cff95fb659f5c1467  verify-1.json
8: def42cfde652bdc501c794bde829693e554016a2ad900a4cff95fb659f5c1467  verify-2.json
9: f24b6cd7e1a7862750ea8173d86205d77ec72ee2ba50e1193371391865b87169  verify-changed.txt

File notes/pilot/INPUTS.sha256 SHA-256 d00174e4158c3a7d828bc42f26e1699b5a370a8b45ddf0e3b49211bdac478c4b
1: 02ee8cf2d441014718a2bee6bc44de6b8b1ec91e3e24bfa73c3e56191c7886ce  devtools/build_plugins.py
2: cf725430f91439fda385e595c6513cb71773315162218b124abe017e709ba781  devtools/from_gsd.py
3: 54448b8665cd5876366e95373016b030be26f77efecfc1f3e3a24801ae1bb83b  devtools/release_plugins.py
4: 6d38a1074a8ba55304d53d93942d0d7b528ae9eeab9aea90edd5d218cf254be5  devtools/sync.py
5: 76914c48aaa2a044c2e918a1ac5c698b3031cea4099bc9d7217160ad459bc9f8  skills/coders/scripts/coders_tool.py
6: 870703f38119086515c068cbefef4d810ddbd1ed9c10c648d94f293320476f74  skills/commit-checks/scripts/check.py
7: d4550a62295b2d4ac1fba859ea269fdcbcf86add496aefbb92080061715f26b1  skills/commit-checks/scripts/install.py
8: 9c6a3e5da32cbe52b1153890ae024d7c10fbe8d9a541315cc3e2a4f76a515fc1  skills/commit-checks/scripts/reach_adopt.py
9: ddf4280e5106e709e051b3119ee51c35600d78d630c41f66b0d6bd22d075aec9  skills/commit-checks/scripts/reach_changes.py
10: 02d86bfeb2535b737a74371ddd9a97373b9471aaa1cefd7c4ea2d085eafaf975  skills/commit-checks/scripts/reach_evidence.py
11: 99c46e6261833853edb84d1b21c245307f828154457e8f20e4b9a194b374df14  skills/commit-checks/scripts/reach_gate.py
12: e31d3505563e06d13c7652390aec6da4a493abfef4dd92c28f2a348453160fe5  skills/commit-checks/scripts/reach_probe.py
13: 1833f8cf91ac727206cef844d0b6a10ae2bdf005de8064a670f7bc150293e3cc  skills/commit-checks/scripts/reach_upgrade.py
14: 5c7a38214e3d8fa59644f6ee9faafbc7fbf521f41bf4cbb591301106fca114e7  skills/components/scripts/components_index.py
15: 6ac35e862e48ac213cb8d4db58ff986301a99ac5b76c0c10d36e764d41050bfa  skills/components/scripts/python_reach.py
16: 6aa2d0e91d72bbc1fd6d7f086bbf38efdd36d8584816adf56264b8254126f4f6  skills/components/scripts/rules_check.py
17: 93d9f3b9effd6654384ebcdf0856b3c888f9b11ee806254b38e1ce4c4282e1d5  skills/dev-handoff/scripts/handoff.py
18: 8e66c6895e4224c3a283b4c5c729306f49939c539a80e89b0ec513b22aa0879d  skills/disk-cleanup/scripts/disk_cleanup.py
19: 674070ebc9a8b5437520dfc047ebd69d61a4310a0a56a0d4dab749ba9ef299d6  skills/milestone/process-phase/scripts/review_tool.py
20: 7d22c78fb0d6c9ff4d876efb07ba8d8752d8ebcf50b505610e13ec393a6f678d  skills/phase/process-phase/scripts/coder_pool.py
21: b76100bba5d96943fbb8df8f8437914a449bfc0a825c1790c928ccfca516faf9  skills/phase/process-phase/scripts/codex_gate.py
22: 78d203e6ae6752717a5403cc746254e7fab1c1fdd186dfee2836484aa50220ee  skills/phase/process-phase/scripts/phase_tool.py
23: 674070ebc9a8b5437520dfc047ebd69d61a4310a0a56a0d4dab749ba9ef299d6  skills/phase/process-phase/scripts/review_tool.py
24: fb3aa9072b96e0f994059f99a031ef9593374ba57db30926b39850cfb2303e8b  skills/phase/pytest/phase_selection.py
25: c21c7db5942e842f553a71ce42e987287f234aa3177d801d15123a8e9050b47d  .devtools/components/COMPONENTS.md
26: 4dc3f28456100bac99cef1ed1822819d689e43f483571c41cbe2e091c4ee08b5  .devtools/components_index.settings.json
27: 5c7a38214e3d8fa59644f6ee9faafbc7fbf521f41bf4cbb591301106fca114e7  plugins/dvtm/skills/components/scripts/components_index.py
