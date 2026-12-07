# Development token accounting

**Plan gate.** See the [delegated ruling](../001-plan.md) and [auto intake](auto-intake.md). Prior review opinions and the amended scope are recorded at the gate.

**Goal.** Measure coding-assistant token consumption for a repository by milestone, phase, role, and model. Recover historical usage wherever surviving evidence supports it, including for projects already underway. Give owners observed historical usage subtotals with coverage and a way to compare completed work.

**Completion predicates.** C1 establishes testable provider contracts and their coverage limits. C2 produces an auditable historical report for dev-tools and a repeatable intake for in-progress projects. C3 records new activity with explicit phase attribution across both initial assistants. C4 reconciles phase, milestone, and project totals and reports optional API-equivalent costs. C5 documents and ships the supported workflow through the project gates.

## 0. Binding design rules

- **Provider evidence governs consumption.** Preserve the tool, provider, raw model identity and its provenance, timestamps, disjoint token buckets, source version and evidence grade. A missing measure stays unknown. Track requested and reported models independently where both exist.
- **One observation contributes once.** Reconcile overlapping sources and cumulative snapshots before aggregation. Flag inconsistent evidence, lineage ambiguity and unsupported formats.
- **Attribution has provenance.** Maintain evidence for project and phase independently of usage evidence. Unresolved events remain in a visible unassigned bucket. Measure discarded rounds, retries, subagents and reviews where captured, and show their roles independently of coding credit.
- **Evidence stays local.** Read authorized trace roots. Retain sanitized usage and join metadata, with no prompts, responses, tool contents, credentials, account identifiers or private paths in tracked reports. Retention and collection are local owner choices.
- **Money has a named basis.** Keep token quantities, API-equivalent estimates, and separately sourced actual billing or subscription consumption distinct. Preserve missing-rate coverage.
- The seven [standing design rules](../../../../.devtools/project.md#standing-design-rules) apply at every phase spec.

## 1. Scope, sources and authority

The owner requested phase-level tracking, model attribution and recovery from development traces. The first supported harnesses are Claude Code and Codex, the two named in [PROJECT.md](../../../PROJECT.md). Other tools can enter once a later spec has a validated adapter. The [agent-quality close, Q6](../../agent-quality/008-close.md) retained elapsed time as the cross-vendor measure pending a plan gate with comparable billing units and authoritative sources. This plan proposes reopening Q6 for observed vendor token buckets and dated provider price scenarios. Elapsed time remains available from coder records. The [research note](research.md) documents the alternatives and a bounded local pilot.

| Obligation | Source and evidence status | Owner and gate |
|---|---|---|
| Show reported token buckets by tool and model | Owner request and agent-quality Q6. Provider semantics differ and need fixtures | Phase 1, C1 |
| Recover usage for projects underway | Owner request. Pilot observed retained usage and missing review evidence | Phase 2, C2 |
| Capture new development by milestone and phase | Owner request. Proposed explicit run bindings | Phase 3, C3 |
| Explain the observed historical subtotal and its optional dated price scenario | Owner request. Price and coverage rules proposed | Phase 4, C4 |
| Preserve standalone projects, component reuse, workflow and release requirements | PROJECT.md, CONTRIBUTING.md and project rules | Phases 1–4, C5 |

## 2. Contract proposal and product behavior

The product presents cumulative observed usage as of a timestamp, along with milestone and phase totals by harness, provider, reported model and role. Include planning, implementation, verification, review, repair and trials when evidence permits. Show milestone-wide work against the milestone, outside numbered phases. Show missing or unattributed evidence alongside associated totals. A commit trailer credits code. It can corroborate a phase or model association but carries no usage measurement.

The proposed observation holds pseudonymous run, session and response or stream identities as available, provider and harness, raw and optionally resolved model, model provenance, UTC timestamp, optional role, evidence source and version, disjoint fresh input, cache reads, cache writes and output, and optional nested reasoning and cache-write TTL detail. The project/phase join has its own provenance and can evolve without changing observed counters. Preserve absent fields as unknown unless the specific source version documents an inclusive/exclusive relationship that derives the value.

Use exact workflow bindings ahead of corroborated historical joins. A project, worktree or repository match alone establishes project scope only. Phase history, review timestamps, model declarations and commit ranges can suggest a join. Publish a historical inferred assignment only with documented independent corroboration and no competing phase, and surface inferred usage separately in phase reports. Session-wide counts spanning multiple phases without adequate event boundaries stay unassigned. Quantities based on incomplete local transcripts remain explicitly partial. Missing traces appear as gaps with a known denominator when a run inventory exists. An open-ended history has unknown completeness.

For new runs, prefer the narrowest reliable structured usage event. Claude Code API request telemetry and Codex machine-readable output or usage events are candidates. Use controlled local collection, scoped to runs or turns, and keep summaries as reconciliation when request events already contributed. Use app-server or allowlisted OpenTelemetry only where phase 1 demonstrates coverage or identity that a simpler integration lacks. This accommodates interactive sessions and automation without requiring an organization-wide collector.

The cross-provider monetary unit proposed for Q6 is USD API-equivalent under an explicitly dated scenario. Use the official OpenAI API and Anthropic API price schedules for the corresponding direct vendors. Price third-party providers only with an authoritative schedule for that provider. Store the source URL, snapshot date, applicable effective date, tier and rates in the report inputs. Compute from disjoint buckets and observed model/provider. [OpenAI API pricing](https://openai.com/api/pricing/) · [Anthropic API pricing](https://platform.claude.com/docs/en/about-claude/pricing) Show the date basis and unpriced observations. Older usage without a historical rate can be repriced under an explicitly dated scenario. Actual spend or subscription consumption needs its own verifiable source and attribution. Token totals count processing volume, including repeated cached context, and vendor tokenizers differ. Phase/model comparisons should retain the work outcome, role and coverage.

## 3. Dependencies and artifact homes

Phase 1 owns the field and source contracts. Phase 2 owns historical normalization, deduplication and attribution. Phase 3 consumes the same contracts and reconciles overlap with phase 2. Phase 4 consumes both to produce the report and rollout. Phase IDs are stable. External pilot data, additional hosts and paid provider calls are optional and require their own access or authorization as applicable. A bounded dev-tools pilot, redistributable fixtures and a phase 1 evidence-only fixture runner are required. Phase 2 owns a private replay manifest with source fingerprints, adapter version, scope and capture date, plus retained allowlisted normalized observations. Store the snapshot in an owner-selected private repository-specific directory outside the checkout, and retain it through milestone close. Phase 4 owns the documented replay reader. The shared report keeps sanitized aggregates and a manifest digest. The close reviewer replays redistributable fixtures independently. For a private snapshot, record an operator replay and whether the reviewer had authorized access to reproduce it. Phase 4 replays report totals from normalized records and checks extraction independently with shareable raw-shape fixtures. Exact re-extraction of historical raw traces depends on local retention.

Use the existing component index. Searches found `coders.attribution` and `phase.coder_pool` for declared identity and rounds, `review.rounds` for retained run metadata, `handoff.notes` for cross-machine evidence boundaries and `cleanup.scan` for history locations. Review found one component description older than its source, `coders.attribution`. Use source to verify its contract. Usage and telemetry searches plus a targeted source search did not find a shared token importer. Later specs own exact module homes and recorded reuse decisions. Workflow records reference sanitized reports and digests. Raw inputs and private working data remain outside tracked planning files.

## 4. Phases, deliverables and criteria

| Phase | Needs | Deliverable and criterion |
|---|---|---|
| 1. Establish evidence contracts | Plan gate, then phase spec owner gate | **C1** Publish a source/version capability matrix, a small evidence-only executable fixture runner with independently computed expected values, and a measured two-harness pilot. Show the runner rejects a deliberately wrong result. Check candidate interactive and automated collection paths on both assistants for request and model identity, phase boundaries, failure and resume. Use retained witnesses or an owner-authorized bounded live trial. Missing evidence blocks the affected C3 scope unless the owner amends the requirement. Limit source claims to the tested versions and shapes. |
| 2. Recover historical usage | Phase 1 | **C2** Import both supported trace families with idempotent deduplication and lineage checks. Report a bounded observed historical subtotal in token units, including project-only usage and known missing runs. State dates, hosts, source roots by safe label, observed and inventory-backed run counts, and unknown completeness where no denominator exists. Inventory both assistants across milestone and pull-request review locations, including failed and unmatched runs. Label tracked and local-only inventories. Demonstrate intake in an in-progress checkout and a fresh checkout with an explicitly mapped, corroborated historical trace root. The mapped checkout reproduces fixture totals. An unrelated unmatched checkout contributes zero. |
| 3. Capture new phase usage | Phases 1–2 | **C3** Integrate local opt-in project/phase and run bindings. Require one named, working interactive path for each assistant and the automated reviewer launch path. Show that an interactive session crossing a phase boundary assigns usage to both phases correctly. A reduction in required coverage needs an explicit owner ruling. Demonstrate mixed model/role work, review and child sessions, failure, interruption, resume, and two concurrent worktrees without leakage or overlap. Report any surface that produces no supported usage. |
| 4. Report cost and ship | Phases 2–3 | **C4** Produce reproducible phase, milestone and project rollups, plus optional dated API-equivalent pricing with uncaptured and unpriced coverage. **C5** Verify standalone use, document adoption and historical intake, regenerate the component index and plugin artifacts as the project requires. |

For Q6, the close must reproduce an independently calculated priced case for each direct vendor under the dated USD scenario and demonstrate that missing rates and bucket details remain visible. Provider token counts remain descriptive. Never infer project lifetime completeness from a recent trace sample. Other harnesses, absent remote history and unattested billing remain residuals where applicable.

## 5. Documentation, skill and compatibility surfaces

Phase 1 owns source contracts. Phase 2 owns trace input and historical migration documentation. Phase 3 owns phase-record links, both automated reviewer launch paths and project opt-in instructions. Preserve existing review text and digests by retaining usage metadata separately. If the review record or reader changes, verify compatibility with existing review records. Apply the plugin bump and rebuild rule for skill or agent changes. Phase 4 owns report interpretation, site examples from real sanitized output, release verification and both plugin workflows where the shared entry point applies. Existing projects may generate a historical report without adopting live collection. Older records remain readable and need no rewrite. Shared skill text stays general. A changed skill or agent requires a plugin bump and rebuild.

## 6. Risks and required controls

| Risk | Control |
|---|---|
| Cumulative, repeated, resumed or copied observations inflate usage | Version-specific semantics, stable request identity where available, overlapping-source reconciliation, fixtures with rate-limit rebroadcast, fork and reset |
| Worktree, time window or model alias assigns work to the wrong phase/model | Explicit run bindings for new work, corroboration for history, raw model plus provenance, visible unknown and unassigned buckets |
| Interrupted, ephemeral or expired activity disappears | Run inventory and coverage, retain safe forward observations at ingestion, report no-log runs and source blind spots |
| Private content enters shared evidence | Field allowlist, local roots, synthetic fixtures, content leak test for tracked outputs |
| Monetary estimates label subscription charges or use the wrong rate | Publish value basis and rate date, exercise missing price/TTL/tier cases and keep independently verified spend as a separate source |
| One machine or client version biases totals | Declare scanned scope, deduplicate imported copies, identify unscanned environments, version compatibility fixtures |

## 7. Out of scope

Central collection and billing infrastructure, quota enforcement, estimating tokens from Git diffs or lines of code, retroactive subscription charge allocation, and claiming a complete historical census of all machines. API price schedules are data inputs, with no live pricing service required to run the report.

## 8. Execution, approval and review protocol

Evidence lane with delegated rulings (`auto=true`) for this milestone, per the [owner’s invocation](auto-intake.md). The draft specified manual rulings (`auto=false`). Use the installed milestone workflow. Run an independent Claude Code review through the project's process-phase review helper before the plan gate. A recorded plan ruling pins the reviewed or expressly amended bytes. Each phase then runs its own spec owner gate, test-first implementation where applicable, focused verification, independent review of the diff, refactoring review and record. Follow repository rules for commit and GitHub authority. The milestone close includes the independent close review, question sweep and close record. Full CI runs at close under the project's normal rules.

## 9. Per-phase verification

| Phase | Named evidence and expected result |
|---|---|
| 1 | The phase 1 checks establish source feasibility, fixture derivation, privacy and limitations. Before the phase 1 owner gate, the submitted spec pins the commands, scope and expected outcomes, with an independent holdout or future observation window for the formal pilot. |
| 2 | Historical fixtures for both providers reconcile to hand-calculated totals. A second import changes zero totals. Duplicate copies and interrupted logs preserve correct totals or identify gaps. One bounded dated dev-tools report lists both usage and coverage. |
| 3 | Verify both named interactive paths with phase crossing, both automated reviewer paths, failure, interruption, resume, and simultaneous unrelated worktrees. The expected phase, role and model match the evidence. Unrelated work contributes zero, import overlap contributes once, and missing events have a coverage status. Check existing review records and text digests. |
| 4 | Fixture report totals match the sums of their disjoint rows. Unknown model/tier and unpriced coverage are visible. Replay reproduces the same report from pinned sanitized normalized inputs even if raw traces are unavailable. Independent fixture controls verify extraction and reconciliation. Applicable component and build checks exit 0. Documented usage works from an installed plugin in a disposable project. |

Later exact commands and thresholds are unresolved pending the relevant specs. Close evidence includes phase records, the sanitized pilot and forward-run reconciliation, coverage and pricing methodology, and the close CI result.

## 10. Owner decisions and open questions

| Decision | Proposed ruling |
|---|---|
| D1. Initial support and pilot | Claude Code and Codex, with dev-tools as the required historical pilot and optional additional in-progress repositories |
| D2. Scope of development consumption | Show all observed development effort, with coding, orchestration, review and trials labeled and project-only usage visible |
| D3. Cost basis and historical uncertainty | Reopen agent-quality Q6 on dated USD API-equivalent scenarios using the official OpenAI and Anthropic API schedules for direct-vendor observations. Report token buckets by provider alongside this optional value. Preserve evidence grades and leave ambiguous usage unassigned |
| D4. Collection and rollout | Opt-in local collection, sanitized outputs, no collector infrastructure requirement |
| D5. Independent plan review | Claude Opus reviewed the prior draft. The owner requested Claude Fable review and that round completed. The ruling and disposition of the amended bytes are recorded in [001-plan.md](../001-plan.md). |

The review budget is two completed rounds for this plan, with the failed authentication launch excluded. After the Fable round, apply the project convergence rule and record any unreviewed amendments for the owner.

Phase 1 records a supported collection path and witness for each required capability or documents the missing witness and the part of C3 it blocks.


## Close amendment — 2026-12-06

The [Phase 4 record](../005-phase-4.md) and its [first review disposition](reviews/phase-4-r1/FINDINGS.md) identify the exact direct-vendor pricing sources. Section 2 originally linked the OpenAI API pricing label to `https://openai.com/api/pricing/`. That address routes to product pricing. The dated fixture and report instead cite the official API developer standard-tier rate table. The Anthropic example uses its published direct API ID, `claude-opus-4-8`. The price basis, independent expected amounts and coverage obligation remain pinned in the phase corpus and its delegated amendment.

The [question sweep](close-question-sweep.md) anchors the dispositions and local evidence boundaries for the close ruling.

The [dated pricing-source observations](rate-scenario-sources.md) retain the vendor tiers, rates, check date and rate-card digest.
