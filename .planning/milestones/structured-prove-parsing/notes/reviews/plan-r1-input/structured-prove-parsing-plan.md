# Structured Prove parsing

Status — proposed 2026-12-15. No plan review at drafting time. The independent review follows the frozen draft. Consult the milestone README for the reviewed digest and current ruling.

Goal — give every Prove check the same view of visible evidence and explicit settings. The owner chose the evidence lane, standard library and no regular expressions in Prove parsing. The plan and phase gates are outstanding.

Completion requires C1–C3 in order, public-command regression evidence on both installations, a clean comparison against the integration base, review of the final diff, the question sweep and a separate close record. A hidden method, a malformed selector or missing evidence must never turn a required refusal into success.

## 0. Binding design rules

- **One interpretation.** Tokenize once per document per invocation. Parse into source-located values and sections, then validate. No independent rescans for a verdict, table, pin or mode.
- **No regular expressions.** No pattern engines, compiled patterns, glob substitutes or wrappers in the Prove grammar or its scalar validators. Use explicit token states, productions and typed values. Keep Python 3.11 standard-library JSON decoding and digest checks. No dependency installation or fallback to an older reader.
- **Visible failures.** Reject ambiguity in controlled syntax with file, line and reason. Never echo sensitive values. Preserve the JSON envelope, prior failures, decision ordering, and the original digest inputs. No writes during verification.
- **Compatibility.** Preserve documented unselected behavior and advisory evidence reporting. Require positive and negative tests for every branch. Both installed workflows and both synced clients consume the shared source.
- Apply all seven rules in CONTRIBUTING.md under What makes a change easy to accept in every spec. Follow .devtools/project.md for focused gates and ownership. Use fictional public fixtures.

## 1. Scope, sources and authority

Baseline PR #163 at d786491380e38c1cd0800fe5ff3adce0599a1ad3. Eight prior regression cases exited 0. The second review reproduced the defects below. Main advanced to abfbdc00 after the PR checks. The branches currently conflict in component records, parity checks and generated digests. Both claim 0.2.33. Recheck before integrating. Do not count old GitHub results as evidence for new code.

| Source and section | Obligation | Owner and gate |
|---|---|---|
| Owner direction of 2026-12-15 and phase_tool.py module contract | Standard library only, no regex in Prove readers or delegated syntax checks | C1–C3, structural and runtime tests |
| PR #163 round 2, claims 2–3 and measurement 5 | Quoted claim controls, duplicate and malformed per-trial pins, isolation | C1, FOCUS |
| PR #163 round 2, local 1 and round 1 nested goal | Hidden methods, competing sections and tables, nested goals | C2, FOCUS |
| PR #163 round 2, installation 1–2 | Compare actual scores and both inheritance modes | C3, PARITY and mutation tests |
| prove-experiments plan §§2,4,9 and 009-close.md Boundary | Preserve paired controls, measurement priority, reduction lineage, inherited scope, locks and known coverage gaps | C1–C3, FOCUS and PARITY |
| .planning/PROJECT.md, CONTRIBUTING.md installed behavior, .devtools/project.md gates | Shared source, installed and synced compatibility, real docs, reviewed catalog, reachability and version | Each phase BUILD and INDEX, C3 integration |
| Released dvtm 0.2.14 phase protocol | Independent review, private capture, approval and close | Each phase §8, close §9 |

The roadmap assigns no prerequisite to this change. The prior close has no open questions. Preserve its manual history limitation. Its delegation and exceptions do not apply here.

## 2. Contract proposal and product behavior

The authoritative user grammar will live in skills/phase/process-phase/references/trials.md. Support the documented flat frontmatter and the Markdown structures consumed by Prove. Do not advertise general YAML or CommonMark support.

First read each document with its role and line numbers. The frontmatter lexer recognizes document boundaries, scalar delimiters, quoted tokens, comments and invalid input. A parser preserves every occurrence before a semantic pass resolves field cardinality, type and trial identity. The Markdown block parser builds nested sections, literal blocks, comments and tables. Its inline lexer identifies escapes and code spans before separating cells. Bind goals, methods and controls only after parsing. Each diagnostic points to the offending token or opening line. Fail on malformed controlled structures instead of inferring omissions. Retain the original bytes for hashing.

For selected checking, evaluate every visible method in one unambiguous table. Refuse multiple competing methods sections or tables. Ignore commented examples and fenced code. Required control goals include deeper sections until a peer or ancestor heading. A valid quoted selector is equivalent to its plain spelling. Invalid configuration cannot supply a replay. Missing or invalid trial evidence under an otherwise valid advisory configuration keeps the prior exit. Keep distinct trial failures isolated.

## 3. Dependencies and artifact homes

Use phase.state in skills/phase/process-phase/scripts/phase_tool.py for trial ownership, existing JSON checks and verdicts. Adapt its existing readers at the Prove boundary. Searches for frontmatter, quoted settings, Markdown headings and pipe tables found line readers and routing.setup, with no reusable structured parser for this grammar. Reuse plugins.parity and plugins.release for installed probes and package generation. No GND change. Keep the parser available in standalone script copies. Before adding any new module repeat the component search with a recorded decision and verify sync and inventory coverage.

Keep specs, reviews and evidence under this milestone. Keep private usage and traces outside the repository and reviewer packets. The original milestone remains closed. Use the PR branch, preserve unrelated edits, and integrate main before the final installed checks with owner authorization. Rebuild generated files from shared sources.

## 4. Phases and completion criteria

