from .steps import bridge, invoke


def entry():
    return bridge()


def alternate(callback):
    return invoke(callback)


def receiver_root(obj):
    return obj.m()
