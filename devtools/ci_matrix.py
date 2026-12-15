"""Opt-in pytest timing capture and offline four-group replay; never changes selection."""
import argparse
import json
import math
import os
import platform
import sys
import time
from pathlib import Path

SELECTORS = {
    "plugins": "not test_tools and (test_plugin_parity or test_release_plugins or test_ci_local)",
    "core": "not test_tools and not (test_plugin_parity or test_release_plugins or test_ci_local)",
    "tools-phase": "test_tools and dvtp",
    "tools-other": "test_tools and not dvtp",
}
IDENTITY = ("platform", "python", "revision")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def seconds(value):
    require(type(value) in (int, float) and 0 <= value <= sys.float_info.max, "invalid seconds")
    return value


def read_trace(reports, *, original=False):
    """Validate exact membership and complete phase reports before accepting costs."""
    require(isinstance(reports, list)
            and all(isinstance(r, dict) and isinstance(r.get("group"), str) for r in reports),
            "invalid reports")
    require(len(reports) == 4 and {r["group"] for r in reports} == SELECTORS.keys(), "expected four groups")
    first = reports[0]
    identity = {key: first[key] for key in IDENTITY}
    require(all(isinstance(v, str) and v.strip() for v in (*identity.values(), first["run"])), "missing identity")
    universe = first["universe"]
    require(isinstance(universe, list) and universe
            and all(isinstance(n, str) and "::" in n for n in universe)
            and len(set(universe)) == len(universe), "invalid ungrouped collection")
    membership, paths = first["original_groups"], first["paths"]
    require(isinstance(membership, dict) and isinstance(paths, dict)
            and membership.keys() == paths.keys() == set(universe)
            and all(isinstance(group, str) and group in SELECTORS for group in membership.values()),
            "invalid original groups")
    require(all(isinstance(path, str) and path and path == node.partition("::")[0]
                for node, path in paths.items()), "invalid item paths")
    costs, outcomes, units, original_groups, overhead, groups = {}, {}, {}, {}, [], []
    placements = {}
    for index, group in enumerate(SELECTORS):
        report = next(r for r in reports if r["group"] == group)
        require(all(report[k] == v for k, v in identity.items())
                and report["run"] == first["run"], "trace identity mismatch")
        require(report["universe"] == universe, "ungrouped collection mismatch")
        require(report["original_groups"] == membership and report["paths"] == paths,
                "original collection metadata mismatch")
        if original:
            require(report["selector"] == SELECTORS[group], "original selector changed")
        selected = report["selected"]
        require(isinstance(selected, list) and all(isinstance(node, str) for node in selected),
                "invalid selection")
        selected_set = set(selected)
        require(len(selected_set) == len(selected)
                and selected == [n for n in universe if n in selected_set], "invalid selection")
        if original:
            require(selected == [n for n in universe if membership[n] == group], "original group mismatch")
        require(not costs.keys() & selected_set, "overlapping groups")
        require(type(report["exitcode"]) is int
                and (report["exitcode"] in (0, 1) or (report["exitcode"] == 5 and not selected)),
                "incomplete pytest session")
        phases = {node: {} for node in selected}
        require(isinstance(report["phases"], list)
                and all(isinstance(row, dict) for row in report["phases"]), "invalid phases")
        for row in report["phases"]:
            node, phase = row["node"], row["phase"]
            require(isinstance(node, str) and isinstance(phase, str)
                    and node in phases and phase in ("setup", "call", "teardown"), "unexpected phase")
            require(phase not in phases[node], "duplicate phase")
            require(row["path"] == paths[node], "phase path mismatch")
            require(row["outcome"] in ("passed", "failed", "skipped")
                    and (row["xfail"] is None or isinstance(row["xfail"], str)), "invalid outcome")
            seconds(row["seconds"])
            phases[node][phase] = row
        for node, rows in phases.items():
            require("setup" in rows and "teardown" in rows, "missing phase")
            expected = ["setup", "call", "teardown"] if rows["setup"]["outcome"] == "passed" else ["setup", "teardown"]
            require(list(rows) == expected, "missing or unexpected phase")
            costs[node] = seconds(sum(row["seconds"] for row in rows.values()))
            outcomes[node] = [[phase, row["outcome"], row["xfail"]] for phase, row in rows.items()]
            module = paths[node]
            unit = module
            if module == "tests/test_tools.py":
                require(membership[node] in ("tools-phase", "tools-other"), "invalid tools partition")
                unit += "::" + membership[node]
            units[node] = unit
            require(placements.get(unit, index) == index, "split unit")
            placements[unit] = index
            if original:
                require(original_groups.get(unit, index) == index, "split original module")
                original_groups[unit] = index
        elapsed = seconds(report["elapsed"])
        collection = seconds(report["collection"])
        spent = seconds(sum(costs[node] for node in selected))
        require(elapsed + 1e-6 >= spent + collection, "elapsed omits phase or collection costs")
        overhead.append(max(0.0, elapsed - spent))
        groups.append(selected)
    require(set(costs) == set(universe), "omitted or substituted node IDs")
    return dict(identity=identity, run=first["run"], universe=universe, costs=costs,
                outcomes=outcomes, units=units, original=original_groups, overhead=overhead, groups=groups,
                membership=membership, successful=all(r["exitcode"] in (0, 5) for r in reports)
                and all(row["outcome"] != "failed" for r in reports for row in r["phases"]))


