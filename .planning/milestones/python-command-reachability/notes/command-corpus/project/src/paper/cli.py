"""Dispatch two routes by direct comparisons of the supplied arguments."""

from importlib import import_module
from pathlib import Path
import sys

from paper import idle


def main():
    if sys.argv[1:2] == ["render"]:
        return import_module("paper.render").run(Path(sys.argv[2]))
    if sys.argv[1:2] == ["scan"]:
        return import_module("paper.scan").run(Path(sys.argv[2]))
    if sys.argv[1:2] == ["wrapped"]:
        return import_module("paper.wrapping").wrapped_route()
    print(f"{sys.argv[0]} expects render or scan")
    raise SystemExit(7)
