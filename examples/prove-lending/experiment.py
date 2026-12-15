"""Measure one fresh fictional trial after generate.py and before its kept close."""
import argparse
from copy import deepcopy
from itertools import combinations
import json
from pathlib import Path
import runpy
import sys
import time

HERE = Path(__file__).resolve().parent
generator = runpy.run_path(str(HERE / "generate.py"))
canonical, sha, save, decide = (generator[k] for k in ("canonical", "sha", "save", "decide"))
subject_api = runpy.run_path(str(HERE / "subjects.py"))
checkout = subject_api["checkout"]
faulty_checkout = subject_api["faulty_checkout"]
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
        if (isinstance(raw, str) and raw.isascii() and raw.isdigit()
                and (raw == "0" or not raw.startswith("0"))):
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


def freeze_faults(trial, manifest, digest, frozen, subjects, cases, values, answers):
    """Resolve independently authored controls before any subject sees an input."""
    selectors = json.loads((HERE / "fault-controls.json").read_bytes())
    key = json.loads((HERE / "fault-answers.json").read_bytes())
    names = {"always-allow", "always-deny", "ignore-branch", "read-future", "ignore-availability",
             "literal-patron", "unknown-as-deny"}
    if len(selectors) != len(names) or set(key) != names or {s["fault"] for s in selectors} != names:
        raise ValueError("expected seven distinct faults")
    sources = {r["id"]: r["variant"] for r in manifest["cases"] if r["obligation"] == "checkout"}
    controls = []
    for item in selectors:
        matches = [r["id"] for r in cases if sources.get(r["source"]) == item["source"]
                   and r["variant"] == item["variation"]]
        expected, faulty = key[item["fault"]]
        if (len(matches) != 1 or answers[matches[0]] != expected or expected == faulty
                or faulty not in ("allow", "deny", "unknown")):
            raise ValueError("invalid fault designation")
        controls.append(dict(fault=item["fault"], case=matches[0], expected=expected, faulty=faulty))
    plan = dict(version=1, trial=trial.name, manifest_sha256=digest, variations_sha256=frozen,
                subjects_sha256=subjects, candidate="reference", controls=controls)
    pin = save(trial / "fault-plan.json", canonical(plan))
    withheld = sorted(k for k, v in values.items()
                      if any(int(branch) != int(v["desk"]) for _, branch, _, _ in v["events"] or []))
    print(f"fault_plan_{trial.name}: {pin}", flush=True, file=sys.stderr)
    return pin, withheld, [name for name in key if name not in SUBJECTS]


def measure(trial: Path, *, validate_faults: bool = False) -> dict:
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
    files.update(("fault-plan.json", "fault-observations.json", "validation.json"))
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
    extra, results = [], []
    if validate_faults:
        pin, withheld, extra = freeze_faults(trial, manifest, digest, frozen, subjects, cases, values, answers)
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
            for fault in extra:
                if elapsed() >= SECONDS:
                    raise TimeoutError
                try:
                    outcome = faulty_checkout(deepcopy(values[ident]), fault=fault)
                except Exception as exc:
                    print(f"{fault} unavailable: {type(exc).__name__}", file=sys.stderr)
                    truncated = True
                    break
                results.append(dict(id=ident, subject=fault, observed=outcome))
            if truncated:
                break
    except TimeoutError:
        truncated = True
    observations = save(trial / "observations.json", canonical(dict(rows=rows)))
    minimized = save(trial / "reductions.json", canonical(dict(rows=reductions)))
    if validate_faults:
        observations_hash = save(trial / "fault-observations.json", canonical(dict(rows=results)))
    seconds = elapsed()
    report = dict(version=1, trial=trial.name, manifest_sha256=digest, variations_sha256=frozen,
                  subjects_sha256=subjects, observations_sha256=observations, reductions_sha256=minimized,
                  truncated=truncated or seconds >= SECONDS, seconds=seconds)
    execution = save(trial / "execution.json", canonical(report))
    if validate_faults:
        validation = dict(version=1, trial=trial.name, plan_sha256=pin, withheld=withheld,
                          execution_sha256=execution, observations_sha256=observations_hash)
        save(trial / "validation.json", canonical(validation))
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trial", type=Path)
    parser.add_argument("--validate-faults", action="store_true")
    args = parser.parse_args()
    print(json.dumps(measure(args.trial, validate_faults=args.validate_faults)))
