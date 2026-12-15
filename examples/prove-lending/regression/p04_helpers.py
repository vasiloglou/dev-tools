"""Check the reviewed wrong-desk and same-desk cases from prove.md section 4."""
import os
from subjects import checkout


def verify(payload, expected):
    subject = os.environ["CHECKOUT_SUBJECT"]
    if subject not in ("reference", "ignore-branch"):
        raise ValueError("unknown subject")
    observed = checkout(payload, ignore_branch=subject == "ignore-branch")
    if observed != expected:
        raise AssertionError(f"expected {expected}, observed {observed}")
