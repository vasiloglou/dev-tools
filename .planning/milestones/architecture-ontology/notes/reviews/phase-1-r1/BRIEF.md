Adversarially review the completion evidence for dev-tools architecture-ontology phase 1. Report numbered findings with file and line, concrete consequence, and reproduction where possible. State the claims checked and scope limits. End with an APPROVE or CHANGES_REQUESTED verdict. The owner amended the work after the GND pilot. Test the evidence against the effective requirements. The custody attestations intentionally supply only aggregate evidence. Review only this packet. The phase is an evidence-only change with no runtime changes.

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

File notes/phase-1-evidence-review.md SHA-256 233a1d738771c9000fec1d6decb50554823563bb150f43f79400ef32fc60d581
1: # Phase 1 evidence for independent review
2: 
3: Base d87dd092315d492f29704c3336759f6ce2e60a76. This phase changed planning and evidence files. The review packet is the phase 1 spec and ruling, the effective plan amendment, the public pilot evidence and mapping dispositions, and the two aggregate custody attestations. No sealed input, case-level output or custody location is part of the packet.
4: 
5: | Criterion | Evidence |
6: |---|---|
7: | A1 | custody-receipt-20261208.md records clean and verified inputs, 40 successful searches, and 20 byte-identical replay pairs. custody-manual-addendum-20261208.md records 20 independent ordered projections matching the custodian's. |
8: | A2 | The custody attestation reports 12 ownership, four related and four unsupported cases, three scored families, zero family intersections and zero unresolved labels. |
9: | A3 | The custody attestation reports that both readers resolved all scored endpoints. The public deliberately absent endpoint pilot.absent_component was found absent. |
10: | A4–A5, original route | The pinned GND trial escalated on incomplete source evidence. Its retained bundle verified twice, and the changed-evidence control refused. See pilot/trial.md. |
11: | A4–A5, amended route | The owner adopted the component-facts and reviewed-manual-mappings route in 002-amendment.md. The export replayed identically. The independent Claude mapping review returned two accepts and two narrower amendments. Gate B retains independent census, provenance, invalidation and replay. |
12: 
13: The focused public evidence digests matched. The released components checker with the pinned GND executable available ran changed --base d87dd092315d492f29704c3336759f6ce2e60a76 --strict and exited 0. Its first run without GND on PATH exited 2. No product runtime behavior changed, so there is no refactoring candidate from this phase's edits. The sealed evidence remains in restricted temporary custody. A durable custody copy must preserve the same access boundary before long-term replay can be relied on.
14: 
15: Review whether the measured evidence fulfills the amended phase criteria, whether the changed route preserves the downstream obligations, and whether the custody and replay limitations are stated accurately. Identify any missing or contradictory public evidence by file and line. Treat the aggregate checks as custodian attestations. Reproduce public findings where possible. Do not request sealed material.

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

File notes/pilot/mapping-review.md SHA-256 b777424afd8056319de742f1bd3911de0831530ec47c42da0ad3a824690cedbe
1: # Public mapping review packet
2: 
3: Author: Codex implementation session. Source commit: 314499028d906e3ef41633959ef3b7af95fc7f5d. The four module digests are in INPUTS.sha256. The fact export SHA-256 is fac24a7f64c6ab31b14041adf0fc9161df66c250e2796b25bccf263333c0dc5c. All rows await an independent ruling.
4: 
5: | ID | Proposed assertion | Inspect at the pinned commit |
6: |---|---|---|
7: | M1 | sync.copies owns detection of other planning systems. | devtools/sync.py, other_plans, lines 870–889, enumerates markers and returns detected tools. |
8: | M2 | plugins.release owns advancing the plugin version. | devtools/release_plugins.py, cmd_bump, lines 135–143, chooses the next version and writes the version file. |
9: | R1 | migrate.from_gsd delegates planning-system detection to sync.copies. | devtools/from_gsd.py, other_plans, lines 493–495, calls sync.other_plans and projects the result into migration records. |
10: | R2 | plugins.release delegates plugin regeneration to plugins.build. | devtools/release_plugins.py line 141 calls build_plugins.main. devtools/build_plugins.py lines 237–261 computes and writes the generated files. |
11: 
12: The facts export binds all four paths to their indexed component IDs. Its two component_runs entries describe observed module loads at from_gsd.py:49 and release_plugins.py:35. The call sites above supply the narrower interpretation in R1 and R2. The PNG remains unsupported and the synthetic absent endpoint remains invalid.
13: 
14: For each row the independent reviewer records accept, amend or reject, a source citation and a reason. Bind the ruling to this packet digest, identify reviewer and date, and record actual review minutes. An amendment identifies the exact revised assertion and its support. This packet contains public development examples only.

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

