"""Independent review regressions for the advisory Python safety query."""

import json
from pathlib import Path
import subprocess
import sys
from textwrap import dedent

import pytest

CLI = Path(__file__).resolve().parents[1] / "skills/components/scripts/components_index.py"
DECODE = "escaping-json-decode"
TEMPORARY = "temporary-publication-leak"
TEMP_IMPORTS = "import os, tempfile\nfrom pathlib import Path\n"


@pytest.mark.parametrize(
    ("source", "rule", "expected"),
    [
        ("""\
        import json
        def entry(lines):
            return [json.loads(line) for line in lines]
        """, DECODE, "unresolved"),
        (TEMP_IMPORTS + dedent("""\
        def publish(src, dst):
            os.replace(src, dst)
        def entry(path):
            with tempfile.NamedTemporaryFile(delete=False) as handle:
                pass
            publish(handle.name, path)
        """), TEMPORARY, "unresolved"),
        (TEMP_IMPORTS + dedent("""\
        def entry(path):
            with tempfile.NamedTemporaryFile(delete=False) as handle:
                name: str = handle.name
            os.rename(name, path)
        """), TEMPORARY, "finding"),
        (TEMP_IMPORTS + dedent("""\
        def entry(path):
            with tempfile.NamedTemporaryFile(delete=False) as handle:
                pass
            Path(handle.name).replace(path)
        """), TEMPORARY, "unresolved"),
        (TEMP_IMPORTS + dedent("""\
        def entry(path):
            with tempfile.NamedTemporaryFile(delete=False) as handle:
                pass
            try:
                try:
                    os.replace(handle.name, path)
                except OSError:
                    return False
            except Exception:
                os.unlink(handle.name)
                raise
        """), TEMPORARY, "finding"),
        ("""\
        import json
        def entry(raw):
            try:
                return json.loads(raw)
            except json.decoder.JSONDecodeError as error:
                print(error)
                raise RuntimeError("invalid input") from error
        """, DECODE, "clear"),
        ("""\
        from json import loads
        from json.decoder import JSONDecodeError
        def entry(raw):
            try:
                return loads(raw)
            except JSONDecodeError:
                return None
        """, DECODE, "clear"),
    ],
    ids=["comprehension", "helper-transfer", "annotated-rename", "path-replace",
         "swallowed-failure", "qualified-handler", "imported-handler"],
)
def test_reproduced_safety_review_findings(tmp_path, source, rule, expected):
    (tmp_path / "app.py").write_text(dedent(source))
    result = subprocess.run(
        [sys.executable, str(CLI), "--root", str(tmp_path), "reach", "safety", "--entry", "app:entry"],
        capture_output=True, text=True, timeout=20,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    report = json.loads(result.stdout)
    observed = "clear"
    if any(rule in row["rules"] for row in report["unresolved"]):
        observed = "unresolved"
    if any(rule == row["rule"] for row in report["findings"]):
        observed = "finding"
    if expected == "finding and unresolved":
        assert any(rule in row["rules"] for row in report["unresolved"]), report
        assert any(rule == row["rule"] for row in report["findings"]), report
    else:
        assert observed == expected, report


@pytest.mark.parametrize(
    ("tail", "expected"),
    [
        ("""\
        try:
            try:
                os.replace(handle.name, path)
            except IsADirectoryError:
                return False
        except Exception:
            os.unlink(handle.name)
            raise
        """, "finding"),
        ("os.replace(src=handle.name, dst=path)", "finding"),
        ("source, destination = handle.name, path\nos.replace(source, destination)", "unresolved"),
        ('files = {"pending": handle.name}\nos.replace(files["pending"], path)', "unresolved"),
        ("state.pending = handle.name\nos.replace(state.pending, path)", "unresolved"),
        ("os.replace((source := handle.name), path)", "unresolved"),
        ("publish = lambda: os.replace(handle.name, path)\npublish()", "unresolved"),
    ],
    ids=["subclass-intercept", "keyword-src", "tuple-alias", "mapping-alias",
         "attribute-alias", "walrus-alias", "closure-capture"],
)
def test_reproduced_temporary_ownership_gaps(tmp_path, tail, expected):
    from textwrap import indent

    prefix = "def entry(path, state=None):\n    with tempfile.NamedTemporaryFile(delete=False) as handle:\n        pass\n"
    source = TEMP_IMPORTS + prefix + indent(dedent(tail), "    ")
    test_reproduced_safety_review_findings(tmp_path, source, TEMPORARY, expected)


def test_dynamic_temporary_keywords_are_unresolved(tmp_path):
    test_reproduced_safety_review_findings(tmp_path, TEMP_IMPORTS + dedent("""\
        def entry(path):
            with tempfile.NamedTemporaryFile(**{"delete": False}) as handle:
                pass
            os.replace(handle.name, path)
        """), TEMPORARY, "unresolved")


def test_decode_alias_reraise_is_not_treated_as_handled(tmp_path):
    test_reproduced_safety_review_findings(tmp_path, """\
        import json
        def entry(raw):
            try:
                return json.loads(raw)
            except json.JSONDecodeError as error:
                original = error
                raise original
        """, DECODE, "finding")


@pytest.mark.parametrize("handler", ["os.error", "socket.error", "FAILURES"])
def test_cleanup_does_not_assume_unknown_inner_handler_propagates(tmp_path, handler):
    source = TEMP_IMPORTS + dedent(f"""\
        import socket
        FAILURES = (OSError,)
        def entry(path):
            with tempfile.NamedTemporaryFile(delete=False) as handle:
                pass
            try:
                try:
                    os.replace(handle.name, path)
                except {handler}:
                    return False
            except Exception:
                os.unlink(handle.name)
                raise
        """)
    test_reproduced_safety_review_findings(tmp_path, source, TEMPORARY, "finding")


def test_cleanup_must_precede_early_exit_and_catch_suppress(tmp_path):
    source = TEMP_IMPORTS + dedent("""\
        import contextlib
        def entry(path, flag):
            with tempfile.NamedTemporaryFile(delete=False) as handle:
                pass
            try:
                with contextlib.suppress(OSError):
                    os.replace(handle.name, path)
                os.replace(handle.name, path)
            except Exception:
                if flag:
                    return False
                os.unlink(handle.name)
                raise
        """)
    test_reproduced_safety_review_findings(tmp_path, source, TEMPORARY, "finding")


@pytest.mark.parametrize(("arguments", "expected"), [
    ('"w", -1, None, None, None, None, None, False', "finding"),
    ('*options', "unresolved"),
])
def test_positional_or_dynamic_delete_is_not_reported_clear(tmp_path, arguments, expected):
    source = TEMP_IMPORTS + dedent(f"""\
        def entry(path, options=()):
            with tempfile.NamedTemporaryFile({arguments}) as handle:
                handle.write("fixture")
            os.replace(handle.name, path)
        """)
    test_reproduced_safety_review_findings(tmp_path, source, TEMPORARY, expected)


@pytest.mark.parametrize("expression", ["saved[0]", "error if flag else error"])
def test_unmodeled_reraise_is_not_treated_as_handled(tmp_path, expression):
    source = dedent(f"""\
        import json
        def entry(raw, flag):
            try:
                return json.loads(raw)
            except json.JSONDecodeError as error:
                saved = [error]
                raise {expression}
        """)
    test_reproduced_safety_review_findings(tmp_path, source, DECODE, "finding")


@pytest.mark.parametrize("operation", ["handle.write(b'abc')", "handle.flush()", "os.fsync(handle.fileno())"])
def test_unprotected_stream_operation_before_guarded_publish(tmp_path, operation):
    source = TEMP_IMPORTS + dedent(f"""\
        def entry(path):
            with tempfile.NamedTemporaryFile(delete=False) as handle:
                {operation}
            try:
                os.replace(handle.name, path)
            finally:
                os.unlink(handle.name)
        """)
    test_reproduced_safety_review_findings(tmp_path, source, TEMPORARY, "finding")


@pytest.mark.parametrize("cleanup", [
    "marker = True\nos.unlink(handle.name)",
    "marker: bool\nos.unlink(handle.name)",
    "with contextlib.suppress(os.error):\n    os.unlink(handle.name)",
    "with contextlib.suppress(builtins.OSError, MyError, shutil.Error):\n    os.unlink(handle.name)",
    "marker: bool = True\nos.unlink(handle.name)",
    "with contextlib.suppress(OSError):\n    os.unlink(handle.name)",
    "with contextlib.suppress(FileNotFoundError):\n    os.unlink(handle.name)",
    "try:\n    os.unlink(handle.name)\nexcept FileNotFoundError:\n    pass",
])
def test_other_finally_cleanup_forms(tmp_path, cleanup):
    from textwrap import indent
    source = TEMP_IMPORTS + "import builtins, contextlib, shutil\nclass MyError(Exception): pass\n" + dedent("""\
        def entry(path):
            with tempfile.NamedTemporaryFile(delete=False) as handle:
                pass
            try:
                os.replace(handle.name, path)
            finally:
        """) + indent(cleanup, "        ")
    test_reproduced_safety_review_findings(tmp_path, source, TEMPORARY, "clear")

@pytest.mark.parametrize("expression", ["w = handle.write; w(b'x')", "list(map(handle.write, chunks))"])
def test_indirect_stream_method_is_unresolved(tmp_path, expression):
    source = TEMP_IMPORTS + dedent(f"""\
        def entry(path, chunks):
            with tempfile.NamedTemporaryFile(delete=False) as handle:
                {expression}
            try:
                os.replace(handle.name, path)
            finally:
                os.unlink(handle.name)
        """)
    test_reproduced_safety_review_findings(tmp_path, source, TEMPORARY, "unresolved")


def test_dynamic_suppress_arguments_leave_cleanup_unresolved(tmp_path):
    source = TEMP_IMPORTS + dedent("""\
        from contextlib import suppress
        def entry(path, errors):
            with tempfile.NamedTemporaryFile(delete=False) as handle:
                pass
            try:
                os.replace(handle.name, path)
            finally:
                with suppress(*errors):
                    os.unlink(handle.name)
        """)
    test_reproduced_safety_review_findings(tmp_path, source, TEMPORARY, "unresolved")

@pytest.mark.parametrize(("argument", "write", "expected"), [
    ("*errors", "handle.write(b'x')", "finding and unresolved"),
    ("subprocess.CalledProcessError", "pass", "clear"),
    ("socket.timeout", "pass", "clear"),
    ("ERRS", "pass", "clear"),
    ("errors", "pass", "clear"),
    ("(OSError, MyError)", "pass", "clear"),
    ("socket.absent_attribute", "pass", "unresolved"),
])
def test_cleanup_argument_evaluation(tmp_path, argument, write, expected):
    source = TEMP_IMPORTS + dedent(f"""\
        import socket, subprocess
        from contextlib import suppress
        class MyError(Exception): pass
        ERRS = (OSError,)
        def entry(path, errors):
            with tempfile.NamedTemporaryFile(delete=False) as handle:
                pass
            {write}
            try:
                os.replace(handle.name, path)
            finally:
                with suppress({argument}):
                    os.unlink(handle.name)
        """)
    test_reproduced_safety_review_findings(tmp_path, source, TEMPORARY, expected)

@pytest.mark.parametrize("signature", ["key=lambda inner: inner", "key: (lambda inner: inner) = None"])
def test_nested_signature_parameter_cannot_guard_cleanup(tmp_path, signature):
    source = TEMP_IMPORTS + dedent(f"""\
        from contextlib import suppress
        def entry(path, {signature}):
            with tempfile.NamedTemporaryFile(delete=False) as handle:
                pass
            try:
                os.replace(handle.name, path)
            finally:
                with suppress(inner):
                    os.unlink(handle.name)
        """)
    test_reproduced_safety_review_findings(tmp_path, source, TEMPORARY, "unresolved")


@pytest.mark.parametrize(("setup", "local", "argument", "expected"), [
    ("import urllib.error", "", "urllib.error.URLError", "clear"),
    ("import http.client as hc", "", "hc.HTTPException", "clear"),
    ("import concurrent.futures", "", "concurrent.futures.TimeoutError", "clear"),
    ("import queue, decimal, pickle", "", "(queue.Empty, decimal.InvalidOperation, pickle.PicklingError)", "clear"),
    ("import asyncio, sqlite3, multiprocessing", "", "(asyncio.TimeoutError, sqlite3.Error, multiprocessing.TimeoutError)", "clear"),
    ("ERRS = OSError\nif flag: ERRS = ValueError", "", "ERRS", "clear"),
    ("try: ERRS = value()\nexcept Exception: ERRS = OSError", "", "ERRS", "clear"),
    ("A, B = OSError, ValueError", "", "(A, B)", "clear"),
    ("", "ERRS = (OSError,)", "ERRS", "clear"),
    ("if flag: ERRS = ValueError", "", "ERRS", "unresolved"),
    ("class E(Exception): pass\ndel E", "", "E", "unresolved"),
    ("def helper(): pass\ndel helper", "", "helper", "unresolved"),
    ("import socket\ndel socket", "", "socket.timeout", "unresolved"),
    ("class E(Exception): pass\nif flag: del E", "", "E", "unresolved"),
    ("", "ERRS = OSError\n    del ERRS", "ERRS", "unresolved"),
    ("import urllib", "", "urllib.error.URLError", "unresolved"),
])
def test_cleanup_binding_paths(tmp_path, setup, local, argument, expected):
    source = TEMP_IMPORTS + "from contextlib import suppress\n" + setup + "\n"
    source += f"def entry(path):\n    {local}\n" + """    with tempfile.NamedTemporaryFile(delete=False) as handle:
        pass
    try:
        os.replace(handle.name, path)
    finally:
""" + f"        with suppress({argument}):\n            os.unlink(handle.name)\n"
    test_reproduced_safety_review_findings(tmp_path, source, TEMPORARY, expected)


@pytest.mark.parametrize(("argument", "expected"), [("exports.Kept", "clear"), ("exports.Hidden", "unresolved")])
def test_checkout_relative_star_reexport(tmp_path, argument, expected):
    package = tmp_path / "exports"
    package.mkdir()
    (package / "__init__.py").write_text("from .errors import *\n")
    (package / "errors.py").write_text(
        "__all__ = ['Kept']\nclass Kept(Exception): pass\nclass Hidden(Exception): pass\n")
    test_cleanup_binding_paths(tmp_path, "import exports", "pass", argument, expected)


@pytest.mark.parametrize("outer", ["for _ in paths:", "while paths:", "match paths:\n        case _:",
                                   "try:\n        pass\n    except* ValueError:"])
def test_guarded_publish_in_compound_body(tmp_path, outer):
    from textwrap import indent
    body = """with tempfile.NamedTemporaryFile(delete=False) as handle:
    pass
try:
    os.replace(handle.name, path)
finally:
    with suppress(OSError):
        os.unlink(handle.name)
"""
    source = TEMP_IMPORTS + "from contextlib import suppress\ndef entry(path, paths):\n    " + outer + "\n"
    source += indent(body, "            " if outer.startswith("match") else "        ")
    test_reproduced_safety_review_findings(tmp_path, source, TEMPORARY, "clear")


def test_export_with_submodule_name_is_not_always_a_module(tmp_path):
    test_cleanup_binding_paths(tmp_path, "from unittest import main", "pass", "main.TestProgram", "unresolved")


def test_nested_function_deletes_cleanup_binding(tmp_path):
    test_cleanup_binding_paths(tmp_path, "", "E = OSError\n    def kill():\n        nonlocal E\n        del E\n    kill()", "E", "unresolved")


def test_package_attribute_shadows_existing_submodule(tmp_path):
    package = tmp_path / "exports"
    package.mkdir()
    (package / "__init__.py").write_text("from . import errors as _e\nerrors = None\n")
    (package / "errors.py").write_text("class Hidden(Exception): pass\n")
    test_cleanup_binding_paths(tmp_path, "from exports import errors", "pass", "errors.Hidden", "unresolved")


@pytest.mark.parametrize("setup", ["if flag: errors = None", "try: from ._fast import errors\nexcept ImportError: pass",
                                   "for errors in (None,): pass"])
def test_possible_export_blocks_submodule_fallback(tmp_path, setup):
    package = tmp_path / "exports"
    package.mkdir()
    (package / "__init__.py").write_text(setup + "\n")
    (package / "errors.py").write_text("class Hidden(Exception): pass\n")
    test_cleanup_binding_paths(tmp_path, "from exports import errors", "pass", "errors.Hidden", "unresolved")


def test_class_can_delete_captured_cleanup_name(tmp_path):
    test_cleanup_binding_paths(tmp_path, "", "E = OSError\n    class K:\n        nonlocal E\n        del E", "E", "unresolved")


def test_failed_match_guard_can_replace_module_before_cleanup(tmp_path):
    source = TEMP_IMPORTS + """from contextlib import suppress
def entry(path):
    import socket
    match path:
        case socket if False:
            pass
        case _:
            with tempfile.NamedTemporaryFile(delete=False) as handle:
                pass
            try:
                os.replace(handle.name, path)
            finally:
                with suppress(socket.timeout):
                    os.unlink(handle.name)
"""
    test_reproduced_safety_review_findings(tmp_path, source, TEMPORARY, "unresolved")


@pytest.mark.parametrize("initializer", ["from .other import *", "try: from . import errors\nexcept ImportError: raise"])
def test_unrelated_export_allows_real_child(tmp_path, initializer):
    package = tmp_path / "exports"
    package.mkdir()
    (package / "__init__.py").write_text(initializer + "\n")
    (package / "other.py").write_text("x = 1\n")
    (package / "errors.py").write_text("class Hidden(Exception): pass\n")
    test_cleanup_binding_paths(tmp_path, "from exports import errors", "pass", "errors.Hidden", "clear")


@pytest.mark.parametrize(("setup", "argument"), [
    ("from asyncio import exceptions", "exceptions.TimeoutError"),
    ("from sqlite3 import dbapi2", "dbapi2.Error"),
    ("from zoneinfo import _common", "_common.ZoneInfoNotFoundError"),
    ("from tkinter import messagebox", "messagebox.Message"),
    ("from curses import panel", "panel.error"),
])
def test_stdlib_child_with_reexports(tmp_path, setup, argument):
    test_cleanup_binding_paths(tmp_path, setup, "pass", argument, "clear")


@pytest.mark.parametrize("header", [
    "if (socket := path): pass", "with (socket := path): pass",
    "match (socket := path):\n        case _: pass",
    "match path:\n        case _ if (socket := path): pass",
])
def test_header_assignment_changes_cleanup_binding(tmp_path, header):
    test_cleanup_binding_paths(tmp_path, "", "import socket\n    " + header, "socket.timeout", "unresolved")


def test_cached_dotted_import_keeps_package_shadow(tmp_path):
    package = tmp_path / "exports"
    package.mkdir()
    (package / "__init__.py").write_text("from . import errors as _e\nerrors = None\n")
    (package / "errors.py").write_text("class Hidden(Exception): pass\n")
    test_cleanup_binding_paths(tmp_path, "import exports.errors", "pass", "exports.errors.Hidden", "unresolved")



def test_cleanup_in_matching_walrus_guard(tmp_path):
    source = TEMP_IMPORTS + """from contextlib import suppress
def entry(path):
    import socket
    match path:
        case _ if (socket := path):
            with tempfile.NamedTemporaryFile(delete=False) as handle:
                pass
            try:
                os.replace(handle.name, path)
            finally:
                with suppress(socket.timeout):
                    os.unlink(handle.name)
"""
    test_reproduced_safety_review_findings(tmp_path, source, TEMPORARY, "unresolved")


@pytest.mark.parametrize("export_list", ["['errors']", "('x',) + ('errors',)"])
def test_star_export_can_invoke_dynamic_lookup(tmp_path, export_list):
    package = tmp_path / "exports"
    package.mkdir()
    (package / "__init__.py").write_text("from .other import *\n")
    (package / "other.py").write_text(f"__all__ = {export_list}\nx = 1\ndef __getattr__(name): return None\n")
    (package / "errors.py").write_text("class Hidden(Exception): pass\n")
    test_cleanup_binding_paths(tmp_path, "from exports import errors", "pass", "errors.Hidden", "unresolved")


@pytest.mark.parametrize("header", [
    "try: raise ValueError\n    except (socket := ValueError): pass",
    "def h(*, x=(socket := path)): pass",
    "class K(metaclass=(socket := type)): pass",
])
def test_nested_header_expression_rebinds_import(tmp_path, header):
    test_cleanup_binding_paths(tmp_path, "", "import socket\n    " + header, "socket.timeout", "unresolved")


def test_default_expression_can_shadow_child_module(tmp_path):
    test_possible_export_blocks_submodule_fallback(tmp_path, "def h(x=(errors := None)): pass")
