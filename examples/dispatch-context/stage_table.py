def trim(value):
    return value.strip()

def uppercase(value):
    return value.upper()

STAGES = {"trim": trim, "uppercase": uppercase}

def dispatch(name, value):
    return STAGES[name](value)

def run(name, value, fallback):
    dispatch(name, value)
    return getattr(fallback, name)(value)
