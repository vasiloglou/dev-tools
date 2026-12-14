"""Phase 1 scope comparisons, using the approved C01–C16 rows and answers."""
from copy import deepcopy
from itertools import combinations
import os
from pathlib import Path
import runpy

import pytest


ROOT = Path(__file__).resolve().parents[1]
SOURCE = "skills/milestone/process-phase/scripts/milestone_permissions.py"
INSTALLED = [f"plugins/{side}/skills/{entry}/scripts/milestone_permissions.py"
             for side in ("dvtp", "dvtm") for entry in ("process-milestone-phase", "process-phase")]
pytestmark = pytest.mark.parametrize("script", [SOURCE, *INSTALLED])

# Keep the field order and answers independent of the helper and the plugin catalog.
A, B, C, D, E, F = (letter * 64 for letter in "abcdef")
ROWS = {
    "capture": dict(source=A, data=B),
    "setup": dict(source=A, data=B, commands=C),
    "controller": dict(source=A, data=B, commands=C, budget=D),
    "review": dict(reviewer=A, data=B, budget=D),
    "commit": dict(branch=A, commit_scope=B),
}
MATCH = ("matched", ())
BLOCK = ("blocked", ())
OMIT = ("omitted", ())
UNSELECTED = ("unselected", ())
INVALID = None


def load(script):
    path = ROOT / script
    assert path.is_file(), f"missing {script}"
    return runpy.run_path(str(path))["compare_scope"]


def check(compare, base_action, expected, **changes):
    row = ROWS[base_action]
    args = dict(action=base_action, requested=row.copy(), alternatives=(row.copy(),), blocked=False, exhausted=False)
    args.update(changes)
    before = deepcopy(args)
    if expected is INVALID:
        with pytest.raises(ValueError) as error:
            compare(**args)
        assert type(error.value) is ValueError
        assert error.value.args == ("invalid scope comparison",)
        assert str(error.value) == "invalid scope comparison"
    else:
        result = compare(**args)
        assert result == expected, (base_action, changes)
        assert type(result) is tuple and type(result[1]) is tuple
        assert all(type(label) is str for label in (result[0], *result[1]))
    assert args == before


class Text(str):
    pass


class Row(dict):
    pass


class Alternatives(tuple):
    pass


def test_validate_every_field_even_after_a_match(script):
    compare = load(script)
    for action, row in ROWS.items():
        invalid = [Row(row), list(row.items()), dict(row, extra=E)]
        for field, value in row.items():
            rest = row.copy()
            del rest[field]
            invalid.extend([rest, {**rest, Text(field): value}, {**rest, field.encode(): value}])
            for bad in (value[:-1], value + "0", value.upper(), value + "\n", "g" * 64,
                        "１" * 64, Text(value), value.encode(), None, 0):
                invalid.append({**rest, field: bad})
        for bad in invalid:
            check(compare, action, INVALID, requested=bad)
            check(compare, action, INVALID, alternatives=(row.copy(), bad))
        # C11. Neither omission nor denial short-circuits validation.
        bad = dict(row, extra=E)
        check(compare, action, INVALID, requested=None, alternatives=(row.copy(), bad))
        check(compare, action, INVALID, blocked=True, alternatives=(row.copy(), bad))
        check(compare, action, INVALID, alternatives=(None,))


def test_validate_action_flags_and_containers(script):
    compare = load(script)
    for action, row in ROWS.items():
        check(compare, action, INVALID, action=Text(action))
        for bad in (None, row.copy(), [], [row.copy()], Alternatives((row.copy(),))):
            check(compare, action, INVALID, alternatives=bad)
        for flag in ("blocked", "exhausted"):
            for bad in (0, 1, None, "false"):
                check(compare, action, INVALID, **{flag: bad})
        if "budget" not in row:
            check(compare, action, INVALID, exhausted=True)
        check(compare, action, MATCH, alternatives=tuple(row.copy() for _ in range(128)))
        check(compare, action, INVALID, alternatives=tuple(row.copy() for _ in range(129)))
    # C12. Try unsupported actions with an otherwise complete commit request.
    for bad in ("push", "publish", "merge", "tag", "Commit", None, []):
        check(compare, "commit", INVALID, action=bad)


def test_eligibility_precedes_scope_and_budget(script):
    compare = load(script)
    # C01, C08. Only these exact actions are requested.
    for action in ("capture", "review"):
        check(compare, action, MATCH)
    for action, row in ROWS.items():
        check(compare, action, MATCH)
        check(compare, action, MATCH, alternatives=(row.copy(), row.copy()))
        for exhausted in (False, True) if "budget" in row else (False,):
            for blocked in (False, True):
                flags = dict(blocked=blocked, exhausted=exhausted)
                check(compare, action, OMIT, requested=None, **flags)  # C02
                check(compare, action, BLOCK if blocked else UNSELECTED, alternatives=(), **flags)  # C07, C16
            check(compare, action, BLOCK, blocked=True, exhausted=exhausted)  # C06, C15
            check(compare, action, BLOCK, blocked=True, requested=dict.fromkeys(row, F), exhausted=exhausted)


