"""From a trial copy, rebuild, check conformance and test the actual entry point."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent.parent
LOG = Path(sys.argv[1]).resolve()
LOG.mkdir(parents=True, exist_ok=True)
ENV = dict(os.environ, PATH=str(Path(sys.executable).parent) + os.pathsep + os.environ['PATH'], PYTHONDONTWRITEBYTECODE="1")
ENV.pop("PYTHONPATH", None)


def record(name, cmd, cwd, expected):
    result = subprocess.run(cmd, cwd=cwd, env=ENV, capture_output=True, text=True)
    for suffix, data in [('stdout', result.stdout), ('stderr', result.stderr)]:
        (LOG / (name + '.' + suffix)).write_text(data)
    meta = dict(cwd=cwd.name, argv=cmd, exit=result.returncode, expected=expected)
    (LOG / (name + '.command.json')).write_text(json.dumps(meta, indent=2) + '\n')
    print(f'{name}: {result.returncode} (expected {expected})', flush=True)
    assert result.returncode == expected, (name, result.stderr)
    return result


def snapshot(path):
    return {p.relative_to(path).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in path.rglob('*') if p.is_file()}


def guard_cases(app):
    # Run each injection in its own CLI process with the same real transition.
    cases = [
        ('noisy-denial', 'return False', 1),
        ('noisy-admit', 'return True', 0),
        ('provider-exit', 'raise SystemExit(0)', 2),
        ('factory-exit', 'raise SystemExit(0)', 2),
        ('factory-error', "raise RuntimeError('roster offline')", 2),
        ('provider-interrupt', 'raise KeyboardInterrupt', None),
    ]
    for name, action, expected in cases:
        factory_failure = name.startswith('factory-')
        body = """import os, sys
from service.badge import main
def factory(path):
    print("opening roster", file=sys.stderr)
