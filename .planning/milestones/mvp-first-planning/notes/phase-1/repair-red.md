# First review · reproduction on 3bf218ec

The product under 93d1d1bf is identical to 3bf218ec. On beast-3 the disposable checkout at 93d1d1bf received [only these tests](repair-red.patch). The patch is bound by SHA-256 df124d9cf07d742a62a30705b31b5d571aeb06367a499b1c3aa309f79be28bd8. Eight pytest workers used the private Python 3.11 environment.

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_first_pin_separator or mvp_first_pin_prose or mvp_first_marker_text or mvp_first_amendment_keeps_dependencies'
    10 failed, 4 passed in 11.88s
    exit 1

| ID | Observed behavior | Decision |
|---|---|---|
| F1 | All four installed combinations refused active status after appending a single necessary separator and the original pin to a project with no final newline. | Blocking. Allow the missing separator once while preserving all original bytes. Reject a blank line and other edits. |
| F2 | Both readers rejected prose in the marker controls. Each installed combination rejected an actual project with prose ahead of the pin. | Blocking. Use the same physical record to interpret, authenticate and remove a pin. Keep malformed and duplicate declarations in the refusal set. |
| F3 | All four amendments that dropped the dependency produced BAD_APPROVAL. The same amended core with the original edge was accepted. | Reject. The proposed intermediate receipt cannot enter the history validated by Milestone.state. Keep the control. |
| F4 | The review named its truncated input. The first brief's digest alone could not establish how much was visible. | Include the approved spec, amendment reader and earlier test diff at the front of the focused review. Keep the provider, transport and round budget unchanged. |
