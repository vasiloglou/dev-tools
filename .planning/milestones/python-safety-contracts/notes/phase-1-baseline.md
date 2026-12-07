# Phase 1 baseline observations

Source revision 0dd174e50b1c579e3f7db61429f16511613d39e7. Python 3.13.15.

## tests/test_sync.py::test_safety_contract_bad_receipt_cli[truncated]

`uv run --offline --no-project --python 3.13 --with pytest python -m pytest -q tests/test_sync.py::test_safety_contract_bad_receipt_cli[truncated]` exited 1.

```
F                                                                        [100%]
=================================== FAILURES ===================================
_______________ test_safety_contract_bad_receipt_cli[truncated] ________________

project = PosixPath('/private/var/folders/x5/8wcrvbf56bd7d2y479w8_rkw0000gn/T/pytest-of-nikolaosvasiloglou/pytest-10876/test_safety_contract_bad_recei0/project')
data = b'{"files":', diagnostic = 'invalid JSON'

    @pytest.mark.parametrize(
        ("data", "diagnostic"),
        [(b'{"files":', "invalid JSON"), (b"\xff", "invalid UTF-8")],
        ids=["truncated", "utf8"],
    )
    def test_safety_contract_bad_receipt_cli(project, data, diagnostic):
        receipt = project / sync.RECEIPT
        receipt.write_bytes(data)
        result = subprocess.run(
            [sys.executable, sync.__file__, "check", "--project", str(project), "--receipt-only"],
            capture_output=True, text=True, timeout=10,
        )
>       assert result.returncode == 2, result.stderr
E       AssertionError: Traceback (most recent call last):
E           File "/Users/nikolaosvasiloglou/.codex/worktrees/python-safety-contracts/dev-tools/devtools/sync.py", line 1548, in <module>
E             sys.exit(main())
E                      ~~~~^^
E           File "/Users/nikolaosvasiloglou/.codex/worktrees/python-safety-contracts/dev-tools/devtools/sync.py", line 1538, in main
E             return args.run(args)
E                    ~~~~~~~~^^^^^^
E           File "/Users/nikolaosvasiloglou/.codex/worktrees/python-safety-contracts/dev-tools/devtools/sync.py", line 570, in cmd_check
E             receipt = read_json(project / RECEIPT)
E           File "/Users/nikolaosvasiloglou/.codex/worktrees/python-safety-contracts/dev-tools/devtools/sync.py", line 206, in read_json
E             return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
E                    ~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E           File "/Users/nikolaosvasiloglou/.local/share/uv/python/cpython-3.13.15-macos-aarch64-none/lib/python3.13/json/__init__.py", line 352, in loads
E             return _default_decoder.decode(s)
E                    ~~~~~~~~~~~~~~~~~~~~~~~^^^
E           File "/Users/nikolaosvasiloglou/.local/share/uv/python/cpython-3.13.15-macos-aarch64-none/lib/python3.13/json/decoder.py", line 345, in decode
E             obj, end = self.raw_decode(s, idx=_w(s, 0).end())
E                        ~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^
E           File "/Users/nikolaosvasiloglou/.local/share/uv/python/cpython-3.13.15-macos-aarch64-none/lib/python3.13/json/decoder.py", line 363, in raw_decode
E             raise JSONDecodeError("Expecting value", s, err.value) from None
E         json.decoder.JSONDecodeError: Expecting value: line 1 column 10 (char 9)
E         
E       assert 1 == 2
E        +  where 1 = CompletedProcess(args=['/Users/nikolaosvasiloglou/.cache/uv/builds-v0/.tmpDoAVHo/bin/python', '/Users/nikolaosvasilogl...Expecting value", s, err.value) from None\njson.decoder.JSONDecodeError: Expecting value: line 1 column 10 (char 9)\n').returncode

tests/test_sync.py:1763: AssertionError
=========================== short test summary info ============================
FAILED tests/test_sync.py::test_safety_contract_bad_receipt_cli[truncated] - ...
1 failed in 0.97s
WARN `--no-project` was provided, but no project was found
```

