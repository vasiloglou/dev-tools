"""Render the input text."""


def run(path):
    print(f"rendered {path.read_text().strip()}")
