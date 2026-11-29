# Findings ledger: phase-1-r1

One row per finding the review returned, under the reviewer's own id. Fill every cell:

- Reproduced: yes or no. A finding is believed only once it is reproduced against the bytes.
- Class: blocking, hardening or completeness, assigned here, not by the reviewer
  (review-convergence.md).
- Disposition: fixed, deferred, rejected or open.
- Repaired at: for a fixed finding, the commit or tag that holds the repaired bytes. Those
  bytes are unreviewed until a later round reads them; `review_tool.py status` says which.
- Notes: the regression test for a fixed finding, the target for a deferred one, the reason
  for a rejected one.

If the review returned no findings, replace the table with the line: No findings.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | A name an import binds leaks across scopes; a rebound module name is still read as the module | yes | blocking | fixed | `dc057f7` | `tests/test_tools.py::test_a_name_an_import_binds_is_read_in_the_scope_that_binds_it`, red in `red.txt`. Every name is now looked up the way Python finds it, scope by scope; the module-wide table of imports is gone. |
| F2 | Writes the binding table misses: `global` in another function, a `case` capture, an annotation alone | yes | blocking | fixed | `dc057f7` | `tests/test_tools.py::test_a_name_another_scope_can_rebind_is_not_followed`. A name any function declares `global` or `nonlocal` is never followed; `case` captures and a bare annotation are bindings. |
| F3 | Readable paths come out unread: a comprehension target, a method beside a class name, a default argument | yes | completeness | deferred |  | Unread, never a wrong edge. The method case is repaired with F1 (asserted in its test). The comprehension target and the default argument stay unread: target, the question sweep at the close of held-by-checks. |
| F4 | `executable=` and `shell=True` change what the list runs, and the edge is still drawn | yes | blocking | fixed | `dc057f7` | `tests/test_tools.py::test_a_keyword_that_changes_what_a_command_runs_makes_it_unread`. Such a call is an unread row. Boundary, stated in build.md: options passed with `**` are not seen. |
| F5 | A wrapper that changes its command in place is still read; of two commands a wrapper runs, one is read | yes | blocking | fixed | `dc057f7` | `tests/test_tools.py::test_a_wrapper_is_one_that_leaves_the_command_alone_and_each_of_its_commands_is_read`. Boundary, stated in build.md: a command changed by a function it is handed to. |
| F6 | A parent taken after `..` resolves to the wrong file; `with_name("sub/b.py")` is accepted | yes | blocking | fixed | `dc057f7` | `tests/test_tools.py::test_a_parent_taken_after_two_dots_and_a_name_with_a_slash_are_not_guessed`. Both are unread. |
| F7 | RecursionError on a long chain of names; OverflowError on a huge `parents[n]` | yes | blocking | fixed | `dc057f7` | `tests/test_tools.py::test_source_of_any_depth_and_a_parent_of_any_number_are_read_without_a_traceback`. At most 40 names are followed; the tree is walked with a stack; a parent above the checkout is counted, not built. |
| F8 | A line someone wrote under `runs` or `run_by` in an existing catalog is removed by `write` | yes | hardening | fixed | `dc057f7` | Reproduced with `rewrite` on an entry holding both lines. It is finding I12 of the spec. Ruled by the owner on 2026-11-29 ("Yes, announce it"): `write` stays as it is and the change is announced. The field table of `skills/components/SKILL.md` now says the two keys were free until 0.1.10 and that a line written under either is replaced. The release's notes are made from commit subjects, so the commit of this phase is to name it. No regression test: the behaviour is the ruled one. |
| F9 | `changed --strict` exits 0 when an entry newly states (`also_runs`) a load of a retired component | yes | blocking | fixed | `dc057f7` | `tests/test_tools.py::test_a_load_an_entry_newly_states_of_a_retired_component_warns`. |
| F10 | A file at the base is decoded as UTF-8 whatever it declares, so a load can be lost there | yes | hardening | fixed | `dc057f7` | `tests/test_tools.py::test_a_file_at_another_commit_is_read_in_the_encoding_it_declares`. The decoding was there before this phase (imports had it too); `source_text` now reads the declared encoding. |
| F11 | `show` says "(no component)" for a script outside the package that a component holds | yes | hardening | fixed | `dc057f7` | `tests/test_tools.py::test_show_names_the_component_of_a_script_outside_the_package`. |
| F12 | A test file an entry holds gets a run edge, against D7 | yes | completeness | rejected |  | The behaviour is as described, and it is the one intended. D7 leaves out the three places that read test files no entry holds (`outside_importers`, the line of `show`, the group of `review`). A file an entry names is a module of the index, and its imports were edges before this phase. build.md now says "test files no entry holds". |
| F13 | The loads of a pair are sorted by target before line; 6.5 says source path and line | yes | hardening | fixed | `dc057f7` | `tests/test_tools.py::test_the_loads_of_a_pair_are_in_the_order_of_their_lines`. |
| F14 | Each lookup rebuilt a list of bindings (quadratic); a cold check cost 2.35 times the released one | yes | hardening | fixed | `dc057f7` | `tests/test_tools.py::test_many_bindings_of_one_name_cost_no_more_than_their_number` (37.6 times the time for 8 times the source before; under 24 asked). The reader now walks each file once and looks each name up once. Measured here, 8 cold checks each, medians: released 0.282 s, this 0.416 s (1.48 times); the reader alone 0.096 s over 12 files, where the first repair took 0.482 s. |
| F15 | T12a ran the old `--check` over files the new script wrote, and the old script keeps lines it does not know | yes | hardening | fixed | `dc057f7` | `tests/test_tools.py::test_a_project_with_no_load_gets_the_files_the_last_release_wrote` now has both scripts write from the catalog as a person wrote it and compares the files byte for byte. A writer changed to add `- runs: (none)` fails it (run on 2026-11-29, then restored). |
| F16 | The own-index test kept only the path of each unread row | yes | hardening | fixed | `dc057f7` | `tests/test_own_index.py::test_the_index_shows_which_script_runs_which` holds the component, the kind and that each row is a line of its own holding such a call. |
| F17 | build.md: "any other option runs no file" is false (`-Wd`); the SKILL words the warning as an import alone; rules.md and the site page do not point to build.md | yes | hardening | fixed | `dc057f7` | `tests/test_tools.py::test_an_option_of_the_interpreter_is_read_for_what_it_does`: `-Wx` and `-Xx` are skipped, an unknown option makes the row unread. The three texts are corrected and the two pointers added. The old heading in the site capture stays, with its caption (I13, the owner's). |

## Triage

Seventeen findings, all reproduced before any was repaired: twelve by a test seen to fail against the bytes
the round read (`red.txt`, the script at SHA-256 `673288eb…4c7cd`), F3, F8 and F12 by a probe, F15 by a
changed writer, F16 by reading the assertion. Seven blocking (a wrong edge, a traceback, or a check that
exits 0 when it should not), eight hardening, two completeness. One is rejected (F12), one deferred (F3); F8 was
ruled by the owner and is announced, with `write` unchanged.

The repairs replaced the name lookup of the reader, so the bytes of `components_index.py` as they stand are
unreviewed. One reviewer is one reviewer.
