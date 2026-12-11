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
    d=json.loads(record('U1',['python','../control/evaluate.py'],app,0).stdout)
    assert d['status']=='unresolved' and d['plan']=='incomplete'


with tempfile.TemporaryDirectory() as tmp:
    work=Path(tmp)
    shutil.copytree(ROOT/'evidence/control', work/'control')
    run(work)
