def source():
    return ()

def accept(item):
    return bool(item)

def rescue():
    return 1

def delayed():
    return (item for item in source() if accept(item))

def guarded():
    try:
        return int("x")
    except ValueError:
        return rescue()
