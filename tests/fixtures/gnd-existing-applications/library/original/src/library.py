import json
from pathlib import Path
import sys

from summary import summary


def main(argv):
    try:
        command, path = argv
        loan = json.loads(Path(path).read_bytes())
        if (command not in ("renew", "summary") or not isinstance(loan["id"], str)
                or not loan["id"] or type(loan["overdue"]) is not bool
                or type(loan["reserved"]) is not bool):
            raise ValueError
    except (KeyError, TypeError, ValueError, OSError):
        print("invalid loan", file=sys.stderr)
        return 2
    if command == "summary":
        print(summary(loan))
        return 0

    from renewal import renew
    try:
        code, message = renew(loan)
    except RuntimeError:
        print("renewal unavailable", file=sys.stderr)
        return 2
    print(message)
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
