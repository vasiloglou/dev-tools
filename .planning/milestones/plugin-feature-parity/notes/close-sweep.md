# Plugin feature parity · close sweep

The product candidate is c888d6d3364758905b75219601f2bae0a1d8a64d. The [personal plan ruling](../001-plan.md) and [execution delegation](auto-intake.md) govern. Retain the original plan bytes and read the historical proposal status with those rulings. The phase amendments bind implementation details. None changes the approved goal.

## Exit predicates

| Predicate | Evidence and limit |
|---|---|
| Complete union | 002 and 003. Both transitional maps are empty. Preserve the verified b868fec5 migration and the pinned comparator object. Both packages have the same 176 paths, 18 skills, five roles and 23 templates with compatibility copies. Namespace, default and original invocation constraints remain intentional. |
| Either workflow on either client | 004–008 and 010. Eight offline client, provider and workflow cells and 12 dual controls. The catalog has 18 groups, 42 executable pairs and 134 static paths per installation. The focused phase tests cover the deeper native transitions. A matrix cell is a routing journey. It does not repeat every phase test or launch either real client. |
| Upgrade and mixed delivery | 009. All 16 transitions and both mixed directions retain workflow and pending work. A provider transfer uses explicit old and new names. Preserve original installation bytes for interrupted recovery. |
| Permanent checks | 002 and 010. Compare against Git history. Require installed behavior in the PR job, local checks and committed release preflight. The reviewer found silent successes on the initial candidate. Repairs at ba420efb check CLI effects, independent content and result expectations and required wiring. Review policy and the affected pins together on any future change. |
| Reconcile and rule | All ten prior records, comparison and observed gates below. The close review and delegated ruling belong to 011-close. |

## Open-questions sweep

Each number identifies the original record. The same row disposes its refuted premises. No phase asked for an outstanding change to the approved plan.

| Source | Disposition |
|---|---|
| 001 | Closed by 002 for D2, D4 and D6. No optional spec review. The integration base differs from 34a21502 only in the version and two manifests. This check and the historical comparison below close the baseline question. |
| 002 | Closed by 003 for contract selection before union and 004 for routing. Keep the second-parent migration proof. Phase 1 F5 was transferred to 010 and is closed by the empty implementation and hollow result controls. |
| 003 | Closed by 004, 009 and 010. Retain actual release manifests, supply the trusted prior delivery for provider changes and unknown historical inputs, and check effects on both sides. |
| 004 | Closed by 005, 009 and 010. Ownership constrains replacement and retirement even when a settings list is incomplete. Retire live-client qualification from this scope under D5. The owner may commission it separately. |
| 005 | Closed by 006–010 for locks, execution, review, recovery and permanent parity. Preserve the original approval history and the latest selected gate result. A record name alone cannot admit the next unit. |
| 006 | Closed by 007, 008 and 010 for execution, final gates and permanent behavior checks. Keep optional pytest verification on ordinary committed files. Package checks were isolated. Accept the unresolved cause of intermittent host Git errors as a local limitation. Persistent errors still fail. The maintainer owns investigation if they recur. |
| 007 | Closed by 008–010 for final review, transfer and parity. Retain exact historical review inputs and candidate ancestry. No automatic replay of pending work. Run staged Git checks independently after contention. |
| 008 | Closed by 009 and 010. Preserve forward recovery, raw patches and ledger replay. Accept the documented exact wording constraints and the limit of unsigned public evidence. A private capture still needs live verification. |
| 009 | Closed by 010 for equally incomplete implementations and all three callers. Preserve the earliest provider names and exact historical file digests. Earlier deferred live exercises remain outside this authorization. |
| 010 | Closed by the clean candidate gates below. The dry run and installed probes verify the local candidate. Full hosted CI is triggered on main. Publication, a PR and live acceptance remain with the owner. |

## Refactoring review

Records 002–010 each report executed refactoring, its scope and regression evidence. No deferred refactor needs reassignment. Retain separate native approvals, historical replay and private live checks. The close changes evidence only.

## Review coverage

Before close, the installed review helper's status over notes/reviews exited 1. All ten rounds were done, each with an empty problem list. The plan has eight findings and the phases have 65. All phase findings have repair dispositions except the original transfer, now closed by 010. The status reported 341 reviewed paths and 132 unreviewed paths at the candidate. Later changed bytes have no new phase review opinion. The close review concerns milestone evidence under the one-round budget. It cannot certify a new diff review of the repairs.

