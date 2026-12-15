# Reproduction on the reviewed adoption

The first run on beast-3 used the reviewed implementation at 15e40ff9 with new tests. It exposed coercion of non-integer codes, inconsistent verdicts, missing or damaged proof, classification based on a single tree and missing target checks. Both already-connected models and a benign file addition should route to extension. An adapter without its model and a linked adapter should stop without any writer call.

Decision ownership was already observable. Removing just requires_unreserved changed the reserved case to renewal. A missing model or changed request made renewal unavailable. The real failed transition includes a hypothetical renewed fact even on denial. All three denied calls returned 1 with a reason and no published renewal. Rejecting a checker solely because it computes that hypothetical fact would reject genuine denials.

The full failure output stays private. Its SHA-256 and the failure summary follow.

    c9f5d5d68258ec59107d30cbfa3adb47f9445f17ec335ba7537a8c0f78db6156  newFixRed1
    uv run --no-project --python 3.11 --with pytest python -m pytest tests/test_gnd_application_adoption.py -q --tb=short -k 'installed or evolution or checkout or policy or evidence or adoption_trial or model_change or delivery'
    FAILED tests/test_gnd_application_adoption.py::test_policy_report[bool-current-free]
    FAILED tests/test_gnd_application_adoption.py::test_policy_report[bool-current-reserved]
    FAILED tests/test_gnd_application_adoption.py::test_policy_report[float-current-free]
    FAILED tests/test_gnd_application_adoption.py::test_policy_report[float-current-reserved]
    FAILED tests/test_gnd_application_adoption.py::test_policy_report[nonfail-current-free]
    FAILED tests/test_gnd_application_adoption.py::test_policy_report[nonfail-current-reserved]
    FAILED tests/test_gnd_application_adoption.py::test_policy_report[mapping-current-free]
    FAILED tests/test_gnd_application_adoption.py::test_policy_evidence[missing]
    FAILED tests/test_gnd_application_adoption.py::test_policy_evidence[order] - ...
    FAILED tests/test_gnd_application_adoption.py::test_policy_evidence[mode] - a...
    FAILED tests/test_gnd_application_adoption.py::test_policy_evidence[result]
    FAILED tests/test_gnd_application_adoption.py::test_policy_evidence[effects]
    FAILED tests/test_gnd_application_adoption.py::test_policy_evidence[identity]
    FAILED tests/test_gnd_application_adoption.py::test_policy_repeat[equivalent]
    FAILED tests/test_gnd_application_adoption.py::test_policy_repeat[installed]
    FAILED tests/test_gnd_application_adoption.py::test_policy_repeat[extended]
    FAILED tests/test_gnd_application_adoption.py::test_policy_repeat[adapter-only]
    FAILED tests/test_gnd_application_adoption.py::test_policy_repeat[link] - Ass...
    18 failed, 15 passed, 72 deselected in 112.49s (0:01:52)
    exit 1