def compare(before, after):
    """Compare every phase, including setup errors, skips, xfails and xpasses."""
    left, right = read_trace(before), read_trace(after)
    require(left["run"] != right["run"], "comparison must be independent")
    require(left["identity"] == right["identity"] and left["universe"] == right["universe"],
            "comparison identity mismatch")
    require(left["units"] == right["units"] and left["membership"] == right["membership"],
            "original units changed")
    require(left["outcomes"] == right["outcomes"], "phase outcomes changed")
    require(any(r["exitcode"] == 1 for r in before) == any(r["exitcode"] == 1 for r in after),
            "session failure status changed")


def freeze(reports):
    trace = read_trace(reports, original=True)
    require(trace["successful"], "failing original trace")
    costs = {}
    for node, unit in trace["units"].items():
        costs[unit] = costs.get(unit, 0.0) + trace["costs"][node]
    loads, assignment = [0.0] * 4, {}
    for unit in sorted(costs, key=lambda name: (-costs[name], name)):
        group = min(range(4), key=lambda index: (loads[index], index))
        assignment[unit] = group
        loads[group] += costs[unit]
    return dict(identity=trace["identity"], universe=trace["universe"], training_run=trace["run"],
                assignment=assignment, outcomes=trace["outcomes"],
                membership=dict(trace["membership"]), units=dict(trace["units"]))


def evaluate(proposal, reports):
    """Score a frozen proposal on an independent matching original-group trace."""
    require(isinstance(proposal, dict), "invalid proposal")
    trace = read_trace(reports, original=True)
    require(trace["successful"], "failing original trace")
    require(isinstance(proposal["training_run"], str) and proposal["training_run"].strip(),
            "invalid training run")
    require(proposal["training_run"] != trace["run"], "validation must be independent")
    require(proposal["identity"] == trace["identity"] and proposal["universe"] == trace["universe"],
            "validation identity mismatch")
    require(proposal["outcomes"] == trace["outcomes"], "phase outcomes changed")
    require(proposal["membership"] == trace["membership"] and proposal["units"] == trace["units"],
            "original units changed")
    assignment = proposal["assignment"]
    require(isinstance(assignment, dict) and assignment.keys() == set(trace["units"].values())
            and all(type(i) is int and 0 <= i < 4 for i in assignment.values()), "invalid assignment")
    selected = [[n for n in trace["universe"] if assignment[trace["units"][n]] == i] for i in range(4)]
    extra = seconds(sum(value / 4 for value in trace["overhead"]))
    before = [seconds(sum(trace["costs"][n] for n in group) + extra) for group in trace["groups"]]
    after = [seconds(sum(trace["costs"][n] for n in group) + extra) for group in selected]
    peak = max(before)
    return dict(before_peak=peak, after_peak=max(after), before_total=math.fsum(before),
                after_total=math.fsum(after), gain=(peak - max(after)) / peak if peak else 0.0,
                selected=selected, overhead=trace["overhead"], modeled_overhead=extra,
                actual_before_peak=max(seconds(r["elapsed"]) for r in reports))


def replay(training, validation):
    return evaluate(freeze(training), validation)


def pytest_addoption(parser):
    group = parser.getgroup("ci-matrix")
    for name in ("output", "group", "run", "revision"):
        group.addoption("--ci-matrix-" + name, default=None)