"""
        if factory_failure:
            body += f"    {action}\n"
        else:
            body += f'''    def lookup(*, person):
        assert person == "Ada"
        os.write(1, b'{{"entry":{{"person":"Ada"}}}}\\n')
        print(17)
        {action}
    return lookup
'''
        if expected is None:
            # Confirm the interrupt reaches the caller after the descriptors are restored.
            body += 'try:\n    main(provider_factory=factory)\nexcept KeyboardInterrupt:\n    print("interrupted", file=sys.stderr)\n    sys.exit(130)'
        else:
            body += 'sys.exit(main(provider_factory=factory))'
        before = snapshot(app)
        r = record(name, ['python', '-c', body, '--native', 'fixtures/native.json',
                          '--person', 'Ada'], app, 130 if expected is None else expected)
        assert before == snapshot(app)
        if expected is None:
            assert r.stdout == '' and r.stderr == 'interrupted\n'
            continue
        assert r.stdout == ('{"entry": {"person": "Ada"}}\n' if expected == 0 else '')
        audit = json.loads(r.stderr)
        assert audit['diagnostics'] == ('opening roster\n' if factory_failure else
                                        'opening roster\n{"entry":{"person":"Ada"}}\n17\n')
        calls = audit['lookups']
        assert len(calls) == (0 if factory_failure else 1)
        if calls:
            assert calls[0]['bindings'] == {'person': 'Ada'}
        if expected == 2:
            assert audit['status'] == 'unavailable' and audit['transition_report'] is None
            assert audit['diagnostic'] == ('factory_exception' if factory_failure else 'provider_exception')
            detail = audit['detail'] if factory_failure else f"{calls[0]['error_type']}: {calls[0]['error']}"
            assert detail == ('RuntimeError: roster offline' if name == 'factory-error' else 'SystemExit: 0')
        else:
            assert calls[0]['result'] is (expected == 0)
            report = audit['transition_report']
            assert report['outcome'] == ('accepted' if expected == 0 else 'violated')
            assert report['exit_code'] == expected and report['acceptance_ready'] is (expected == 0)
            if expected == 1:
                assert [v['obligation'] for v in audit['failed_preconditions']] == ['requires_current_membership']


def run(work):
    app = work / "app"
    shutil.copytree(ROOT / 'app', app)
    pin = record("pin", ["python", "-c", "from importlib.metadata import distribution; print(distribution('get-nick-done').read_text('direct_url.json'))"], app, 0)
    info = json.loads(pin.stdout)
    assert info["url"] == "https://github.com/vasiloglou/gnd-public" and info["vcs_info"]["commit_id"] == "391db8dea8f0fd488d1e07fce7fae34d3579bb52"
    gen = work / 'generation'
    gen.mkdir()
    shutil.copy2(app/'model.orm.yaml', gen)
    record("validate", ["gnd", "validate", "model.orm.yaml"], gen, 0)
    record("generate", ["gnd", "codegen", "model.orm.yaml", "--out", "service"], gen, 0)
    manifest = (gen/'service/.gnd-codegen.json').read_bytes()
    assert manifest == (app/'service/.gnd-codegen.json').read_bytes()
    (LOG/'manifest.json').write_bytes(manifest)
    for name, directory in [('initial-conformance',gen),('finished-conformance',app)]:
        r = record(name, ['gnd','conformance','model.orm.yaml','service','--format','json'], directory, 0)
        d=json.loads(r.stdout)
        assert not d['findings'] and len(d['assertions']) == 4 and all(a['ran'] is True for a in d['assertions'])
    r=record('population',['gnd','verify','model.orm.yaml','fixtures/native.json','--no-extraction','--format','json'], app, 0)
    d=json.loads(r.stdout)
    assert d['coverage']['entry']=={'declared':'declared','facts':0} and d['outcome']=='accepted' and d['verdicts']==[]
    def case(name, *, expected=0, result=True, diagnostic=None, obligation=None,
             native='native', person=True, roster='active', provider='fixture'):
        flags=['--native',f'fixtures/{native}.json']
        if person:
            flags += ['--person','Ada']
        if roster:
            flags += ['--roster',f'fixtures/{roster}.json']
        cmd=['python','-m','service.badge']
        if provider != 'fixture':
            factory={'missing':'None','integer':'lambda path: lambda *, person: 1'}[provider]
            cmd=['python','-c',f'from service.badge import main; raise SystemExit(main(provider_factory={factory}))']
        before=snapshot(app)
        r=record(name,cmd+flags,app,expected)
        assert before == snapshot(app)
        audit=json.loads(r.stderr)
        call,=audit['lookups']
        assert call['fact_type']=='rostered' and call['role_types']=={'person':'person'}
        assert call['bindings']==({'person':'Ada'} if person else {})
        report=audit['transition_report']
        if expected == 2:
            assert audit['status']=='unavailable' and audit['diagnostic']==diagnostic and report is None and r.stdout==''
            if name == 'unreadable':
                assert 'fixtures/nonexistent.json' in call['error']
            if name == 'malformed-roster':
                assert (call['error_type'], call['error']) == ('ValueError', 'Expected an array of person names')
            if provider=='integer':
                assert call['invalid_result_repr']=='1' and call['result_type']=='int'
            return
        assert call['result'] is result and 'rostered' not in audit['pre']['population']['covers']
        assert audit['pre']['facts']['rostered']==([{'person':'Ada'}] if result else [])
        assert audit['pre']['facts']['entry']==[] and report['exit_code']==expected
        assert report['acceptance_ready'] is (expected==0)
        if expected==1:
            assert report['outcome']=='violated' and r.stdout==''
            assert [v['obligation'] for v in audit['failed_preconditions']]==[obligation]
        else:
            assert report['outcome']=='accepted' and json.loads(r.stdout)=={'entry':{'person':'Ada'}}
    active=app/'fixtures/active.json'
    shutil.copyfile(app/'fixtures/on.json',active)
    case('admit')
    shutil.copyfile(app/'fixtures/off.json',active)
    case('roster-denial',expected=1,result=False,obligation='requires_current_membership')
    shutil.copyfile(app/'fixtures/on.json',active)
    case('restored')
    case('native-denial',expected=1,native='unenrolled',obligation='requires_enrollment')
    case('missing-provider',expected=2,provider='missing',diagnostic='missing_provider')
    case('missing-person',expected=2,person=False,diagnostic='missing_or_invalid_role_binding')
    case('missing-source',expected=2,roster=None,diagnostic='missing_source')
    case('unreadable',expected=2,roster='nonexistent',diagnostic='provider_exception')
    case('integer',expected=2,provider='integer',diagnostic='non_boolean')
    case('malformed-roster', expected=2, roster='malformed', diagnostic='provider_exception')
    before = snapshot(app)
    usage = record('invalid-arguments', ['python', '-m', 'service.badge'], app, 2)
    assert usage.stdout == ''
    assert json.loads(usage.stderr) == {
        'status': 'unavailable', 'diagnostic': 'invalid_arguments',
        'detail': 'the following arguments are required: --native',
        'lookups': [], 'transition_report': None,
    }
    help_result = record('help', ['python', '-m', 'service.badge', '--help'], app, 0)
    assert help_result.stdout.startswith('usage:') and '--native' in help_result.stdout
    assert help_result.stderr == '' and before == snapshot(app)
    guard_cases(app)


with tempfile.TemporaryDirectory() as tmp:
    control = Path(tmp) / "control"
    shutil.copytree(ROOT / "evidence/control", control)
    for name, request, band in [('U1', 'extension', 1), ('bound-membership', 'membership', 0)]:
        r = record(name, ['python', '-IS', 'evaluate.py', 'capabilities.json', request + '.json'],
                   control, band)
        result = json.loads(r.stdout)
        assert r.stderr == ''
        assert result['request'] == json.loads((control / (request + '.json')).read_text())
        assert result['unresolved'] == (['U1'] if band else [])
        assert result['verdict'] == ('incomplete' if band else 'supported')
        assert result['issues'] == (['unbound required input: String person',
                                     'requested all String person, service returns Boolean'] if band else [])

with tempfile.TemporaryDirectory() as tmp:
    run(Path(tmp))
