# Review brief: a phase's diff

You are an independent reviewer, working in a different tool from the one that produced
this work. Nothing here asks you to agree with it. Answer from the files themselves, not
from any summary of them, including this brief's.

## The question

Review only the milestone CI repair at 8e153623. Does this preserve C1 paired refusal and C6 upgrade compatibility without authorizing a locally edited companion? Examine catalog provenance, both copied providers and whether the test mutation still proves the missing negative. The original matrix lacked historical tags for test_handoff. All 137 cases then exited 0 on each platform after the tags were restored. The original C1 mutation also skipped challenge enforcement and therefore failed at the wrong diagnostic. Seven historical dvtp upgrades refused the unchanged Prove template. All 66 upgrade and 4 focused mutation cases exited 0 on each platform after repair. The 60 release and CI parity cases exited 0. Give numbered findings or No findings and a verdict for this repair only. Use only supplied dev-tools text.

## Claims to test

The author claims what follows. For each, try to show where it is false: a claim is
met only if you looked for the case that breaks it and did not find one.

- C1. Shared correction and regression tests follow.
diff --git a/devtools/PLUGIN_VERSION b/devtools/PLUGIN_VERSION
index 8bc53d52..1b87bf5d 100644
--- a/devtools/PLUGIN_VERSION
+++ b/devtools/PLUGIN_VERSION
@@ -1 +1 @@
-0.2.28
+0.2.29
diff --git a/devtools/ci_local.sh b/devtools/ci_local.sh
index a8dcd1fb..d9c4e117 100755
--- a/devtools/ci_local.sh
+++ b/devtools/ci_local.sh
@@ -39,8 +39,8 @@ from pathlib import Path
 import sys
 
 for name, expected in {
-    "devtools/plugin_parity.py": "c2d17de67844c24aba9734283f8357c50c2b43b35008b1ad8745d2fc9522a073",
-    "tests/fixtures/plugin-parity/cells.json": "61d864adea5ab965e43995f11d2abe14c290ab9214131a65fa54dc19fff83f49",
+    "devtools/plugin_parity.py": "d40ebad932e703e9e75b2fa73bc565561896bba3f54a56bd1aaf2a4f81b47b8e",
+    "tests/fixtures/plugin-parity/cells.json": "3f4084ce130f42173fbe0473f4a5fe6b49193c3da64d911c807c73e7ac4c093b",
 }.items():
     path = Path(name)
     if path.is_symlink() or not path.is_file() or sha256(path.read_bytes()).hexdigest() != expected:
diff --git a/devtools/plugin_parity.py b/devtools/plugin_parity.py
index 1d7b46fb..231f09ee 100644
--- a/devtools/plugin_parity.py
+++ b/devtools/plugin_parity.py
@@ -91,7 +91,7 @@ WORKFLOW = ".github/workflows/gates.yml"
 WORKFLOW_SHA256 = "9bf8acbae1f2d5d69d54e0e1227989efb127bc3b80922542e71a2ed169a18dc0"
 # The independent case review includes owner assignments, both controls,
 # applicability, static content and the observed answers for every probe.
-CASE_SHA256 = "61d864adea5ab965e43995f11d2abe14c290ab9214131a65fa54dc19fff83f49"
+CASE_SHA256 = "3f4084ce130f42173fbe0473f4a5fe6b49193c3da64d911c807c73e7ac4c093b"
 CLIENTS = ("codex", "claude")
 MODES = {
     "phase": {"planning", "roadmap", "exposure"},
diff --git a/devtools/release_plugins.py b/devtools/release_plugins.py
index 51eeee11..4cca0f1c 100644
--- a/devtools/release_plugins.py
+++ b/devtools/release_plugins.py
@@ -193,8 +193,8 @@ def check_behavior(head: str) -> None:
     """Exercise only committed files, without checkout filters, ignored replacements or release credentials."""
     runner = "devtools/plugin_parity.py"
     reviewed = {
-        runner: "c2d17de67844c24aba9734283f8357c50c2b43b35008b1ad8745d2fc9522a073",
-        "tests/fixtures/plugin-parity/cells.json": "61d864adea5ab965e43995f11d2abe14c290ab9214131a65fa54dc19fff83f49",
+        runner: "d40ebad932e703e9e75b2fa73bc565561896bba3f54a56bd1aaf2a4f81b47b8e",
+        "tests/fixtures/plugin-parity/cells.json": "3f4084ce130f42173fbe0473f4a5fe6b49193c3da64d911c807c73e7ac4c093b",
     }
     inputs = [*reviewed, "devtools/build_plugins.py", ".github/workflows/gates.yml",
               ".claude-plugin/marketplace.json", "devtools/PLUGIN_VERSION"]
diff --git a/skills/commit-checks/references/upgrade-prior.json b/skills/commit-checks/references/upgrade-prior.json
index 0dd9141e..46dfdb6c 100644
--- a/skills/commit-checks/references/upgrade-prior.json
+++ b/skills/commit-checks/references/upgrade-prior.json
@@ -221,6 +221,9 @@
     "550c627fe495c09d27c30c7671ad3df93e2abc54346ded2943e2ed263e6f625d",
     "8993c70bed7f8d22848d07d28326dde4f3433de801d85b54433905be49580a0a"
   ],
