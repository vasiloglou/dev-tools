# What changed in the component reader

All runs below used Python 3.11 on beast-3. Product baseline 34e4d29a,
phase start b3d9e288 and approved spec cece7182 share the same reader.

## First result

With the Python block from [#238](https://github.com/vasiloglou/dev-tools/issues/238)
stored as ../repro.py (digest in plan section 3), run
`python3 ../repro.py skills/components/scripts/components_index.py`.
The script catches the refusal, so the output determines success. Both
commands exited 0. Before the change the output was

```text
False ['src/demo/__init__.py']
True unsafe_path .planning
```

After rebuilding the reader the output was

```text
False ['src/demo/__init__.py']
True ['src/demo/__init__.py']
```

The result appeared in the first focused comparison after implementation.
No separate implementation clock or driver token counts were collected.

## Paired checks

Use `uv run --no-project --python 3.11 --with pytest python -m pytest -q`
with each selection below. The fixture commits real and alias paths in
temporary repositories. No historical evidence directory changed.

| Selection | Exit | Observation |
|---|---|---|
| tests/test_tools.py -k workflow_directory_alias on the baseline | 0 | 44 cases |
| tests/test_commit_checks.py -k 'scope_pin or scope_refresh or scope_approval' on the baseline | 0 | 51 cases |
| tests/test_tools.py -k approved_planning_archive --tb=short before changing the reader | 1 | Both plugins returned unsafe_path at .planning when the added link should have invalidated the old proof. Nine guards held. |
| Same selection with regenerated plugins | 0 | 11 cases. Each installed reader verified host/__init__.py and host/greet.py, returned host.greeting for welcome visitor and no match for rotate bitmap. |
| Same selection with explicit scope-refresh coverage | 0 | 12 cases. The new nested archive still required approval after refresh. |
| tests/test_tools.py -k 'workflow_directory_alias or workflow_index_verification' --tb=short | 0 | 51 cases including the vendor and scope controls |
| tests/test_commit_checks.py -k 'scope_pin or scope_refresh or scope_approval' --tb=short | 0 | 51 cases |

The first test edit used truncated text and exited 2 at collection. Restoring
the original test file from Git and inserting only the additions removed
that editing error. The initial phase-layout guard then reached route_conflict
before the reader. Selecting its actual workflow made the guard test the
intended refusal. Neither attempt supplies the regression evidence above.

Both plugins rejected an unstaged retarget as unsafe_path. After staging,
both returned stale_proof and left the prior proof intact. Verification
replaced it. Removing the approval, changing a pinned member or the ruling,
or adding an unrelated source refused verification. The negative matrix
retains refusal for the whole milestone, a file, phases layout, alternate
or additional aliases, paths-only pins and all three source overlaps.

## Delivery and reachability

The patch bump rebuilt both plugins at 0.2.105. The first offline parity
run exited 1 because the source guide hash differs from its generated
form. The builder rewrites settings locations and command paths. After
pinning the matching installed guides and refreshing the runner and CI
hashes, `bash devtools/ci_local.sh parity` exited 0.

```text
plugin parity: 8 solo, 12 dual, 207 paths, 61 executable pairs, 0 skipped, sha256=7ba7907bd1fb2d6eed61ccfa353c52744d50177d790538803a3bec6752dbc681
```

The export comparison and uncached strict index check exited 0. The
reachability gate initially exited 1 for the old refusal at line 3355.
Both comparisons identified the same removed arm. The replay under
`fe0db6800202c65232ed3084d14b9376f40c6c954732bfefaed505c88efcb60d`
in .devtools/reach-evidence.json runs the build check on each revision.
Both comparisons exited 0 with that disposition. Tests above judge the
reader's behavior separately.

## Independent review follow-up

The phase reviewer returned APPROVE for the original 24-file brief.
The later test, site and evidence changes have no independent opinion.
The expanded approved_planning_archive selection exited 0 for 24 cases
on beast-3. Both plugins now exercise the same ten refusals, the paired
search and retarget paths, and the nested scope-refresh case. Refusal
assertions name the exact link. The nested docs/.planning link was refused.
The other two focused selections each cover 51 different cases.
Phase-local and cumulative reachability exited 0 after the extension.

With a temporary .devtools/phase_tool.settings.json setting planning_dir
to plans, the issue's direct workflow_scope call still admitted the literal
root .planning link. Changing the link name to plans instead yielded
`True unsafe_path plans`. This is the literal-name limit in plan section 7.
The site now states it. No claim is made about selecting a renamed
planning directory in the workflow resolver.

## Refactoring review

None needed. workflow_scope already computes validated roots. Passing that
list into the sole exclusion reader keeps scope-refresh and workflow entry
on the same decision. The existing overlap helper covers both directions.
