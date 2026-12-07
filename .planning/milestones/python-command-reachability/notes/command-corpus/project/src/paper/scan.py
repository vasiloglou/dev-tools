"""Count the words in the input."""


def run(path):
    print(f"scanned {len(path.read_text().split())} words")
    return 0
