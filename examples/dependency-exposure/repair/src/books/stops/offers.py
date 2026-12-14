from books.stops.policy import DAILY_LIMIT


def ask_limit(spent):
    return "Ask the bookseller" if spent >= DAILY_LIMIT else None
