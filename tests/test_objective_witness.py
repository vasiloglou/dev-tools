"""Focused controls for the objective command runner and evidence projected to GND."""
import json
import os
import runpy
import shlex
import sys
from itertools import permutations, product
from pathlib import Path
from textwrap import dedent
from unittest.mock import Mock

import pytest

from test_tools import commit, git_in


SCRIPTS = Path(__file__).resolve().parents[1] / "skills/phase/process-phase/scripts"
WITNESS = runpy.run_path(str(SCRIPTS / "objective_witness.py"))
TOOL = runpy.run_path(str(SCRIPTS / "phase_tool.py"))
COMMAND = shlex.join([sys.executable, "run stages.py"])
HEAD = "a" * 40
SOURCE = "b" * 64
PATH = "stages.py"
ENTRY = "compare"


def run(root, implementation, script, *entries, timeout=10):
    (root / PATH).write_text(dedent(implementation))
    (root / "run stages.py").write_text(dedent(script))
    rows = [dict(path=PATH, entry=entry) for entry in entries or (ENTRY,)]
    return WITNESS["run_command"](root, COMMAND, rows, timeout=timeout)


def test_threads_and_sitecustomize(tmp_path, monkeypatch):
    other = tmp_path / "existing startup"
    other.mkdir()
    (other / "sitecustomize.py").write_text("import os\nos.environ['CHAINED'] = 'yes'\n")
    monkeypatch.setenv("PYTHONPATH", str(other))
    result = run(tmp_path, """
        def compare(barrier, depth=1):
            if depth:
                return compare(barrier, depth - 1)
            barrier.wait(3)
    """, """
        import os
        from concurrent.futures import ThreadPoolExecutor
        from threading import Barrier
        from stages import compare

        with ThreadPoolExecutor(2) as pool:
            list(pool.map(compare, [Barrier(2)] * 2))
        print(os.environ["CHAINED"])
        print(os.environ["PYTHONPATH"])
    """)
    assert result["command"] == COMMAND and result["exit"] == 0
    marker, path, end = result["output"].split("\n")
    assert marker == "yes" and end == ""
    directory, inherited = path.split(os.pathsep)
    assert inherited == str(other)
    assert not Path(directory).is_relative_to(tmp_path) and not Path(directory).exists()
    left, right = result["calls"]
    assert left["process"] == right["process"] and left["thread"] != right["thread"]
    assert left["start"] <= right["start"] < min(left["finish"], right["finish"])


def test_only_outermost_entry_counts(tmp_path):
    result = run(tmp_path, """
        import asyncio

        def recurse(depth):
            if depth:
                recurse(depth - 1)

        def reenter(callback=None):
            if callback:
                callback()

        def values(child=None):
            yield 1 if child is None else next(child)

        async def compare(depth):
            if depth:
                await compare(depth - 1)
            await asyncio.sleep(0)
    """, """
        import asyncio
        from stages import recurse, reenter, values, compare

        recurse(2)
        reenter(lambda: reenter())
        child = values()
        assert list(values(child)) == [1]
        # Resume the nested generator after the outer frame has returned.
        assert list(child) == []
        asyncio.run(compare(1))
    """, "recurse", "reenter", "values", ENTRY)
    assert [row["entry"] for row in result["calls"]] == ["recurse", "reenter", "values", ENTRY]


@pytest.mark.parametrize("method", ["spawn", "fork"])
def test_child_exit(tmp_path, method):
    result = run(tmp_path, """
        def compare():
            return None
    """, f"""
        import multiprocessing
        import os
        from stages import compare

        def child():
            compare()
            os._exit(0)

        if __name__ == "__main__":
            compare()
            process = multiprocessing.get_context({method!r}).Process(target=child)
            process.start()
            process.join()
            assert process.exitcode == 0
            print(os.getpid(), process.pid)
    """)
    assert [row["process"] for row in result["calls"]] == list(map(int, result["output"].split()))


