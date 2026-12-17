"""Use the shared pytest selector for locked milestone comparisons."""

from pathlib import Path
from runpy import run_path

# The pytest console command need not put the repository root on sys.path.
_selector = run_path(str(Path(__file__).resolve().parents[1] / "skills/phase/pytest/phase_selection.py"))
pytest_addoption = _selector["pytest_addoption"]
pytest_ignore_collect = _selector["pytest_ignore_collect"]
pytest_collection_modifyitems = _selector["pytest_collection_modifyitems"]
