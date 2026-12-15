"""Freeze one fictional checkout trial per seed using GND 0.7.4 with synth."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import time

TARGET = "fact_types[held].constraints[0]"
PIN = "0.7.4@a3d23770ee9cff395b18614345e26040d0ffb7bf"
SECONDS = 30
LIMIT = 50


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False,
                      allow_nan=False).encode()


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def save(path, raw):
    with path.open("xb") as stream:
        stream.write(raw)
    return sha(raw)


def decide(available: bool | None, branch: bool | None, active: bool | None) -> str:
    values = available, branch, active
    if False in values:
        return "deny"
    return "allow" if all(values) else "unknown"


def checkout(rows, *, copy=1, loan_end=10, activation=9):
    """One copy and one local member at checkout. Times are integer ticks."""
    branches = {row["branch"] for row in rows if row["copy"] == copy}
    desk = min(branches)
    observations = [loan_end <= 10, True if len(branches) == 1 else None, activation <= 10]
    return dict(held=rows, desk=desk, checkout=10, member=[desk, 1], activation=activation,
                loan={"copy": copy, "borrower": [desk, 2], "end": loan_end},
                observations=observations)


def population(pop, meta, kind, seed):
    """Check actual facts independently of the generator's prediction."""
    doc = json.loads(pop)
    rows = sorted(doc["facts"]["held"], key=canonical)
    groups = {}
    for row in rows:
        if type(row["copy"]) is not int or type(row["branch"]) is not int:
            raise ValueError("expected integer identifiers")
        groups.setdefault(row["copy"], set()).add(row["branch"])
    if not groups:
        raise ValueError("no subjects")
    duplicates = [copy for copy, desks in groups.items() if len(desks) > 1]
    duplicate = bool(duplicates)
    violating = kind == "violating"
    if (duplicate != violating or doc["population"]["label"] != kind or meta["class"] != kind
            or meta["population_sha256"] != sha(pop) or meta["gnd_version"] != "0.7.4"
            or meta["generator_version"] != "gnd-synth/1"
            or meta["baseline_seed" if violating else "seed"] != seed
            or meta["expectations"][TARGET]["expected_verdict"] != ("fail" if violating else "pass")
            or violating and (meta["target"] != TARGET or meta["isolation_verified"] is not True)):
        raise ValueError("wrong uniqueness prediction or provenance")
    return checkout(rows, copy=min(duplicates or groups))


def synthesize(model, out, seed, kind, remaining):
    folder = out / ("raw-" + kind)
    folder.mkdir()
    result = subprocess.run(["gnd", "synth", str(model.resolve()), "--out", str(folder.resolve()),
                             "--class", kind, "--seed", str(seed), "--baseline-seed", str(seed),
                             "--format", "json"], capture_output=True, check=True, timeout=remaining)
    report = json.loads(result.stdout)
    if report["exit_code"] or report.get("quarantined"):
        raise ValueError("quarantined generation")
    selected = [p for p in report["populations"] if p["class"] == kind and
                (kind == "conforming" or p.get("operator") == "duplicate-covered-role-value")]
    if len(selected) != 1:
        raise ValueError("missing or ambiguous class")
    pop, side = (Path(selected[0][key]).read_bytes() for key in ("population", "sidecar"))
    value = population(pop, json.loads(side), kind, seed)
    return value, {"class": kind, "constraint": TARGET,
                   "population_sha256": save(out / (kind + ".json"), pop),
                   "sidecar_sha256": save(out / (kind + ".meta.json"), side)}


def generate(model: Path, out: Path, *, seed: int) -> dict:
    start = time.monotonic()
    if seed not in (17, 29) or not out.is_dir() or out.is_symlink():
        raise ValueError("use a registered trial directory and seed 17 or 29")
    kinds = ("conforming", "violating")
    targets = {"challenge-model.json", "challenge.json", "run.json", "manifest.json",
               "challenge-inputs.json", "challenge-expectations.json"}
    for kind in kinds:
        targets.update(("raw-" + kind, kind + ".json", kind + ".meta.json"))
    for path in out.iterdir():
        if path.name in targets:
            raise FileExistsError(path.name)
    anchors = json.loads(model.with_name("inputs.json").read_bytes())
    key = model.with_name("answers.json").read_bytes()
    answers = json.loads(key)
    if len(anchors) != 9 or {k: decide(*v) for k, v in anchors.items()} != answers:
        raise ValueError("anchor mismatch")
    code = sha(Path(__file__).read_bytes())
    deps = dict(model=sha(model.read_bytes()), generator=code, adapter=code, decisions=sha(key),
                gnd=sha(PIN.encode()))
    cases, inputs, labels = [], {}, {}
    missing = {"empty": "zero subjects", "unsupported": "no generator coverage"}
    required = [*anchors, "boundary", "late", *kinds, *missing]
    obligation = dict(id="checkout", scope={"checkout": 10, "selected_copies": 1}, required=required,
                      rule_sha256=sha(canonical(anchors)), dependencies=deps)

    def add(variant, value, expected, **extra):
        row = dict(variant=variant, obligation="checkout", input_sha256=sha(canonical(value)),
                   origin="generated" if extra else "authored", **extra)
        identity = {k: v for k, v in row.items() if k not in ("population_sha256", "sidecar_sha256")}
        ident = sha(canonical(dict(**identity, seed=seed, dependencies=deps)))
        cases.append(dict(**row, id=ident))
        inputs[ident], labels[ident] = value, expected

    save(out / "challenge-model.json", model.read_bytes())
    try:
        if len(required) - len(missing) > LIMIT:
            raise ValueError("case budget exhausted")
        for name, values in anchors.items():
            add(name, dict(checkout=10, desk=1, member=[2 if values[1] is False else 1, 1],
                           observations=values), answers[name])
        held = [{"copy": 1, "branch": 1}]
        for name, activation, expected in [("boundary", 10, "allow"), ("late", 11, "deny")]:
            value = checkout(held, activation=activation)
            if decide(*value["observations"]) != expected:
                raise ValueError("boundary mismatch")
            add(name, value, expected)
        for kind in kinds:
            remaining = SECONDS - (time.monotonic() - start)
            if remaining <= 0:
                raise TimeoutError("time budget exhausted")
            value, source = synthesize(out / "challenge-model.json", out, seed, kind, remaining)
            add(kind, value, decide(*value["observations"]), **source)
        gaps = [dict(obligation="checkout", variant=v, count=0, denominator=len(required), reason=r)
                for v, r in missing.items()]
        manifest = dict(version=1, seed=seed, cases=cases, obligations=[obligation], uncovered=gaps)
        report = dict(version=1, trial=out.name,
                      manifest_sha256=save(out / "manifest.json", canonical(manifest)),
                      inputs_sha256=save(out / "challenge-inputs.json", canonical(inputs)),
                      expectations_sha256=save(out / "challenge-expectations.json", canonical(labels)))
        if time.monotonic() - start > SECONDS:
            raise TimeoutError("time budget exhausted")
    except Exception as exc:
        save(out / "run.json", canonical(dict(count=len(cases), seconds=time.monotonic() - start,
                                             truncated=True, reason=type(exc).__name__)))
        raise
    save(out / "run.json", canonical(dict(count=len(cases), seconds=time.monotonic() - start,
                                         truncated=False)))
    save(out / "challenge.json", canonical(report))
    return manifest


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trial", type=Path)
    parser.add_argument("--seed", type=int, required=True, choices=(17, 29))
    args = parser.parse_args()
    generate(Path(__file__).with_name("model.json"), args.trial, seed=args.seed)
