from books.stops.policy import DAILY_LIMIT
from books.stops.offers import ask_limit


def budget_reached(spent):
    return ask_limit(spent) is not None
