"""Plan ownership-checked native hook changes for the routing setup writer."""

import hashlib
import json
from pathlib import Path
import re
import shlex


COMPANION = ".devtools/workflow-routing/prompt.py"
RECEIPT = ".devtools/workflow-routing/hooks.json"
EVENT = "UserPromptSubmit"
GUARD = "PreToolUse"
DESTINATIONS = {"codex": ".codex/hooks.json", "claude": ".claude/settings.json"}
ACTIVATION = {
    "codex": "restart Codex in this checkout, then review and trust the definition in /hooks",
    "claude": "trust this checkout in Claude Code and restart the session to reload project settings",
}


def group(harness, guard_digest=None):
    command = (
        'root=$(git rev-parse --show-toplevel) || exit 0; '
        f'exec "${{DVT_PYTHON:-python3}}" -I -B "$root/{COMPANION}" {harness}'
    )
    handler = {"type": "command", "command": command, "timeout": 2}
    if guard_digest is None:
        return {"hooks": [handler]}
    handler["command"] = command.replace("|| exit 0", "|| exit 1") + f" --guard {guard_digest}"
    handler["onFailure"] = "block"
    return {"matcher": "apply_patch" if harness == "codex" else "Write|Edit", "hooks": [handler]}


def checked_path(root, name):
    path = root / name
    if path.resolve() != path or any(
        part.is_symlink() for part in (path, *path.parents) if part != root and part.is_relative_to(root)
    ):
        raise ValueError(f"{name}: redirected routing path; restore a regular project-local file")
    return path


def unique_object(pairs):
    value = {}
    for key, item in pairs:
        if key in value:
            raise ValueError("duplicate JSON key")
        value[key] = item
    return value


def invalid_constant(_value):
    raise ValueError("non-JSON number")


def document(content, name):
    try:
        value = json.loads(content, object_pairs_hook=unique_object, parse_constant=invalid_constant)
        if isinstance(value, dict):
            return value
    except (ValueError, RecursionError):
        pass
    raise ValueError(f"{name}: expected a valid JSON object; repair the file and rerun preview")


def encoded(value):
    return (json.dumps(value, indent=2, ensure_ascii=True) + "\n").encode()


def known_group(harness, saved):
    if saved == group(harness):
        return True
    # Accept the prior Python command only when the receipt claims the entire
    # group and its script was a project companion or a selected plugin copy.
    try:
        command = saved["hooks"][0]["command"]
        python, isolated, no_cache, script, adapter = shlex.split(command)
    except (IndexError, KeyError, TypeError, ValueError):
        return False
    path = Path(script)
    return (
        (python, isolated, no_cache, adapter) == ("python3", "-I", "-B", harness)
        and (script == COMPANION or (
            path.is_absolute() and path.parts[-4:] == ("skills", "workflow-routing", "scripts", "prompt.py")
        ))
        and saved == {"hooks": [{"type": "command", "command": command, "timeout": 2}]}
    )


def receipt_state(value):
    if value is None:
        return
    if (not isinstance(value, dict) or set(value) - {"guards"} != {"config", "planning_dir", "sha256", "handlers"}
            or not isinstance(value["config"], dict) or not isinstance(value["planning_dir"], str)
            or not isinstance(value["sha256"], str) or not re.fullmatch("[a-f0-9]{64}", value["sha256"])
            or not isinstance(value["handlers"], dict) or not value["handlers"].keys() <= DESTINATIONS.keys()):
        raise ValueError(f"{RECEIPT}: invalid ownership record")
    # A companion digest alone cannot identify which of two identical
    # installations was selected. Its client binding is part of the receipt.
    config = value["config"]
    if "providers" in config:
        providers = config["providers"]
        delivery = config.get("delivery")
        if (not isinstance(providers, dict) or not isinstance(delivery, dict)
                or any(delivery.get(client) != "plugin" or provider not in ("dvtp", "dvtm")
                       for client, provider in providers.items())
                or set(value["handlers"]) != {client for client, route in delivery.items() if route != "disabled"}):
            raise ValueError(f"{RECEIPT}: invalid provider ownership record")
    for harness, saved in value["handlers"].items():
        if not known_group(harness, saved):
            raise ValueError(f"{RECEIPT}: invalid managed {harness} definition")
    expected = {harness: group(harness, value["sha256"]) for harness in value["handlers"]}
    if value.get("guards", {}) != (expected if value["config"].get("write_guard") is True else {}):
        raise ValueError(f"{RECEIPT}: invalid managed write guard definition")


def read_receipt(content, exists):
    if not exists:
        return None, None
    value = document(content, RECEIPT)
    if (set(value) not in ({"version", "current"}, {"version", "current", "previous"})
            or type(value["version"]) is not int or value["version"] != 1 or value["current"] is None):
        raise ValueError(f"{RECEIPT}: invalid ownership record")
    receipt_state(value["current"])
    receipt_state(value.get("previous"))
    return value, value["current"]


