handlers = {}


def handler():
    return 3


def register():
    handlers["print"] = handler


def read():
    return handlers.get("print")


def together():
    register()
    return read()
