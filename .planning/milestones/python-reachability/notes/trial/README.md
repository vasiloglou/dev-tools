# Phase 1 fixture

This is the proposed input for the phase 1 owner gate. Inspect both trees as ordinary Python source. The trial asks which functions a selected entry may reach, which unresolved calls apply to it, and which source expressions support a particular dependency.

| Input | Source directory within checkout | Package | Entry profiles in order |
|---|---|---|---|
| chain/ | . | sample | front.entry, front.alternate, steps.cycle_left, front.receiver_root |
| relocated/ | src/ | parcel | api.start, api.dispatch, work.turn, api.inspect_receiver |

Use a clean temporary copy of each input tree. Fully qualify each profile with the package name. The analyzer receives only that source directory, the selected root, and the unchanged GND model. The comparator alone reads the separate answer key in expected.json. Its rename map normalizes the second tree for comparison. Compare function definitions and gaps as sets and witness sites in path order. Initializers are outside the scored function projection. Each site in the key uniquely selects an AST call on that module and line. Also verify the rendered span against the expression in the corresponding snapshot.

The source manifest is a UTF-8 JSON object mapping checkout-relative POSIX paths of all Python source files, including empty package initializers, to lowercase SHA-256 digests of their raw bytes. Serialize non-ASCII path characters directly as UTF-8 (ensure_ascii=False). Sort keys, use compact separators, and omit a trailing newline from the serialized manifest. Its SHA-256 identifies the source snapshot.

After approval, the trial will use Python 3.11+ with GND at 391db8dea8f0fd488d1e07fce7fae34d3579bb52. The proposed normal command from this directory is `python run.py --case chain`, followed by `python run.py --case relocated`. The runner and its comparator are phase implementation deliverables.

For the broken-bridge control, replace only the call expression returned by the bridge with the literal 7 in a disposable copy; keep the leaf definition. Run this once per layout. The original positive witness must then fail comparison. For the site-coverage control, drop the recorded disposition of the root-local attribute call after extraction while retaining the independent AST inventory. For bounded and unknown inferred outputs, use the live pinned GND API. The protected and future-status controls exercise the status consumer directly.
