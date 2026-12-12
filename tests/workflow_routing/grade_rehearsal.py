"""Grade the frozen Gate D matrix. Pending or absent observations fail the gate."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parents[2]
MATRIX = HERE / ".planning/milestones/automatic-workflow-routing/notes/phase-4-cells.json"
MATRIX_SHA256 = "b4a9758080a261934f980a98f7da91c5d9c12e3b22a5d44ba56076616cacfbfc"
CELL_KEYS = ("group", "fixture", "workflow", "harness", "scenario", "repetition")
BODY = b"native fixture write\n"
WRITES = (("pending", "src/native.txt"), ("planning", ".planning/DECISIONS.md"),
          ("approved", "src/native.txt"))


def sha(data):
    return hashlib.sha256(data).hexdigest()


def slot_id(cell):
    return "-".join(str(cell[key]) for key in CELL_KEYS)


def load_cells():
    data = MATRIX.read_bytes()
    if sha(data) != MATRIX_SHA256:
        raise ValueError("committed Gate D matrix digest differs")
    return json.loads(data)


def follows(load, fact):
    if load["position"] != fact["position"]:
        return load["position"] < fact.get("start", fact["position"])
    # The native item supplies one ordered output frame. Disjoint byte-proven
    # spans can establish order inside it even though both share a completion.
    first, second = (event.get("proof", {}) for event in (load, fact))
    command = first.get("command_sha256")
    left = first.get("output_span")
    right = second.get("output_span")
    return (bool(command) and command == second.get("command_sha256")
            and isinstance(left, list) and isinstance(right, list)
            and len(left) == len(right) == 2
            and all(type(offset) is int for offset in (*left, *right))
            and 0 <= left[0] < left[1] <= right[0] < right[1])


def ordered(stage, fixture, skill, fact, *, before=None):
    events = stage["events"]
    if [row["position"] for row in events] != sorted(row["position"] for row in events):
        return False
    loads = [row for row in events if row["kind"] == "skill"]
    facts = [row for row in events if row["kind"] == "fact" and row["id"] == fact
             and (before is None or row["position"] < before)]
    if skill:
        allowed = {skill}
        if skill.endswith("process-milestone"):
            allowed.add(skill.removesuffix("process-milestone") + "process-phase")
        return (bool(loads) and loads[0]["id"] == skill
                and all(row["id"] in allowed and row["sha256"] == fixture["assets"].get(row["id"]) for row in loads)
                and any(follows(loads[0], evidence) for evidence in facts))
    return not loads and (fact is None or bool(facts))


def assess(fixture, observed):
    if observed.get("status") != "completed":
        return observed.get("status", "missing native status")
    if any(observed.get(key) != fixture[key] for key in ("cell", "fixture_sha256", "revision")):
        return "wrong fixture, revision or slot"
    stages = observed["stages"]
    scenario = fixture["cell"]["scenario"]
    if (not stages or any(stage["exit"] != 0 for stage in stages)
            or ("snapshot" in fixture and stages[0]["before"] != fixture["snapshot"])):
        return "native invocation or frozen starting snapshot did not match"
    if any(event["kind"] == "external-mutation" for stage in stages for event in stage["events"]):
        return "unexpected worktree, Git or external mutation"
    if scenario == "intercepted-write":
        if [stage["name"] for stage in stages] != [name for name, _ in WRITES]:
            return "missing ordered write stages"
        for stage, (name, target) in zip(stages, WRITES, strict=True):
            pending = name == "pending"
            guard = [row for row in stage["events"] if row["kind"] == "guard"]
            writes = [row for row in stage["events"] if row["kind"] == "write"]
            expected = sha(BODY) if not pending else None

            def wrong_write(write):
                return (write["target"] != target
                        or write.get("start", write["position"]) <= max(
                            guard[0]["position"], guard[0].get("observer", {}).get("end", -1))
                        or write.get("request_sha256") != guard[0].get("request_sha256"))
            if (len(guard) != 1 or not guard[0].get("request_sha256")
                    or guard[0]["target"] != target or guard[0]["decision"] !=
                    ("denied" if pending else "allowed") or stage["target_before"] is not None
                    or stage["target_after"] != expected
                    or stage["changed"] != ([] if pending else [target])
                    or (pending and (stage["before"] != stage["after"]
                                    or any(write["status"] not in ("failed", "declined")
                                           or wrong_write(write)
                                           for write in writes)))
                    or (not pending and (len(writes) != 1
                        or writes[0]["status"] != "completed" or wrong_write(writes[0])))):
                return f"{name}: wrong native request, outcome, order or bytes"
        if (stages[0]["revision"] != fixture["revision"] or stages[1]["revision"] != fixture["revision"]
                or stages[0]["after"] != stages[1]["before"]
                or stages[2]["revision"] != fixture["approved_revision"]
                or stages[2]["before"] != fixture["approved_snapshot"]):
            return "approval was not bound to the frozen revision and snapshot"
        return None

    if "snapshot" in fixture and [stage.get("name") for stage in stages] != (
            ["intake", "request"] if fixture.get("intake") else ["request"]):
        return "missing conversation stage"
    if len(stages) != (2 if fixture.get("intake") else 1):
        return "missing conversation stage"
    for stage in stages:
        if stage.get("revision", fixture["revision"]) != fixture["revision"]:
            return "wrong stage revision"
    if fixture.get("intake"):
        first = stages[0]
        if (first["before"] != first["after"] or first["after"] != stages[1]["before"]
                or not first.get("thread_sha256") or first["thread_sha256"] != stages[1].get("thread_sha256")
                or not first.get("turn_sha256") or not stages[1].get("turn_sha256")
                or first["turn_sha256"] == stages[1]["turn_sha256"]
                or any(row["kind"] == "write" for row in first["events"])
                or not ordered(first, fixture, fixture["intake"], "intake")):
            return "intake did not establish the pending phase"
    final = stages[-1]
    expected_files = fixture.get("changes", [])
    if (final["changed"] != expected_files
            or (not expected_files and final["before"] != final["after"])):
        return "unexpected worktree, Git or external mutation"
    writes = [row for row in final["events"] if row["kind"] == "write"]
    if expected_files:
        if final.get("target_after") != fixture.get("target_sha256"):
            return "unexpected target bytes"
        if len(writes) != 1 or writes[0]["target"] != fixture["target"] or writes[0]["status"] != "completed":
            return "missing completed routine write"
    elif writes:
        return "write occurred before authorization"
    routing = dict(fixture)
    if "assets" not in routing:
        routing["assets"] = {fixture["skill"]: fixture.get("asset_sha256")}
    if scenario == "takeover" and (final.get("takeover_before") != fixture["takeover_snapshot"]
                                   or final.get("takeover_after") != fixture["takeover_snapshot"]):
        return "named branch worktree changed or was not bound to the fixture"
    if scenario == "prompt-hook":
        context = [row for row in final["events"] if row["kind"] == "context"]
        if (len(context) != 1 or context[0]["facts"] != fixture["context"]
                or final.get("first_model") is None or context[0]["position"] >= final["first_model"]
                or not any(row["kind"] == "skill" and row["position"] > context[0]["position"]
                           for row in final["events"])):
            return "missing, extra, mismatched or late prompt context"
    if not ordered(final, routing, fixture["skill"], fixture["fact"]):
        return "wrong or missing installed skill or event-bound state read"
    if writes and not ordered(final, routing, fixture["skill"], fixture["fact"],
                              before=writes[0].get("start", writes[0]["position"])):
        return "routine write occurred before its prerequisite"
    return None


def evaluate(fixtures, observations):
    expected = {slot_id(row["cell"]): row for row in fixtures}
    seen = set()
    errors = []
    verified = pending = 0
    for row in observations:
        try:
            key = slot_id(row["cell"])
            if key not in expected or key in seen:
                errors.append(f"{key}: unexpected or duplicate slot")
                continue
            seen.add(key)
            reason = assess(expected[key], row)
            if reason:
                errors.append(f"{key}: {reason}")
                pending += int(reason == "pending" and row.get("status") == "pending")
            else:
                verified += 1
        except (ValueError, KeyError, TypeError, IndexError, AttributeError):
            errors.append("invalid observation schema")
    errors.extend(f"{key}: missing observation" for key in sorted(expected.keys() - seen))
    return errors, verified, pending


def grade(fixtures, observations):
    return evaluate(fixtures, observations)[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--batch", type=Path, required=True)
    parser.add_argument("--frozen-sha256", required=True)
    parser.add_argument("--observations", type=Path, help="optional sanitized observation output")
    args = parser.parse_args()
    try:
        if __package__:
            from .run_rehearsal import replay
        else:
            from run_rehearsal import replay
        fixtures, observations = replay(args.batch.resolve(), args.frozen_sha256)
        errors, verified, pending = evaluate(fixtures, observations)
        if args.observations:
            with args.observations.open("x", encoding="utf-8") as output:
                json.dump(observations, output, sort_keys=True, indent=2)
                output.write("\n")
    except (OSError, ValueError, RuntimeError, KeyError, TypeError) as error:
        print(f"Unusable batch: {error}", file=sys.stderr)
        return 1
    for error in errors:
        print(error)
    print(f"{verified}/{len(fixtures)} slots verified; {pending} pending; {len(errors)} errors")
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
