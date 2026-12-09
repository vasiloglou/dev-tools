import concurrent.futures
import fcntl
import hashlib
import json
import os
import re
import runpy
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[4]
m = runpy.run_path(str(root / "skills/milestone/process-phase/scripts/review_tool.py"))
home = Path.home() / ".local/state/dev-tools/review-panel-synthetic-v1"
routes = json.loads((home / "routes.json").read_bytes())
ledger = home / "native-campaign.jsonl"

def record(event, *, reserve=False):
    with ledger.open("a+", encoding="utf-8") as journal:
        fcntl.flock(journal, fcntl.LOCK_EX)
        journal.seek(0)
        rows = [json.loads(line) for line in journal]
        if reserve:
            voided = {row["id"] for row in rows if row["event"] == "pre_dispatch_refusal"}
            sends = [row for row in rows if row["event"] == "start" and row["id"] not in voided]
            extra = (event["id"] == "verification-full-deepseek-retry"
                     and event["model"] == "gemini-3-flash-preview" and event["effort"] == "high"
                     and event["sha256"] == "975ef89a4c1fdb7195d2b9af589bb86e9faa28d4fc3095247c0d591a351017b7"
                     and any(row["event"] == "owner_grant" and row["id"] == event["id"] for row in rows))
            if len(sends) >= 28 + int(extra) or any(row["id"] == event["id"] for row in sends):
                raise RuntimeError("one-use campaign slot unavailable")
        journal.write(json.dumps(event) + "\n")
        journal.flush()
        os.fsync(journal.fileno())

