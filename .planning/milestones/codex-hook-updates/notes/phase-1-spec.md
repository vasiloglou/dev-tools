# Phase 1 · Stable Codex usage hooks

## 1. Status

Proposed for delegated approval on 2026-12-17. The separate ruling binds the exact bytes.

## 2. Provenance

[Plan](codex-hook-updates-plan.md) §§0–10, [ruling](../001-plan.md), [intake](auto-intake.md)
and [plan review](reviews/plan-r1/FINDINGS.md). Start cd80874a, integration base 568a2fa4.
Gemini reviewed the plan. This spec has no independent review opinion.

## 3. Obligations

| Source | Obligation | Discharge |
| --- | --- | --- |
| §4 O1, §9 | Capture before and after old cache removal using the same project commands | A, B |
| §4 O2, §6, §10, F1–F3 | Bind Git identity and both scripts, switch together, retain usable fallback | B, C, D |
| §4 O3, §10, F4 | Preserve routing, never silently replace capture, diagnose without executing | A, E |
| §4 O4, §0, §5, prior ask-phase-capture-hooks close | Respect consent, skip and trust before a fresh measured turn | A, E, F |
| §4 O5, §9, F5 | Ship, explain and verify both exports and repository artifacts | F |

No earlier phase or acceptance debt is relabeled as proof. The prior close's
native client qualification remains a per-client check. The plan's verification
requirement is “The O1 command must exit 0 on both provider fixtures, with observed
counts from each synthetic turn and a byte comparison across replacement.”

## 4. Standing design rules

- A script change comes with a test. A–E exercise installer, dispatch and diagnosis.
- The plugins are rebuilt, and released under a new version. F includes bump and comparison.
- A wording change says what prompted it. Cache eviction invalidated literal version paths.
- Shared skills stay general. Accept either provider without developer-specific paths.
- Both agents read the same file. Qualify the instructions by client and delivery.
- Captures on the site are real output. No new transcript or terminal capture.
- The page that describes it is updated too. Update adoption and coders guidance with F.

## 5. Goal

Give a new project with approved Codex usage capture a working submit and stop pair
whose text stays unchanged across compatible upgrades. No background process.

## 6. Design

Search “capture handlers installation update” found signed milestone repair,
coders.capture and commits.install. Reuse usage_capture and usage_accounting for
all data work. Keep marketplace installation in a separate coders module
`skills/coders/scripts/codex_hooks.py`. Reuse the existing passive parser.
Preserve routing.setup ownership of its own handlers.

The installed script offers preview and apply from a trusted, ordinary POSIX
Codex plugin checkout. Preview shows both literal commands, project settings,
source, provider, private paths and a token bound to the input bytes and options.
After owner review of all effective sources including inherited, user, managed,
inline and external producers, apply with the token and affirmative confirmation.
Reject linked or ambiguous inheritance for this first-setup route. Preserve other
settings. Never write a stale proposal or overwrite an unknown launcher. Private
runtime storage is per provider under the verified developer home, outside Git,
with a fixed launcher ending in skills/coders/scripts/usage_capture.py.
A release refresh changes only private payload state. Replacing the launcher
itself is a separate explicit maintenance decision.

For dvtm or dvtp, bind the invocation to the standard dvt Git marketplace inside
the user's real Codex home. Check configured source, installation metadata, provider,
revision and local Git origin and HEAD. Compare the installed provider manifest,
usage_capture.py and usage_accounting.py to blobs from that commit. Select the
cache by that manifest's exact version. Refuse symlinked payloads, unverified
sources and unsafe private writes. Use an isolated interpreter and local-only Git.
The two modules import only each other and the standard library for capture.
Verify the hook CLI from a private snapshot without relying on the cache.
Serialize activation and atomically switch a digest-bound reference. Forward the
original event once. Preserve script exits. Retain the prior pair on update failure
with only a private pending notice. Without a valid pair exit nonzero with a
generic diagnostic and no stdout or personal paths.

## 7. Decisions

The delegated ruling covers all five obligations, the owner inspection, initial
client trust, static launcher, detached private snapshots, and strict refusal
cases. Preserve disabled hooks. A new project does not consent to reading usage
by installing dev-tools. Existing signed or direct capture keeps its own rules.

## 8. Verification selection and first-result corpus

Use the following cases as the expected results before implementing. Run focused
commands via SSH on beast-3 with Python 3.11. The supervisor handles replay,
packaging and repository bookkeeping. Write acceptance tests before the implementation.

| Case | Input and action | Expected result |
| --- | --- | --- |
| A | Fresh Git project with unrelated prompt, each provider alone, preview, apply twice | Preview has no writes, identical reapply leaves exactly one pair and original prompt |
| B | Arm a private fixture, invoke submit and stop with synthetic trace, install another revision, remove old cache and invoke again | One observation per turn, identical hooks, selected provider and new snapshot |
| C | Broken metadata, wrong source, altered or missing script, extra cache folder | No unverified switch or extra delivery. Prior snapshot survives and recovers |
| D | Simultaneous launchers, corrupted active data | Complete snapshots only. Corrupt active pair refuses privately |
| E | Changed token inputs, preexisting or partial capture, inherited setup and passive inspection | Refuse unsafe writes. Passive recognition reports only exact compatible configurations |
| F | Both plugin trees, catalog and docs | Paired effect and refusal. Updated pins, release metadata and index agree |

Direct gate for A–E is `python -m pytest -q tests/test_codex_hooks.py`.
Also run capture command and source cases in test_commit_install, B2 in
test_workflow_routing_hooks and exact-driver activation in test_usage_capture.
For F run selected plugin parity tests including the new mutation, the paired
probe, `python devtools/build_plugins.py --check --parity-base origin/main`,
strict index and changed checks against the phase start, reach_gate phase and
the commit range check. Broader suites remain unselected. The first-result
checkpoint is the first focused run after rendering the packages. No private
events, production changes or external Git service are needed as test inputs.

## 9. Exclusions

Plan §7 applies. No changes to synced or Claude capture, signed approval,
controller dispatch, journal format, global hook settings or prior installations.

## 10. Size

One module, installer and launcher together, one fixture file, focused changes
to passive diagnosis, documentation and package gates. Budget the first 30
implementation minutes for A and B. Track actual diff and gate outcomes at close.

## 11. Approval instrument

Corpus first, one independent plan review, no extra spec round, mandatory diff
and close reviews by Gemini. Measured implementation under the approved Codex
controller. No trial sampling, full suite, publication or model maintenance.
