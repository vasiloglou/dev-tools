from dataclasses import dataclass


def east():
    return "e"


def west():
    return "w"


@dataclass(frozen=True)
class Routes:
    back: object
    outbound: object


def invoke(routes):
    return routes.back()


def start():
    return invoke(Routes(west, east))
