from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
HEADER = HERE / "header.py"
BODY = HERE / "body.py"


def plain():
    return "plain"


def rich():
    return "rich"


@dataclass(frozen=True)
class Styles:
    first: object
    second: object


def choose(styles):
    return styles.second()


def load(path):
    from runpy import run_path
    return run_path(str(path))


def render():
    for path in (HEADER, BODY):
        if not path.is_file():
            raise FileNotFoundError(path)
    load(BODY)
    return choose(Styles(plain, rich))
