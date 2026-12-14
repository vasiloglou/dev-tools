# Phase 2 · Audit known consumers

Owner-decided (2026-12-13) by delegation under auto=true. The owner directly supplied the inventory.

## 2. Provenance

Issue #142, plan §§0–10, 001-plan.md and 002-phase-1.md at 49d7b0c8. Released dvtm 0.2.14 governs. No native progress. Ontology admission and readiness exited 0 under the existing grace policy. See evidence/phase-2 and notes/phase-2/reach-start.json. Phase 1 supplies passive observations and leaves client activity unknown. Its stale open-run finding stays with Phase 4.

## 3. Obligations

| Source | Obligation | Evidence |
|---|---|---|
| §4 P2A, O9, Q2 | Owner-selected roots only, alias and worktree reconciliation, exclusions with reasons | T1 and dated private roster |
| §4 P2B, O1, O3 | Reuse tested inspector and scope supplemental probes. Separate client delivery, policy, freshness and PR enforcement | T2–T4 and real replay |
| §4 P2C, O4, development-token-accounting close | Digest replay over bounded enumerated inputs. Never infer total history | T5 |
| §5, O10, plugin-feature-parity close | Ship one shared runner and test both clients and providers. Review the installer, sync survey, inventory, catalog and caller pins | T6 |
| §§6–9 R1, R2, R7 | Distinguish missing and stale, block private disclosures and consumer execution, test mirrored faults | T2–T7 |
| §9 G2 | “Inventory totals reconcile exactly. Every admitted checkout and client pair has one result and every exclusion has a reason. Replay distinguishes stale graph, absent hook, partial token history and missing local authorization. The export contains zero seeded identifiers.” | T1–T7 and public attachment |
| §9 G7 | Retain stable private keys, input digests and final replay scope for close | T7 and private evidence |

## 4. Standing rules

Separate policy from observation with distinct setup and probe results. Preserve existing authority by refusing automatic repair or enforcement claims. Keep private evidence local with a fixed public projection. Reuse the existing verifier from a trusted installation. Ship both plugins together with an independent refusal mutation.

A script change comes with a test in test_consumer_audit.py and installed parity. The plugins are rebuilt, and released under a new version through bump and build checks with publication withheld. A wording change says what prompted it through the observed passive-versus-live ambiguity. Shared skills stay general by taking a caller-supplied roster. Both agents read the same file with launcher paths and both harnesses tested. Captures on the site are real output or omitted. The page that describes it is updated too in docs/adopt.html and docs/token-accounting.html.

## 5. Goal

Compare clean disposable public clones of dev-tools and gnd-public using both harnesses. Keep one private repository unassessed. No private settings, journals, transcripts, credential reads, live clients or replay windows authorized. Four admitted pairs, one excluded repository. No issue posting.

## 6. Design

| Searches | Decision |
|---|---|
| survey repository delivery / checkout roster inventory | Adapt sync.survey concepts. Reject automatic discovery and consumer scripts. Use explicit roots and canonical Git identities. |
| doctor feature report / strict graph freshness | Reuse commits.install and components.index. No inference from copied files. |
| replay token digest / usage recovery gaps | Adapt coders.usage evidence. Separate an independently supplied input manifest from actual replay receipts. |
| redact public export / sanitize audit table | Reject free text sanitization from review.rounds for this schema. Construct public output from finite choices and counts. |

Refresh component receipts before edits. Ship skills/commit-checks/scripts/audit.py with both plugins, install.py and check.py unchanged. Run via the trusted launcher with -I -B. Provide audit_checkout(root: Path, harness: str, target: str, inspector: Path) -> dict, recovery(manifest, receipts) -> str and public_report(rows) -> dict or equivalent documented pure boundaries.

CLI accepts --root PATH --harness codex|claude or --roster FILE, --target REF, optional --inspector PATH to a trusted package, and --public for redaction. Default private JSON goes to stdout only. Version 1 roster contains repositories with stable keys, checkout roots and clients or an exclusion reason. Reject duplicate identities or pairs, malformed shapes and unsafe targets with exit 2 and fixed diagnostics. Exit 0 means audit completed, including reported gaps. Record individual probe failures without manufacturing rows of configured features. No writes in inspected trees. No global census or credentials. Isolate external commands and disable project hooks, fetches, helpers, caches and locks. Never run code selected by the consumer. Document exact CLI and JSON keys in the shared skill.

