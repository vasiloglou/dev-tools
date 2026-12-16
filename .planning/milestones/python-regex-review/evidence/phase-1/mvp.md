# Phase 1 first example

2026-12-16 · A1 · [Approved spec](../../notes/phase-1-spec.md) · checkpoint 3f904751

The separate Codex CLI implementation session authored the test after the released usage entry check exited 0. The CLI was read-only and could not reach beast-3. The supervising session applied the test patch after checking its paths and ran the command over SSH. The remote checkout used the checkpoint plus the new test, Python 3.11.18 and a project environment with GND pinned to a3d23770ee9cff395b18614345e26040d0ffb7bf.

## First focused run

The command on beast-3 exited 1 at 05:20:37 UTC, 116 seconds from session launch and about 90 seconds from measured entry.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_commit_checks.py::test_regex_review_staged_inventory -q
```

The inventory test exited 0. The installer exited 2, before either staged check. These are separate excerpts of the observed output.

```text
1 passed in 0.06s
```

```text
install.py: error: unrecognized arguments: --bind-regex-target refs/heads/main
```

```text
1 failed in 1.65s
```

## First working example

The supervisor applied the measured driver's three-script patch after `git apply --check` exited 0. The same focused command on beast-3 exited 0 at 05:23:19 UTC, 4 minutes 38 seconds from session launch.

```text
1 passed in 6.58s
```

The assertions require inventory exit 0, checker exit 1 with the new call and inventory path, then checker exit 0 after restoring only the selected entries in the index. The changes on disk remain in place. This is the delivered staged checker in a disposable linked worktree. Actual Git hook refusal, the wider call and history matrix, cumulative checks and shipping gates remain pending.

## Diagnostic replay

The same command with `-s` added emitted the following output. The two script digests match the worktree sources.

```text
.                                                                        [100%]
1 passed in 0.06s
python3.11 2dbdd6e2fd14df61c675551e8409243fbfbf3910d48cc5c1617a697c81ff6b9a
check.py e33bf0bbf4d7ac459284efeb7f85557650110c58113d7175fb62a0afcd9607b7
regex_review.py 900eb5d3edfb5d0567d7264d0941351e9de890e649bb739bb11b3030368026f5
checking staged tree
regex inventory changed: tests/test_patterns.py
src/parser.py:3:12 parse compile occurrence 1 of 1
regex review exited 1
skip: component index not installed
skip: project rule checker not installed
skip: phase branch checker not installed
.
1 passed in 24.96s
```

## Driver coverage

The initial session and retry lacked an open run. Neither edited implementation files. For the authorized one-run invocation the supervisor checked that only the two approved dvtm native commands were enabled and supplied them through CLI session settings. The owner allowed the one-run hook trust option. No global trust setting changed.

The supervisor matched the exact implementation prompt to the native CLI turn independently of the usage journal. The live CLI process and event stream confirmed a running turn even though a separate metadata reader described the externally running turn as interrupted. The released entry check exited 0 for that binding. The matching completed check exited 0 with 58 observations. These observations cover the CLI driver. The supervising session handled patch application and remote execution separately.

```sh
usage_capture.py arm --repo . --milestone python-regex-review --phase phase-1
usage_capture.py check --repo . --milestone python-regex-review --phase phase-1 --harness codex --session <private>
usage_capture.py check --repo . --milestone python-regex-review --phase phase-1 --harness codex --session <private> --completed <private>
```