## tests/test_sync.py::test_safety_contract_bad_receipt_cli[utf8]

`uv run --offline --no-project --python 3.13 --with pytest python -m pytest -q tests/test_sync.py::test_safety_contract_bad_receipt_cli[utf8]` exited 1.

```
F                                                                        [100%]
=================================== FAILURES ===================================
__________________ test_safety_contract_bad_receipt_cli[utf8] __________________

project = PosixPath('/private/var/folders/x5/8wcrvbf56bd7d2y479w8_rkw0000gn/T/pytest-of-nikolaosvasiloglou/pytest-10877/test_safety_contract_bad_recei0/project')
data = b'\xff', diagnostic = 'invalid UTF-8'

    @pytest.mark.parametrize(
        ("data", "diagnostic"),
        [(b'{"files":', "invalid JSON"), (b"\xff", "invalid UTF-8")],
        ids=["truncated", "utf8"],
    )
    def test_safety_contract_bad_receipt_cli(project, data, diagnostic):
        receipt = project / sync.RECEIPT
        receipt.write_bytes(data)
        result = subprocess.run(
            [sys.executable, sync.__file__, "check", "--project", str(project), "--receipt-only"],
            capture_output=True, text=True, timeout=10,
        )
>       assert result.returncode == 2, result.stderr
E       AssertionError: Traceback (most recent call last):
E           File "/Users/nikolaosvasiloglou/.codex/worktrees/python-safety-contracts/dev-tools/devtools/sync.py", line 1548, in <module>
E             sys.exit(main())
E                      ~~~~^^
E           File "/Users/nikolaosvasiloglou/.codex/worktrees/python-safety-contracts/dev-tools/devtools/sync.py", line 1538, in main
E             return args.run(args)
E                    ~~~~~~~~^^^^^^
E           File "/Users/nikolaosvasiloglou/.codex/worktrees/python-safety-contracts/dev-tools/devtools/sync.py", line 570, in cmd_check
E             receipt = read_json(project / RECEIPT)
E           File "/Users/nikolaosvasiloglou/.codex/worktrees/python-safety-contracts/dev-tools/devtools/sync.py", line 206, in read_json
E             return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
E                               ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
E           File "/Users/nikolaosvasiloglou/.local/share/uv/python/cpython-3.13.15-macos-aarch64-none/lib/python3.13/pathlib/_local.py", line 546, in read_text
E             return PathBase.read_text(self, encoding, errors, newline)
E                    ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
E           File "/Users/nikolaosvasiloglou/.local/share/uv/python/cpython-3.13.15-macos-aarch64-none/lib/python3.13/pathlib/_abc.py", line 633, in read_text
E             return f.read()
E                    ~~~~~~^^
E           File "<frozen codecs>", line 325, in decode
E         UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte
E         
E       assert 1 == 2
E        +  where 1 = CompletedProcess(args=['/Users/nikolaosvasiloglou/.cache/uv/builds-v0/.tmpCae53r/bin/python', '/Users/nikolaosvasilogl... line 325, in decode\nUnicodeDecodeError: \'utf-8\' codec can\'t decode byte 0xff in position 0: invalid start byte\n').returncode

tests/test_sync.py:1763: AssertionError
=========================== short test summary info ============================
FAILED tests/test_sync.py::test_safety_contract_bad_receipt_cli[utf8] - Asser...
1 failed in 0.19s
WARN `--no-project` was provided, but no project was found
```

## tests/test_reach_gate.py::test_safety_contract_report_directory

`uv run --offline --no-project --python 3.13 --with pytest python -m pytest -q tests/test_reach_gate.py::test_safety_contract_report_directory` exited 1.

