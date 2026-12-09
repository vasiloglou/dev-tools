"""Run the delivered ontology snapshot command from a development checkout."""

from pathlib import Path
import runpy


if __name__ == "__main__":
    runpy.run_path(str(Path(__file__).resolve().parents[1] /
                       "skills/components/scripts/ontology_snapshot.py"), run_name="__main__")
