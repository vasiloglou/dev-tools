import hashlib
import json
import shlex
from pathlib import Path
import runpy
import subprocess
import sys


CLI = Path(__file__).resolve().parents[1] / "devtools/ontology_snapshot.py"


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args], text=True).strip()


def test_mutations_and_atomic_refusal(tmp_path):
    root = tmp_path / "repo"
    root.mkdir()
    git(root, "init", "-q")
    git(root, "config", "user.email", "test@example.org")
    git(root, "config", "user.name", "test")
    src = root / "src"
    src.mkdir()
    original = src / "original.py"
    original.write_text("def original():\n    return 1\n")
    (src / "opaque.rs").write_text("fn external() {}\n")
    mapping = {
        "id": "m1", "assertion": "Own the original operation",
        "components": ["sample.owner"], "relation": "owns",
        "responsibility": "original.operation", "author": "author",
        "reviewer": "reviewer", "ruling": "review-1",
        "evidence": [{"path": "src/original.py", "start": 1, "end": 2,
                      "sha256": hashlib.sha256(original.read_bytes()).hexdigest()}],
    }
    review = tmp_path / "review.md"
    review.write_text("Public fixture: two independently issued review rulings.\n")
    mapping["review_sha256"] = hashlib.sha256(review.read_bytes()).hexdigest()
    facts, mappings, output = [tmp_path / name for name in ("facts.json", "mappings.json", "snapshot.json")]

    def commit(paths):
        git(root, "add", "-A")
        git(root, "commit", "-qm", "fixture revision")
        payload = {"format": "devtools-facts/1", "revision": git(root, "rev-parse", "HEAD"), "facts": {
            "component_is_listed": [{"component": "sample.owner"}],
            "component_has_module": [{"component": "sample.owner", "path": path} for path in paths],
        }}
        facts.write_text(json.dumps(payload))

    def run(*options, code=0):
        result = subprocess.run(
            [sys.executable, str(CLI), "--root", str(root), "--facts", str(facts), "--mappings",
             str(mappings), "--review", str(review), "--source", "src", "--output", str(output), *options],
            capture_output=True, text=True,
        )
        assert result.returncode == code, result.stderr
        return json.loads(output.read_bytes()) if output.exists() else None

    commit(["src/original.py"])
    mappings.write_text(json.dumps([mapping]))
    for invalid in ({**mapping, "id": 7}, {
        **mapping, "responsibility": "original.operation ",
    }, {
        **mapping,
        "evidence": [{"path": "src/opaque.rs", "start": 1, "end": 1,
                      "sha256": hashlib.sha256((src / "opaque.rs").read_bytes()).hexdigest()}],
    }):
        mappings.write_text(json.dumps([invalid]))
        run(code=2)
    mappings.write_text(json.dumps([mapping]))
    initial = run()
    assert initial["mappings"]["m1"]["state"] == "active"
    assert initial["inventory"]["src/opaque.rs"]["disposition"] == "unsupported"
    initial_bytes = output.read_bytes()
    run(code=2)
    assert output.read_bytes() == initial_bytes
    run("--previous", str(output))
    assert output.read_bytes() == initial_bytes

    original_facts = facts.read_bytes()
    retired = json.loads(original_facts)
    retired["facts"]["component_has_status"] = [{"component": "sample.owner", "status": "deprecated"}]
    facts.write_text(json.dumps(retired))
    run("--previous", str(output), "--require-current", code=2)
    assert output.read_bytes() == initial_bytes
    assert run("--previous", str(output))["mappings"]["m1"]["state"] == "stale"
    output.write_bytes(initial_bytes)

    omitted = json.loads(original_facts)
    omitted["facts"]["component_has_module"] = []
    facts.write_text(json.dumps(omitted))
    run("--previous", str(output), "--require-current", code=2)
    assert output.read_bytes() == initial_bytes
    facts.write_bytes(original_facts)

    added = src / "unknown.py"
    added.write_text("X = 1\n")
    commit(["src/original.py"])
    run("--previous", str(output), "--require-current", code=2)
    after_add = run("--previous", str(output))
    assert after_add["inventory"]["src/unknown.py"]["disposition"] == "unresolved"
    assert after_add["mappings"] == initial["mappings"]

    renamed = src / "renamed.py"
    original.rename(renamed)
    commit(["src/renamed.py"])
    before_rename = output.read_bytes()
    run("--previous", str(output), "--require-current", code=2)
    assert output.read_bytes() == before_rename
    after_rename = run("--previous", str(output))
    assert after_rename["mappings"]["m1"]["state"] == "stale"
    assert after_rename["history"] == [initial["mappings"]["m1"]]
    assert "src/original.py" not in after_rename["inventory"]
    stale_bytes = output.read_bytes()
    mappings.write_text("[]")
    run("--previous", str(output), "--require-current", code=2)
    assert output.read_bytes() == stale_bytes

    renewed = {**mapping, "evidence": [{**mapping["evidence"][0], "path": "src/renamed.py"}]}
    mappings.write_text(json.dumps([renewed]))
    before_unreviewed = output.read_bytes()
    run("--previous", str(output), code=2)
    assert output.read_bytes() == before_unreviewed

    renewed["ruling"] = "review-2"
    mappings.write_text(json.dumps([renewed]))
    assert run("--previous", str(output))["mappings"]["m1"]["state"] == "active"
    bad = {**renewed, "id": "dangling", "components": ["missing.owner"]}
    mappings.write_text(json.dumps([renewed, bad]))
    run("--previous", str(output), code=2)
    rollback = {**renewed, "ruling": mapping["ruling"]}
    mappings.write_text(json.dumps([rollback]))
    run("--previous", str(output), code=2)
    mappings.write_text(json.dumps([renewed]))

    (src / "nested").mkdir()
    moved = src / "nested" / "renamed.py"
    renamed.rename(moved)
    commit(["src/nested/renamed.py"])
    assert run("--previous", str(output))["mappings"]["m1"]["state"] == "stale"

    moved.unlink()
    commit([])
    assert run("--previous", str(output))["mappings"]["m1"]["state"] == "stale"
    before_refusal = output.read_bytes()
    bad = {**mapping, "id": "dangling", "components": ["missing.owner"]}
    mappings.write_text(json.dumps([renewed, bad]))
    run("--previous", str(output), code=2)
    assert output.read_bytes() == before_refusal

    mappings.write_text(json.dumps([renewed]))
    facts.unlink()
    run("--previous", str(output), code=2)
    assert output.read_bytes() == before_refusal