## Comparison and gate output

At the candidate, check each citation against the Git blob in the commit that introduced its immutable record. Compare every plugin path in the release tags, approved main tree and paired migration with both current trees. Counts include only tracked paths. The first tag below predates workflow routing. At that release gnd-application was present in both packages. The two missing milestone coordinator skills and the different process-phase implementation arose from separate packaging selections.

```text
001-plan.md 10decd40 8 citations verified
002-phase-1.md bdece9da 48 citations verified
003-phase-2.md 1d41164f 63 citations verified
004-phase-3.md 9eae0ed7 50 citations verified
005-phase-4.md be85f789 42 citations verified
006-phase-5.md 0c2bbf7e 43 citations verified
007-phase-6.md d421fc3a 53 citations verified
008-phase-7.md 1997b87f 56 citations verified
009-phase-8.md 300ca411 46 citations verified
010-phase-9.md c888d6d3 49 citations verified
37 local release tags plus planning, integration and migration snapshots, zero dropped paths
plugins-v0.1.96 files 104 63 P-only 46 M-only 5 skill counts 12 13
34a21502 files 111 68 P-only 49 M-only 6 skill counts 14 14
origin/main files 111 68 P-only 49 M-only 6 skill counts 14 14
b868fec5 files 168 168 P-only 0 M-only 0 skill counts 18 18
HEAD files 176 176 P-only 0 M-only 0 skill counts 18 18
local version 0.2.14
```

