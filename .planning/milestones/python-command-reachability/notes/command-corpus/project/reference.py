"""Independent reference launcher for the paper entry point."""

from pathlib import Path
import site
import sys

installed = {Path(path).resolve() for path in site.getsitepackages()}
source = str(Path(__file__).resolve().parent / "src")
for index, path in enumerate(sys.path):
    if Path(path).resolve() in installed:
        sys.path.insert(index, source)
        break
else:
    sys.path.append(source)
from paper.cli import main

if __name__ == "__main__":
    sys.argv[0] = "paper"
    sys.exit(main())
