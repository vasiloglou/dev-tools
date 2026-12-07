"""Forwarding decorator acceptance controls."""

from functools import wraps


def handler():
    pass


def relay(captured):
    @wraps(captured)
    def wrapper(*args, **kwargs):
        return captured(*args, **kwargs)
    return wrapper


def guarded(captured):
    def wrapper(*args, **kwargs):
        if not kwargs.get("done", False):
            return None
        return captured(*args, **kwargs)
    return wrapper


def never(captured):
    @wraps(captured)
    def wrapper(*args, **kwargs):
        return None
    return wrapper


def rebound(captured):
    def wrapper(*args, **kwargs):
        captured = None
        return captured(*args, **kwargs)
    return wrapper


@relay
def packaged(value, *, done=False):
    handler()


def wrapped_route():
    return packaged("sample", done=True)