+  "skills/process-phase/templates/PROVE.md": [
+    "707f337bfea44800c0ddc68fbfafc924618db402d7687b1201992f9071d8cbd7"
+  ],
   "skills/process-phase/templates/continue-here.md": [
     "8fadb677c20a882cfa134f697797d8d8ad6be7bca76201aaf54827405b83942c",
     "aedf5ce00543908cfa432cfa8ef01def9fed1f2c0a180c1957b92f0c789b77b7"
diff --git a/tests/fixtures/plugin-parity/cells.json b/tests/fixtures/plugin-parity/cells.json
index d1a0cb43..ee7d518c 100644
--- a/tests/fixtures/plugin-parity/cells.json
+++ b/tests/fixtures/plugin-parity/cells.json
@@ -362,7 +362,7 @@
     },
     "skills/commit-checks/references/components-check.yml": "b29a0b4d8a418f23f9da96dfa3ee1eba6e3f217adc3cf14e284d46636980b647",
     "skills/commit-checks/references/toolchain.json": "849c2cf26a36dc71dc2e4a2cc35a1e4fa11f9aa4d922ace75bfd5844fca560b2",
-    "skills/commit-checks/references/upgrade-prior.json": "b86f21135d6e9f39506a35a263906994e7e3e120420d9096acb48b1d0c4af693",
+    "skills/commit-checks/references/upgrade-prior.json": "02d4edc5c0193bd9dd8f69b60eda6fd4d32775d366bc920db35d8defb40e5805",
     "skills/commit-checks/scripts/reach_evidence.orm.json": "864ff776cbd6bf5fa2bc392300213652ac9dccf0e7f73ac637be87214c2f41a3",
     "skills/components/SKILL.md": {
       "dvtp": "156039f0e1b2c6b07f05d12a2b3dfbf6cc5b385c600b9d7aa8d3694f2d62b4a8",
diff --git a/tests/test_plugin_parity.py b/tests/test_plugin_parity.py
index 9293d4bb..93925b69 100644
--- a/tests/test_plugin_parity.py
+++ b/tests/test_plugin_parity.py
@@ -673,7 +673,8 @@ def advance(route, selection, supervisor):
 @pytest.mark.parametrize("provider", SIDES)
 def test_parity_claim_controls(repo, provider):
     script = repo / "skills/phase/process-phase/scripts/phase_tool.py"
-    dispatch = "def check_prove(pl: Planning, nn: str, notes=None) -> list:"
+    # Leave challenge enforcement intact so only the missing negative can escape.
+    dispatch = "def check_claim_controls(pl: Planning, nn: str, methods: list, *, facts, retained, text, path) -> list:"
     original = script.read_text()
     assert original.count(dispatch) == 1
     script.write_text(original.replace(dispatch, dispatch + "\n    return []"))
diff --git a/tests/test_reach_upgrade.py b/tests/test_reach_upgrade.py
index a76517ca..5864a55e 100644
--- a/tests/test_reach_upgrade.py
+++ b/tests/test_reach_upgrade.py
@@ -16,6 +16,7 @@ UNIT = ".devtools/commit-checks"
 POLICY = ".devtools/reachability.json"
 PRIOR = "skills/commit-checks/references/upgrade-prior.json"
 SELECTION = "skills/process-phase/references/verification-selection.md"
+PROVE = "skills/process-phase/templates/PROVE.md"
 SUPPORTED_RELEASES = {
     "plugins-v0.1.53": "4ab142d046900e81ea71de500c4d61562a75064f",
     "plugins-v0.1.54": "11191b6b37a2ae5f64b2c288ed52f8877721d78b",
@@ -400,6 +401,8 @@ def test_upgrade_prior_catalog():
     expected[PRIOR].add(hashlib.sha256(previous).hexdigest())
     for tag, revision in SUPPORTED_RELEASES.items():
         provider = "dvt-milestone" if tag == "plugins-v0.1.53" else "dvtm"
+        phase = "dvt-phase" if tag == "plugins-v0.1.53" else "dvtp"
+        expected.setdefault(PROVE, set()).add(hashlib.sha256(released(revision, phase, PROVE)).hexdigest())
         for path in (PRIOR, SELECTION):
             expected.setdefault(path, set()).add(hashlib.sha256(released(revision, provider, path)).hexdigest())
     # Pin the changed companions independently of the proposed installer's inventory.
@@ -434,16 +437,20 @@ def install_supported_release(repo, tmp_path, tag, old_name):
     subprocess.run([sys.executable, installer, "--root", repo, "--prepare-manual"], check=True)
 
 
-def test_upgrade_refuses_edited_verification_selection(project, tmp_path):
+@pytest.mark.parametrize("old, new, companion", [
+    ("dvt-milestone", "dvtm", SELECTION),
+    ("dvt-phase", "dvtp", PROVE),
+])
+def test_upgrade_refuses_edited_companion(project, tmp_path, old, new, companion):
     from test_workflow_routing_setup import snapshot
 
     repo, _ = project
-    install_supported_release(repo, tmp_path, "plugins-v0.1.53", "dvt-milestone")
-    path = f"{UNIT}/plugin/{SELECTION}"
+    install_supported_release(repo, tmp_path, "plugins-v0.1.53", old)
+    path = f"{UNIT}/plugin/{companion}"
     put(repo, path, (repo / path).read_bytes() + b" ")
     base = save(repo)
     before = snapshot(repo)
-    error = action(repo, "enable", "--target", base, "--root", "demo", code=2)
+    error = action(repo, "enable", "--target", base, "--root", "demo", plugin=ROOT / "plugins" / new, code=2)
     assert f"{path} differs from release; preserve and reconcile the local file" in error
     assert snapshot(repo) == before
     assert git(repo, "rev-parse", "HEAD") == base
- C2. Relevant release and probe context.
    return plugin


def matches_release(data, source, previous, digests):
    return (data == source.read_bytes() or hashlib.sha256(data).hexdigest() in digests
            or (previous is not None and previous.is_file() and data == previous.read_bytes()))


def companions(project, mapped, declined, previous, plugin, historic):
    if plugin.resolve().is_relative_to(project):
        raise ValueError("run from a trusted dev-tools release outside the project")
    unit = mapped.get("skills/commit-checks", ".devtools/commit-checks")
    if previous and (not (previous/".claude-plugin/plugin.json").is_file()
                     or previous.resolve().is_relative_to(project)):
        raise ValueError("--previous-release needs a trusted external plugin directory")
    origin = plugin/"skills/commit-checks"
    template = "skills/commit-checks/references/components-check.yml"
    wanted = {}
    def add(dest, ref, owner):
        if any(Path(owner).is_relative_to(d) for d in declined):
            raise ValueError(f"{owner} declined in .devtools.toml; review this project choice")
        local(project, dest)
        if dest in wanted:
            raise ValueError(f"conflicting delivery destination {dest}")
        old = previous/ref if previous else None
        wanted[dest] = (plugin/ref, old)
    for dest, src in delivery_sources(origin, "plugin").items():
        rel = src.relative_to(plugin).as_posix()
        add(str(Path(unit)/dest), rel, rel if str(dest).startswith("plugin/skills/") else "skills/commit-checks")
    for source in (WORKER, WORKER.replace(".py",".orm.json"), INDEX):
        if source in mapped:
            add(mapped[source], source, source)
    workflow = mapped.get(WORKFLOW, ".github/workflows/components-check.yml")
    if Path(workflow).parent != Path(".github/workflows") or unit != ".devtools/commit-checks":
        raise ValueError(f"manual PR integration required for runner {unit} at {workflow}")
    # Preserve the paths of known workflows. A customized range job needs its owner's review.
    existing_workflows = []
    for path in sorted((project/".github/workflows").glob("*")):
        if path.suffix not in (".yml",".yaml"):
            continue
        raw = local(project, str(path.relative_to(project))).read_bytes()
        if matches_release(raw, plugin/template, previous/template if previous else None,
                           historic.get(template, ())):
            existing_workflows.append(str(path.relative_to(project)))
            continue
        commands = [line for line in raw.splitlines() if not line.lstrip().startswith(b"#")]
        if any(re.search(rb"(?:check\.py|\$runner)[\x22\x27]?\s+--range(?:\s|=)", line) for line in commands):
            raise ValueError(f"manual PR integration required: {path.relative_to(project)}")
    for name in existing_workflows or [workflow]:
        add(name, template, WORKFLOW)
    return wanted


def prepare(project, shadow, base, head, choices, previous=None):
    """Only the disposable checkout receives the policy, managed files and refreshed index."""
    project, shadow = project.resolve(), shadow.resolve()
    if preference(project).get("declined"):
        raise ValueError("project declined reachability; explicitly reconsider first")
    cfg, mapped = read_config(shadow)
    policy = select_policy(shadow, base, head, choices)
    plugin = release_plugin(shadow)
    historic = json.loads((plugin/"skills/commit-checks/references/upgrade-prior.json").read_bytes())
    wanted = companions(project, mapped, cfg.get("declined", []), previous, plugin, historic)
    for dest, (src, old) in wanted.items():
        path = local(shadow, dest)
        current = local(project, dest)
        key = str(src.relative_to(plugin))
        if current.exists() and not matches_release(current.read_bytes(), src, old, historic.get(key, ())):
            hint = (". For an unrecognized release, retry with --previous-release PATH pointing to "
                    "the exact trusted plugin outside the project" if previous is None else "")
            raise ValueError(f"{dest} differs from release; preserve and reconcile the local file{hint}")
        if current.exists() and current.stat().st_mode & 0o100 != src.stat().st_mode & 0o100:
            raise ValueError(f"{dest}: reconcile local executable mode")
        atomic(path, src.read_bytes(), src.stat().st_mode & 0o777)
    if not local(shadow, POLICY).exists():
        atomic(local(shadow, POLICY), (json.dumps(policy, indent=2)+"\n").encode())
    def _claim_controls(self, path, project):
        """Remove a negative case and rebind every digest so only the pair is missing."""
        planning = project / ".planning"
        phase = planning / "phases/04-lending"
        evidence = phase / "04-EVIDENCE"
        evidence.mkdir(parents=True)
        (planning / "STATE.md").write_text("---\ncurrent_phase: 04\n---\n")
        (planning / "ROADMAP.md").write_text("## Phase 4: Lending\n- **Slug:** lending\n")
        (phase / "04-CONTEXT.md").write_text(
            "---\ntrial_home: trials\nclaim_controls: required\n---\n## Goals and targets\n"
            "| Goal id | Verdict |\n|---|---|\n| G1 | Go |\n")

        def run(*args, code=0):
            return json.loads(command(path, "--root", project, "--format", "json", *args,
                                      env=environment(project.parent), code=code)[0])

        trial = run("trial", "--phase", "04", "--new", "--question", "Can inactive patrons borrow?",
                    "--asset", "copy", "--rerun", "local replay")["data"]["id"]
        run("trial", "--phase", "04", "--close", trial, "--disposition", "kept", "--result", "measured")

        def save(name, value):
            raw = json.dumps(value).encode()
            (project / "trials" / trial / name).write_bytes(raw)
            return digest(raw)

        def prove(inputs, expected, controls, code):
            claim = dict(goal="G1", hypothesis="Active members only", scope="One branch",
                         falsifier="Inactive loan", limits="No renewals", controls=controls)
            sha = save("controls.json", dict(version=1, trial=trial, claims=[claim],
                       inputs_sha256=save("inputs.json", inputs),
                       expectations_sha256=save("expectations.json", expected)))
            (evidence / "prove.md").write_text(
                "---\nprove_format: 2\n---\n## 4. Validated oracle cases\n### Claim controls\n"
                f"| Goal | Trial id | SHA256 |\n|---|---|---|\n| G1 | {trial} | {sha} |\n"
                "## 5. Contract\n### Method record\n"
                "| Goal | Asset (hash) | Metric before → after; items lost | Inputs given (paths) | "
                "Tools allowed | Instruction file (path, sha256) | Model, effort | Turns | Wall | Spend | "
                "Evidence folder | Trial id |\n|" + "---|" * 12 + "\n| G1 |" + " none |" * 9 +
                f" trials | {trial} |\n")
            try:
                return run("check", "--prove", "04", code=code)
            except ValueError as exc:
                # The isolated worker reports only the last line of the exception.
                raise ValueError(f"claim controls: {str(exc).splitlines()[0]}") from exc

        good = {"id": "a", "observed": "allow"}
        bad = {"id": "b", "observed": "deny"}
        pair = prove({"a": "active", "b": "inactive"}, {"a": "allow", "b": "deny"}, [good, bad], 0)
        advisory, enforced = self._challenge(phase, trial, run, save)
        (project / "trials" / trial / "challenge.json").unlink()
        missing = prove({"a": "active"}, {"a": "allow"}, [good], 1)
        return (pair["data"]["checks"], [i["message"] for i in missing["data"]["issues"]],
                advisory, enforced)

    def _challenge(self, phase, trial, run, save):
        """Compare broken and frozen evidence before removing the paired controls."""
        context = phase / "04-CONTEXT.md"
        original = context.read_text()
        advisory, enforced = [], []

        def challenge():
            try:
                context.write_text(original)
                info = run("check", "--prove", "04")
                context.write_text(original.replace("trial_home:", "challenge: required\ntrial_home:"))
                refusal = run("check", "--prove", "04", code=1)
            except ValueError as exc:
                raise ValueError(f"challenge: {str(exc).splitlines()[0]}") from exc
            advisory.extend(n for n in info["data"]["notes"] if n.startswith("challenge "))
            enforced.extend(i["message"] for i in refusal["data"]["issues"])
            return advisory[-1] if advisory else ""

        save("challenge.json", {})

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = ROOT/"plugins/dvtm"
UNIT = ".devtools/commit-checks"
POLICY = ".devtools/reachability.json"
PRIOR = "skills/commit-checks/references/upgrade-prior.json"
SELECTION = "skills/process-phase/references/verification-selection.md"
PROVE = "skills/process-phase/templates/PROVE.md"
SUPPORTED_RELEASES = {
    "plugins-v0.1.53": "4ab142d046900e81ea71de500c4d61562a75064f",
    "plugins-v0.1.54": "11191b6b37a2ae5f64b2c288ed52f8877721d78b",
    "plugins-v0.1.58": "0dd174e50b1c579e3f7db61429f16511613d39e7",
    "plugins-v0.1.60": "42c3df4323080fffd77d5ec681058eeee7e91d84",
    "plugins-v0.1.66": "462bc237e0c58edbefbaf290c0f52149c000170f",
    "plugins-v0.1.96": "9d289256ecb8a70d2b7c803e5620b8b85a0b9c5e",
    "plugins-v0.2.0": "166725738f8ccb14381760555aeb06475b8f4da9",
}


def git(repo, *args):
    assert "token accounting backfill" in refused
    assert git(repo, "status", "--porcelain") == before
    assert not (repo / POLICY).exists()


def test_upgrade_prior_catalog():
    def released(revision, provider, path):
        return subprocess.check_output([
            "git", "--no-replace-objects", "cat-file", "blob", f"{revision}:plugins/{provider}/{path}",
        ], cwd=ROOT)

    # Keep the 0.2.0 catalog intact. Each new digest must come from a released file at that path.
    previous = released(SUPPORTED_RELEASES["plugins-v0.2.0"], "dvtm", PRIOR)
    expected = {key: set(values) for key, values in json.loads(previous).items()}
    expected[PRIOR].add(hashlib.sha256(previous).hexdigest())
    for tag, revision in SUPPORTED_RELEASES.items():
        provider = "dvt-milestone" if tag == "plugins-v0.1.53" else "dvtm"
        phase = "dvt-phase" if tag == "plugins-v0.1.53" else "dvtp"
        expected.setdefault(PROVE, set()).add(hashlib.sha256(released(revision, phase, PROVE)).hexdigest())
        for path in (PRIOR, SELECTION):
            expected.setdefault(path, set()).add(hashlib.sha256(released(revision, provider, path)).hexdigest())
    # Pin the changed companions independently of the proposed installer's inventory.
    for tag in ("plugins-v0.1.96", "plugins-v0.2.0"):
        revision = SUPPORTED_RELEASES[tag]
        for provider in ("dvtp", "dvtm"):
            paths = [
                ".claude-plugin/plugin.json", "skills/commit-checks/scripts/check.py",
                "skills/commit-checks/scripts/install.py", "skills/process-phase/references/review-tool.md",
                "skills/process-phase/scripts/review_tool.py",
            ]
            if provider == "dvtp":
                paths.extend(["skills/process-phase/references/implement.md", "skills/process-phase/scripts/phase_tool.py"])
                if tag == "plugins-v0.2.0":
                    paths.append("skills/process-phase/scripts/codex_gate.py")
            if tag == "plugins-v0.2.0":
                paths.extend(["skills/components/scripts/rules_check.py", "skills/workflow-routing/scripts/setup.py",
                              "skills/workflow-routing/scripts/hook_setup.py"])
            for path in paths:
                expected.setdefault(path, set()).add(hashlib.sha256(released(revision, provider, path)).hexdigest())
    catalog = (ROOT / PRIOR).read_bytes()
    assert {k: sorted(v) for k, v in json.loads(catalog).items()} == {k: sorted(v) for k, v in expected.items()}
    for provider in ("dvtp", "dvtm"):
        assert (ROOT / "plugins" / provider / PRIOR).read_bytes() == catalog


def install_supported_release(repo, tmp_path, tag, old_name):
    release = tmp_path / "release"
    git(ROOT, "clone", "-q", "--shared", "--branch", tag, str(ROOT), str(release))
    assert git(release, "--no-replace-objects", "rev-parse", "HEAD") == SUPPORTED_RELEASES[tag]
    installer = release / "plugins" / old_name / "skills/commit-checks/scripts/install.py"
    subprocess.run([sys.executable, installer, "--root", repo, "--prepare-manual"], check=True)


@pytest.mark.parametrize("old, new, companion", [
    ("dvt-milestone", "dvtm", SELECTION),
    ("dvt-phase", "dvtp", PROVE),
])
def test_upgrade_refuses_edited_companion(project, tmp_path, old, new, companion):
    from test_workflow_routing_setup import snapshot

    repo, _ = project
    install_supported_release(repo, tmp_path, "plugins-v0.1.53", old)
    path = f"{UNIT}/plugin/{companion}"
    put(repo, path, (repo / path).read_bytes() + b" ")
    base = save(repo)
    before = snapshot(repo)
    error = action(repo, "enable", "--target", base, "--root", "demo", plugin=ROOT / "plugins" / new, code=2)
    assert f"{path} differs from release; preserve and reconcile the local file" in error
    assert snapshot(repo) == before
    assert git(repo, "rev-parse", "HEAD") == base
    assert not git(repo, "status", "--porcelain")


@pytest.mark.parametrize(("tag", "old_name", "new_name"), [
    ("plugins-v0.1.53", "dvt-phase", "dvtp"),
    ("plugins-v0.1.53", "dvt-milestone", "dvtm"),
    ("plugins-v0.1.54", "dvtp", "dvtp"),
    ("plugins-v0.1.54", "dvtm", "dvtm"),
    ("plugins-v0.1.58", "dvtp", "dvtp"),
    ("plugins-v0.1.58", "dvtm", "dvtm"),
    ("plugins-v0.1.60", "dvtp", "dvtp"),
    ("plugins-v0.1.60", "dvtm", "dvtm"),
    ("plugins-v0.1.66", "dvtp", "dvtp"),
    ("plugins-v0.1.66", "dvtm", "dvtm"),
])
def test_upgrade_from_supported_releases(project, tmp_path, tag, old_name, new_name):
    repo, _ = project
    install_supported_release(repo, tmp_path, tag, old_name)
    base = save(repo)

    if tag in ("plugins-v0.1.58", "plugins-v0.1.60"):
        private = tmp_path / "private"
        private.mkdir(mode=0o700)
        empty = tmp_path / "empty-trace-root"
        empty.mkdir()
        config = private / "backfill.json"
        config.write_text(json.dumps({
            "start": "2026-12-05", "end": "2026-12-06", "snapshot": str(private / "snapshot.json"),
            "codex_root": str(empty),
        }))
        config.chmod(0o600)
        git(repo, "config", "--local", "devtools.usageBackfill", str(config))
        initial = json.loads(action(repo, "post-upgrade", plugin=ROOT / "plugins" / new_name))["token_backfill"]
        put(repo, ".planning/reviews/pr-1-r1/run.json", '{"reviewer":"claude","state":"done"}')
    plugin = ROOT / "plugins" / new_name
    result = json.loads(action(repo, "enable", "--target", base, "--root", "demo", plugin=plugin))
    assert result["evidence_ok"]
    if tag in ("plugins-v0.1.58", "plugins-v0.1.60"):
        backfill = result["token_backfill"]
        assert backfill["status"] == "verified"
        assert backfill["sources"] == {"claude": "not-configured", "codex": "no-matching-files"}
        assert backfill["report"]["coverage"]["observations"] == 0
        assert backfill["snapshot"] != initial["snapshot"]
        for version in (initial, backfill):
            assert (private / version["snapshot"]).is_file()
            assert (private / version["digest_receipt"]).is_file()
    else:
        assert result["token_backfill"] == {"status": "not-opted-in"}
    assert f"{UNIT}/plugin/.claude-plugin/plugin.json" in result["written"]
    bundle = repo / UNIT / "plugin"
    for path in bundle.rglob("*"):
        if path.is_file():
            assert path.read_bytes() == (plugin / path.relative_to(bundle)).read_bytes()


def test_enable_trial_is_retained_and_preserves_index(project):
    repo, base = project
    put(repo, "unrelated.txt", "keep\n")
    git(repo, "add", "unrelated.txt")
    original = git(repo,"write-tree")
    result = json.loads(action(repo, "enable","--target",base,"--root","demo"))
                               "--codex-plugin-root", plugin, "--codex-provider", provider), 0)
    return previous, plugin, save(repo)


