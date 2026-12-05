def bridge():
    return leaf()


def leaf():
    return 7


def invoke(callback):
    return callback()


def cycle_left(callback, count):
    if count > 0:
        return cycle_right(callback, count - 1)


def cycle_right(callback, count):
    callback()
    return cycle_left(callback, count)