```
F                                                                        [100%]
=================================== FAILURES ===================================
____________________ test_safety_contract_report_directory _____________________

safety_report_repo = PosixPath('/private/var/folders/x5/8wcrvbf56bd7d2y479w8_rkw0000gn/T/pytest-of-nikolaosvasiloglou/pytest-10878/test_safety_contract_report_di0')

    def test_safety_contract_report_directory(safety_report_repo):
        parent = safety_report_repo / "reports"
        destination = parent / "report.json"
        destination.mkdir(parents=True)
        sentinel = destination / "keep"
        sentinel.write_bytes(b"original")
        result = gate(safety_report_repo, "pr", "--target", "HEAD", "--output", destination)
        assert result.returncode == 2, result.stderr
        assert "reach gate refused" in result.stderr
        assert sentinel.read_bytes() == b"original"
>       assert list(parent.iterdir()) == [destination]
E       AssertionError: assert [PosixPath('/...tmp9ilu0ntl')] == [PosixPath('/...report.json')]
E         
E         Left contains one more item: PosixPath('/private/var/folders/x5/8wcrvbf56bd7d2y479w8_rkw0000gn/T/pytest-of-nikolaosvasiloglou/pytest-10878/test_safety_contract_report_di0/reports/tmp9ilu0ntl')
E         Use -v to get more diff

tests/test_reach_gate.py:253: AssertionError
=========================== short test summary info ============================
FAILED tests/test_reach_gate.py::test_safety_contract_report_directory - Asse...
1 failed in 0.22s
WARN `--no-project` was provided, but no project was found
```

## tests/test_reach_gate.py::test_safety_contract_report_injected_failure[serialize]

`uv run --offline --no-project --python 3.13 --with pytest python -m pytest -q tests/test_reach_gate.py::test_safety_contract_report_injected_failure[serialize]` exited 1.

```
F                                                                        [100%]
=================================== FAILURES ===================================
___________ test_safety_contract_report_injected_failure[serialize] ____________

tmp_path = PosixPath('/private/var/folders/x5/8wcrvbf56bd7d2y479w8_rkw0000gn/T/pytest-of-nikolaosvasiloglou/pytest-10879/test_safety_contract_report_in0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x108964b00>
stage = 'serialize'
capsys = <_pytest.capture.CaptureFixture object at 0x108994590>

    @pytest.mark.parametrize("stage", ["serialize", "replace"])
    def test_safety_contract_report_injected_failure(tmp_path, monkeypatch, stage, capsys):
        import importlib.util
    
        monkeypatch.syspath_prepend(str(SCRIPTS))
        spec = importlib.util.spec_from_file_location("isolated_reach_gate", SCRIPTS / "reach_gate.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        destination = tmp_path / "report.json"
        destination.write_bytes(b"previous")
        monkeypatch.setattr(module, "run", lambda *args: {"ok": True})
        monkeypatch.setattr(sys, "argv", ["reach_gate", "pr", "--target", "HEAD", "--output", str(destination)])
        reached = []
    
        def fail(*args, **kwargs):
            reached.append(stage)
            raise OSError("injected report failure")
    
        if stage == "serialize":
            monkeypatch.setattr(module.json, "dump", fail)
        else:
            monkeypatch.setattr(module.os, "replace", fail)
        assert module.main() == 2
        assert reached == [stage]
        assert "injected report failure" in capsys.readouterr().err
        assert destination.read_bytes() == b"previous"
>       assert list(tmp_path.iterdir()) == [destination]
E       AssertionError: assert [PosixPath('/...tmpqr8ofr_6')] == [PosixPath('/...report.json')]
E         
E         Left contains one more item: PosixPath('/private/var/folders/x5/8wcrvbf56bd7d2y479w8_rkw0000gn/T/pytest-of-nikolaosvasiloglou/pytest-10879/test_safety_contract_report_in0/tmpqr8ofr_6')
E         Use -v to get more diff

tests/test_reach_gate.py:282: AssertionError
=========================== short test summary info ============================
FAILED tests/test_reach_gate.py::test_safety_contract_report_injected_failure[serialize]
1 failed in 0.06s
WARN `--no-project` was provided, but no project was found
```

