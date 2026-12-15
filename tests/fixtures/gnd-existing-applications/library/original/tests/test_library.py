"""Run with the standard library alone from the application root."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class LibraryTest(unittest.TestCase):
    def check_cli(self, command, loan, code, out, err=""):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "loan.json"
            data = json.dumps(loan).encode()
            path.write_bytes(data)
            result = subprocess.run(
                [sys.executable, "-E", "-B", *(["-S"] if sys.flags.no_site else []),
                 "src/library.py", command, path],
                cwd=Path(__file__).resolve().parents[1], capture_output=True, text=True,
            )
            self.assertEqual((result.returncode, result.stdout, result.stderr), (code, out, err))
            self.assertEqual(path.read_bytes(), data)

    def test_renewal(self):
        for reserved in (False, True):
            loan = {"id": "L7", "reserved": reserved}
            self.check_cli("renew", dict(loan, overdue=False), 0, "renewed L7\n")
            self.check_cli("renew", dict(loan, overdue=True), 1, "denied overdue\n")

    def test_summary(self):
        self.check_cli("summary", {"id": "L7", "reserved": True, "overdue": False},
                       0, "L7 reserved\n")

    def test_invalid(self):
        self.check_cli("renew", {"id": "L7", "reserved": True}, 2, "", "invalid loan\n")


if __name__ == "__main__":
    unittest.main()