def test_independent_changes_and_exhaustion(script):
    compare = load(script)
    review = ROWS["review"]
    for field, value in (("data", C), ("reviewer", C), ("budget", E)):  # C03, C04
        check(compare, "review", ("changed", (field,)), requested={**review, field: value})
    check(compare, "commit", ("changed", ("branch",)), requested=dict(ROWS["commit"], branch=C))
    for budget in (D, E):  # C05
        check(compare, "review", ("changed", ("reviewer", "budget")), exhausted=True,
              requested=dict(review, reviewer=C, budget=budget))
    check(compare, "setup", ("changed", ("commands",)), requested=dict(ROWS["setup"], commands=F))  # C08
    check(compare, "controller", ("changed", ("source", "data", "budget")), exhausted=True,
          requested=dict(ROWS["controller"], source=F, data=E))  # C13


def test_every_field_combination_in_contract_order(script):
    compare = load(script)
    for action, row in ROWS.items():
        if "budget" in row:
            check(compare, action, ("changed", ("budget",)), exhausted=True)
        for size in range(1, len(row) + 1):
            for fields in combinations(row, size):
                request = dict(reversed(row.items()))
                request.update({key: f"{i:064x}" for i, key in enumerate(fields, 1)})
                args = dict(requested=request, alternatives=(dict(reversed(row.items())),))
                check(compare, action, ("changed", fields), **args)
                if "budget" in row:
                    labels = fields if "budget" in fields else (*fields, "budget")
                    check(compare, action, ("changed", labels), exhausted=True, **args)


def test_correlated_alternatives_and_bound(script):
    compare = load(script)
    review = ROWS["review"]
    request = dict(review, data=E)
    pair = (review.copy(), dict(review, reviewer=C, data=E))
    for rows in (pair, pair[::-1]):  # C09
        check(compare, "review", ("changed", ("reviewer",)), requested=request, alternatives=rows)
        check(compare, "review", MATCH, requested=request, alternatives=(*rows, request.copy()))
    full = pair + tuple(request.copy() for _ in range(126))  # C10
    check(compare, "review", MATCH, requested=request, alternatives=full)
    check(compare, "review", INVALID, requested=request, alternatives=(*full, request.copy()))
    check(compare, "review", MATCH, requested=request, alternatives=pair * 63 + pair[:1] + (request.copy(),))


def test_distance_then_field_positions_then_exhaustion(script):
    compare = load(script)
    row = ROWS["controller"]
    tie = (dict(row, source=F, commands=E), dict(row, source=E, data=F))
    for rows in (tie, tie[::-1]):
        check(compare, "controller", ("changed", ("source", "data")), alternatives=rows)
        closer = dict(row, commands=F)
        check(compare, "controller", ("changed", ("commands",)), alternatives=(*rows, closer))
    # Apply exhaustion only after selecting the nearest complete alternative.
    review = ROWS["review"]
    check(compare, "review", ("changed", ("reviewer", "budget")), exhausted=True,
          alternatives=(dict(review, budget=E), dict(review, reviewer=C)))


def test_private_inputs_stay_local(script, tmp_path, monkeypatch, capfd, caplog):
    assert (ROOT / script).is_file(), f"missing {script}"
    code = compile((ROOT / script).read_bytes(), script, "exec")
    monkeypatch.chdir(tmp_path)

    def forbidden(*args, **kwargs):
        pytest.fail("scope comparison attempted external access")

    # Guard module initialization too, including directly imported I/O functions.
    with monkeypatch.context() as guard:
        for name in ("builtins.open", "io.open", "os.open", "os.stat", "os.listdir", "os.scandir", "os.getcwd",
                     "os.mkdir", "os.remove", "os.unlink", "os.rename", "os.chdir", "os.putenv", "os.unsetenv",
                     "os.system", "os.fork", "os.posix_spawn", "os.posix_spawnp", "os.execv", "os.execve",
                     "subprocess.Popen", "socket.socket",
                     "socket.create_connection", "socket.getaddrinfo", "socket.gethostbyname"):
            guard.setattr(name, forbidden)
        for name in ("__getitem__", "__setitem__", "__delitem__", "__iter__", "__len__"):
            guard.setattr(type(os.environ), name, forbidden)
        namespace = {"__name__": "milestone_permissions", "__file__": script}
        exec(code, namespace)
        compare = namespace["compare_scope"]
        for action, row in ROWS.items():
            check(compare, action, MATCH)
            check(compare, action, OMIT, requested=None)
            check(compare, action, BLOCK, blocked=True)
            check(compare, action, UNSELECTED, alternatives=())
            check(compare, action, ("changed", tuple(row)), requested=dict.fromkeys(row, "decafbad" * 8))
        for secret in ("/synthetic/private/branch", A.upper(), A + "\n", "token-canary", "session-canary",
                       "transcript-canary", "key-canary"):  # C14
            check(compare, "commit", INVALID, requested=dict(ROWS["commit"], branch=secret))
    assert not list(tmp_path.iterdir())
    assert capfd.readouterr() == ("", "")
    assert not caplog.records


def test_shared_module_bytes_and_mode(script):
    path = ROOT / script
    assert path.is_file() and not path.is_symlink(), f"missing regular file {script}"
    assert not path.stat().st_mode & 0o111
    assert path.read_bytes() == (ROOT / SOURCE).read_bytes()
