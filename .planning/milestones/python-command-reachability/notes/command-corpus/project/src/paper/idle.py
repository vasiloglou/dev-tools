"""Load a module without calling its handler."""


def run(path):
    raise AssertionError("idle handler should not execute")
