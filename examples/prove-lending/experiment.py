"""Measure one fresh fictional trial after generate.py and before its kept close."""
import argparse
from copy import deepcopy
from itertools import combinations
import json
from pathlib import Path
import re
import runpy
import time

HERE = Path(__file__).resolve().parent
generator = runpy.run_path(str(HERE / "generate.py"))
canonical, sha, save, decide = (generator[k] for k in ("canonical", "sha", "save", "decide"))
checkout = runpy.run_path(str(HERE / "subjects.py"))["checkout"]
SUBJECTS = ("reference", "ignore-branch")
VARIANTS = ("rename", "decimal", "at-checkout", "late", "permuted", "other-desk")
LIMIT, SECONDS = 50, 30


def render(value: dict, *, variant: str) -> dict:
    desk, tick = value["desk"], value["checkout"]
    branch, member = value["member"]
    if "held" in value:
        if variant != "base":
            raise ValueError("transform the eligible anchor only")
        return dict(desk=desk, checkout=tick, local=member, held=value["held"], loan=value["loan"],
                    copy=value["loan"]["copy"], events=[["grant", branch, member, value["activation"]]])
    available, matched, active = value["observations"]
    if variant not in ("base", *VARIANTS) or variant != "base" and not all(value["observations"]):
        raise ValueError("unexpected variation")
    # Apply the same one-to-one public numbering to applicants and grants.
    local = member + 6
    other = local + 1
    if variant == "rename":
        local += 34
    if variant == "decimal":
        local = str(local)
    if matched is False and branch == desk:
        branch = desk + 1
    when = {"at-checkout": tick, "late": tick + 1}.get(variant, tick - 1 if active else tick + 1)
    events = [["grant", desk + 1 if variant == "other-desk" else branch, local, when]]
    if variant == "permuted":
        events.insert(0, ["grant", desk, other, tick + 2])
    if variant == "other-desk":
        events.insert(0, ["grant", desk, other, tick - 2])
    data = dict(desk=desk, local=local, checkout=tick, events=events if active is not None else None)
    if variant == "other-desk" or variant == "base" and all(value["observations"]):
        data["note"] = "morning"
    if matched is None:
        data.update(copy=1, held=[])
    if matched is False and active is None:
        data.update(copy=1, held=[{"copy": 1, "branch": branch}])
    if available is not True:
        data.update(copy=1, loan=None if available is None else {"copy": 1, "end": tick + 1})
    return data


def oracle(payload):
    """Judge facts independently of the subject's event processing."""
    def identifier(raw):
        if type(raw) is int:
            return raw
        if isinstance(raw, str) and re.fullmatch(r"0|[1-9][0-9]*", raw):
            return int(raw)
        raise ValueError("invalid identifier")

    tick, desk = payload["checkout"], identifier(payload["desk"])
    patron = identifier(payload["local"])
    free = True
    if "loan" in payload:
        loan = payload["loan"]
        free = None if loan is None else (identifier(loan["copy"]) != identifier(payload["copy"])
                                         or loan["end"] <= tick)
    matched = True
    if "held" in payload:
        owners = {identifier(r["branch"]) for r in payload["held"]
                  if identifier(r["copy"]) == identifier(payload["copy"])}
        matched = owners == {desk} if len(owners) == 1 else None
    grants = payload["events"]
    active = None
    if grants is not None:
        starts = []
        for op, b, local, t in grants:
            if op != "grant":
                raise ValueError("unexpected event")
            if (identifier(b), identifier(local)) == (desk, patron):
                starts.append(t)
        active = bool(starts) and min(starts) <= tick
    return decide(free, matched, active)


def observe(payload, subject):
    if subject not in SUBJECTS:
        raise ValueError("unknown subject")
    return checkout(deepcopy(payload), ignore_branch=subject == "ignore-branch")


def candidates(payload):
    events = payload["events"] or []
    for size in range(len(events) + 1):
        for indices in combinations(range(len(events)), size):
            for strip in ([True, False] if "note" in payload else [False]):
                item, steps = deepcopy(payload), []
                if strip:
                    del item["note"]
                    steps.append("remove-note")
                for i in reversed(range(len(events))):
                    if i not in indices:
                        item["events"].pop(i)
                        steps.append(f"remove-event-{i}")
                yield item, steps


