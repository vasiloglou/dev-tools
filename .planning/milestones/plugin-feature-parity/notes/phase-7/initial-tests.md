# Phase 7 pre-change controls

A disposable Git clone at ee019375 without a remote received only the proposed test files. The following selection exited 1 before accepting the implementation.

```sh
uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_review_tool.py tests/test_usage_capture.py tests/test_python_safety_workflow.py tests/test_plugins.py tests/test_tools.py tests/test_toolchain.py -k 'verified_native or test_paired_catalog or test_shipped_entry_inventory_smoke' --tb=short
```

The pre-change tools lacked the stronger evidence and close contract in both deliveries. A new native phase could still start under an older approval alone. The red cases cover review, observation, trusted runner, package inventory, guidance, native completion and the selected roadmap gate. The hashes identify the intermediate tests in this local observation.

```text
17 failed, 3 passed, 949 deselected in 10.51s
0043f6069efc14b8852c2c348c72352ba0281d98feb5d2ba8aa946c6f711eb00  tests/test_review_tool.py
02b89fbf5da32ebe62a2a0b0b084baf30e27e962e7804f0769a1ff1c787151c6  tests/test_usage_capture.py
676bb6a0eedaffe88f37297d7bf3c452c0e7d105d87187faed6cf67c894e572e  tests/test_python_safety_workflow.py
1026d1c7b85c55311573fb40dcda1df39a1a9798e07bc9a37cf52500baa06552  tests/test_plugins.py
835c479f116e828f5eb4c336bc578817f5d86037ae2f5d731ba2a35f4c296830  tests/test_tools.py
3eefd704a2168b53f44325f41362eed814aabf05bcf550e9defaea9f8590274b  tests/test_toolchain.py
```