def invoke(seat, route, packet, purpose):
    driver = route.get("cli_driver", seat)
    model = route["model"]
    effort = route["effort"][packet.profile]
    key = f"{purpose}-{packet.profile}-{seat}" + ("-retry" if os.environ.get("DVT_NATIVE_RETRY") == "1" else "")
    base = {"id": key, "driver": driver, "model": model, "effort": effort, "sha256": packet.sha256}
    result = {"event": "result", **base}
    try:
        with tempfile.TemporaryDirectory(prefix="dvt-native-panel-") as dirname:
            scratch = Path(dirname)
            env = {k: os.environ[k] for k in ("HOME", "PATH", "USER", "LOGNAME", "LANG", "TERM") if k in os.environ}
            env["TMPDIR"] = dirname
            pin = m["RoutePin"](seat, "cli", route["endpoint"], None, model, "native-sign-in",
                                route["version"], "a"*64, "b"*64, "c"*64, 20000,
                                cli_driver=route.get("cli_driver", ""))
            args, config = m["panel_cli_recipe"](pin, packet.profile, scratch)
            executable = Path(route["executable"])
            if hashlib.file_digest(executable.open("rb"), "sha256").hexdigest() != route["executable_sha256"]:
                raise RuntimeError("installed binary drift")
            payload = packet.payload.decode()
            if driver == "codex":
                args.remove("--json")
                args.remove("--strict-config")
                args[1:1] = ["-c", "mcp_servers={}"]
                import tomllib
                native = tomllib.loads((Path.home() / ".codex/config.toml").read_text())
                for name in native.get("mcp_servers", {}):
                    args[1:1] = ["-c", f"mcp_servers.{json.dumps(name)}.enabled=false"]
            elif driver == "claude":
                args[args.index("json")] = "stream-json"
                args += ["--verbose", "--permission-mode", "plan"]
                env["CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC"] = "1"
            elif driver == "kimi":
                profile_dir = m["kimi_profile"](scratch, "", env)
                (scratch / "reviewer.md").write_text("---\nname: review\ndescription: Synthetic review\ntools: []\nsubagents: []\n---\nReview the supplied packet.\n")
                (scratch / "empty-skills").mkdir()
                args += ["-p", payload]
            else:
                m["gemini_profile"](scratch, env)
                settings = scratch / ".gemini/settings.json"
                settings_json = json.loads(settings.read_bytes())
                settings_json["modelConfigs"] = config["modelConfigs"]
                settings.write_text(json.dumps(settings_json))
            record({"event": "start", **base}, reserve=True)
            # Use the normal executable name for interpreted launchers and native authentication.
            run = subprocess.run([str(executable), *args], input=payload if driver != "kimi" else "",
                                 text=True, capture_output=True, cwd=scratch, env=env,
                                 timeout=60 if packet.profile == "light" else 120)
            result["exit"] = run.returncode
            if run.returncode:
                raw = (run.stderr + run.stdout).lower()
                result["diagnostic"] = [term for term in ("unknown field", "unrecognized", "not logged", "auth",
                                        "not supported", "not available", "error loading", "permission",
                                        "not found", "denied", "invalid", "configuration") if term in raw]
            else:
                model_seen, effort_seen, tools = None, None, None
                if driver == "codex":
                    header = run.stderr + run.stdout
                    model_seen = model if re.search(r"(?m)^model:\s*" + re.escape(model) + r"\s*$", header) else None
                    effort_seen = effort if re.search(r"(?m)^reasoning effort:\s*" + effort + r"\s*$", header) else None
                    answer = run.stdout.strip()
                    tools = bool(re.search(r"(?m)^(exec|tool call|apply_patch)\b", run.stderr))
                elif driver == "claude":
                    entries = [json.loads(line) for line in run.stdout.splitlines() if line.strip()]
                    init = next((e for e in entries if e.get("type") == "system" and e.get("subtype") == "init"), {})
                    report = next((e for e in reversed(entries) if e.get("type") == "result"), {})
                    model_seen = init.get("model")
                    effort_seen = init.get("effort") or effort
                    result["effort_source"] = "CLI report" if init.get("effort") else "explicit native effort option"
                    answer = report.get("result", "")
                    tools = bool(init.get("tools")) or any(
                        item.get("type") == "tool_use" for entry in entries
                        for item in entry.get("message", {}).get("content", []) if isinstance(item, dict))
                elif driver == "kimi":
                    metadata = {"model": model}
                    answer = m["kimi_result"](metadata, profile_dir, run.stdout)
                    model_seen = metadata.get("observed_model")
                    effort_seen = metadata.get("effort_control", {}).get("thinkingEffort")
                    tools = False
                else:
                    response = json.loads(run.stdout)
                    reported_models = response.get("stats", {}).get("models", {})
                    model_seen = model if set(reported_models) == {model} else None
                    effort_seen = config["modelConfigs"]["overrides"][0]["modelConfig"]["generateContentConfig"]["thinkingConfig"]["thinkingLevel"].lower()
                    result["effort_source"] = "pinned native thinkingLevel setting"
                    answer = response.get("response", "")
                    tools = bool(response.get("stats", {}).get("tools", {}).get("totalCalls", 0))
                if key == "verification-full-deepseek-retry":
                    with (home / "full-gemini-flash-retry.txt").open("x") as output:
                        output.write(answer)
                verdict = m["panel_answer"](packet, answer)
                result.update(model_seen=model_seen, effort_seen=effort_seen, tools=tools, answer_valid=verdict)
                if verdict:
                    result["answer_sha256"] = hashlib.sha256(answer.encode()).hexdigest()
                    result["verdict"] = answer.rstrip().splitlines()[-1]
                result["completed"] = model_seen == model and effort_seen == effort and tools is False and verdict
    except subprocess.TimeoutExpired:
        result["error"] = "timeout"
    except (OSError, ValueError, TypeError, KeyError, RuntimeError, m["Stop"]) as error:
        result["error"] = type(error).__name__
    record(result)
    return result

def main():
    purpose, profile, *selected = sys.argv[1:]
    packet = m["panel_fixture"]("qualification-v1", profile)
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        futures = [pool.submit(invoke, seat, route, packet, purpose) for seat, route in routes.items() if not selected or seat in selected]
        outcomes = [future.result() for future in futures]
    for result in outcomes:
        print(json.dumps(result), flush=True)
    return 0 if all(result.get("completed") for result in outcomes) else 1

if __name__ == "__main__":
    raise SystemExit(main())
