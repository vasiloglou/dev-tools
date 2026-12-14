from books.stops.policy import DAILY_LIMIT


def budget_reached(spent):
    return spent >= DAILY_LIMIT
