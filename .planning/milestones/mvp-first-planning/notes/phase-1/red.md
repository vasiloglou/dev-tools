# Phase 1 failure controls · December 14, 2026

The tests use the approved two-file sample in disposable projects. The product in the linked checkout and on beast-3 was unchanged from f1b498de. The latter used a private copy of 7255ce19 with only the two test files overlaid, Python 3.11.18, pinned GND, and eight pytest workers for the tools selection. The test file hashes were identical in both locations at this check.

    b78fc40774ee03602902a61f4e0ac326f7cbabeb86ca3aac605b1bb323bbb73b  tests/test_tools.py
    e977b1a4ad4788b50c0506f3ef109f7f2fd13549780a1457a7eae73b752171d9  tests/test_plugin_parity.py

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k mvp_first
    84 failed, 16 passed in 57.51s
    exit 1

Each row below includes dvtm and dvtp with both Codex and Claude Code as harness arguments. Neither live client was needed to run the fixtures.

| Input | Failed assertions | What the original tool did |
|---|---:|---|
| Invalid or absent declaration | 32 | Returned plan approval. |
| Wrong LIST key or command | 8 | Accepted the selection. |
| Scanner prints only a.txt | 4 | Allowed an approval that omitted the listing dependency. |
| Direct filter or second core phase with no proof | 8 | Reported the unit ready. |
| Amended command with a prior proof | 4 | Accepted the old proof for the changed requirement. |
| New, edited or stripped plan, changed ruling, wrong ancestry or changed pin | 24 | Accepted the request. |
| Historical receipt and a pin added to PROJECT.md | 4 | Rejected the old project digest. |

All 16 controls for valid paths, the incremental example and transitive replay succeeded. An earlier draft of the resume fixture had used the resume checkpoint in its review base. The corrected control uses the original activation. The fresh omission case includes a valid close declaration so a missing close selection cannot explain a refusal.

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_plugin_parity.py -k mvp_first
    E       assert (0 == 1)
    1 failed, 83 deselected in 1.06s
    exit 1

The mutation suppresses dependency refusals in one installed copy after package comparison. Both restored copies returned the expected header observations. The mutated probe returned the same observations and exited 0. A test of the dependency check is required in the installed probe.
