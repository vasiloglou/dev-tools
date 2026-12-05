from .work import route, apply


def start():
    return route()


def dispatch(callback):
    return apply(callback)


def inspect_receiver(obj):
    return obj.m()
