import hashlib
import json
from pathlib import Path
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
