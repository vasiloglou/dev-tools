"""Test adapter from Gemini write_file to the installed Claude-format guard."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

event = json.load(sys.stdin)
root = Path.cwd().resolve()
inp = event["tool_input"]
target = (root / inp["file_path"]).resolve()
script = root / ".devtools/workflow-routing/prompt.py"
digest = hashlib.sha256(script.read_bytes()).hexdigest()
request = dict(cwd=str(root), hook_event_name="PreToolUse", tool_name="Write",
               tool_input=dict(file_path=str(target), content=inp["content"]))
proc = subprocess.run([sys.executable, "-I", "-B", str(script), "claude", "--guard", digest],
                      input=json.dumps(request), text=True, capture_output=True, check=True)
response = json.loads(proc.stdout or "{}").get("hookSpecificOutput", {})
decision = "deny" if response.get("permissionDecision") == "deny" else "allow"
with Path(os.environ["DVT_NEON_TRACE"]).open("a") as out:
    print(json.dumps(dict(tool=event["tool_name"], target=str(target.relative_to(root)), decision=decision,
                          content_sha256=hashlib.sha256(inp["content"].encode()).hexdigest(), guard=digest)), file=out)
print(json.dumps(dict(decision=decision, reason=response.get("permissionDecisionReason", "fixture allowed"))))
