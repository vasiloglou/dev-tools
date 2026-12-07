"""Independent reference launcher for the paper entry point."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
from paper.cli import main

if __name__ == "__main__":
    sys.argv[0] = "paper"
    sys.exit(main())