def test_staged_and_range_maintenance_use_only_the_selected_view(tmp_path):
    root = tmp_path / "project"
    root.mkdir()
    git(root, "init", "-q")
    git(root, "config", "user.email", "test@example.org")
    git(root, "config", "user.name", "test")
    (root / "src").mkdir()
    source = root / "src/scan.py"
    source.write_text("def scan():\n    return 1\n")
    review = root / "review.md"
    review.write_text("Independent review 1\n")
    mapping = {
        "id": "scan", "assertion": "Own source scans", "relation": "owns",
        "responsibility": "scan.source", "components": ["sample.scans"],
        "author": "author", "reviewer": "reviewer", "ruling": "review-1",
        "review_sha256": hashlib.sha256(review.read_bytes()).hexdigest(),
        "evidence": [{"path": "src/scan.py", "start": 1, "end": 2,
                      "sha256": hashlib.sha256(source.read_bytes()).hexdigest()}],
    }
    mappings = root / "mappings.json"
    mappings.write_text(json.dumps([mapping]))
    git(root, "add", "-A")
    git(root, "commit", "-qm", "reviewed source")
    base = git(root, "rev-parse", "HEAD")
    exporter = tmp_path / "exporter.py"
    exporter.write_text(
        "import json, pathlib, subprocess, sys\n"
        "assert sys.argv[1:3] == ['--root', str(pathlib.Path.cwd())]\n"
        "head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()\n"
        "print(json.dumps({'format': 'devtools-facts/1', 'revision': head, 'facts': {"
        "'component_is_listed': [{'component': 'sample.scans'}], "
        "'component_has_module': [{'component': 'sample.scans', 'path': p.as_posix()} "
        "for p in pathlib.Path('src').glob('*.py')]}}))\n"
    )
    baseline = tmp_path / "verified.json"
    command = [sys.executable, str(CLI), "--root", str(root), "--source", "src",
               "--exporter", str(exporter)]

    def run(*args, expected=0, reason=None):
        proc = subprocess.run([*command, *map(str, args)], text=True, capture_output=True)
        assert proc.returncode == expected, proc.stderr
        if reason:
            assert reason in proc.stderr
        return proc.stdout

    run("--mappings", mappings, "--review", review, "--output", baseline, "--require-current")
    original = baseline.read_bytes()
    state = root / ".git/dvt-ontology"
    state.mkdir()
    stored = state / f"snapshot-{hashlib.sha256(original).hexdigest()}.json"
    stored.write_bytes(original)
    receipt = root / "consultation.json"
    receipt.write_text(json.dumps({"version": 1, "head": base, "hits": [], "query": "scan.source",
                                   "ontology": {"sha256": hashlib.sha256(original).hexdigest()}}))
    options = ("--mappings", mappings.name, "--review", review.name,
               "--consultation", receipt.name, "--previous", stored, "--check-only")
    config = root / ".devtools/commit-checks.settings.json"
    config.parent.mkdir()
    hook_command = [sys.executable, str(CLI), "--root", ".", "--source", "src",
                    "--exporter", str(exporter), *map(str, options), "--hook-view"]
    config.write_text(json.dumps({"commands": {"ontology maintenance": hook_command}}))
    checker = CLI.parent.parent / "skills/commit-checks/scripts/check.py"

    def hook(*flags, expected=0):
        proc = subprocess.run([sys.executable, str(checker), "--root", str(root), *flags],
                              text=True, capture_output=True)
        assert proc.returncode == expected, proc.stdout + proc.stderr
        assert f"ontology maintenance exited {expected}" in proc.stdout

    git(root, "add", receipt.name, config.relative_to(root))
    git(root, "mv", "src/scan.py", "src/moved.py")
    moved = root / "src/moved.py"
    mapping["evidence"][0]["path"] = "src/moved.py"
    mappings.write_text(json.dumps([mapping]))
    run("--staged", *options, expected=2, reason="stale reviewed mappings")
    hook("--staged", expected=2)
    git(root, "add", mappings.name)
    verified = json.loads(run("--staged", *options))
    stored.write_bytes(b"changed")
    run("--staged", *options, expected=2, reason="invalid content-addressed prior")
    stored.write_bytes(original)
    assert verified["tree"] == git(root, "write-tree")
    assert verified["view"] == "staged" and verified["base"] == base
    run("--hook-view", *options, expected=2, reason="commit check's selected view")
    broken = json.loads(receipt.read_bytes())
    broken["ontology"] = None
    receipt.write_text(json.dumps(broken))
    git(root, "add", receipt.name)
    run("--staged", *options, expected=2, reason="different ontology snapshot")
    broken["ontology"] = {"sha256": hashlib.sha256(original).hexdigest()}
    receipt.write_text(json.dumps(broken))
    git(root, "add", receipt.name)
    hook("--staged")
    moved.write_text("def scan():\n    return 2\n")
    assert json.loads(run("--staged", *options)) == verified
    git(root, "add", "src/moved.py")
    refreshed_digest = hashlib.sha256(moved.read_bytes()).hexdigest()
    mapping["evidence"][0]["sha256"] = refreshed_digest
    mapping["ruling"] = "review-2"
    mappings.write_text(json.dumps([mapping]))
    git(root, "add", mappings.name)
    run("--staged", *options, expected=2)
    reviewed = {key: value for key, value in mapping.items() if key != "review_sha256"}
    binding = (json.dumps(reviewed, sort_keys=True, ensure_ascii=True, indent=2) + "\n").encode()
    review.write_text(json.dumps({"format": "devtools-ontology-review/1",
                                  "mapping_sha256": hashlib.sha256(binding).hexdigest(),
                                  "author": "author", "reviewer": "reviewer",
                                  "ruling": "review-2", "disposition": "accepted"}))
    mapping["review_sha256"] = hashlib.sha256(review.read_bytes()).hexdigest()
    mappings.write_text(json.dumps([mapping]))
    git(root, "add", mappings.name, review.name)
    assert json.loads(run("--staged", *options))["tree"] == git(root, "write-tree")
    hooks = root / ".git/hooks"
    pre_commit = hooks / "pre-commit"
    pre_commit.write_text("#!/bin/sh\nexec " + shlex.join(
        [sys.executable, str(checker), "--root", str(root), "--staged"]
    ) + "\n")
    pre_commit.chmod(0o755)
    staged_tree = git(root, "write-tree")
    git(root, "commit", "-qam", "re-reviewed")
    assert git(root, "rev-parse", "HEAD^{tree}") == staged_tree
    cumulative = json.loads(run("--range-base", base, *options))
    assert cumulative["revision"] == git(root, "rev-parse", "HEAD")
    assert cumulative["view"] == "range" and cumulative["base"] == base
    hook("--range", f"{base}..HEAD")
    assert cumulative["tree"] == git(root, "rev-parse", "HEAD^{tree}")
    assert baseline.read_bytes() == original

    updated = tmp_path / "updated.json"
    run("--range-base", base, *options[:-1], "--output", updated)
    refreshed = json.loads(updated.read_bytes())
    assert refreshed["mappings"]["scan"]["state"] == "active"

    def issued_review(candidate, name):
        file = root / name
        payload = (json.dumps(candidate, sort_keys=True, ensure_ascii=True, indent=2) + "\n").encode()
        file.write_text(json.dumps({
            "format": "devtools-ontology-review/1",
            "mapping_sha256": hashlib.sha256(payload).hexdigest(),
            "author": candidate["author"], "reviewer": candidate["reviewer"],
            "ruling": candidate["ruling"], "disposition": candidate.get("disposition", "accepted"),
        }))
        return {**candidate, "review_sha256": hashlib.sha256(file.read_bytes()).hexdigest()}

    preserved = {key: value for key, value in mapping.items() if key != "review_sha256"}
    withdrawal = {**preserved, "disposition": "withdrawn", "ruling": "review-3"}
    retained = issued_review({**preserved, "id": "keep", "responsibility": "scan.inventory",
                              "ruling": "review-4"}, "keep-review.json")
    receipt.write_text(json.dumps({
        "version": 1, "head": refreshed["revision"], "hits": [], "query": "scan.source",
        "ontology": {"sha256": hashlib.sha256(updated.read_bytes()).hexdigest()},
    }))
    bad = issued_review({**withdrawal, "assertion": "Changed while withdrawing"}, "withdraw-review.json")
    mappings.write_text(json.dumps([bad, retained]))
    git(root, "add", receipt.name, mappings.name, "withdraw-review.json", "keep-review.json")
    withdraw_args = ("--staged", "--check-only", "--mappings", mappings.name,
                     "--consultation", receipt.name, "--previous", updated,
                     "--review", "withdraw-review.json", "--review", "keep-review.json")
    run(*withdraw_args, expected=2, reason="withdrawal must preserve the preceding assertion")
    good = issued_review(withdrawal, "withdraw-review.json")
    mappings.write_text(json.dumps([good, retained]))
    git(root, "add", mappings.name, "withdraw-review.json")
    assert json.loads(run(*withdraw_args))["view"] == "staged"
    assert updated.read_bytes() == (json.dumps(refreshed, sort_keys=True, ensure_ascii=True, indent=2) + "\n").encode()

    # Input can omit a previously published withdrawal without making it stale.
    module = runpy.run_path(str(CLI.parent.parent / "skills/components/scripts/ontology_snapshot.py"))
    pre_commit.unlink()
    git(root, "commit", "-qm", "record reviewed withdrawal")
    current_facts = module["encode"]({**refreshed["structure"], "revision": git(root, "rev-parse", "HEAD")})
    withdrawn = module["snapshot"](root, current_facts, [good, retained], ["src"], refreshed, {
        good["review_sha256"]: (root / "withdraw-review.json").read_bytes(),
        retained["review_sha256"]: (root / "keep-review.json").read_bytes(),
    }, maintenance=True)
    mappings.write_text(json.dumps([retained]))
    git(root, "add", mappings.name)
    git(root, "commit", "-qm", "prune recorded withdrawal")
    current_facts = module["encode"]({**refreshed["structure"], "revision": git(root, "rev-parse", "HEAD")})
    pruned = module["snapshot"](root, current_facts, [retained], ["src"], withdrawn, {
        retained["review_sha256"]: (root / "keep-review.json").read_bytes(),
    }, maintenance=True)
    module["check_current"](pruned)
    assert pruned["mappings"]["scan"] == withdrawn["mappings"]["scan"]
    assert pruned["mappings"]["scan"]["state"] == "withdrawn"