def test_suspension_and_unwind(tmp_path):
    result = run(tmp_path, """
        import asyncio

        async def compare():
            await asyncio.sleep(0)
            await asyncio.sleep(0)

        def values():
            yield 1
            yield 2

        async def stream():
            yield 3
            await asyncio.sleep(0)
            yield 4

        async def failure():
            await asyncio.sleep(0)
            raise ValueError("unchanged")
    """, """
        import asyncio
        from stages import compare, values, stream, failure

        async def main():
            await asyncio.gather(compare(), compare())
            assert list(values()) == [1, 2]
            assert [x async for x in stream()] == [3, 4]
            try:
                await failure()
            except ValueError as exc:
                print(exc)

        asyncio.run(main())
    """, ENTRY, "values", "stream", "failure")
    assert result["output"] == "unchanged\n"
    assert [row["entry"] for row in result["calls"]] == [ENTRY, ENTRY, "values", "stream"]
    first, second = result["calls"][:2]
    assert first["start"] <= second["start"] < first["finish"]


def test_substitute_and_replacement(tmp_path):
    result = run(tmp_path, """
        def compare(value):
            if not value:
                raise LookupError("empty")
            return value.lower()

        def worker(operation):
            return operation(b"ALPHA")
    """, """
        import stages
        try:
            stages.compare(b"")
        except LookupError as exc:
            print(exc)
        print(stages.worker({b"ALPHA": b"alpha"}.__getitem__))

        def compare(value):
            return b"alpha"

        stages.compare = compare
        print(stages.worker(stages.compare))
    """)
    assert result["output"] == "empty\nb'alpha'\nb'alpha'\n"
    assert result["calls"] == []


def test_monitoring_disables_only_unrelated_code(monkeypatch):
    watch = WITNESS["watch"]
    monitoring = Mock()
    events = monitoring.events
    events.PY_START, events.PY_RETURN, events.PY_UNWIND = 1, 2, 4
    monkeypatch.setitem(watch.__globals__, "sys", Mock(monitoring=monitoring, _getframe=sys._getframe))
    target = run.__code__
    other = target.replace(co_filename="another.py")
    start, finish = Mock(), Mock()
    watch(lambda code: PATH if code is target else None, start, finish, {})
    callbacks = {call.args[1]: call.args[2] for call in monitoring.register_callback.call_args_list}
    assert callbacks[events.PY_START](other, 0) is monitoring.DISABLE
    assert callbacks[events.PY_RETURN](other, 0, None) is monitoring.DISABLE
    assert callbacks[events.PY_UNWIND](other, 0, ValueError()) is None
    start.assert_not_called()
    finish.assert_not_called()
    assert callbacks[events.PY_RETURN](target, 0, None) is None
    assert callbacks[events.PY_START](target, 0) is None
    assert callbacks[events.PY_RETURN](target, 0, None) is None
    start.assert_called_once()
    assert finish.call_count == 2


def test_failed_command_and_timeout(tmp_path):
    with pytest.raises(ValueError, match=r"(?s)exited 7.*stdout.*stderr"):
        run(tmp_path, "", "import sys\nprint('stdout')\nprint('stderr', file=sys.stderr)\nsys.exit(7)")
    with pytest.raises(ValueError, match="timed out after 0.5s.*--timeout"):
        run(tmp_path, "", """
            import subprocess
            import sys
            subprocess.run([sys.executable, "-c", "import time; time.sleep(15)"])
        """, timeout=0.5)


def test_observe_timeout(monkeypatch):
    parser = TOOL["build_parser"]()
    command = ["observe", "--phase", "01"]
    for value in ("0", "-1", "inf", "nan", "1e999", "bad"):
        with pytest.raises(TOOL["ToolError"], match="--timeout"):
            parser.parse_args([*command, "--timeout", value])

    observe = TOOL["cmd_observe"]
    snapshot = Mock(live=True)
    proofs = {"first": ("spec", dict(command=COMMAND, path=PATH, entry=ENTRY))}
    runner = Mock()
    runner.run_path.return_value = {"run_command": runner.run_command}

    def evidence(pl, nn, milestone, *, observe):
        assert observe and nn == "01"
        return TOOL["StageSnapshot"].observe(snapshot, proofs)

    monkeypatch.setitem(observe.__globals__, "objective_evidence", evidence)
    monkeypatch.setitem(observe.__globals__, "runpy", runner)
    for options, seconds in [(["--timeout", "1200.5"], 1200.5), ([], 300)]:
        observe(None, parser.parse_args(command + options))
        assert runner.run_command.call_args.kwargs["timeout"] == seconds


