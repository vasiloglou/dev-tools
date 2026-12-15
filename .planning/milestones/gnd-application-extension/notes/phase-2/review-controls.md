# Controls against the reviewed extension

The new tests ran on beast-3 against the reviewed caller and mode check at 024e4855. The missing and corrupt inputs returned 1 with a traceback. GND accepted duplicate entries and YAML. The original caller returned 2 and 1 respectively. Reordered JSON already worked. Copying the same caller with mode 0664 gave 33204 where the harness expected 33188, with identical file digests.

The original manifest lists architecture.contract.yaml as an extension. Both recorded change sets include the model, checkout.py, architecture.contract.yaml, two derived artifacts and the manifest. Checking that list against the wording in trials.md failed on “four generated files”. The corrected wording matched the manifest and both captures.

The full pytest failure output stays private. Its SHA-256 and summary follow.

    6d2e72ba271c3cd10e7c205c93237828b1242c5f52b9c5ca330f4477f692bc08  newFixRed1
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py -q --tb=short -k 'installed or evolution or checkout or policy or evidence or adoption_trial or model_change or delivery'
    FAILED tests/test_gnd_existing_applications.py::test_checkout_population[missing]
    FAILED tests/test_gnd_existing_applications.py::test_checkout_population[corrupt]
    FAILED tests/test_gnd_existing_applications.py::test_checkout_population[duplicate]
    FAILED tests/test_gnd_existing_applications.py::test_checkout_population[yaml]
    FAILED tests/test_gnd_existing_applications.py::test_model_change_caller_mode
    FAILED tests/test_gnd_existing_applications.py::test_installed_extension - As...
    6 failed, 3 passed, 42 deselected in 89.85s (0:01:29)
    exit 1
