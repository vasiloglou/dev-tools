def route():
    return value()


def value():
    return 7


def apply(callback):
    return callback()


def turn(callback, count):
    if count > 0:
        return repeat(callback, count - 1)


def repeat(callback, count):
    callback()
    return turn(callback, count)