File notes/pilot/public-mapping-review-r1/review.md SHA-256 7553c4f8cdb2221b68d3b94e1a513040d2bb0bc6b2a2a918924fcdfbe58a3a06
1: **Decisions: M1 amend, M2 accept, R1 amend, R2 accept.**
2: Packet SHA-256 (as stated in the packet, not recomputed): `b777424afd8056319de742f1bd3911de0831530ec47c42da0ad3a824690cedbe`
3: 
4: I reviewed only the excerpts pasted in the packet. I did not open the repository at commit 3144990, check `INPUTS.sha256`, or recompute the packet or fact-export digests.
5: 
6: | ID | Ruling | Assertion after review |
7: |---|---|---|
8: | M1 | Amend | sync.copies owns marker-based detection of other planning tools. |
9: | M2 | Accept | plugins.release owns advancing the plugin version. |
10: | R1 | Amend | migrate.from_gsd delegates marker-based detection of other planning tools to sync.copies. |
11: | R2 | Accept | plugins.release delegates plugin regeneration to plugins.build. |
12: 
13: ## M1: amend
14: **Replacement:** "sync.copies owns marker-based detection of other planning tools."
15: 
16: **Citations:**
17: - `devtools/sync.py:865-867` (`OTHER_PLANS`)
18: - `devtools/sync.py:870-878` (glob each marker, collect one sign per tool)
19: - `devtools/sync.py:879-889` (optional foreign planning-folder check)
20: - `devtools/from_gsd.py:645-650` (a competing local check)
21: 
22: **Reasons:**
23: - **Citation gap:** the markers live at 865–867, outside the packet's cited range of 870–889.
24: - **Overbroad scope:** "detection of other planning systems" covers more than sync.copies demonstrably owns. `from_gsd.py:645` checks the planning folder for `ROADMAP.md`, `STATE.md` and `REQUIREMENTS.md` itself and reports a plan "in another format" without going through sync.
25: - **Unowned branch:** the foreign-folder branch at 879–888 runs only when `planning` is passed. The packet shows no caller that passes it, so the amended text leaves it out.
26: 
27: ## M2: accept
28: **Citations:**
29: - `devtools/release_plugins.py:135-140` (`cmd_bump` reads the current version, floors it against released tags, writes the new one)
30: - `devtools/release_plugins.py:72-84` (`next_version`)
31: - `devtools/release_plugins.py:65-69` (`parse`)
32: 
33: **Reasons:**
34: - The choice of the next version and the write to the version file both happen in plugins.release.
35: - Nothing shown in `build_plugins.py` writes the version file.
36: - **Citation correction:** the choosing is done by `next_version` at 72–84, called from line 139. Lines 141–142 are regeneration and a message, not version advancement.
37: - **Caveat:** plugins.build defines the version file, its reader and its format (`VERSION_FILE`, `version()`, `SEMVER`, used at lines 136, 140, 66 and 73). The assertion stands only as "advancing", not as ownership of the version itself.
38: 
39: ## R1: amend
40: **Replacement:** "migrate.from_gsd delegates marker-based detection of other planning tools to sync.copies."
41: 
42: **Citations:**
43: - `devtools/from_gsd.py:493-495` (wrapper calls `sync.other_plans(project)`)
44: - `devtools/from_gsd.py:49-51` (module load)
45: - `devtools/from_gsd.py:646` (the one call site shown)
46: - `devtools/sync.py:870-878` (the code actually reached)
47: 
48: **Reasons:**
49: - The delegation is real but partial. The call passes no `planning` argument, so `sync.py:879-888` is never reached.
50: - from_gsd keeps its own foreign-plan check at line 645.
51: - **Unsupported description:** the packet says the result is projected "into migration records". The only use shown is a `Stop` error message for a non-GSD project (646–650).
52: 
53: ## R2: accept
54: **Citations:**
55: - `devtools/release_plugins.py:141` (`build_plugins.main([])`)
56: - `devtools/release_plugins.py:35-37` (module load)
57: - `devtools/build_plugins.py:209-218` (`build()` computes the outputs)
58: - `devtools/build_plugins.py:237-262` (`main` removes stale files, writes changed ones, fixes modes, prunes empty directories)
59: 
60: **Reasons:**
61: - The empty argument list means `--check` is off, so the call performs a real write.
62: - plugins.release contains no generation logic in the excerpts.
63: - **Citation corrections:** `main` ends at line 262, not 261. The computing is in `build()` (209 onward, called at 241), not in `main`.
64: 
65: ## Unsupported generalizations
66: - **"Owns" (M1, M2):** exclusivity rests on the absence of a counterexample in the excerpts, not on a repo-wide search. For M1 the packet itself contains a counterexample to the unscoped wording.
67: - **Delegation in the export (R1, R2):** both `component_runs` entries are `loads` with `"stated": false`. The export supports only "loads"; delegation rests on the call sites alone.
68: - **R2 is narrower than the load edge:** plugins.release also takes `SEMVER`, `version()` and `VERSION_FILE` from plugins.build, so R2 is valid but not the whole relation.
69: - **R2 breadth:** the delegation is shown only inside `cmd_bump`. Other release commands are not in the packet.
70: - **PNG and absent endpoint:** the packet says the PNG "remains unsupported" and the synthetic absent endpoint "remains invalid", but includes no evidence for either. I made no ruling on them.
71: 
72: ## Ruling record
73: - **Bound to packet:** `b777424afd8056319de742f1bd3911de0831530ec47c42da0ad3a824690cedbe`
74: - **Reviewer:** Claude Fable 5.2 (`claude-fable-5-2`), public mapping reviewer, separate from the Codex authoring session.
75: - **Date:** 2026-12-07
76: - **Review minutes:** not measured. I have no clock for this session, so please record the elapsed time on your side rather than take a figure from me.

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
