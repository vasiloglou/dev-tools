# Findings ledger for phase-1-r1

Claude Code read c90673af. All four findings were reproduced on beast-3 with the new expectations against the pre-repair code. R1 covers that commit only.

| Id | Finding | Reproduced | Class | Disposition | Repaired at | Notes |
|---|---|---|---|---|---|---|
| F1 | Unrelated historical drafts suppressed valid proofs | yes | blocking | fixed | ef1f3e273e32bd9573a9d70b1eb9a9249b14d083 | test_selected_phase_review_round adds and removes an invalid unrelated draft. test_selected_phase_review_history retains the reopen control. |
| F2 | List entries and prose headings misread as declarations | yes | blocking | fixed | ef1f3e273e32bd9573a9d70b1eb9a9249b14d083 | test_selected_phase_review_round varies the frontmatter sequence and an unnumbered notes heading. test_selected_phase_graph_headers keeps the malformed controls. |
| F3 | A sibling file made the plan directory ambiguous | yes | blocking | fixed | ef1f3e273e32bd9573a9d70b1eb9a9249b14d083 | test_selected_phase_review_round adds a same-prefix regular file beside the approved phase directory. |
| F4 | An extra model input denial was presented as missing proof | yes | hardening | fixed | ef1f3e273e32bd9573a9d70b1eb9a9249b14d083 | test_selected_phase_model varies the inputs_ready rule in both installations with a verified predecessor and requires inspect-model. |

The first command exited 1 against c90673af with six failures and three successful controls. After repair the second command exited 0 with 29 cases and the third exited 0 with 32 cases. The controls retain a proof hold after a reopened phase, a duplicate status or an ambiguous canonical ID.

~~~sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py::test_selected_phase_review_round tests/test_process_roadmap.py::test_selected_phase_model --tb=short
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py -k 'selected_phase_review_round or selected_phase_model or selected_phase_graph_headers or selected_phase_review_history or selected_phase_review_compat' --tb=short
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_process_roadmap.py -k 'selected_phase_preview or selected_phase_graph and not headers or selected_phase_readiness or selected_phase_effects'
~~~