1. **phase-1 — C1, configuration and pins.** Implement the [first spec](phase-1-spec.md). All configuration consumers share parsed values. Check every combination in the spec, including malformed quotes alongside a valid binding. No replay for an affected invalid trial. Depends on plan and spec rulings.
2. **phase-2 — C2, Markdown and evidence selection.** Depends on C1. Replace Prove heading, fence, comment, table, literal cell and verdict matching. Include the facts command and standalone challenge mode. Exercise hidden, nested and repeated sections, inline code, escaped pipes, CRLF, Unicode, indentation and malformed rows. A visible unsupported trial after a hidden supported example exits 1. An extra visible method table exits 1 when selected. A single valid table exits 0. Preserve legacy single-table behavior. Specify a deterministic grammar and a table of expected outputs before implementation.
3. **phase-3 — C3, validation and distribution.** Depends on C2. Finish migrating Prove-owned ID, digest, phase, deletion and remaining scalar checks, including the lending adapter identifier reader. Audit all parser entry points and their delegated helpers. Test trial registration, verification, facts, inherited and promoted cases. Mutate a score and advisory inheritance independently and require the installed gate to reject both. Resolve integration conflicts without losing main's wave override behavior or Prove. Verify both plugins and synced clients, update documentation and record the current proposed version.

The close checks the combined result separately. Empty and unsupported lending variants remain uncovered. The demo still reports inadequate measurement.

## 5. Documentation, skills and compatibility

Each phase updates trials.md and docs/phase.html for its behavior. C2 checks CONTEXT.md, PROVE.md and the discuss and specify references against the grammar. C3 checks the fictional walkthrough, sync and upgrade fixtures, catalog, checksums, runner pins and generated installations. Regenerate any affected capture from a real run. No automatic document migrations or lock edits. Include a before and after example for every formerly accepted ambiguity.

## 6. Risks and required controls

Parser drift can recur through shared helpers. Pin a reviewed inventory of parser functions and reachable lexical helpers. Use Python AST inspection for imports, aliases, compiled patterns and indirect calls, plus runtime probes that fail on pattern use by the reader. Treat unresolved dispatch as a review gap. Do not block unrelated standard-library internals or unrelated commands. Inspect the inventory against public entry points in every review. Keep existing JSON duplicate-key and nonfinite-number refusals.

Use a deterministic matrix with explicit expected results independent of the parser. Vary syntax without changing meaning, then mutate one fact and require a changed outcome. Include long unmatched delimiters and repeated markers. Require bounded scanning with forward progress and no recursion proportional to input length. An unused parser alongside the old gate earns no credit. Check inputs and locks for changes before and after public commands.

## 7. Outside scope

No repository-wide regex removal, new dependency, full YAML language, generic Markdown renderer, new evidence format, GND extension, automatic approvals or paid execution. The example clock boundary and negative-ID policy from round 2 remain separate issues. Preserve documented budget accounting and conservative inheritance. No publication, tagging or merging the PR.

## 8. Execution, approval and review

Run released dvtm 0.2.14. Obtain an explicit ruling on the reviewed plan, then a separate ruling on each concrete spec unless the owner explicitly delegates this milestone. Treat prior reviews as evidence only about their pinned inputs. Before each implementation, run routing, ontology admission, readiness, private usage arm and live driver check. Confirm completed usage before advancing. Never substitute prior records or synthetic receipts. Record reachability and any enabled Python safety evidence under the project rules.

Each phase harvests obligations, freezes its spec, demonstrates failing tests, implements, verifies, obtains independent diff review and refactoring review, and records results and remaining questions. Use review_tool.py with agy Gemini 4 Neon High on the existing subscription, public dev-tools material only, no added spend. Keep bounded packets and verify visible coverage. At most two rounds per artifact. Stop on unchanged blockers or rising repair churn and use executable evidence. Unresolved blockers go to the owner. Keep every reviewed digest distinct. Observe separate authorizations for commits, push and posting.

## 9. Verification and consumers

Run local CI only on beast-3 with Python 3.11 and the pinned GND on PATH. Each positive selection must exit 0 and its specified negative control must refuse. Record revision, commands, actual exit, case denominator, skips, and limitations. These commands are proposed gates, with no results claimed.

| Gate | Command | Consumers |
|---|---|---|
| FOCUS | `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_phase_trials.py tests/test_phase_trial_rules.py -q` | Phase authors and existing trial projects |
| BUILD | `uv run --no-project --python 3.11 python devtools/build_plugins.py --check` | Both plugin installations |
| INDEX | `uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict` | Maintainers |
| PARITY | `bash devtools/ci_local.sh parity` | Both workflows, both providers |
| MUTATIONS | `uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_release_plugins.py -q` | Release checks |

Use FOCUS, BUILD, INDEX and PARITY each phase. Add MUTATIONS for changed probes. C3 also checks the current merge base, installed and sync selections, commit range and applicable GitHub checks. Exact new selectors belong to the relevant spec. Full matrix once at milestone close. Record any red platform separately. Close requires the final review, all phase receipts, disposition of every finding, question sweep and numbered close record.

```text
dvt-close {"phases":["phase-1","phase-2","phase-3"],"questions":["Can formatting suppress a required check?","Which parser paths are free of regular expressions?"],"requirements":{"exit":"bash devtools/ci_local.sh parity","build":"uv run --no-project --python 3.11 python devtools/build_plugins.py --check"},"slow":{"command":"devtools/ci_local.sh","trigger":"milestone close","reason":"full platform matrix once at close"}}
```

## 10. Owner decisions and open questions

The owner selected the evidence lane and a proper standard-library parser with no regular expressions on 2026-12-15. Proposed for the plan gate are the three-phase scope, compatibility boundaries, mandatory refusal of competing method tables in selected checks and the exclusions in §7. Confirm the detailed syntax choices at each spec gate. No execution delegation has been assumed.
