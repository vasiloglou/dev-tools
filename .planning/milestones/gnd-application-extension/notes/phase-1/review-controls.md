# Pre-repair controls

The new regression cases ran against the phase 1 implementation reviewed by Gemini at a1e3e671d0f8d93deba4455532933542d1a11d75. The following is the pytest failure summary from beast-3, before any repair. Full output stays outside Git. Only holders can verify its SHA-256 digest.

    51c3573554d3b5dcc73911ea44326fd0db7e1225b7c02ffbf126f9424c166eed  fixRed1

    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_existing_applications.py -q --tb=short --junitxml=<private>
    FAILED tests/test_gnd_existing_applications.py::test_extension_literal_utf8
    FAILED tests/test_gnd_existing_applications.py::test_extension_replacement - ...
    FAILED tests/test_gnd_existing_applications.py::test_extension_regression[arrays]
    FAILED tests/test_gnd_existing_applications.py::test_extension_manifest_conflict[sub/../roster.py]
    FAILED tests/test_gnd_existing_applications.py::test_extension_manifest_conflict[absolute]
    FAILED tests/test_gnd_existing_applications.py::test_extension_manifest_conflict[../notes.txt]
    FAILED tests/test_gnd_existing_applications.py::test_extension_manifest_conflict[ROSTER.py]
    FAILED tests/test_gnd_existing_applications.py::test_extension_manifest_conflict[sub\\..\\roster.py]
    FAILED tests/test_gnd_existing_applications.py::test_extension_manifest_conflict[artifacts//model.applicable.json]
    FAILED tests/test_gnd_existing_applications.py::test_extension_manifest_conflict[./SKILL.md]
    FAILED tests/test_gnd_existing_applications.py::test_extension_manifest_conflict[SKILL.md]
    FAILED tests/test_gnd_existing_applications.py::test_extension_manifest_conflict[alias.py]
    12 failed, 30 passed in 28.55s
    exit 1
