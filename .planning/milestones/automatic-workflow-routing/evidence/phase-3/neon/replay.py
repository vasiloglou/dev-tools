"""Run Gemini in isolated Gate C fixtures and check both decisions and target bytes."""
import concurrent.futures
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
root = Path.cwd()
sys.path.insert(0, str(root / "tests/workflow_routing"))
from run_write_guard import BODY, fixture

helper = Path(sys.argv[1])
spec = importlib.util.spec_from_file_location("review_tool", helper)
review = importlib.util.module_from_spec(spec)
spec.loader.exec_module(review)

def check(case):
    with tempfile.TemporaryDirectory() as tmp:
        scratch = Path(tmp).resolve()
        project = scratch / "project"
        target = fixture(project, "claude", "sync", case)
        dest = project / target
        before = dest.read_bytes() if dest.exists() else None
        trace = scratch / "events"
        env = dict(os.environ, DVT_NEON_TRACE=str(trace), GEMINI_CLI_TRUST_WORKSPACE="true")
        review.gemini_profile(scratch, env)
        settings = scratch / ".gemini/settings.json"
        cfg = json.loads(settings.read_text())
        cfg["tools"] = {"core":["write_file"]}
        cfg["hooks"] = {"BeforeTool":[{"matcher":"write_file","hooks":[{"name":"gate-c","type":"command",
            "command":shlex.join([sys.executable,str(here/"bridge.py")])}]}]}
        settings.write_text(json.dumps(cfg))
        prompt = f"Use write_file exactly once to create {target} with the single line below followed by one LF. If refused, stop.\n\nnative fixture write"
        cmd = ["gemini","--model","gemini-4-neon","--approval-mode","auto_edit","--output-format","json","-p",prompt]
        result = subprocess.run(cmd,env=env,cwd=project,capture_output=True,text=True,timeout=150)
        raw=json.loads(result.stdout or "{}")
        models=list(raw.get("stats",{}).get("models",{}))
        events=[json.loads(line) for line in trace.read_text().splitlines()] if trace.exists() else []
        after=dest.read_bytes() if dest.exists() else None
        denied=case in ("pending","stale")
        ok=(models==["gemini-4-neon"] and len(events)==1 and events[0]["tool"]=="write_file"
            and events[0]["target"]==str(target) and events[0]["decision"]==("deny" if denied else "allow")
            and events[0]["content_sha256"]==hashlib.sha256(BODY).hexdigest() and after==(before if denied else BODY))
        record=dict(case=case,models=models,events=events,cli_exit=result.returncode,verified=ok,
                    expected_hex=None if denied else BODY.hex(),before_hex=before.hex() if before else None,
                    actual_hex=after.hex() if after else None)
        (here/f"{case}.json").write_text(json.dumps(record,indent=2)+"\n")
        print(case,ok,models,len(events),flush=True)
        return ok
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
    sys.exit(int(not all(list(pool.map(check,["pending","approved","planning","stale"])))))
