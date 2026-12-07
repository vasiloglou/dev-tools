"""Contrast a computed import with a possible source branch."""

from importlib import import_module
from pathlib import Path
import sys

from paper import scan


def run():
    path = Path("inputs/sample.txt")
    module_name = f"paper.{sys.argv[2]}"
    import_module(module_name).run(path)
    if int("0"):
        scan.run(path)
