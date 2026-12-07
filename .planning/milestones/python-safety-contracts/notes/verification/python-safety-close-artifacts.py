"""Check numbered-record evidence against current or retained historical bytes."""
from hashlib import sha256
from pathlib import Path
import subprocess

root = Path('.planning/milestones/python-safety-contracts')
plan_path = str(root / 'notes/python-safety-contracts-plan.md')
historical = {
    ('001-plan.md', plan_path): root / 'notes/python-safety-contracts-plan-approved-baseline.md',
    ('001-plan.md', str(root / 'notes/phase-1-spec.md')): root / 'notes/phase-1-spec-reviewed-draft.md',
    ('002-plan.md', plan_path): '92c5717',
    ('008-phase-3-spec.md', 'tests/test_python_contracts.py'): 'a8af3dc',
    ('010-phase-4-spec.md', 'tests/test_python_safety_workflow.py'): '850bd4a',
    ('015-phase-6.md', 'docs/adopt.html'): '379557c',
}
count = 0
for record in sorted(root.glob('[0-9]*.md')):
    artifact = None
    for line in record.read_text().splitlines():
        if line.startswith('  - path: '):
            artifact = line.removeprefix('  - path: ')
        if not line.startswith('    sha256: '):
            continue
        assert artifact, record
        expected = line.removeprefix('    sha256: ')
        alternate = historical.get((record.name, artifact))
        if isinstance(alternate, str):
            data = subprocess.check_output(['git', 'show', f'{alternate}:{artifact}'])
        else:
            data = (alternate or Path(artifact)).read_bytes()
        assert sha256(data).hexdigest() == expected, (record, artifact, expected)
        artifact = None
        count += 1
print(f'Verified {count} artifact bindings, including {len(historical)} preserved historical versions.')
