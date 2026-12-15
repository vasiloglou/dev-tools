"""Offline lending walkthrough. Use only with a fresh disposable project."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from experiment import measure, observe
from generate import canonical, generate, save

HERE = Path(__file__).resolve().parent
HEADER = ("Goal", "Asset (hash)", "Metric before → after; items lost", "Inputs given (paths)",
          "Tools allowed", "Instruction file (path, sha256)", "Model, effort", "Turns", "Wall",
          "Spend", "Evidence folder", "Trial id")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def require(condition, why):
    if not condition:
        raise ValueError(why)


def table(*rows):
    return "".join("| " + " | ".join(row) + " |\n" for row in (rows[0], ["---"] * len(rows[0]), *rows[1:]))


def controls(folder, goal):
    payloads = {name: dict(checkout=10, desk=1, local=7, events=[["grant", branch, 7, 9]])
                for name, branch in (("same", 1), ("other", 2))}
    inputs = save(folder / "inputs.json", canonical({k: canonical(v).decode() for k, v in payloads.items()}))
    expected = save(folder / "expectations.json", canonical({"same": "allow", "other": "deny"}))
    claim = dict(goal=goal, hypothesis="Only the issuing desk can grant membership", scope="Two desks",
                 falsifier="A grant at the other desk authorizes checkout", limits="One available copy",
                 controls=[dict(id=k, observed=observe(v, "reference")) for k, v in payloads.items()])
    return save(folder / "controls.json", canonical(dict(version=1, trial=folder.name, claims=[claim],
                                                       inputs_sha256=inputs, expectations_sha256=expected)))


def inherit(folder, old, revision):
    snapshot = folder / "inherited" / old.name
    snapshot.mkdir(parents=True)
    for path in old.iterdir():
        if path.is_file():
            shutil.copyfile(path, snapshot / path.name)
    source = dict(phase="04", trial=old.name, revision=revision, challenge_sha256=digest(old / "challenge.json"),
                  validation_sha256=digest(old / "validation.json"), plan_sha256=digest(old / "fault-plan.json"))
    ob, = json.loads((old / "manifest.json").read_bytes())["obligations"]
    link = hashlib.sha256(canonical(dict(source=source, obligation=ob))).hexdigest()
    request = dict(version=1, trial=folder.name, source=source, obligations=[dict(ob, source_sha256=link)])
    return save(folder / "inheritance.json", canonical(request))


def demonstrate(work, run, revision=None):
    nn = "05" if revision else "04"
    phase = work / ".planning/phases" / (nn + "-example")
    evidence = phase / (nn + "-EVIDENCE")
    evidence.mkdir(parents=True)
    context = phase / (nn + "-CONTEXT.md")
    front = f"---\ntrial_home: trials/{nn}\nchallenge: required\n"
    if not revision:
        front += "challenge_replays: propose\nclaim_controls: required\n"
    context.write_text(front + "---\n")
    methods, bindings, goals = [], [], []
    for index, seed in enumerate((17, 29), 1):
        goal = f"G{index}"
        trial = run("trial", "--phase", nn, "--new", "--question", f"Check branch membership for seed {seed}",
                    "--asset", "lending", "--rerun", "See the lending walkthrough")["id"]
        folder = work / "trials" / nn / trial
        if revision:
            old = sorted((work / "trials/04").glob("EXP-*"))[index - 1]
            front += f"inheritance_{trial}: {inherit(folder, old, revision)}\n"
        else:
            bindings.append((goal, trial, controls(folder, goal)))
            goals.append((goal, "Pivot: keep the wrong-desk regression"))
            generate(HERE / "model.json", folder, seed=seed)
            result = measure(folder, validate_faults=True)
            print(f"seed {seed} seconds={result['seconds']} truncated={result['truncated']}")
            require(not result["truncated"], "budget exhausted")
            front += f"fault_plan_{trial}: {digest(folder / 'fault-plan.json')}\n"
        run("trial", "--phase", nn, "--close", trial, "--result", "Incomplete coverage", "--disposition", "kept")
        methods.append((goal, *(["none"] * 9), f"trials/{nn}", trial))
    body = "---\nprove_format: 2\n---\n"
    context.write_text(front + "---\n## Goals and targets\n" + table(("Goal id", "Verdict"), *goals))
    if bindings:
        body += "## 4. Validated oracle cases\n### Claim controls\n" + table(("Goal", "Trial id", "SHA256"), *bindings)
    body += "## 5. Contract\n### Method record\n" + table(HEADER, *methods)
    (evidence / "prove.md").write_text(body)
    return check_proof(run, nn)


def check_proof(run, nn):
    result = run("check", "--prove", nn, code=1)
    messages = [i["message"] for i in result["issues"]]
    for message in messages:
        print(message)
    require(len(messages) == 2 and all(all(token in m for token in
            ("inadequate_measurement", "7/7 detected", "withheld 6/7", "ignore-branch survived",
             "empty", "unsupported", "checkout=untested" if nn == "05" else "2 mismatches"))
            for m in messages), "unexpected verdict")
    return [json.loads(n.removeprefix("replay proposal ")) for n in result.get("notes", [])
            if n.startswith("replay proposal ")]


def regression(work, selector):
    result = subprocess.run([sys.executable, "-B", "tests/acceptance/p04_replay/test_checkout.py"],
                            env=dict(os.environ, PYTHONPATH=str(work), CHECKOUT_SUBJECT=selector),
                            cwd=work, capture_output=True, text=True)
    print(selector, "exit", result.returncode)
    if selector == "ignore-branch":
        require(result.returncode == 1 and result.stderr.endswith("AssertionError: expected deny, observed allow\n"),
                result.stderr)
        print(result.stderr.splitlines()[-1])
    else:
        require(result.returncode == 0, result.stderr)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tool", type=Path)
    parser.add_argument("project", type=Path)
    parser.add_argument("--approve-demo", action="store_true")
    args = parser.parse_args()
    work, tool = args.project.absolute(), args.tool.resolve()
    fixture = work / "tests/fixtures/p04_replay/checkout.json"
    phase = work / ".planning/phases/04-example"

    def git(*args):
        return subprocess.check_output(["git", "-c", "core.hooksPath=" + os.devnull, *args],
                                       cwd=work, text=True).strip()

    with tempfile.TemporaryDirectory() as temp:
        # Use plain trial registrations. Only generation needs the installed GND.
        (Path(temp) / "git").symlink_to(shutil.which("git"))

        def run(*args, code=0, root=work):
            proc = subprocess.run([sys.executable, "-B", tool, "--root", root, "--format", "json", *args],
                                  cwd=root, text=True, capture_output=True, env=dict(os.environ, PATH=temp))
            require(proc.returncode == code, proc.stderr + proc.stdout)
            return json.loads(proc.stdout)["data"]

        if not args.approve_demo:
            work.mkdir()
            git("init", "-q", "-b", "main", "--template=")
            planning = work / ".planning"
            planning.mkdir()
            (planning / "STATE.md").write_text("---\ncurrent_phase: 04\nphase_status: context_approved\n---\n")
            (planning / "ROADMAP.md").write_text("## Phase 4: Example\n- **Slug:** example\n"
                                                  "## Phase 5: Example\n- **Slug:** example\n")
            (planning / "DECISIONS.md").write_text("# Decisions\n")
            proposals = demonstrate(work, run)
            chosen, = [p for p in proposals if p["seed"] == 17 and p["replay"]["transformations"]]
            require(len(proposals) == 4 and chosen["replay"]["expected"] == "deny", "unexpected proposals")
            fixture.parent.mkdir(parents=True)
            save(fixture, canonical(chosen))
            tests = work / "tests/acceptance/p04_replay"
            tests.mkdir(parents=True)
            for name in ("test_checkout.py", "p04_helpers.py"):
                shutil.copyfile(HERE / "regression" / name, tests / name)
            shutil.copyfile(HERE / "subjects.py", work / "subjects.py")
            regression(work, "ignore-branch")
            (phase / "04-TESTS.md").write_text("G1 checkout → test_checkout_replay. Expected deny, observed allow. "
                                               "Same-desk control allows. No claim about empty or unsupported cases.\n")
            git("add", ".planning", "trials/04", "tests", "subjects.py")
            git("-c", "user.name=Example", "-c", "user.email=example@example.invalid",
                "commit", "--no-gpg-sign", "-qm", "Retain the lending demonstration before approval")
            print("Review the fixture, test, helper and trace before approving.")
            return 0

        require((work / ".git").is_dir() and not (phase / "04-TESTLOCK.json").exists()
                and not git("status", "--porcelain"), "expected the unchanged prepared project")
        revision = git("rev-parse", "HEAD")
        proposals = check_proof(run, "04")
        require(sum(canonical(p) == fixture.read_bytes() for p in proposals) == 1, "proposal differs")
        with (phase / "04-TESTS.md").open("a") as stream:
            stream.write("Initial disposable lock approved with --approve-demo.\n")
        run("testlock", "--phase", "04", "--write", "--fixture", "tests/fixtures/p04_replay")
        run("check", "--testlock", "04")
        regression(work, "reference")
        with tempfile.TemporaryDirectory() as altered:
            copy = shutil.copytree(work, Path(altered) / "copy", ignore=shutil.ignore_patterns(".git"))
            (copy / fixture.relative_to(work)).write_text("{}")
            result = run("check", "--testlock", "04", code=1, root=copy)
            require(any(i["message"] == "locked fixture modified" for i in result["issues"]), "missing refusal")
            print("edited fixture exit 1")
        run("check", "--testlock", "04")
        demonstrate(work, run, revision)
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
