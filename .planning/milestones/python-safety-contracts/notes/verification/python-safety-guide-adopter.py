"""Replay the exact project and manifest in the Phase 6 GitHub Pages guide."""
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

ROOT = Path.cwd()

class Examples(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.active = False
        self.blocks = []
        self.feed(path.read_text())

    def handle_starttag(self, tag, attrs):
        if tag == 'pre':
            self.active = True
            self.blocks.append('')

    def handle_endtag(self, tag):
        if tag == 'pre':
            self.active = False

    def handle_data(self, data):
        if self.active:
            self.blocks[-1] += data

examples = Examples(ROOT / 'docs/python-safety-contracts.html').blocks

def example(prefix):
    block, = [block for block in examples if block.startswith(prefix)]
    return block

with tempfile.TemporaryDirectory(prefix='python-safety-guide-') as directory:
    repo = Path(directory)
    python = sys.executable

    def run(*argv, expected=0):
        result = subprocess.run(argv, cwd=repo, capture_output=True, text=True, timeout=30)
        assert result.returncode == expected, (argv, result.returncode, result.stdout, result.stderr)
        return result.stdout

    def commit(message):
        run('git', 'add', '.')
        run('git', 'commit', '-qm', message)

    def report(*argv, expected=0):
        return json.loads(run(python, *argv, expected=expected))

    run('git', 'init', '-qb', 'main')
    run('git', 'config', 'user.name', 'Guide example')
    run('git', 'config', 'user.email', 'guide@example.invalid')
    run('git', 'config', 'core.hooksPath', str(repo / '.hooks-unused'))
    for name in ('app', 'tests', '.devtools'):
        (repo / name).mkdir()
    helper = repo / 'app/helper.py'
    helper.write_text(example('# app/helper.py') + '\n')
    (repo / 'tests/test_contract.py').write_text(example('# tests/test_contract.py') + '\n')
    (repo / 'tests/data.txt').write_text('accepted\n')
    commit('Project before adoption')
    run('git', 'update-ref', 'refs/remotes/origin/main', 'HEAD')
    run('git', 'switch', '-qc', 'trial')
    external = str(ROOT / 'skills/commit-checks/scripts/python_contracts.py')
    installed = str(repo / '.devtools/commit-checks/scripts/python_contracts.py')
    compare = ('compare', '--target', 'origin/main', '--head', 'HEAD', '--python', python)
    assert report(external, *compare)['status'] == 'disabled'
    (repo / '.devtools/python-safety.json').write_text(example('{\n  "version": 1,\n  "contracts": [') + '\n')
    run(python, str(ROOT / 'plugins/dvtp/skills/commit-checks/scripts/install.py'), '--root', str(repo), '--prepare-manual')
    commit('Propose the guide manifest and install the runner')
    installed_trial = report(installed, *compare)
    assert (installed_trial['status'], installed_trial['cases'][0]['result']) == ('trial','satisfied')
    assert report(external, *compare)['cases'][0]['result'] == 'satisfied'
    run('git', 'update-ref', 'refs/remotes/origin/main', 'HEAD')
    state = ('--target', 'origin/main', '--state', 'PHASE-SAFETY-START.json', '--trusted')
    report(installed, 'begin', *state)
    helper.write_text('VALUE = 4\n')
    run('git', 'add', 'app/helper.py')
    failed = report(installed, 'phase', *state, '--python', python, expected=1)
    assert (failed['status'], failed['cases'][0]['result']) == ('enforced','violation')
    helper.write_text('VALUE = 3  # corrected\n')
    run('git', 'add', 'app/helper.py')
    green = report(installed, 'phase', *state, '--python', python)
    assert (green['status'], green['cases'][0]['result']) == ('enforced','satisfied')
    print('Exact guide illustration: disabled 0, trial satisfied 0, staged enforced violation 1, staged corrected replay 0.')

    manual = repo / '.manual'
    manual.mkdir()
    repo = manual
    run('git', 'init', '-qb', 'main')
    run('git', 'config', 'user.name', 'Guide example')
    run('git', 'config', 'user.email', 'guide@example.invalid')
    run('git', 'config', 'core.hooksPath', str(repo / '.hooks-unused'))
    for name in ('app', 'tests', '.devtools'):
        (repo / name).mkdir()
    helper = repo / 'app/helper.py'
    helper.write_text(example('# app/helper.py') + '\n')
    (repo / 'tests/test_contract.py').write_text(example('# tests/test_contract.py') + '\n')
    (repo / 'tests/data.txt').write_text('accepted\n')
    (repo / '.devtools/python-safety.json').write_text(example('{\n  "version": 1,\n  "contracts": [') + '\n')
    setup = example('INSTALLER="$DEVTOOLS_RELEASE')
    env = os.environ | {'DEVTOOLS_RELEASE': str(ROOT / 'plugins/dvtp')}
    prepared = subprocess.run(['sh', '-eu', '-c', setup], capture_output=True, text=True, cwd=repo, env=env, timeout=30)
    assert prepared.returncode == 0, prepared.stderr + prepared.stdout
    start = '.planning/SAFETY-START.json'
    checkpoint = '.planning/SAFETY-REPORT.json'
    verification = ('--target', 'base', '--state', start, '--python', python, '--trusted')
    helper.write_text('VALUE = 4\n')
    assert 'Stage <code>app/helper.py</code> and <code>.planning/SAFETY-START.json</code>' in (ROOT / 'docs/python-safety-contracts.html').read_text()
    run('git', 'add', '--', 'app/helper.py', start)
    run('git', 'commit', '-qm', 'Seed regression and preserve the original start file')
    failed = report(external, 'phase', *verification, '--output', checkpoint, expected=1)
    assert failed['cases'][0]['result'] == 'violation'
    failed['cases'][0]['result'] = 'satisfied'
    (repo / checkpoint).write_text(json.dumps(failed) + '\n')
    run('git', 'add', '--', checkpoint)
    run('git', 'commit', '-qm', 'Save seed checkpoint')
    run('git', 'branch', '-m', 'renamed')
    source = repo
    fresh = repo / '.fresh'
    run('git', 'clone', '-q', str(source), str(fresh))
    repo = fresh
    run('git', 'branch', 'base', 'origin/base')
    assert (repo / start).is_file() and (repo / checkpoint).is_file()
    observed = report(external, 'phase', *verification, '--prior', checkpoint, '--inspect', expected=2)
    assert 'restore' in observed['reason']
    run('git', 'fetch', '-q', str(source), '+refs/devtools/reach-start/*:refs/devtools/reach-start/*')
    observed = report(external, 'phase', *verification, '--prior', checkpoint, '--inspect', expected=2)
    assert observed['cases'][0]['result'] == 'unverified'
    live = report(external, 'phase', *verification, '--prior', checkpoint, expected=1)
    assert live['cases'][0]['result'] == 'violation'
    env = os.environ | {'RUNNER': external, 'TEST_PYTHON': python}
    snippet = example('# run from the disposable clone after restoring the start ref')
    repaired = subprocess.run(['sh', '-eu', '-c', snippet], capture_output=True, text=True, cwd=repo, env=env, timeout=30)
    assert repaired.returncode == 0, repaired.stderr + repaired.stdout
    final = json.loads(repaired.stdout)
    assert (final['selected'], final['cases'][0]['result']) == (1, 'satisfied')
    print('Exact guide correction in the same fresh checkout: missing ref 2, inspection 2, live violation 1, staged correction selected and satisfied 0.')