def test_snapshot_checks_entries_and_rechecks_cleanliness(tmp_path):
    tmp_path = tmp_path.resolve()
    git_in(tmp_path, "init", "-q")
    (tmp_path / PATH).write_text(dedent("""
        class Job:
            def work(self):
                def nested():
                    return 42
                return nested()
    """))
    script = tmp_path / "run stages.py"
    script.write_text("from stages import Job\nprint(Job().work())\n")
    commit(tmp_path)
    snapshot = TOOL["StageSnapshot"](TOOL["Planning"](tmp_path))
    proofs = {key: ("spec", dict(command=COMMAND, path=PATH, entry=entry))
              for key, entry in [("first", "Job.work"), ("second", "Job.work.<locals>.nested")]}
    witness = snapshot.observe(proofs)
    assert witness["head"] == git_in(tmp_path, "rev-parse", "HEAD")
    command, = witness["commands"]
    assert command["output"] == "42\n"
    assert [c["entry"] for c in command["calls"]] == ["Job.work", "Job.work.<locals>.nested"]
    proofs["second"][1]["entry"] = "Job.work.nested"
    with pytest.raises(ValueError, match="second.*Job.work.nested"):
        snapshot.observe(proofs)
    script.write_text("open('unexpected', 'w').close()\n")
    commit(tmp_path)
    with pytest.raises(ValueError, match="dirty"):
        TOOL["StageSnapshot"](TOOL["Planning"](tmp_path)).observe({"first": proofs["first"]})


def call(start, finish):
    return dict(process=1, thread=start, entry=ENTRY, path=PATH, start=start, finish=finish)


def item(work, start=0, finish=100):
    return dict(work=work, start=start, finish=finish, clock="monotonic_ns", input_sha256=work * 64,
                output_sha256="e" * 64, expected_sha256="e" * 64)


def evidence(calls, items, *, effect=False, dependency=False):
    kind = "live-effect" if effect else "live-overlap"
    observations = sorted(TOOL["OBJECTIVE_OBSERVATIONS"][kind])
    row = dict(id="comparison", phase="phase-1", kind=kind, path=PATH, command=COMMAND)
    proof = dict(row, requirement="work", entry=ENTRY, observations=observations)
    row.update(mode="live", stage=row["id"], exit=0, implementation_sha256=SOURCE, items=items)
    if dependency:
        observations.append("dependency-allowed")
        row["constraint"] = dict(producer="a", consumer="b", reason="use prior output")
    run = dict(command=COMMAND, exit=0, output="", calls=calls)
    report = dict(version=2, head=HEAD, objectives_sha256=SOURCE, rows=[row], witness=dict(head=HEAD, commands=[run]))
    return proof, report


@pytest.fixture
def judge(monkeypatch):
    check = TOOL["check_stage_results"]

    def project(proof, report):
        facts = {}

        def capture(pl, packet, family):
            assert family == "prerequisites"
            facts.update(packet)
            return []

        monkeypatch.setitem(check.__globals__, "judge_phase_facts", capture)
        key = proof["id"]
        check(None, json.dumps(report).encode(), HEAD, SOURCE, {key: proof}, {key: ("spec", proof)},
              proof["phase"], lambda path: SOURCE)
        return {name: {row["evidence"] for row in rows} for name, rows in facts.items()
                if name.endswith(("_observation", "_dependency"))}

    return project


def test_assignment_and_overlap(judge):
    wide, narrow = item("a"), item("b", 1, 8)
    # The first call fits either item. The wide item must give it up to the narrow one.
    calls = [call(2, 7), call(4, 10)]
    facts = judge(*evidence(calls, [wide, narrow]))
    assert "execution" in facts["expected_observation"]
    assert facts["expected_observation"] == facts["recorded_observation"]
    # The first complete assignment is serial. A different pair intersects.
    facts = judge(*evidence([call(1, 2), *calls], [wide, item("b")]))
    assert "positive-overlap" in facts["recorded_observation"]
    facts = judge(*evidence([call(1, 2), call(2, 7)], [wide, item("b")]))
    assert "execution" in facts["recorded_observation"]
    assert "positive-overlap" not in facts["recorded_observation"]
    for incomplete in ([], calls[:1], [call(2, 9), call(4, 10)]):
        facts = judge(*evidence(incomplete, [wide, narrow]))
        assert "execution" in facts["expected_observation"] - facts["recorded_observation"]
    assert not WITNESS["assign"]({"a": dict(items=[wide]), "b": dict(items=[narrow])}, calls[:1])


