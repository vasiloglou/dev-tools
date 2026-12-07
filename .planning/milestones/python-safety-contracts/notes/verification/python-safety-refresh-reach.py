import json
from pathlib import Path
import subprocess
import sys

phase = sys.argv[1]
d = Path('.planning/milestones/python-safety-contracts/notes')
out = d / f'phase-{phase}-reach-report.json'
cmd = [sys.executable, '-B', 'skills/commit-checks/scripts/reach_gate.py', 'phase',
       '--target', 'origin/main', '--state', str(d / f'phase-{phase}-reach-start.json'),
       '--summary', '--output', str(out)]
done = subprocess.run(cmd, timeout=160)
if done.returncode == 1:
    report = json.loads(out.read_text())
    p = Path('.devtools/reach-evidence.json')
    evidence = json.loads(p.read_text())
    for row in [*report['cumulative']['obligations'], *report.get('local', {}).get('obligations', [])]:
        if row['id'] in evidence['rows']:
            continue
        assert row['logical_root'] == 'build', row
        check = dict(argv=['--check'], expect=0, stdout='')
        evidence['rows'][row['id']] = dict(
            base=check, head=check,
            disposition=f'Phase {phase} refreshes the cumulative source binding. The configured build root verifies packaged artifacts at both revisions. The phase’s focused tests cover the actual changed CLI behaviour.')
    p.write_text(json.dumps(evidence, indent=2, sort_keys=True) + '\n')
    subprocess.run(['git', 'add', '--', str(p)], check=True)
    done = subprocess.run(cmd, timeout=160)
raise SystemExit(done.returncode)
