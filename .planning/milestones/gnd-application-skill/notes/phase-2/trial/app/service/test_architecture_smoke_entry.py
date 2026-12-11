"""Smoke rows declared in architecture.contract.yaml, run by gnd.archsmoke."""
from gnd.archsmoke import build_smoke_module

test_smoke, test_smoke_declares_rows, _smoke_floor = build_smoke_module(__file__)