Include observation date, revision, observed delivery and version separately from inspector identity, nine features, probe outcomes (working only from direct scoped positive evidence, failed, untested or inapplicable), next action and recovery window and gaps. Bound strict index checks, graph freshness, reread leads, policy, hook, attribution, capture and comparison. Record PR wiring separately and treat bypass as possible absent independent proof. Keep private evidence outside Git. Never trust arbitrary status text or echo diagnostics in public output. Public JSON contains aggregate counts and controlled values with positional public aliases only. Retain excluded totals.

## 7. Decisions

Q2 is settled by the owner's reply in auto-intake. No historical permission means unassessed. Accept no raw history. Synthetic authorized fixtures test the evidence contract. Use the exact Phase 1 dvtm package archived at 175b8a44 as real inspector. A refusal stays a refusal. The first disposable gnd-public run exited 2 for its internal planning link. Preserve that baseline and test a bounded independent fallback for supplemental observations without rewriting the checkout. Do not silently replace the tested inspector. Escaping or private links stay refused. The alias limitation belongs in the subsequent compatibility work.

## 8. Tests and selection

| Case | Expected observation |
|---|---|
| T1 | Two admitted roots × two clients and one excluded entry yield four distinct rows, three repositories and an exclusion reason. Aliases and duplicates refuse 2. Distinct linked worktrees remain distinct. |
| T2 | Single and roster projections agree. Missing hook, internal planning alias refusal and stale graph yield explicit incomplete results at audit exit 0. Never classify a doctor refusal as verified. |
| T3 | Healthy strict index, stale graph, reread lead, unknown policy, scoped valid and invalid attribution and unconfigured capture have independent controls. PR file presence never proves enforcement. |
| T4 | Trapped consumer script, poisoned path, traversal, forbidden local file and private sentinel controls yield zero execution, zero disclosure and identical before/after state. |
| T5 | Without consent unassessed. Confirmed empty unavailable. Enumerated matching digests and intervals replayed. Any gap, unknown counter, overlap, unmatched, stale or incomplete receipt partial. History completeness unknown. |
| T6 | Both isolated providers exercise successful and refused audit. Mirrored fault exits 1 at parity. Check inventory, transitional maps, docs, runner and caller pins. |
| T7 | Private roster and public export reconcile exactly. Reject free-form fields in public rows. Zero seeded identifiers. Compare real single versus roster output and independently review the sanitized attachment. |

V1 covers T1–T5 and T7. V2 covers survey and historical reader callers. V3–V6 cover T6. V7–V11 cover index, staging, protected range and attribution. Run strict changed against the phase base too and retain the reach gate. Repeat affected gates for each changed input. Full matrix on hosted close cadence only.

```bash
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_consumer_audit.py -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_sync.py tests/test_usage_accounting.py -k 'survey or replay' -q
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_plugin_parity.py tests/test_plugins.py tests/test_release_plugins.py tests/test_ci_local.py -k 'audit or feature_mutations or scripts_are_copied or paired_catalog or parity_behavior or parity_wiring or parity_job or parity_release_refusal' -q
uv run --no-project --python 3.11 python devtools/build_plugins.py --check
uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
bash devtools/ci_local.sh parity
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --staged
uv run --no-project --python 3.11 python skills/commit-checks/scripts/check.py --range origin/main..HEAD
uv run --no-project --python 3.11 python plugins/dvtm/skills/coders/scripts/coders_tool.py check --base origin/main
```

## 9. Out of scope

No migration, enforcement, account changes, raw history, trigger installation, paid trials, public posting or claim of live client activity. Phases 3–6 own later changes. Preserve frozen inputs for G7.

## 10. Size

Estimate 450–800 runner lines, 350–650 tests and 50–150 parity and documentation lines before generated outputs. Bound work to named consumers. Current fixtures demonstrate each predicate without needing a real private import.

## 11. Approval instrument

Approve the seven controlled cases above before implementation. Start with a failing CLI subset covering the absent interface. Keep later findings separate from the approved text. The independent review must inspect both implementation and public attachment. Budget two calls at most with the installed convergence rule. G2 requires a committed record before Phase 3.