def reduce_failure(payload: dict, *, subject: str, expected: str, observed: str,
                   charge=None) -> dict:
    if expected == observed or oracle(payload) != expected or observe(payload, subject) != observed:
        raise ValueError("original discrepancy did not reproduce")
    best, changes = payload, []
    def cost(item):
        raw = canonical(item)
        return len(raw), raw
    for item, steps in candidates(payload):
        if not steps:
            continue
        if charge:
            try:
                charge()
            except TimeoutError:
                return dict(subject=subject, expected=expected, observed=observed, reduced=best,
                            transformations=changes, incomplete=True)
        if cost(item) >= cost(best):
            continue
        try:
            if oracle(item) == expected and observe(item, subject) == observed:
                best, changes = item, steps
        except Exception:
            # A candidate outside the subject's domain cannot reproduce the failure.
            continue
    return dict(subject=subject, expected=expected, observed=observed, reduced=best, transformations=changes)


def freeze(trial, manifest, inputs, labels, digest):
    adapter = save(trial / "experiment.py", Path(__file__).read_bytes())
    cases, values, answers = [], {}, {}
    for source in manifest["cases"]:
        key = source["id"]
        variants = VARIANTS if source["variant"] == "eligible" else ()
        for variant in ("base", *variants):
            value = render(inputs[key], variant=variant)
            relation = ("identity" if variant == "base" else
                        "reverse" if variant in ("late", "other-desk") else "preserve")
            expected = oracle(value)
            if expected != ({"deny": "allow", "allow": "deny"}[labels[key]] if relation == "reverse" else labels[key]):
                raise ValueError("unexpected transition")
            row = dict(source=key, variant=variant, relation=relation, input_sha256=sha(canonical(value)))
            ident = sha(canonical(dict(**row, manifest_sha256=digest, adapter_sha256=adapter)))
            cases.append(dict(**row, id=ident))
            values[ident], answers[ident] = value, expected
    variations = dict(version=1, manifest_sha256=digest, adapter_sha256=adapter, required=VARIANTS,
                      inputs_sha256=save(trial / "variation-inputs.json", canonical(values)),
                      expectations_sha256=save(trial / "variation-expectations.json", canonical(answers)),
                      cases=cases)
    frozen = save(trial / "variations.json", canonical(variations))
    return frozen, cases, values, answers


def measure(trial: Path) -> dict:
    start = time.monotonic()
    def read(name, expected=None):
        path = trial / (name + ".json")
        if path.is_symlink() or not path.is_file():
            raise ValueError("invalid input")
        raw = path.read_bytes()
        if expected is not None and sha(raw) != expected:
            raise ValueError("changed frozen input")
        return json.loads(raw)

    if trial.is_symlink():
        raise ValueError("expected trial folder")
    files = {"experiment.py", "subjects.py", "variations.json", "variation-inputs.json",
             "variation-expectations.json", "execution.json", "observations.json", "reductions.json"}
    if files.intersection(p.name for p in trial.iterdir()):
        raise FileExistsError("existing execution")
    root, run = read("challenge"), read("run")
    if root["trial"] != trial.name or run["truncated"]:
        raise ValueError("wrong trial or incomplete generation")
    digest = root["manifest_sha256"]
    manifest = read("manifest", digest)
    inputs = read("challenge-inputs", root["inputs_sha256"])
    labels = read("challenge-expectations", root["expectations_sha256"])
    frozen, cases, values, answers = freeze(trial, manifest, inputs, labels, digest)
    subjects = save(trial / "subjects.py", (HERE / "subjects.py").read_bytes())
    rows, reductions = [], []
    count = run["count"]

    def elapsed():
        return run["seconds"] + time.monotonic() - start

    def charge():
        nonlocal count
        if count >= LIMIT or elapsed() >= SECONDS:
            raise TimeoutError
        count += 1

    truncated = False
    try:
        for row in cases:
            charge()
            ident = row["id"]
            for subject in SUBJECTS:
                observed = observe(values[ident], subject)
                rows.append(dict(id=ident, subject=subject, manifest_sha256=digest, observed=observed))
                if observed != answers[ident]:
                    result = reduce_failure(values[ident], subject=subject, expected=answers[ident],
                                            observed=observed, charge=charge)
                    reductions.append(dict(id=ident, source=row["source"],
                                           original_input_sha256=row["input_sha256"], **result))
                    if result.get("incomplete"):
                        raise TimeoutError
    except TimeoutError:
        truncated = True
    observations = save(trial / "observations.json", canonical(dict(rows=rows)))
    minimized = save(trial / "reductions.json", canonical(dict(rows=reductions)))
    seconds = elapsed()
    report = dict(version=1, trial=trial.name, manifest_sha256=digest, variations_sha256=frozen,
                  subjects_sha256=subjects, observations_sha256=observations, reductions_sha256=minimized,
                  truncated=truncated or seconds >= SECONDS, seconds=seconds)
    save(trial / "execution.json", canonical(report))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trial", type=Path)
    print(json.dumps(measure(parser.parse_args().trial)))
