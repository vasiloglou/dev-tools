"""Search-rule verdicts for records shared by multiple files or briefs."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

import pytest

GND_REVISION = json.loads((Path(__file__).resolve().parents[1] / "devtools/toolchain.json").read_bytes())["gnd-revision"]
CHECKER = Path(__file__).resolve().parents[1] / "skills/components/scripts/rules_check.py"


def check(root, facts, *, env=None):
    packet = root / "changes.json"
    packet.write_text(json.dumps({"comparisons": [{"label": "staged", "head": facts}]}))
    return subprocess.run([sys.executable, CHECKER, "--root", root, "check", "--search", packet],
                          capture_output=True, text=True, env=env)


@pytest.mark.skipif(not shutil.which("gnd"), reason="requires GND")
def test_override_excuses_only_the_named_file_when_a_decision_lost_its_receipt(tmp_path):
    # Both files are assigned and grew in this view. The decision cites a missing receipt.
    paths = [{"path": p} for p in ("src/a.py", "src/b.py")]
    facts = {"module": paths, "grown": paths, "assigned": paths,
             "decision_file": [dict(p, decision="design") for p in paths],
             "decision_receipt": [{"decision": "design", "receipt": "missing"}],
             "overridden": paths[:1]}
    partly = check(tmp_path, facts)
    assert partly.returncode == 1
    assert "src/b.py" in partly.stdout and "src/a.py" not in partly.stdout
    facts["overridden"] = paths
    covered = check(tmp_path, facts)
    assert covered.returncode == 0, covered.stdout + covered.stderr
    # When that same decision is sent in a brief, the receipt is still required.
    facts.update(brief=[{"brief": "task"}], brief_decision=[{"brief": "task", "decision": "design"}],
                 known_decision=[{"decision": "design"}], allowed=[dict(p, brief="task") for p in paths])
    brief = check(tmp_path, facts)
    assert brief.returncode == 1 and "cited_receipt_exists" in brief.stdout


def test_unusable_judge_report_names_the_required_installation(tmp_path):
    judge = tmp_path / "gnd"
    judge.write_text(f"#!{sys.executable}\nprint('{{\"exit_code\": 0, \"schema_version\": 17, \"verdicts\": []}}')\n")
    judge.chmod(0o755)
    result = check(tmp_path, {"module": [{"path": "src/a.py"}]}, env=dict(os.environ, PATH=str(tmp_path)))
    assert result.returncode == 2 and "no verdict" in result.stderr
    assert "install" in result.stderr and GND_REVISION[:8] in result.stderr