def pytest_configure(config):
    if config.getoption("ci_matrix_output") is None:
        return
    import pytest
    try:
        for option in ("output", "run", "revision"):
            value = config.getoption("ci_matrix_" + option)
            require(isinstance(value, str) and value.strip(), f"blank or missing {option}")
        require(not any(os.environ.get(key) for key in ("PYTEST_ADDOPTS", "PYTEST_PLUGINS")),
                "capture requires empty PYTEST_ADDOPTS and PYTEST_PLUGINS")
        require(config.args == ["tests"], "capture requires the unfiltered tests directory")
        for option in ("markexpr", "lf", "stepwise", "deselect", "ignore", "ignore_glob",
                       "collectonly", "pyargs", "numprocesses", "ff", "failedfirst", "nf",
                       "newfirst", "stepwise_skip", "maxfail"):
            require(not config.getoption(option, default=None), f"capture forbids {option}")
        require(not config.getini("addopts"), "capture requires empty configured addopts")
        require(config.getoption("ci_matrix_group") in SELECTORS, "unknown group")
        require(config.getoption("keyword") == SELECTORS[config.getoption("ci_matrix_group")],
                "capture requires the original group selector")
    except ValueError as exc:
        raise pytest.UsageError(str(exc)) from exc
    pytest.hookimpl(hookwrapper=True, tryfirst=True)(Capture.pytest_collection_modifyitems)
    config.pluginmanager.register(Capture(config), "ci-matrix-capture")


class Capture:
    def __init__(self, config):
        self.config = config
        self.started = time.perf_counter()
        self.output = Path(config.getoption("ci_matrix_output"))
        self.report = dict(platform=platform.platform(), python=sys.version,
                           revision=config.getoption("ci_matrix_revision"), run=config.getoption("ci_matrix_run"),
                           group=config.getoption("ci_matrix_group"), selector=config.getoption("keyword"),
                           universe=[], selected=[], phases=[], paths={}, original_groups={}, collection=0.0)

    def pytest_sessionstart(self, session):
        self.started = time.perf_counter()

    def pytest_collection_modifyitems(self, items):
        # Use pytest's own keyword matcher before its deselection runs.
        from _pytest.mark import Expression, KeywordMatcher
        from _pytest.fixtures import reorder_items
        selectors = {name: Expression.compile(expression) for name, expression in SELECTORS.items()}
        # Match unfiltered pytest fixture order without changing the live selection.
        self.report["universe"] = [item.nodeid for item in reorder_items(items.copy())]
        for item in items:
            matcher = KeywordMatcher.from_item(item)
            groups = [name for name, expression in selectors.items() if expression.evaluate(matcher)]
            require(len(groups) == 1, "ambiguous original group")
            self.report["original_groups"][item.nodeid] = groups[0]
            self.report["paths"][item.nodeid] = item.path.relative_to(self.config.rootpath).as_posix()
        yield

    def pytest_collection_finish(self, session):
        self.report["selected"] = [item.nodeid for item in session.items]
        self.report["collection"] = time.perf_counter() - self.started

    def pytest_runtest_logreport(self, report):
        self.report["phases"].append(dict(node=report.nodeid, path=self.report["paths"][report.nodeid],
                                          phase=report.when, outcome=report.outcome,
                                          xfail=getattr(report, "wasxfail", None), seconds=report.duration))

    def pytest_sessionfinish(self, session, exitstatus):
        self.report.update(elapsed=time.perf_counter() - self.started, exitcode=int(exitstatus))
        self.output.write_text(json.dumps(self.report, indent=2, allow_nan=False) + "\n")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("selectors")
    freeze_parser = commands.add_parser("freeze")
    freeze_parser.add_argument("reports", nargs=4)
    replay_parser = commands.add_parser("replay")
    replay_parser.add_argument("proposal")
    replay_parser.add_argument("reports", nargs=4)
    compare_parser = commands.add_parser("compare")
    compare_parser.add_argument("before", nargs=4)
    compare_parser.add_argument("after", nargs=4)
    args = parser.parse_args(argv)
    def read(path):
        return json.loads(Path(path).read_text())
    try:
        if args.command == "selectors":
            result = SELECTORS
        elif args.command == "freeze":
            result = freeze([read(p) for p in args.reports])
        elif args.command == "replay":
            result = evaluate(read(args.proposal), [read(p) for p in args.reports])
        else:
            compare([read(p) for p in args.before], [read(p) for p in args.after])
            result = {"outcomes": "identical"}
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, KeyError, TypeError, OSError, StopIteration, OverflowError) as exc:
        parser.exit(1, f"ci matrix: {exc}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