The original comparison is in [comparison.md](comparison.md) and [file-inventory.csv](file-inventory.csv). The following gates ran in the clean topic checkout at c888d6d3. The status command uses exit 1 to signal unreleased changes. The dry run created no ref. No platform matrix, live client, account change, publication or push was selected.

    $ git merge-base --is-ancestor b868fec5302b09b28fb86f7f4a1c5caff0f74604 HEAD && git rev-parse HEAD && git merge-base origin/main HEAD
    c888d6d3364758905b75219601f2bae0a1d8a64d
    166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ set -o pipefail; git --no-replace-objects cat-file blob bcc8860f79bcf807a253042211c23522981af9f4 | python3.13 -I -S -B - --check --parity-base 166725738f8ccb14381760555aeb06475b8f4da9
    exit 0

    $ uv run --no-project --python 3.11 python devtools/build_plugins.py --check --parity-base "$(git merge-base origin/main HEAD)"
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ bash devtools/ci_local.sh parity
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=4aacfdd3be4d1d92e71e40475c356a73f6348bf2a0100eef4abb697625c49408
    exit 0

    $ uv run --no-project --python 3.14 python -I -S -B devtools/plugin_parity.py
    WARN `--no-project` was provided, but no project was found
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=4aacfdd3be4d1d92e71e40475c356a73f6348bf2a0100eef4abb697625c49408
    exit 0

    $ uv run --no-project --python 3.11 python devtools/release_plugins.py status
    WARN `--no-project` was provided, but no project was found
    version in the tree: 0.2.14
    released: 0.2.0 (plugins-v0.2.0)
    227 plugin file(s) changed since plugins-v0.2.0
    0.2.14 is ready: after the merge, run `release_plugins.py tag` on main
    exit 1

    $ uv run --no-project --python 3.11 python devtools/release_plugins.py tag --dry-run --any-branch
    WARN `--no-project` was provided, but no project was found
    plugin parity: 8 solo, 12 dual, 176 paths, 42 executable pairs, 0 skipped, sha256=4aacfdd3be4d1d92e71e40475c356a73f6348bf2a0100eef4abb697625c49408
    would tag plugins-v0.2.14 at c888d6d3:

    dvt plugins 0.2.14

    - fix(phase-8): preserve legacy ownership and pin prior delivery hashes (66765593)
    - feat(phase-8): preserve workflow and history across explicit provider changes (7c6f8a59)
    - fix(phase-7): verify historical evidence and support forward recovery (8aca9496)
    - feat(phase-7): verify native review and completion evidence in both plugins (cccd7ed6)
    - fix(phase-6): Preserve reviewed candidates and admission through recovery (8cb3e787)
    - feat(phase-6): Admit and verify execution waves for milestone units (2194087f)
    - fix(phase-5): Bind executed acceptance evidence to committed inputs (90b43f28)
    - feat(phase-5): Bind acceptance cases and locks to approved units (77f4974c)
    - fix(phase-4): Verify original approvals and native record history (d82a4cab)
    - feat(phase-4): Check native milestone progress in both plugins (f37f20ef)
    - fix(phase-3): Keep route ownership through opt-out and recovery (9e95cd50)
    - feat(phase-3): Route either workflow from either plugin (c9434811)
    - fix(phase-2): Guard direct entry and preserve project settings (0b7cdd89)
    - feat(phase-2): Ship one catalog under both plugin names (b868fec5)
    - fix(phase-1): Verify migration history and bootstrap checks (538e435a)
    - feat(phase-1): Guard both plugin inventories before writes (1eab0828)
    exit 0

    $ git status --porcelain && git tag --list 'plugins-v0.2*'
    plugins-v0.2.0
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtm/skills/components/scripts/components_index.py --check --strict
    WARN `--no-project` was provided, but no project was found
    exit 0

    $ python3.13 "$CT" check --base origin/main
    check: 19 commit(s) checked after origin/main, 0 refused
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --handoff --require
    WARN `--no-project` was provided, but no project was found
    listed_present_or_waived: fails example judged
    listed_present_or_waived: passes example judged
    folder_count_matches: fails example judged
    folder_count_matches: passes example judged
    waiver_names_listed: fails example judged
    waiver_names_listed: passes example judged
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --search --require
    WARN `--no-project` was provided, but no project was found
    module_search: fails example judged
    module_search: passes example judged
    growth_search: fails example judged
    growth_search: passes example judged
    prior_search_for_addition: fails example judged
    prior_search_for_addition: passes example judged
    added_assignment: fails example judged
    added_assignment: passes example judged
    grown_assignment: fails example judged
    grown_assignment: passes example judged
    brief_names_decision: fails example judged
    brief_names_decision: passes example judged
    brief_search: fails example judged
    brief_search: passes example judged
    brief_files: fails example judged
    brief_files: passes example judged
    cited_receipt_exists: fails example judged
    cited_receipt_exists: passes example judged
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --trials --require
    WARN `--no-project` was provided, but no project was found
    prove_trial_home: fails example judged
    prove_trial_home: passes example judged
    prove_trial_log: fails example judged
    prove_trial_log: passes example judged
    trial_rerunnable: fails example judged
    trial_rerunnable: passes example judged
    trial_folder_in_home: fails example judged
    trial_folder_in_home: passes example judged
    experiment_registered: fails example judged
    experiment_registered: passes example judged
    paid_trial_authorized: fails example judged
    paid_trial_authorized: passes example judged
    trial_branch_registered: fails example judged
    trial_branch_registered: passes example judged
    open_trial_branch: fails example judged
    open_trial_branch: passes example judged
    closed_trial_closable: fails example judged
    closed_trial_closable: passes example judged
    closed_trial_digest: fails example judged
    closed_trial_digest: passes example judged
    kept_trial_answered: fails example judged
    kept_trial_answered: passes example judged
    method_trial_registered: fails example judged
    method_trial_registered: passes example judged
    method_held_trial: fails example judged
    method_held_trial: passes example judged
    method_evidence_in_home: fails example judged
    method_evidence_in_home: passes example judged
    rehearsal_receipt: fails example judged
    rehearsal_receipt: passes example judged
    launch_step_authorized: fails example judged
    launch_step_authorized: passes example judged
    rehearsal_request: fails example judged
    rehearsal_request: passes example judged
    rehearsal_digest: fails example judged
    rehearsal_digest: passes example judged
    rehearsal_mode: fails example judged
    rehearsal_mode: passes example judged
    rehearsal_assets: fails example judged
    rehearsal_assets: passes example judged
    rehearsal_matching_receipt: fails example judged
    rehearsal_matching_receipt: passes example judged
    exit 0

    $ uv run --no-project --python 3.11 python plugins/dvtp/skills/components/scripts/rules_check.py test --branches --require
    WARN `--no-project` was provided, but no project was found
    phase_work_branch_registered: fails example judged
    phase_work_branch_registered: passes example judged
    exit 0