def hook_arrays(settings, name):
    hooks = settings.get("hooks", {})
    if not isinstance(hooks, dict):
        raise ValueError(f"{name}: hooks must be an object")
    for event, groups in hooks.items():
        if not isinstance(groups, list):
            raise ValueError(f"{name}: {event} must be an array")
        for item in groups:
            if (not isinstance(item, dict) or not isinstance(item.get("matcher", ""), str)
                    or not isinstance(item.get("hooks"), list)
                    or any(not isinstance(handler, dict) or not isinstance(handler.get("type"), str)
                           or (handler["type"] == "command" and not isinstance(handler.get("command"), str))
                           or ("timeout" in handler and (
                               type(handler["timeout"]) not in (int, float) or not handler["timeout"] > 0
                           ))
                           for handler in item["hooks"])):
                raise ValueError(f"{name}: malformed {event} hook definition")
    return hooks


def reconcile(content, exists, harness, before, desired, event):
    name = DESTINATIONS[harness]
    settings = document(content, name) if exists else {}
    hooks = hook_arrays(settings, name)
    groups = hooks.get(event, [])
    known = [candidate for candidate in before if candidate is not None]
    matches = [index for index, item in enumerate(groups) if item in known]
    reserved = [handler["command"] for item in [*known, desired] if item is not None
                for handler in item["hooks"]]
    command_prefix = group(harness, "" if event == GUARD else None)["hooks"][0]["command"]

    def is_reserved(handler):
        command = handler.get("command", "")
        return command in reserved or (command == command_prefix if event == EVENT
                                       else command.startswith(command_prefix))

    definitions = sum(is_reserved(handler) for item in groups for handler in item["hooks"])
    if len(matches) > 1 or definitions != len(matches) or (not matches and None not in before):
        raise ValueError(f"{name}: missing, duplicate, unowned or edited managed {event} handler; "
                         "restore the exact definition from the routing receipt before retrying")
    actual = groups[matches[0]] if matches else None
    if actual == desired:
        return content
    if matches:
        groups[matches[0]:matches[0] + 1] = [desired] if desired is not None else []
    else:
        groups.append(desired)
    if groups:
        hooks[event] = groups
    else:
        hooks.pop(event)
    settings["hooks"] = hooks
    return encoded(settings)


def plan(root, config, routes, original, *, doctor):
    """Return ordinary writes plus a transition receipt for interrupted apply."""
    paths = {name: checked_path(root, name) for name in (RECEIPT, COMPANION)}
    before = {name: original(path) for name, path in paths.items()}
    receipt, current = read_receipt(before[RECEIPT][0], before[RECEIPT][1] is not None)
    pending = receipt is not None and "previous" in receipt
    if pending and doctor:
        raise ValueError(f"{RECEIPT}: interrupted apply; rerun apply with the same delivery options")
    previous = receipt["previous"] if pending else current
    options = [previous, current] if pending else [previous]

    sources = {(route.directory.parent / "workflow-routing/scripts/prompt.py").read_bytes()
               for route in routes.values()}
    if not routes:
        sources = {before[COMPANION][0]}
    if len(sources) != 1:
        raise ValueError(f"{COMPANION}: selected deliveries disagree; update both before applying")
    source, = sources
    # Inspect the protocol declaration without executing an adopter's delivery.
    if routes and config.get("write_guard") and source.partition(b"\n")[0].rstrip(b"\r") != b"# dev-tools write-guard-v1":
        raise ValueError("selected companion lacks write guard v1 support; update the plugin or sync delivery")
    desired = {
        "config": config,
        "planning_dir": (next(iter(routes.values())).settings["planning_dir"] if routes
                         else previous["planning_dir"] if previous else "."),
        "sha256": hashlib.sha256(source).hexdigest(),
        "handlers": {harness: group(harness) for harness in routes},
    }
    if config.get("write_guard"):
        desired["guards"] = {harness: group(harness, desired["sha256"]) for harness in routes}
    if previous and previous["handlers"] and routes and previous["planning_dir"] != desired["planning_dir"]:
        raise ValueError(f"{RECEIPT}: planning_dir differs from the previous routing setup")
    if pending and current != desired:
        raise ValueError(f"{RECEIPT}: rerun interrupted apply with the original delivery options and bytes")

    content, mode = before[COMPANION]
    if mode is not None and hashlib.sha256(content).hexdigest() not in {
        state["sha256"] for state in options if state is not None
    }:
        raise ValueError(f"{COMPANION}: unowned or drifted companion; restore its delivered bytes before applying")
    if mode is None and doctor and routes:
        raise ValueError(f"{COMPANION}: companion is missing; rerun routing apply")
    after = {COMPANION: source}
    for harness, name in DESTINATIONS.items():
        if harness not in desired["handlers"] and not any(
            state and harness in state["handlers"] for state in options
        ):
            continue
        paths[name] = checked_path(root, name)
        before[name] = original(paths[name])
        content, mode = before[name]
        for event, key in ((EVENT, "handlers"), (GUARD, "guards")):
            old = [state.get(key, {}).get(harness) if state else None for state in options]
            new = desired.get(key, {}).get(harness)
            if new is not None or any(item is not None for item in old):
                content = reconcile(content, mode is not None or bool(content), harness, old, new, event)
        after[name] = content
    final = encoded({"version": 1, "current": desired})
    if receipt is not None and not pending and current == desired:
        final = before[RECEIPT][0]
    transition = encoded({"version": 1, "current": desired, "previous": previous})
    return paths, before, after, transition, final
