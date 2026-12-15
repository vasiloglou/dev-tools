# Close review round 1

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| 1 | Final phase 5 and phase 3 changes lacked phase review and sweep disposition | yes | blocking | fixed | 5695a5b | Compare 006 and 004 with b20e79d. Preserve both gaps in the sweep and supply all three outstanding shared diffs to close round 2. No owner override inferred for phases 3 or 5. |
| 2 | Seed 29 has the wrong source trial | no | blocking | rejected | n/a | The ID difference reproduces. The claimed misbinding does not. Each parameterized test_promotion_replay has its own project. Both original inventories and registrations match exactly. The separate two-trial check below addresses the requested replay. |
| 3 | The sweep underreported evidence limitations | yes | hardening | fixed | 5695a5b | Compared earlier status errors, final repair commits, review ledgers and the intake prefix. Record all five MISSING_APPROVAL results, phase 1 verification scope, plan and ledger limitations, append-only intake and independent review boundaries. |

Gemini 4 Neon High requested changes. The packet included the later records and replay summaries as claims. The reviewer reported truncated file entries and did not execute the matrix. Budget two rounds. Stop after the second or earlier under the convergence rule. The first three findings had no earlier close repair.

## Trial identity check on beast-3

Re-read both original single-trial test projects. Compare the exact parsed proposals, inventory hashes, durations, truncation flags, faulty assertion and reference outputs with evidence/phase-5/replay.json. The comparison exited 0. No repeated measurement.

For each installed phase tool, clone the retained disposable walkthrough at its committed pre-approval revision into two fresh directories. Run check --prove 04 and select the proposal with a reduction for the given seed. Compare all fields to the single-project proposal. Verify the manifest digest and reductions row. Write that canonical fixture and corresponding goal trace before the first disposable lock. Use testlock --phase 04 --write --fixture tests/fixtures/p04_replay and check --testlock 04. Recompute all three protected hashes and run the same test on both subjects. Check the lock again before changing the fixture to {} and requiring locked fixture modified. All four probes exited 0. No existing lock was changed. No provider generated new cases.

```json
[
  {
    "provider": "dvtm",
    "seed": 17,
    "single": "EXP-001-trial",
    "paired": "EXP-001-trial",
    "changed_proposal_fields": [],
    "manifest_sha256": "d941d4cd13caa4bc2a175ad5070c9ca718822c8d5ebb6eba976969f7f9edd611",
    "replay_sha256": "9eb256ea7fd727c277a0b7c34f3aec67931a0a69283dce5694070ab65d3ad392",
    "inventory": {
      "tests/acceptance/p04_replay/p04_helpers.py": "972976fb073c6ca6c790aa7906af73516df7a654ff14ccd2f37235dbd8b8799d",
      "tests/acceptance/p04_replay/test_checkout.py": "05517f1fb90ffdbc5ecb355399557dcb293e08b41f304e498fc6d82acc814e8d",
      "tests/fixtures/p04_replay/checkout.json": "85e2464e2791989a2237affee09328466aed65a368dbbad57a94c02a680cc3df"
    },
    "runs": [
      [
        "ignore-branch",
        1
      ],
      [
        "reference",
        0
      ]
    ],
    "lock_exit": 0,
    "altered_fixture_exit": 1
  },
  {
    "provider": "dvtm",
    "seed": 29,
    "single": "EXP-001-trial",
    "paired": "EXP-002-trial",
    "changed_proposal_fields": [
      "trial"
    ],
    "manifest_sha256": "bf43b6df0271fb1062fd6ba7af19ce1a18aea10d8a65a4ee354715c7e2b30c30",
    "replay_sha256": "4ec489345912fad128ca8cd45c96760a0dfb0e9f4e736a986267de1733fe6d4e",
    "inventory": {
      "tests/acceptance/p04_replay/p04_helpers.py": "972976fb073c6ca6c790aa7906af73516df7a654ff14ccd2f37235dbd8b8799d",
      "tests/acceptance/p04_replay/test_checkout.py": "05517f1fb90ffdbc5ecb355399557dcb293e08b41f304e498fc6d82acc814e8d",
      "tests/fixtures/p04_replay/checkout.json": "c79b4ee317880311127e28a83f452c5c5cb4a5482911148432da5797577fa45e"
    },
    "runs": [
      [
        "ignore-branch",
        1
      ],
      [
        "reference",
        0
      ]
    ],
    "lock_exit": 0,
    "altered_fixture_exit": 1
  },
  {
    "provider": "dvtp",
    "seed": 17,
    "single": "EXP-001-trial",
    "paired": "EXP-001-trial",
    "changed_proposal_fields": [],
    "manifest_sha256": "d941d4cd13caa4bc2a175ad5070c9ca718822c8d5ebb6eba976969f7f9edd611",
    "replay_sha256": "9eb256ea7fd727c277a0b7c34f3aec67931a0a69283dce5694070ab65d3ad392",
    "inventory": {
      "tests/acceptance/p04_replay/p04_helpers.py": "972976fb073c6ca6c790aa7906af73516df7a654ff14ccd2f37235dbd8b8799d",
      "tests/acceptance/p04_replay/test_checkout.py": "05517f1fb90ffdbc5ecb355399557dcb293e08b41f304e498fc6d82acc814e8d",
      "tests/fixtures/p04_replay/checkout.json": "85e2464e2791989a2237affee09328466aed65a368dbbad57a94c02a680cc3df"
    },
    "runs": [
      [
        "ignore-branch",
        1
      ],
      [
        "reference",
        0
      ]
    ],
    "lock_exit": 0,
    "altered_fixture_exit": 1
  },
  {
    "provider": "dvtp",
    "seed": 29,
    "single": "EXP-001-trial",
    "paired": "EXP-002-trial",
    "changed_proposal_fields": [
      "trial"
    ],
    "manifest_sha256": "bf43b6df0271fb1062fd6ba7af19ce1a18aea10d8a65a4ee354715c7e2b30c30",
    "replay_sha256": "4ec489345912fad128ca8cd45c96760a0dfb0e9f4e736a986267de1733fe6d4e",
    "inventory": {
      "tests/acceptance/p04_replay/p04_helpers.py": "972976fb073c6ca6c790aa7906af73516df7a654ff14ccd2f37235dbd8b8799d",
      "tests/acceptance/p04_replay/test_checkout.py": "05517f1fb90ffdbc5ecb355399557dcb293e08b41f304e498fc6d82acc814e8d",
      "tests/fixtures/p04_replay/checkout.json": "c79b4ee317880311127e28a83f452c5c5cb4a5482911148432da5797577fa45e"
    },
    "runs": [
      [
        "ignore-branch",
        1
      ],
      [
        "reference",
        0
      ]
    ],
    "lock_exit": 0,
    "altered_fixture_exit": 1
  }
]
```