@pytest.mark.parametrize("workflow", ["phase", "milestone"])
@pytest.mark.parametrize("tag,switch", [
    ("plugins-v0.1.53", True), ("plugins-v0.1.96", True), ("plugins-v0.2.0", True),
    ("plugins-v0.1.96", False), ("plugins-v0.2.0", False),
])
def test_parity_upgrade_reach(project, tmp_path, workflow, tag, switch):
    from test_workflow_routing_setup import PLUGINS, snapshot

    repo, base = project
    old = PLUGINS[workflow]
    provider = ("dvtm" if old == "dvtp" else "dvtp") if switch else old
    previous, plugin, head = routed_release(repo, tmp_path, tag, workflow, provider)
    # Switched projects exercise adoption. Same-provider upgrades also check the old base verifier.
    target = base if switch else head
    command = ("enable", "--target", target)
    before = snapshot(repo)
    if switch:
        refusal = f"wrong provider {old}; use {provider}"
        assert refusal in inspect(repo, target, plugin, code=2)
        assert snapshot(repo) == before
        for prior in (None, plugin, repo / UNIT / "plugin"):
            options = ("--previous-release", prior) if prior else ()
            assert refusal in action(repo, *command, *options, plugin=plugin, code=2)
            assert snapshot(repo) == before
        command += ("--previous-release", previous)
    else:
        shutil.rmtree(previous)
    result = json.loads(action(repo, *command, plugin=plugin))
    assert result["ok"] and result["evidence_ok"] and result["head"] == head
    assert result["status"] == ("adoption-trial" if switch else "enforced")
    assert result["token_backfill"] == {"status": "not-opted-in"}
    assert result["roots"] == json.loads(before[Path(POLICY)][1])["roots"]
    assert git(repo, "rev-parse", "HEAD") == head and not git(repo, "diff", "--cached")
    after = snapshot(repo)
    for path, original in before.items():
        if not path.is_relative_to(UNIT):
            assert after[path] == original
    assert (repo / UNIT / "plugin/.claude-plugin/plugin.json").read_bytes() == (
        plugin / ".claude-plugin/plugin.json").read_bytes()
    save(repo)
    assert git(repo, "rev-parse", "HEAD^{tree}") == result["tree"]
    saved = snapshot(repo)
    report = inspect(repo, target, plugin)
    assert report["threshold"] == 37 and report["declined"] == ["skills/coders"]
    phase = next(row for row in report["checks"] if row["name"] == "phase")
    if workflow == "phase":
        assert phase["state"] == "present"
    else:
@pytest.mark.parametrize("provider", SIDES)
def test_parity_claim_controls(repo, provider):
    script = repo / "skills/phase/process-phase/scripts/phase_tool.py"
    # Leave challenge enforcement intact so only the missing negative can escape.
    dispatch = "def check_claim_controls(pl: Planning, nn: str, methods: list, *, facts, retained, text, path) -> list:"
    original = script.read_text()
    assert original.count(dispatch) == 1
    script.write_text(original.replace(dispatch, dispatch + "\n    return []"))
    rebuild(repo)
    done = run_probe(repo, "phase_tool", provider)
    assert done.returncode == 1 and "phase_tool.py: claim controls:" in done.stderr, done.stderr
    assert "expected exit 1" in done.stderr and "got 0" in done.stderr


@pytest.mark.parametrize("provider", SIDES)
def test_parity_challenge(repo, provider):
    script = repo / "skills/phase/process-phase/scripts/phase_tool.py"
    dispatch = "if mode == \"required\":  # enforce challenge"
    original = script.read_text()
    assert original.count(dispatch) == 1
    script.write_text(original.replace(dispatch, "if False:"))
    rebuild(repo)
    done = run_probe(repo, "phase_tool", provider)
    assert done.returncode == 1 and "challenge" in done.stderr, done.stderr
    assert "expected exit 1" in done.stderr and "got 0" in done.stderr
        if not table or "Verdict" not in table[0][1]:
            continue
        verdict = table[0][1].index("Verdict")
        for _, cells in table[1:]:
            if len(cells) > verdict and cells[verdict].startswith(("Go", "Pivot")) and cells[0] not in goals:
                issues.append(issue(rel(pl.root, path), 0, "prove", "missing method record for " + cells[0]))
            if mode == "required":
                value = cells[verdict] if len(cells) > verdict else ""
                if not cells[0] or cells[0] in selected or not re.fullmatch(r"Go|Pivot:\s*\S.*|Kill(?:\b.*)?", value):
                    issues.append(issue(rel(pl.root, path), 0, "prove", "expected a unique goal and measured verdict"))
                selected[cells[0]] = value
    if mode is not None and (mode != "required" or version != "2"):
        issues.append(issue(rel(pl.root, path), 0, "prove", "claim_controls needs required and prove_format: 2"))
        return issues
    if version != "2" and ("challenge" in parse_frontmatter(context_text)
                           or _replay_settings(split_frontmatter(context_text)[0])
                           or _trial_bindings(split_frontmatter(context_text)[0], set(), "inheritance_")[1]):
        issues.extend(check_challenge(pl, nn, [], facts={}, notes=notes))
    if version == "2":
        methods = [cells for _, cells in tables[0][1:]] if tables and tables[0][0][1] == expected else []
        facts = trial_facts(pl, nn, methods)
        issues.extend(check_challenge(pl, nn, methods, facts=facts, notes=notes))
        if mode == "required":
            if not facts.get("trial_log"):
                return issues + [issue(rel(pl.root, path), 0, "prove", "Claim controls require a trial home and log")]
            if not selected or len(tables) != 1 or len(re.findall(r"^### Method record\b", text, re.M)) != 1:
                issues.append(issue(rel(pl.root, path), 0, "prove", "expected goal verdicts and one method table"))
            retained = {goal for goal, value in selected.items() if value.startswith(("Go", "Pivot"))}
            issues.extend(check_claim_controls(pl, nn, methods, facts=facts, retained=retained, text=text, path=path))
        # Plain, unpaid registrations keep the original structural prove gate on a machine
        # without GND. An enabled requirement or native experiment still needs its judge.
        if (trial_gnd(pl) or SETTINGS.get("paid_entry_points") or facts.get("paid_trial")

## The change under review

The work from `72013c1311b02f19003e9b8d8e1579df4eb00b26` to the working tree at `8e1536232b36`. Its diff is `.planning/milestones/prove-experiments/notes/reviews/phase-6-ci-r1/diff.patch`.

## What to read

Paths are relative to the repository root, the directory you start in. Before you rely
on a file, check its SHA-256 (`shasum -a 256 <path>`); if one differs, say so first in
your answer: you are not reading the bytes this brief names.

| File | SHA-256 |
|---|---|
| `.planning/milestones/prove-experiments/notes/reviews/phase-6-ci-r1/diff.patch` | `81a5846a36a2ca33fae8569e1d8936e040b80b5eb49ad544d00eca958da90a22` |
| `.devtools/components/COMPONENTS.md` | `bd1bc09f0a1ba9a346f4970a58564b58c624403a54564dd80dd760d80f2520a1` |
| `.devtools/reach-evidence.json` | `dce2ee036c95485d9747b787d7fd87fc423786e3fa557fb9dbebdc2c82e2ff1f` |
| `devtools/PLUGIN_VERSION` | `54d41562d736496499b3132f249565fd614136017239227ba521b854fb5925a4` |
| `devtools/ci_local.sh` | `ee4c87aa79eaa300d57b3ed40706bb7c082c89162964657c0cdb6a157d7a3e68` |
| `devtools/plugin_parity.py` | `d40ebad932e703e9e75b2fa73bc565561896bba3f54a56bd1aaf2a4f81b47b8e` |
| `devtools/release_plugins.py` | `e52bcf476aad338077c1a34df89d67a137e665150e540d8de07e31ed8b13b435` |
| `plugins/dvtm/.claude-plugin/plugin.json` | `39cc6049cb502e000a95e572cca437581d054aaa578d820eda4a64dad75bdfe5` |
| `plugins/dvtm/skills/commit-checks/references/upgrade-prior.json` | `02d4edc5c0193bd9dd8f69b60eda6fd4d32775d366bc920db35d8defb40e5805` |
| `plugins/dvtp/.claude-plugin/plugin.json` | `1d8c6646e8b353943fddf9f5ac0e863b7523ee7c7de9300564e9f77f1db4c965` |
| `plugins/dvtp/skills/commit-checks/references/upgrade-prior.json` | `02d4edc5c0193bd9dd8f69b60eda6fd4d32775d366bc920db35d8defb40e5805` |
| `skills/commit-checks/references/upgrade-prior.json` | `02d4edc5c0193bd9dd8f69b60eda6fd4d32775d366bc920db35d8defb40e5805` |
| `tests/fixtures/plugin-parity/cells.json` | `3f4084ce130f42173fbe0473f4a5fe6b49193c3da64d911c807c73e7ac4c093b` |
| `tests/test_plugin_parity.py` | `b3223504e07e655738278de12103bf86f17f11ab59c49648a7e4fd70319027b4` |
| `tests/test_reach_upgrade.py` | `01c2ea6b91c0ae52e105247e6d10887c681b27e3c094cfa9fa86e228786cea51` |
| `.planning/milestones/prove-experiments/notes/phase-6-spec.md` | `9bcd6f74b0e4a22b36178c1082014e03e96df9f5f9de7264b8939171e0d91a21` |

You may read anything else in the repository that helps you answer.

## A standing check: code fitted to its examples

Whatever the question above, also look in the code this change adds or changes for a
solution that handles the examples in its tests and fixtures, and not the whole class of
input it is given:

- a regular expression, string split, slice or index over structured text (JSON, YAML,
  TOML, source code, paths, command lines) that a parser or an existing reader in this
  repository already reads;
- a pattern over output this project renders itself (a report, a table, a log line), where
  the code could have been handed the data instead;
- a pattern fitted to the fixtures: it matches every committed example and fails on a
  legal input with other whitespace, quoting, casing, nesting, Unicode or a line break;
- a branch on one literal name, file or message, added to make one case pass;
- a second matcher for something an existing helper already does.

A regular expression is not a finding in itself: one that states the whole grammar of a
flat token (an identifier, a version number, a hex digest) is the right tool. For each
suspect, build a legal input that the tests and fixtures lack and run the code on it.
Report a finding only with that input: what the code returned and what it should have
returned. A suspicion with no breaking input is style: label it so. In your list of what
you checked, name each matcher you tried and the input you tried it with.

## Rules

- Read only. Do not edit, create, stage, commit, push or post anything.
- Do not open `.env` files, keys, tokens, `auth.json` or any other credential file, and do
  not print environment variables. If you need one, name it and go on without it.
- A finding names its file and line and the consequence someone would observe. Run what
  you can to show it; where you only read, say so.

## What to return

1. Findings, each with an id (F1, F2, ...), file and line, what is wrong, the observable
   consequence, and how to reproduce it. A finding with no observable consequence is
   style: label it so.
2. What you checked and found true.
3. What you could not check, and why.
4. A last line: `VERDICT: APPROVE` or `VERDICT: CHANGES_REQUESTED`.
