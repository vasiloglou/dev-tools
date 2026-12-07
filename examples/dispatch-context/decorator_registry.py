HANDLERS = {}

def register(name):
    def add(handler):
        HANDLERS[name] = handler
        return handler
    return add

@register("double")
def double(value):
    return value * 2

@register("increment")
def increment(value):
    return value + 1

def run(name, value, fallback):
    HANDLERS[name](value)
    return getattr(fallback, name)(value)
