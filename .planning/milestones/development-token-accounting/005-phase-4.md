---
milestone: development-token-accounting
station: phase-4
skill: process-phase
scope: phase-4
date: 2026-12-06
gates:
  - command: 'python3.12 -m unittest discover -s tests -p test_usage_reporting.py -v'
    exit: 0
  - command: 'UV_CACHE_DIR=private-cache uv run --offline --no-project --python /opt/homebrew/bin/python3.12 --with pytest python -m pytest tests/test_usage_reporting.py tests/test_usage_accounting.py tests/test_usage_capture.py -q -p no:cacheprovider'
    exit: 0
  - command: 'dev-tools Phase 2 private snapshot digest verification and cmp against the tracked aggregate'
    exit: 0
  - command: 'python3.12 devtools/build_plugins.py --check'
    exit: 0
  - command: 'python3.12 plugins/dvtm/skills/components/scripts/components_index.py --check --strict'
    exit: 0
  - command: 'python3.12 plugins/dvtm/skills/components/scripts/components_index.py changed --base origin/main --strict'
    exit: 0
  - command: 'python3.12 skills/commit-checks/scripts/check.py --staged'
    exit: 0
  - command: 'installed reach_gate.py phase --target origin/main --state .planning/milestones/development-token-accounting/notes/phase-4-reach-start.json'
    exit: 0
  - command: 'installed coders_tool.py check --base b954d41 --pending <phase 4 commit message>'
    exit: 0
evidence:
  - path: skills/coders/SKILL.md
    sha256: fcfc8952e26a092fee05cc0af258855cf7d2fb66c7aa08a96543d7ac8bb93ac7
  - path: skills/coders/scripts/usage_accounting.py
    sha256: 27d698d904bf05ff7012e0572585b378e7fc4c0e11392d2107bbf4f2602b7584
  - path: skills/coders/scripts/usage_capture.py
    sha256: 7693257ae59fd164e7464329f88a9bf3bd714b6046a6fe07b28fe078eed27d5a
  - path: tests/test_usage_reporting.py
    sha256: 5e8064b7a4a5270b4ce21d43cc061f562f7bdbf0f2110d61ec383eec25be06ab
  - path: tests/test_usage_capture.py
    sha256: f9ec9668253b1326f4764b46a852c3123bac382ac3bee78889fa1db8ac530151
  - path: docs/coders.html
    sha256: 855bf5868f6e914c0b73ae0f71595c0a023193bb5ccf271a57d1bb49aac6b1a6
  - path: examples/token-accounting-api-rates.json
    sha256: b5e54528a9d25eb9bddce50b06cd582c9354845bbad4c522866f7d24d38dba01
  - path: .devtools/reach-evidence.json
    sha256: e1e1c38f97a1fda91d957d40b47297a6f606932d2dc212d8326ce1aa2476b914
  - path: devtools/PLUGIN_VERSION
    sha256: ccb09fa5c8658c6e6fdfef90e7baea1ca7a38c53d0e83c1da4666c4ad51a06ea
  - path: .planning/milestones/development-token-accounting/notes/phase-4-spec.md
    sha256: 45e0493986b634d85eba77b6360304171f98fdbfde81e6cd40f657cc72918cb6
  - path: .planning/milestones/development-token-accounting/notes/phase-4-gate.md
    sha256: 8f869eaf39e964f2ddf94a1424e813c84178dadda74140ad04d51e8702ec2dec
  - path: .planning/milestones/development-token-accounting/notes/phase-4-report-evidence.json
    sha256: 68cdc6d3cb416ab0049167b76a050adf75f20490265868c7a8dcad3b58c58b53
  - path: .planning/milestones/development-token-accounting/notes/phase-4-amendment.md
    sha256: eabfd88399c0b8d106cd6fa0d70fea1f19b59f69788bbce120db508bc7acd329
  - path: .planning/milestones/development-token-accounting/notes/reviews/phase-4-r1/review.md
    sha256: e455beb17fe5adc73bdfc9b083c4f1c2fc0b05d8f21882d15e25645fa7b665d1
  - path: .planning/milestones/development-token-accounting/notes/reviews/phase-4-r2/review.md
    sha256: dca82bf6a19303aefef90fc40cb5ef3293f6a15395379dc10e63bad05bd71c1a
---

# Claim

C4 established project, milestone, phase and unassigned replay totals, with role/model breakdowns and optional dated API-equivalent estimates. C5 established the documented standalone entry point and built both plugin variants at 0.1.57.

## Gate output (verbatim)

    27 passed in 5.00s
    Reach evidence enforced true, cumulative obligations 1, local obligations 1
    Synthetic API-equivalent USD 0.0010115, priced observations 2, unpriced observations 5

The [phase corpus ruling](notes/phase-4-gate.md) pins the independently calculated quote and report checks before implementation. The private December 6 UTC holdout reproduced the [Phase 2 aggregate](notes/phase-2-historical-holdout.json) byte for byte, with its original snapshot digest. The replay command ran without the source roots. Claude and Codex journal-only snapshots also replayed with all three assigned phases per harness. The [sanitized witness](notes/phase-4-report-evidence.json) records both synthetic vendor amounts and the unavailable estimate on the 905 historical rows.

## Independent review

Claude Code Opus completed [round 1](notes/reviews/phase-4-r1/review.md) and [round 2](notes/reviews/phase-4-r2/review.md) with CHANGES_REQUESTED. The first round verified the price math and privacy, then found the corpus pin, actual generated copies, valid timestamps, model identity, unpriced output and scope issues. The [delegated amendment](notes/phase-4-amendment.md) pins the corrected cohort and rate card. Round 2 confirmed those seven repairs and ran independent exact-fraction checks across 300 synthetic reports.

Round 2 reproduced a blocking coverage-key mismatch between live capture/import and replay. The added end-to-end regression exited 1 before the reader accepted inherited, allowlisted native issue keys, then exited 0 and verified identical bytes. The packet omitted a tracked synthetic test dependency. The complete local suite includes it. Current native price attestation remains incomplete and is recorded as a residual. The follow-up repair and supporting docs have changed bytes listed by the review helper at exit 1. The two-round phase budget is exhausted. The close review will see the final supported surface and fixtures.

## Boundary

Only direct API-equivalent scenarios with an authoritative dated rate card and applicable evidence produce amounts. A missing source, model or provider, tier, rate, TTL or token bucket remains visible. Observed token buckets remain meaningful independently of cost coverage. Milestone-only bindings reconcile into milestone totals and keep their unassigned phase visible. The public docs give installation and migration steps, and the installed-copy fixtures run from disposable working directories. The configured hosted matrix is triggered by the numbered close record on main.

## Open questions

- Close records agent-quality Q6 against the two independent vendor arithmetic cases and unavailable historical estimate.
- Future source contracts could attest provider, effective context tier and split cache-write TTLs for more production observations. Carry these evidence limits to the close.

## Refactoring review

The reader reuses the existing versioned serializer, digest and bucket aggregation in the shared accounting component. It reads the private snapshot independently of trace and journal paths. The capture command keeps the same phase behavior and can also retain milestone-only work.
