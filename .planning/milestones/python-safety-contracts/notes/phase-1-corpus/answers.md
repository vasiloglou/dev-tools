# Expected answers

| Case | Node ID | Expected on the old source and on the repaired source |
|---|---|---|
| S1 | tests/test_sync.py::test_safety_contract_bad_receipt_cli[truncated] | Baseline traceback and exit 1 fail the exit assertion. Repair exits 2 with receipt path, invalid JSON diagnostic and original bytes. |
| S2 | tests/test_sync.py::test_safety_contract_bad_receipt_cli[utf8] | Baseline UnicodeDecodeError and exit 1 fail the exit assertion. Repair exits 2 with receipt path, invalid UTF-8 diagnostic and original bytes. |
| S3 | tests/test_sync.py::test_safety_contract_receipt_controls and tests/test_sync.py::test_a_receipt_from_before_shipped_lists_the_untaken_units_once | Legacy path, missing receipt and valid empty receipt all meet existing behaviour on both sources. |
| S4 | tests/test_sync.py::test_safety_contract_bad_receipt_consumers[apply], [survey], [compare] and the drift assertion in S3 | Old malformed cases raise JSONDecodeError. Repair exits 2 with the receipt diagnostic and no writes. Drift exits 1 on both. |
| R1 | tests/test_reach_gate.py::test_safety_contract_report_directory | Baseline leaves an extra file. Repair preserves the existing directory and its sentinel and leaves no extra file. Both exit 2. |
| R2 | tests/test_reach_gate.py::test_safety_contract_report_injected_failure[serialize] and [replace] | Each injection fires once and the old code leaves a file. Repair preserves the previous bytes and leaves no extra file. Both exit 2. |
| R3 | tests/test_reach_gate.py::test_safety_contract_report_success_and_delivery[source] | New and replaced reports remain JSON at mode 0600 in both sources. |
| R4 | tests/test_reach_gate.py::test_safety_contract_report_success_and_delivery[dvtm] and [dvtp] | Both installed layouts publish successfully. Failure exits 2 and only the intended directory and previous report remain after repair. |
