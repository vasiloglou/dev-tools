from hashlib import sha256
import json
import os
from pathlib import Path
from queue import Queue, Empty
import re
import subprocess
import sys
import threading
import time
import tomllib
import uuid

root, harness = Path(sys.argv[1]), sys.argv[2]
cfg = json.loads((root/f"{harness}.json").read_text())
repo, journal = map(Path, (cfg["repo"], cfg["journal"]))
python = "/opt/homebrew/bin/python3.12"
events = Queue()
message_id = 0
resuming = len(sys.argv) > 3 and sys.argv[3] == 'resume'

def arm(phase):
    subprocess.run([python, cfg["script"], "arm", "--journal", str(journal),
                    "--repo", str(repo), "--milestone", "witness", "--phase", phase], check=True)

def hook(name, session, turn=None, path=None):
    event = {"hook_event_name": name, "cwd": str(repo), "session_id": session,
             "turn_id": turn, "transcript_path": str(path) if path else None}
    trace_root = Path.home()/(".codex/sessions" if harness == "codex" else ".claude/projects")
    subprocess.run([python, cfg["script"], "hook", "--journal", str(journal), "--harness", harness,
                    "--trace-root", str(trace_root)], input=json.dumps(event), text=True, check=True)

def reader(stream):
    for line in stream:
        try:
            events.put(json.loads(line))
        except ValueError:
            pass
    events.put(None)

def send(obj):
    child.stdin.write(json.dumps(obj) + "\n")
    child.stdin.flush()

def consume(predicate, timeout=85):
    deadline=time.monotonic()+timeout
    while time.monotonic()<deadline:
        try:
            item=events.get(timeout=min(1,max(0.01,deadline-time.monotonic())))
        except Empty:
            continue
        if item is None:
            raise RuntimeError("interactive process ended before the expected lifecycle event")
        if predicate(item):
            return item
    raise RuntimeError("interactive lifecycle event timed out")

def request(method, params):
    global message_id
    message_id+=1
    mid=message_id
    send({"id":mid,"method":method,"params":params})
    item=consume(lambda row:row.get("id")==mid and ("result" in row or "error" in row))
    if "error" in item:
        raise RuntimeError(method+" returned protocol error "+str(item["error"].get("code")))
    return item["result"]

def codex_path(thread):
    path=thread.get("path")
    if path and Path(path).is_file():
        return Path(path)
    base=Path.home()/".codex/sessions"
    for found in base.glob(f"*/*/*/rollout-*-{thread['id']}.jsonl"):
        return found
    return None

if resuming:
    saved = json.loads(journal.read_text())["runs"]
    existing_hash = next(row["session"] for row in reversed(saved)
                         if row["phase"] == "phase-2" and row["status"] == "completed")
    if harness == "codex":
        candidates = (Path.home()/".codex/sessions").glob("*/*/*/rollout-*.jsonl")
        for path in candidates:
            try:
                with path.open() as stream:
                    metadata = json.loads(stream.readline()).get("payload", {})
            except (OSError, ValueError):
                continue
            recorded = metadata.get("id")
            if metadata.get("cwd") == str(repo) and isinstance(recorded, str) and (
                sha256(("codex:"+recorded).encode()).hexdigest() == existing_hash
            ):
                existing_session = recorded
                break
        else:
            raise RuntimeError("no matching private Codex witness session")
    else:
        encoded=re.sub(r"[^A-Za-z0-9-]","-",str(repo))
        candidates=(Path.home()/".claude/projects"/encoded).glob("*.jsonl")
        for path in candidates:
            if sha256(("claude:"+path.stem).encode()).hexdigest() == existing_hash:
                existing_session = path.stem
                break
        else:
            raise RuntimeError("no matching private Claude witness session")

if harness == "codex":
    argv=["/opt/homebrew/bin/codex", "-c", "features.hooks=false", "-c", "features.apps=false"]
    path=Path.home()/".codex/config.toml"
    for server in tomllib.loads(path.read_text()).get("mcp_servers",{}) if path.is_file() else ():
        if re.fullmatch(r"[a-zA-Z0-9_-]+",server):
            argv += ["-c", f"mcp_servers.{server}.enabled=false"]
    argv+=["app-server","--stdio"]
else:
    session=existing_session if resuming else str(uuid.uuid4())
    argv=["/opt/homebrew/bin/claude","-p","--input-format","stream-json","--output-format","stream-json",
          "--verbose","--restricted","--safe-mode","--strict-mcp-config","--permission-mode","plan",
          "--tools","","--resume" if resuming else "--session-id",session]
fd=os.open(root/f"{harness}-stream.stderr",os.O_WRONLY|os.O_TRUNC|os.O_CREAT,0o600)
with os.fdopen(fd,"wb") as messages:
    child=subprocess.Popen(argv,cwd=repo,stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=messages,
                           text=True,bufsize=1)
    threading.Thread(target=reader,args=(child.stdout,),daemon=True).start()
    try:
        if harness=="codex":
            request("initialize",{"clientInfo":{"name":"devtools-usage-witness","version":"1.0.0"},
                                  "capabilities":{"experimentalApi":True}})
            send({"method":"initialized"})
            if resuming:
                thread=request("thread/resume",{"threadId":existing_session,"cwd":str(repo),
                                                "approvalPolicy":"never","sandbox":"read-only"})["thread"]
            else:
                thread=request("thread/start",{"cwd":str(repo),"approvalPolicy":"never","sandbox":"read-only",
                                               "ephemeral":False,"model":"gpt-6.2-sol"})["thread"]
            session=thread["id"]
        phases = ("phase-3",) if resuming else ("phase-1","phase-2")
        for number, phase in enumerate(phases,3 if resuming else 1):
            arm(phase)
            prompt=f"Reply with exactly WITNESS_{number}. Do not use tools."
            if harness=="codex":
                turn=request("turn/start",{"threadId":session,"input":[{"type":"text","text":prompt}]})["turn"]["id"]
                hook("UserPromptSubmit",session,turn)
                item=consume(lambda row:row.get("method")=="turn/completed"
                             and row.get("params",{}).get("turn",{}).get("id")==turn)
                closed=item["params"]["turn"]["status"]
                hook("Stop" if closed=="completed" else "StopFailure",session,turn,codex_path(thread))
            else:
                hook("UserPromptSubmit",session)
                send({"type":"user","session_id":session,"parent_tool_use_id":None,
                      "message":{"role":"user","content":[{"type":"text","text":prompt}]}})
                result=consume(lambda row:row.get("type")=="result")
                if result.get("session_id") != session:
                    raise RuntimeError("interactive Claude result did not match the declared session")
                style=re.sub(r"[^A-Za-z0-9-]","-",str(repo))
                trace=Path.home()/".claude/projects"/style/(session+".jsonl")
                hook("StopFailure" if result.get("is_error") else "Stop",session,path=trace)
        data=json.loads(journal.read_text())
        recent=[row for row in data["runs"] if row["phase"] in phases][-len(phases):]
        for row in recent:
            print(harness,row["phase"],row["status"],row["measurement"],len(row["observations"]),flush=True)
        if len(recent)!=len(phases) or any(row["status"]!="completed" or not row["observations"] for row in recent):
            raise RuntimeError("phase crossing has incomplete captured evidence")
    finally:
        child.stdin.close()
        try: child.wait(timeout=3)
        except subprocess.TimeoutExpired:
            child.terminate()
            try: child.wait(timeout=3)
            except subprocess.TimeoutExpired:
                child.kill()
