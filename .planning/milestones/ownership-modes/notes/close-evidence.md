# Ownership modes · local acceptance evidence

December 11, 2026. Review the [plan](ownership-modes-plan.md) as approved at [001](../001-plan.md). Its draft status line and the intake status describe the proposal at the time. The delegated [spec gate](phase-1-gate.md) and [phase record](../002-phase-1.md) supersede them. Neither record is amended. One phase was planned and completed.

## Decision and limits

Recommend advisory at adoption, including dev-tools after the reader upgrade. An index can describe a module without settling who should own it. Require reviewed ownership before starts only where the owner needs that assurance. A repository that wants to skip the check indefinitely can commit disabled. Neither choice relaxes ordinary owner gates. Only verified evidence is published.

The same previously omitted file is exercised across modes by test_mode_migration_and_recovery. The final focused selections exited 0 with 101 and 224 cases. They include the four regressions from the last review. The assigned responsibilities, endpoints and evidence paths match the base for components.ontology and phase.state. The owner approved their evidence refresh separately. The live ontology policy has no diff from 365052c6.

The old reader returned pending for the new policy. The rebuilt one verified the same ID on resume. The actual branch was also admitted on the legacy policy. Version 0.1.94 remains local. Check PR #135 and the release number at integration. Publish and upgrade readers before any live change. The owner retains those decisions.

## Close gates

The full selection ran once on beast-3 at 574399d2 using Python 3.11, the project GND pin and ten workers. Parallel scheduling changed no test selection. The hosted matrix is outside this local run. The project hook and index checks were also run against origin/main at 365052c6.

    1959 passed, 4 skipped in 272.97s (0:04:32)
    changed against origin/main (365052c): 83 file(s) differ; 0 to fix, 0 warning(s), 2 to reread, 2 of them subsystem(s)
    component index exited 0
    component search exited 0
    cumulative reachability exited 0
    search rules: no new findings
    {"action": "start", "current_receipt_sha256": "a68c4608c0bc72cd91a2df6839273dd2cd1750da492ac1fae5dc00bfa345af17", "id": "70c4d6bafdf5a3ebe7c4815b671acc3e1e4d288fb46400cc239955e1309e70c5", "kind": "milestone", "receipt_sha256": "1daf4cfb6f2890c7990bbf2a44c84458d7f5b35aaeefcbf5c96a559a253510b8", "reuse": true, "status": "admitted", "target": "ci-ownership-check"}

The 14 evidence digests in 001 and 53 in 002 matched at their own commits. Both phase reviews requested changes. The coordinator reproduced and repaired F1 and F2 in each round and rejected two unconfirmed claims with concrete probes. The final repairs are in 9e716a44. The test excerpt below is copied from tests/test_ontology_admission.py at that commit for direct comparison with the second review.

```python
@pytest.mark.parametrize("kind", ["malformed", "symlink", "managed"])
def test_hidden_committed_settings(tmp_path, kind):
    repo = ownership_repo(tmp_path)
    settings = repo.tools / "components_index.settings.json"
    name = settings.relative_to(repo.root).as_posix()
    if kind == "managed":
        digest = sha(settings.read_bytes())
        receipt = repo.root / ".devtools-receipt.json"
        receipt.write_bytes(encoded({"files": {name: {"mode": "0o644", "sha256": digest}}}))
        repo.policy.update(POLICY_V2)
        repo.policy["exclusions"][receipt.name] = "delivery receipt"
    else:
        repo.policy = POLICY_V2.copy()  # Missing scope must not mask invalid settings.
        if kind == "malformed":
            settings.write_text("{")
        else:
            settings.unlink()
            settings.symlink_to("../.devtools/components_index.settings.json")
    repo.save()
    subprocess.run(["git", "update-index", "--skip-worktree", name], cwd=repo.root, check=True)
    settings.unlink()
    if kind == "managed":
        assert repo.run()["ownership"] == "verified"
        verified = json.loads((repo.root / ".git/dvt-ontology/verified.json").read_bytes())
        assert verified["inputs"]["runtime"]["exporter_settings"] == digest
    else:
        assert repo.run(expected=3)["status"] == "pending"


@pytest.mark.parametrize("external", [False, True])
def test_exporter_parent_segments(tmp_path, external):
    repo = ownership_repo(tmp_path)
    repo.save()
    if external:
        shutil.copytree(repo.tools, tmp_path / "outside")
        exporter = repo.tools / "../../outside/components_index.py"
    else:
        exporter = repo.root / "src/../scripts/components_index.py"
    assert repo.run("start", "01", "--exporter", str(exporter))["status"] == "admitted"


@pytest.mark.parametrize("path", ["file", "dir/components_index.py", "dir/../scripts/components_index.py",
                                  "absent/../file"])
def test_exporter_repository_symlinks(tmp_path, path):
    repo = ownership_repo(tmp_path)
    (repo.root / "file").symlink_to(repo.tools / "components_index.py")
    (repo.root / "dir").symlink_to(repo.tools, target_is_directory=True)
    repo.policy.update(POLICY_V2)
    repo.save()
    assert repo.run("start", "01", "--exporter", str(repo.root / path), expected=3)["status"] == "pending"


```

The test report contained 1,963 cases and zero failures or errors. One live synthetic panel test requires explicit selection. The filesystem refused non-UTF-8 names for three filename controls. Those four skips are outside the ownership-mode cases.