def test_dependency_with_call_across_handover():
    calls = [call(0, 10), call(1, 2), call(3, 4)]
    row = dict(items=[item("a"), item("b")], constraint=dict(producer="a", consumer="b"))
    assert WITNESS["assign"]({"stage": row}, calls) == {"stage": calls[1:]}


@pytest.mark.parametrize("dependency", [False, True])
def test_assignment_against_brute_force(dependency):
    def valid(a, b):
        if dependency:
            return a["finish"] <= b["start"]
        return a["start"] < b["finish"] and b["start"] < a["finish"]

    windows = [(0, 5), (1, 3), (2, 5), (3, 4)]
    for left, right in product(windows, repeat=2):
        row = dict(items=[item("a", *left), item("b", *right)])
        if dependency:
            row["constraint"] = dict(producer="a", consumer="b")
        for ends in product(range(2, 6), range(3, 6), range(4, 6)):
            calls = [call(start, end) for start, end in enumerate(ends, 1)]
            pairs = [(a, b) for a, b in permutations(calls, 2)
                     if left[0] <= a["start"] and a["finish"] <= left[1]
                     and right[0] <= b["start"] and b["finish"] <= right[1]]
            picked = WITNESS["assign"]({"stage": row}, calls)
            assert bool(picked) == bool(pairs)
            if pairs:
                pair = tuple(picked["stage"])
                assert pair in pairs
                assert valid(*pair) == any(valid(*candidate) for candidate in pairs)


def test_dependency_and_effect(judge):
    producer, consumer = item("a"), item("b")
    consumer["input_sha256"] = producer["output_sha256"]
    facts = judge(*evidence([call(2, 5), call(6, 10)], [consumer, producer], dependency=True))
    assert facts["observed_dependency"] == {"positive-overlap"}
    facts = judge(*evidence([call(2, 7), call(6, 10)], [consumer, producer], dependency=True))
    assert not facts["observed_dependency"] and "positive-overlap" not in facts["recorded_observation"]
    effect = dict(producer, readback_sha256=producer["output_sha256"])
    for calls, clock, expected in [([], "monotonic_ns", False), ([call(3, 4)], "wall", False),
                                   ([call(3, 4)], "monotonic_ns", True)]:
        facts = judge(*evidence(calls, [dict(effect, clock=clock)], effect=True))
        assert ("execution" in facts["recorded_observation"]) is expected


def test_witness_binding_and_legacy_replay(judge):
    proof, report = evidence([call(1, 5), call(2, 6)], [item("a"), item("b")])
    witness = report.pop("witness")
    command, = witness["commands"]
    for invalid in [None, dict(witness, head="0" * 40), dict(witness, commands=[command, command]),
                    dict(witness, commands=[dict(command, exit=1)]),
                    dict(witness, commands=[dict(command, calls=[call(1, 5)] * 2)]),
                    dict(witness, commands=[dict(command, calls=[dict(call(1, 5), entry="worker")])])]:
        with pytest.raises(ValueError, match="comparison.*compare.*observe"):
            judge(proof, report if invalid is None else dict(report, witness=invalid))
    read = TOOL["objective_proofs"]

    def declare(version):
        return {"spec": "dvt-proof " + json.dumps(dict(version=version, rows=[proof]))}

    read(declare(2), current=True)
    with pytest.raises(ValueError, match="entry"):
        read(declare(1))
    proof["entry"] = "Job.work.<locals>.nested"
    read(declare(2), current=True)
    for invalid in ("<locals>.work", "Job..work", "work()", "work.<locals>"):
        proof["entry"] = invalid
        with pytest.raises(ValueError, match="entry"):
            read(declare(2))
    proof.pop("entry")
    with pytest.raises(ValueError, match="entry"):
        read(declare(2))
    with pytest.raises(ValueError, match="renew.*version 2"):
        read(declare(1), current=True)
    read(declare(1))
    facts = judge(proof, dict(report, version=1))
    assert "execution" not in facts["expected_observation"]
    assert facts["expected_observation"] == facts["recorded_observation"]