## tests/test_reach_gate.py::test_safety_contract_report_injected_failure[replace]

`uv run --offline --no-project --python 3.13 --with pytest python -m pytest -q tests/test_reach_gate.py::test_safety_contract_report_injected_failure[replace]` exited 1.

```
F                                                                        [100%]
=================================== FAILURES ===================================
____________ test_safety_contract_report_injected_failure[replace] _____________

tmp_path = PosixPath('/private/var/folders/x5/8wcrvbf56bd7d2y479w8_rkw0000gn/T/pytest-of-nikolaosvasiloglou/pytest-10880/test_safety_contract_report_in0')
monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x1086e8b00>
stage = 'replace'
capsys = <_pytest.capture.CaptureFixture object at 0x108718590>

    @pytest.mark.parametrize("stage", ["serialize", "replace"])
    def test_safety_contract_report_injected_failure(tmp_path, monkeypatch, stage, capsys):
        import importlib.util
    
        monkeypatch.syspath_prepend(str(SCRIPTS))
        spec = importlib.util.spec_from_file_location("isolated_reach_gate", SCRIPTS / "reach_gate.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        destination = tmp_path / "report.json"
        destination.write_bytes(b"previous")
        monkeypatch.setattr(module, "run", lambda *args: {"ok": True})
        monkeypatch.setattr(sys, "argv", ["reach_gate", "pr", "--target", "HEAD", "--output", str(destination)])
        reached = []
    
        def fail(*args, **kwargs):
            reached.append(stage)
            raise OSError("injected report failure")
    
        if stage == "serialize":
            monkeypatch.setattr(module.json, "dump", fail)
        else:
            monkeypatch.setattr(module.os, "replace", fail)
        assert module.main() == 2
        assert reached == [stage]
        assert "injected report failure" in capsys.readouterr().err
        assert destination.read_bytes() == b"previous"
>       assert list(tmp_path.iterdir()) == [destination]
E       AssertionError: assert [PosixPath('/...report.json')] == [PosixPath('/...report.json')]
E         
E         At index 0 diff: PosixPath('/private/var/folders/x5/8wcrvbf56bd7d2y479w8_rkw0000gn/T/pytest-of-nikolaosvasiloglou/pytest-10880/test_safety_contract_report_in0/tmpa3yca1z7') != PosixPath('/private/var/folders/x5/8wcrvbf56bd7d2y479w8_rkw0000gn/T/pytest-of-nikolaosvasiloglou/pytest-10880/test_safety_contract_report_in0/report.json')
E         Left contains one more item: PosixPath('/private/var/folders/x5/8wcrvbf56bd7d2y479w8_rkw0000gn/T/pytest-of-nikolaosvasiloglou/pytest-10880/test_safety_contract_report_in0/report.json')
E         Use -v to get more diff

tests/test_reach_gate.py:282: AssertionError
=========================== short test summary info ============================
FAILED tests/test_reach_gate.py::test_safety_contract_report_injected_failure[replace]
1 failed in 0.04s
WARN `--no-project` was provided, but no project was found
```

## Healthy controls

`uv run --offline --no-project --python 3.13 --with pytest python -m pytest -q tests/test_sync.py::test_safety_contract_receipt_controls tests/test_sync.py::test_a_receipt_from_before_shipped_lists_the_untaken_units_once tests/test_reach_gate.py::test_safety_contract_report_success_and_delivery[source]` exited 0.

```
...                                                                      [100%]
3 passed in 1.04s
```

- `tests/test_sync.py` SHA-256 `84ab8638f001a075933b46500f43b37caf2443c91911b5367fba740e71c93e2a`.
- `tests/test_reach_gate.py` SHA-256 `c225dbd417fe64e2d0ee9b9f5386559d3cd116d74c7dfae8fa64f4fb020cc5f4`.
