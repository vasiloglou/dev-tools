#!/usr/bin/env python3
"""Build the Claude Code plugins in plugins/ from the skills in this repository.

    python3 devtools/build_plugins.py          # write plugins/ and .claude-plugin/marketplace.json
    python3 devtools/build_plugins.py --check  # exit 1 if they differ from what a build writes
    python3 devtools/build_plugins.py --check --parity-base REV  # compare the current directory to Git

The two marketplace names share one catalog. Both process-phase protocols
retain their original resources and have distinct canonical names. The legacy
name selects a continuation under the installed plugin's invocation policy.

A plugin is one copy shared by every project, so the build rewrites what in a synced copy
points into the project. Script paths become ``${CLAUDE_PLUGIN_ROOT}/skills/...``, which
Claude Code fills in. The project's rules, which a synced copy keeps in
``references/project.md`` beside the skill, are ``.devtools/project.md`` in the project. The
scripts read their settings from ``.devtools/<script>.settings.json`` in the project when they
run from a plugin (they look for ``.claude-plugin/plugin.json`` above themselves).
``{{devtools:<key>}}`` takes the default in VALUES. Every rewrite must change some file, so
one that stops matching fails the build instead of leaving a stale path.

Scripts are copied byte for byte. The standalone usage reader's GND decisions come from
skills/coders/references/gnd-decisions.json. A build needs GND, at the pinned revision, only
when that file no longer matches its models, evaluator or pin. plugins/ is generated: change the skills, then rebuild.
"""
from __future__ import annotations

import sys

if sys.version_info < (3, 11):  # toolchain minimum
    sys.stderr.write(f"{sys.argv[0]} needs Python 3.11 or newer (this is {sys.version_info[0]}.{sys.version_info[1]})\n")
    raise SystemExit(2)


import argparse
from contextlib import chdir
import hashlib
import io
import json
import os
import re
import runpy
import shlex
import subprocess
from pathlib import Path
from types import ModuleType
from typing import NamedTuple
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "plugins"
MARKETPLACE = ROOT / ".claude-plugin" / "marketplace.json"
MARKETPLACE_NAME = "dvt"
OWNER = {"name": "vasiloglou", "url": "https://github.com/vasiloglou"}
REPOSITORY = "https://github.com/vasiloglou/dev-tools"
LICENSE = "Apache-2.0"
# Claude Code installs a plugin version once, so every change ships under a new version:
# devtools/release_plugins.py bump raises it (and rebuilds), release_plugins.py tag releases it.
VERSION_FILE = ROOT / "devtools" / "PLUGIN_VERSION"
SEMVER = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
INVENTORY = "devtools/plugin_inventory.json"
SIDES = ("dvtp", "dvtm")
MANIFEST = ".claude-plugin/plugin.json"
CHECKSUM = "skills/commit-checks/references/phase_tool.sha256"
GENERATED = {MARKETPLACE} | {OUT / s / p for s in SIDES for p in (MANIFEST, CHECKSUM)}
PHASE = "skills/process-phase/SKILL.md"
POLICY = "skills/process-phase/agents/openai.yaml"
CANONICAL = {"dvtp": "process-roadmap-phase", "dvtm": "process-milestone-phase"}
WORKFLOWS = {CANONICAL["dvtp"]: "phase", CANONICAL["dvtm"]: "milestone",
             "dependency-exposure": "phase",
             "start-milestone": "milestone", "process-milestone": "milestone", "process-roadmap": "roadmap"}
REPOSITORY_ONLY = {"skills/adopt-devtools/SKILL.md", "skills/move-from-gsd/SKILL.md"}

# From the reviewed 0.1.111 rows of file-inventory.csv. Paired additions
# may extend the shared set. No local build can extend the exceptions.
FROZEN_TRANSITIONS = "030eba1478d3dc3e3578d925c1b1b0bea2c64b38fb1fb7ae72fd525db229916a"
INITIAL_SHARED_MODES = "ac37f1dc0b2d811ba21b9458e7414ec1e307a90f105066f32516f201186b69b4"
# The original roadmap allowed-tools scalar, excluding its key and newline.
ROADMAP_TOOLS = "84760aa22d65f163f069d30eebba6db36b7203ad975e3617bf868c153a1ca75c"
BOOTSTRAP = "34a215028cf9b008d1c143000f123f1d19031f8d"
FIRST_RELEASE = "166725738f8ccb14381760555aeb06475b8f4da9"
HISTORICAL = "9d289256ecb8a70d2b7c803e5620b8b85a0b9c5e"


def version() -> str:
    text = VERSION_FILE.read_text(encoding="utf-8").strip()
    if not SEMVER.match(text):
        raise SystemExit(f"{VERSION_FILE}: {text!r} is not a version like 1.2.3")
    return text
# The defaults a plugin's skill text is written with.
VALUES = {
    "skill_root": "${CLAUDE_PLUGIN_ROOT}/skills", "planning_dir": ".planning"}
# Inside a skill folder: eval sets and Codex's own metadata, which a Claude Code plugin does not read.
EXCLUDE = {"evals", "agents"}
SKIP = {"__pycache__", ".DS_Store"}
PROJECT_RULES = ".devtools/project.md"
SKILLS = {
    "process-phase": "skills/process-phase.md",
    "process-roadmap-phase": "skills/phase/process-phase",
    "process-milestone-phase": "skills/milestone/process-phase",
    "phase-tests": "skills/phase/phase-tests",
    "route-roadmap-phase": "skills/route-roadmap-phase",
    "start-milestone": "skills/milestone/start-milestone",
    "process-milestone": "skills/milestone/process-milestone",
    "process-roadmap": "skills/milestone/process-roadmap",
    "review-pr": "skills/milestone/review-pr",
    **{name: f"skills/{name}" for name in (
        "review-panel", "workflow-routing", "components", "commit-checks", "coders", "dependency-exposure",
        "gnd-application", "gnd-existing-applications", "handle-issue", "dev-handoff", "dev-takeover", "disk-cleanup",
    )},
}
REVIEW_SOURCE = Path("skills/milestone/process-phase/scripts/review_tool.py")
REVIEW_COPY = Path("skills/phase/process-phase/scripts/review_tool.py")
DECISIONS = Path("skills/coders/references/gnd-decisions.json")
PLUGINS = {
    name: {
        "description": f"Dev-tools for roadmap phases and milestones. Defaults to {default} in unbound projects. "
                       "Includes test planning, helper agents, review, commit checks and the component index.",
        "keywords": ["workflow", "planning", "tdd", "phases", "milestones", "review", "components"],
    }
    for name, default in (("dvtp", "roadmap phases"), ("dvtm", "milestones"))
}
AGENT_REWRITES = [
    (r"`\.claude/agents/(phase-[\w-]+)\.md`", r"the `{plugin}:\1` agent"),
    (r"`(phase-(?:implementer|researcher|test-writer|verifier|code-reviewer))`", r"`{plugin}:\1`"),
]
# (pattern, replacement), applied in order to every Markdown file. The phrases come first,
# then the paths they contain.
REWRITES = [
    (r"`\./references/project\.md` exists beside this file", f"`{PROJECT_RULES}` exists in the project"),
    (r"own `project\.md` beside its synced skills",
     f"own rules (`{PROJECT_RULES}` with a plugin, or the project.md beside its synced skills)"),
    (r"`references/project\.md` in this skill directory", f"`{PROJECT_RULES}` in the project"),
    (r"`project\.md` in this skill's `references/`\s+directory", f"`{PROJECT_RULES}` in the project"),
    (r"`references/project\.md` exists in this skill's directory", f"`{PROJECT_RULES}` exists in the project"),
    (r"`references/project\.md` exists in the process-phase skill(\s+)directory",
     f"`{PROJECT_RULES}` exists in the project\\1"),
    (r"`references/project\.md` beside the(\s+)process-phase skill", f"`{PROJECT_RULES}`"),
    (r"`references/project\.md`\s+beside the process-phase skill", f"`{PROJECT_RULES}`"),
    (r"(?:(?:\.claude|\$\{CLAUDE_PLUGIN_ROOT\})/skills/process-phase/|\.\./process-phase/)?references/project\.md", PROJECT_RULES),
    (r"`project\.md`", f"`{PROJECT_RULES}`"),
    (r"`(\w+)\.settings\.json`(\s+)beside the script", r"`.devtools/\1.settings.json`\2in the project"),
    (r"(?:(?:\.claude|\$\{CLAUDE_PLUGIN_ROOT\})/skills/[\w-]+/)?(?<![\w.}-])scripts/(\w+)\.settings\.json", r".devtools/\1.settings.json"),
    (r"\.devtools/bin/dvt-python", r"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python"),
    (r"skills/phase/pytest/phase_selection\.py", "${CLAUDE_PLUGIN_ROOT}/skills/process-phase/pytest/phase_selection.py"),
    (r"\.claude/skills/(process-phase|phase-tests|components|coders|start-milestone|process-milestone|review-pr|handle-issue|dev-handoff|dev-takeover|disk-cleanup|workflow-routing|route-roadmap-phase)\b",
     r"${CLAUDE_PLUGIN_ROOT}/skills/\1"),
    (r"(?<![\w/.}-])scripts/components_index\.py",
     "${CLAUDE_PLUGIN_ROOT}/skills/components/scripts/components_index.py"),
    (r"\.\./process-phase/scripts/review_tool\.py", "${CLAUDE_PLUGIN_ROOT}/skills/process-phase/scripts/review_tool.py"),
    (r"\.\./process-phase/references/", "${CLAUDE_PLUGIN_ROOT}/skills/process-phase/references/"),
    (r"\.\./dev-handoff/references/", "${CLAUDE_PLUGIN_ROOT}/skills/dev-handoff/references/"),
]
MODES: dict[Path, int] = {}  # each built file's mode, from its source
TOKEN = re.compile(r"\{\{devtools:([a-z_]+)\}\}")
FRONTMATTER = re.compile(r"\A---\n.*?\n---\n", re.S)


def note(plugin: str) -> str:
    """What a skill installed from the plugin reads first: where the project's own files are."""
    return (f"\n> **Installed from the `{plugin}` plugin.** This copy is shared by every project, so the "
            f"project's own files live in the project: its rules for these skills in `{PROJECT_RULES}`, "
            "and each script's settings in `.devtools/<script>.settings.json` (the same keys a synced "
            "copy keeps beside the script; a missing file means the defaults). The scripts are under "
            "`${CLAUDE_PLUGIN_ROOT}/skills/` and are run from the project root. `${CLAUDE_PLUGIN_ROOT}` is "
            "the plugin's folder, two levels above this file (`<plugin>/skills/<skill>/SKILL.md`): Claude "
            "Code fills it in, Codex leaves it empty, so under Codex write that folder's path in its place. "
            f"The planning folder is `{VALUES['planning_dir']}`.\n")


def workflow_guard(mode: str) -> str:
    """Check the installed entry's workflow before its native protocol starts."""
    resolve = ('"${CLAUDE_PLUGIN_ROOT}/bin/dvt-python" "${CLAUDE_PLUGIN_ROOT}/skills/workflow-routing/scripts/setup.py" '
               "resolve --project . --harness HARNESS --requested")
    if mode == "roadmap":
        return (
            "\nBefore any protocol activity, choose exactly one read-only check by argument form.\n"
            "Reject mixed forms before running either check. Never run both or retry with the other.\n"
            "Keep the original arguments verbatim. From the project root replace HARNESS with\n"
            "`claude` or `codex` for this client and use its selected provider.\n\n"
            "For `phases=LIST` (`--phases LIST`), require `phase` for preview (default),\n"
            "`run --workers N [--auto]`, `status [--run-id ID]` or `resume --run-id ID`.\n\n"
            f"```sh\n{resolve} phase\n```\n\n"
            "For NAME without a phase list, require `milestone`.\n\n"
            f"```sh\n{resolve} milestone\n```\n\n"
            "Continue only on exit 0 with the required workflow as output. Otherwise report the\n"
            "conflict or error and stop without writing. Keep all invocation restrictions and owner gates.\n"
        )
    return (
        "\nRun this read-only check from the project root before any protocol activity,\n"
        "including intake, admission, capture or writes. Replace HARNESS with `claude`\n"
        "or `codex` for the current client. Keep the original arguments verbatim.\n\n"
        "```sh\n"
        f"{resolve} {mode}\n"
        "```\n\n"
        f"Continue only on exit 0 with output `{mode}`. Otherwise report the conflict\n"
        "or error and stop without writing. Keep all invocation restrictions and owner gates.\n"
    )


def rewrite(text: str, plugin: str, origin: str, hits: dict) -> str:
    """Fill the tokens and apply REWRITES, then the plugin's own; count each pattern's matches in hits."""
    def fill(match: re.Match) -> str:
        if match.group(1) not in VALUES:
            raise SystemExit(f"{origin}: no plugin value for {{{{devtools:{match.group(1)}}}}}")
        return VALUES[match.group(1)]

    text = TOKEN.sub(fill, text)
    for pattern, replacement in REWRITES + AGENT_REWRITES:
        replacement = replacement.replace("{plugin}", plugin)
        text, count = re.subn(pattern, replacement, text)
        hits[pattern] = hits.get(pattern, 0) + count
    return text


def shipped(folder: Path):
    for path in sorted(folder.rglob("*")):
        relative = path.relative_to(folder)
        # Directory sync needs the reviewer copy. Both plugin paths use the milestone source.
        # The decision manifest is a build input. An installed plugin never builds.
        if path in (ROOT / REVIEW_COPY, ROOT / DECISIONS):
            continue
        invocation_metadata = (
            relative.as_posix() == "agents/openai.yaml"
            and folder in {ROOT / "skills/phase/process-phase", ROOT / "skills/route-roadmap-phase",
                           ROOT / "skills/dependency-exposure", ROOT / "skills/gnd-existing-applications",
                           ROOT / "skills/milestone/process-roadmap"}
        )
        if path.is_file() and not SKIP & set(relative.parts) and (
            relative.parts[0] not in EXCLUDE or invocation_metadata
        ):
            yield path, relative


def manifest(name: str, spec: dict, release: str) -> dict:
    return {"name": name, "version": release, "description": spec["description"], "author": OWNER,
            "repository": REPOSITORY, "license": LICENSE, "keywords": spec["keywords"]}


def build_plugin(name: str, spec: dict, hits: dict, toolchain_files: dict[Path, bytes],
                 origins: dict[Path, Path], release: str) -> dict[str, bytes]:
    phase_tool = ROOT / "skills/phase/process-phase/scripts/phase_tool.py"
    files = {CHECKSUM: hashlib.sha256(phase_tool.read_bytes()).hexdigest().encode()}

    def add(dest: str, source: Path, skill: bool = False) -> None:
        if dest in files or dest == MANIFEST:
            raise SystemExit(f"{name}/{dest}: duplicate destination")
        if not literal_path(dest) or not source.is_file() or source.resolve() != source or not source.is_relative_to(ROOT):
            raise SystemExit(f"{name}/{dest}: invalid destination or missing regular source")
        origins[OUT / name / dest] = source
        data = toolchain_files[source] if source in toolchain_files else source.read_bytes()
        if dest == POLICY and name == "dvtm":
            data = data.replace(b"allow_implicit_invocation: false", b"allow_implicit_invocation: true")
        if source.suffix == ".md" or source.name == "gates.json":
            text = rewrite(data.decode("utf-8"), name, str(source.relative_to(ROOT)), hits)
            if dest == PHASE:
                roadmap = name == "dvtp"
                controls = ""
                if roadmap:
                    protocol = (ROOT / SKILLS[CANONICAL["dvtp"]] / "SKILL.md").read_text(encoding="utf-8")
                    header = FRONTMATTER.match(protocol)
                    hint = header and skill_fields(header[0].splitlines()[1:-1]).get("argument-hint")
                    if not hint:
                        raise ValueError("missing roadmap argument-hint in skill frontmatter")
                    controls = f"argument-hint: {json.dumps(hint)}\ndisable-model-invocation: true\n"
                text = (text.replace("@plugin@", name).replace("@controls@", controls)
                        .replace("@workflow@", "roadmap" if roadmap else "milestone")
                        .replace("@mode@", "phase" if roadmap else "milestone"))
            elif skill and Path(dest).parent.name in CANONICAL.values():
                text = text.replace("name: process-phase\n", f"name: {Path(dest).parent.name}\n", 1)
            if skill:
                head = FRONTMATTER.match(text)
                if not head:
                    raise SystemExit(f"{source}: no frontmatter")
                body = text[head.end():]
                mode = WORKFLOWS.get(Path(dest).parent.name)
                if mode in ("milestone", "roadmap"):
                    # Installed coordinators and the phase itself use the canonical
                    # entry. Keep direct script and reference paths stable.
                    body = re.sub(r"\bprocess-phase\b(?!/(?:scripts|references)/)", CANONICAL["dvtm"], body)
                guard = workflow_guard(mode) if mode else ""
                text = head[0] + note(name) + guard + body
            data = text.encode("utf-8")
        files[dest] = data
        MODES[OUT / name / dest] = source.stat().st_mode & 0o777

    add("bin/dvt-python", ROOT / "skills/commit-checks/hooks/dvt-python")
    add("skills/process-phase/pytest/phase_selection.py", ROOT / "skills/phase/pytest/phase_selection.py")
    for skill, source in SKILLS.items():
        if skill == "process-phase":
            add(PHASE, ROOT / source, skill=True)
            continue
        for path, relative in shipped(ROOT / source):
            main = relative.as_posix() == "SKILL.md"
            add(f"skills/{skill}/{relative.as_posix()}", path, skill=main)
            if skill in CANONICAL.values() and not main:
                # Keep the stable direct paths as well as the relative paths
                # read from inside each canonical protocol.
                add(f"skills/process-phase/{relative.as_posix()}", path)
    for path in sorted((ROOT / "agents").glob("*.md")):
        add(f"agents/{path.name}", path)
    files[MANIFEST] = (json.dumps(manifest(name, spec, release), indent=2) + "\n").encode("utf-8")
    return files


# Materialized values keep workflows and individually synced scripts self-contained.
# Only the revision token on these maintained surfaces belongs to the generator.
GND_CONSUMERS = (
    ".github/workflows/gates.yml", "devtools/ci_local.sh", "CONTRIBUTING.md",
    "docs/adopt.html", "docs/rules.html", "examples/components-check.yml",
    "examples/rules-check.yml", "examples/phase-project.devtools.toml",
    "skills/commit-checks/references/components-check.yml",
    "skills/commit-checks/scripts/check.py", "skills/components/scripts/rules_check.py",
    "skills/components/references/rules.md", "skills/components/references/reach.md",
)


def claude_file_scope(delegated: bool) -> bool:
    """Does a Claude trace require file-level child corroboration?"""
    from rules_check import decide
    return decide("claude_file_scope", delegated=delegated)


def claude_import_diagnostics(matched: bool) -> bool:
    """Can this Claude file contribute malformed rows to a project import?"""
    from rules_check import decide
    return decide("claude_import_diagnostics", matched=matched)


RULES_CHECK = ROOT / "skills/components/scripts/rules_check.py"
# Each compiled decision: the reader's table, the Boolean fact and the consumer that asks GND.
COMPILED = {
    "claude_file_scope": ("CLAUDE_FILE_SCOPE", "delegated", claude_file_scope),
    "claude_import_diagnostics": ("CLAUDE_IMPORT_DIAGNOSTICS", "matched", claude_import_diagnostics),
}
# Generated from the decision_manifest_valid preconditions of the reliable-delivery phase 3 model.
MANIFEST_RULE = {'intact': {'format': 'supported', 'results': 'complete', 'digest': 'equal'}, 'current': {'model': 'equal', 'evaluator': 'equal', 'revision': 'equal'}}


def verify_gnd(command: list[str], revision: str) -> None:
    """Refuse to compile a table unless the GND that will answer is the pinned one."""
    check = runpy.run_path(str(ROOT / "skills/commit-checks/scripts/check.py"))
    found = check["gnd_revision"](ROOT, command, dict(os.environ), False)
    if found["observed"] != revision:
        raise ValueError(f"the decision tables need GND revision {revision}, but the installed GND revision is "
                         f"{found['observed'] or 'unknown'} ({found['source']}). Nothing was written.")


def claude_scope_tables(evaluator: bytes | None = None, revision: str | None = None) -> dict[str, dict[bool, bool]]:
    """Compile both GND guards for the standalone reader, which runs without GND."""
    # Use the exact source about to ship, even on a pin change or a second
    # build in the same process with a different rules_check already loaded.
    module = ModuleType("rules_check")
    module.__file__ = str(RULES_CHECK)
    source = RULES_CHECK.read_bytes() if evaluator is None else evaluator
    with chdir(ROOT), patch.dict(sys.modules, rules_check=module):
        exec(compile(source, module.__file__, "exec"), module.__dict__)
        if revision is not None:
            verify_gnd(shlex.split(module.SETTINGS["gnd_command"]), revision)
        return {table: {flag: consumer(flag) for flag in (False, True)}
                for table, _, consumer in COMPILED.values()}


def decision_models() -> dict[str, str] | None:
    """The digest of each decision's model, or None in a source-only export, which carries none."""
    if not os.path.lexists(ROOT / ".devtools"):
        return None
    models = {}
    for name in COMPILED:
        path = ROOT / ".devtools/gnd-decisions" / (name + ".json")
        if path.resolve() != path or not path.is_file():
            raise ValueError(f"expected regular Claude scope rule: {path}")
        models[name] = hashlib.sha256(path.read_bytes()).hexdigest()
    return models


def manifest_problem(raw: bytes, *, models: dict[str, str] | None, evaluator: str, revision: str) -> str:
    """Why these manifest bytes cannot be rendered, or an empty string when they can."""
    try:
        record = json_object(raw)
    except ValueError:
        return "damaged (not a JSON object)"
    rows = record.get("decisions")
    rows = rows if isinstance(rows, dict) else {}
    complete = rows.keys() == COMPILED.keys() and all(
        isinstance(row, dict) and row.keys() == {"model", "fact", "table", "results"}
        and isinstance(row["model"], str) and re.fullmatch(r"[0-9a-f]{64}", row["model"])
        and (row["table"], row["fact"]) == COMPILED[name][:2] and isinstance(row["results"], dict)
        and row["results"].keys() == {"false", "true"} and all(type(v) is bool for v in row["results"].values())
        for name, row in rows.items())
    supported = (record.keys() == {"version", "revision", "evaluator", "decisions", "sha256"}
                 and type(record["version"]) is int and record["version"] == 1)
    signed = fingerprint({key: value for key, value in record.items() if key != "sha256"})
    same = models is None or {name: isinstance(row, dict) and row.get("model") for name, row in rows.items()} == models
    facts = {
        "intact": {"format": "supported" if supported else "unsupported",
                   "results": "complete" if complete else "incomplete",
                   "digest": "equal" if record.get("sha256") == signed else "different"},
        "current": {"model": "equal" if same else "different",
                    "evaluator": "equal" if record.get("evaluator") == evaluator else "different",
                    "revision": "equal" if record.get("revision") == revision else "different"},
    }
    for group, state in (("intact", "damaged"), ("current", "stale")):
        unmet = [name for name, wanted in MANIFEST_RULE[group].items() if facts[group][name] != wanted]
        if unmet:
            return f"{state} ({', '.join(unmet)})"
    return ""


def decision_manifest(evaluator: bytes, revision: str) -> dict:
    """Read a valid manifest without GND. Otherwise compile a new one with the pinned GND."""
    path = ROOT / DECISIONS
    if path.resolve() != path or not path.is_file():
        raise ValueError(f"{DECISIONS}: missing or not a regular file. Restore it from Git. Nothing was written.")
    raw = path.read_bytes()
    models = decision_models()
    checksum = hashlib.sha256(evaluator).hexdigest()
    problem = manifest_problem(raw, models=models, evaluator=checksum, revision=revision)
    if not problem:
        return json_object(raw)
    if models is None:
        raise ValueError(f"{DECISIONS} is {problem}. A source-only export cannot compile it. "
                         "Restore the file or build from a full checkout. Nothing was written.")
    try:
        tables = claude_scope_tables(evaluator, revision)
    except ValueError as exc:
        raise ValueError(f"{DECISIONS} is {problem}: {exc}") from exc
    record = {"version": 1, "revision": revision, "evaluator": checksum, "decisions": {
        name: {"model": models[name], "fact": fact, "table": table,
               "results": {str(flag).lower(): tables[table][flag] for flag in (False, True)}}
        for name, (table, fact, _) in COMPILED.items()}}
    return {**record, "sha256": fingerprint(record)}


def claude_scope_output(reader: Path, record: dict) -> bytes:
    """Render the reader's table block from the manifest, stamped with the manifest's digest."""
    start = "# Generated Claude scope tables (delegated, matched)\n"
    end = "# End Claude scope tables\n"
    text = reader.read_bytes().decode("utf-8")
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
        raise ValueError(f"{reader}: expected one Claude scope block")
    before, _, tail = text.partition(start)
    after = tail.partition(end)[2]
    body = "".join(f"{table} = {({flag: record['decisions'][name]['results'][str(flag).lower()] for flag in (False, True)})!r}\n"
                   for name, (table, _, _) in COMPILED.items())
    return (before + start + "# " + record["sha256"] + "\n" + body + end + after).encode("utf-8")


def attribution_output(capture: Path) -> bytes:
    """Project conjunctions of observed signal readings into the standalone hook."""
    start, end = "# Generated attribution rules\n", "# End attribution rules\n"
    text = capture.read_text(encoding="utf-8")
    if text.count(start) != 1 or text.count(end) != 1 or text.index(start) >= text.index(end):
        raise ValueError("expected one attribution rules block")
    rules = {}
    for name in ("model.orm.yaml", "context.orm.yaml"):
        path = ROOT / ".devtools/automatic-usage" / name
        if path.resolve() != path or not path.is_file():
            raise ValueError(f"expected regular attribution model: {path}")
        model = json_object(path.read_bytes())
        try:
            if model["constraints"] or not model["operations"]:
                raise ValueError("unsupported attribution model")
            for op in model["operations"]:
                key = op["id"]
                guard, = op["preconditions"]
                if (key in rules or op["dynamic_rules"] or not guard["require"]
                        or op["effects"] != [{"assert": {"fact_type": "allowed", "bind": {"decision": "$decision"}}}]):
                    raise ValueError(f"unsupported attribution operation: {key}")
                rules[key] = {}
                for atom in guard["require"]:
                    signal, reading = atom["bind"]["signal"], atom["bind"]["reading"]
                    if (atom != {"fact_type": "observed", "bind": {"signal": signal, "reading": reading}}
                            or signal in rules[key] or not isinstance(signal, str) or not isinstance(reading, str)):
                        raise ValueError(f"unsupported attribution guard: {key}")
                    rules[key][signal] = reading
        except (KeyError, TypeError, ValueError) as exc:
            raise ValueError(f"invalid attribution model {name}: {exc}") from exc
    before, _, rest = text.partition(start)
    body = json.dumps(rules, indent=4)
    sources = "# Generated from .devtools/automatic-usage/{model,context}.orm.yaml.\n"
    return (before + start + sources + "SCOPE_RULES = " + body + "\n" + end + rest.partition(end)[2]).encode()


def toolchain_outputs() -> dict[Path, bytes]:
    declaration = ROOT / "devtools/toolchain.json"
    shipped_declaration = ROOT / "skills/commit-checks/references/toolchain.json"
    if not declaration.is_file():
        declaration = shipped_declaration
    settings = json.loads(declaration.read_bytes())
    revision = settings["gnd-revision"]
    if not re.fullmatch(r"[0-9a-f]{40}", revision) or settings["requires-python"] != ">=3.11":
        raise SystemExit("toolchain.json needs a full GND commit and requires-python >=3.11")
    out = {shipped_declaration: declaration.read_bytes()}
    shipped_launcher = ROOT / "skills/commit-checks/hooks/dvt-python"
    launcher = ROOT / "devtools/dvt-python"
    if not launcher.is_file():
        launcher = shipped_launcher
    out[shipped_launcher] = launcher.read_bytes()
    MODES[shipped_launcher] = launcher.stat().st_mode & 0o777
    revision_token = re.compile(
        r'(?<=gnd-public@)[0-9a-f]{40}|(?<=gnd-public\.git@)[0-9a-f]{40}'
        r"""|(?<=GND_REVISION = ")[0-9a-f]{40}|(?<=GND_REVISION = ')[0-9a-f]{40}"""
        r'|(?<=tested GND revision is )[0-9a-f]{40}'
    )
    for name in GND_CONSUMERS:
        path = ROOT / name
        # The trusted reachability replay snapshots the shipped skills and plugin
        # inputs. Repository-only documentation and CI can be absent there.
        if not path.is_file() and not name.startswith("skills/") and not (ROOT / ".git").exists():
            continue
        rendered, count = revision_token.subn(revision, path.read_text(encoding="utf-8"))
        if not count:
            raise SystemExit(f"{name}: no materialized GND revision")
        out[path] = rendered.encode("utf-8")
    reader = ROOT / "skills/coders/scripts/usage_accounting.py"
    record = decision_manifest(out[RULES_CHECK], revision)
    out[ROOT / DECISIONS] = (json.dumps(record, indent=2, sort_keys=True) + "\n").encode("utf-8")
    out[reader] = claude_scope_output(reader, record)
    # Source-only exports without project settings carry the generated hook.
    if os.path.lexists(ROOT / ".devtools"):
        capture = reader.with_name("usage_capture.py")
        out[capture] = attribution_output(capture)
    return out


def unique_fields(pairs: list[tuple]) -> dict:
    fields = dict(pairs)
    if len(fields) != len(pairs):
        raise ValueError("duplicate field")
    return fields


def json_object(data: bytes) -> dict:
    value = json.loads(data, object_pairs_hook=unique_fields)
    if not isinstance(value, dict):
        raise ValueError("expected a JSON object")
    return value


def fingerprint(fields: dict) -> str:
    return hashlib.sha256(json.dumps(fields, sort_keys=True).encode()).hexdigest()


def literal_path(path: str) -> bool:
    return (isinstance(path, str) and bool(path) and not re.search(r"[\x00-\x1f\\:*?\[\]]", path)
            and all(part not in {"", ".", ".."} for part in path.split("/")))


class Inventory(NamedTuple):
    shared: set[str]
    executable: set[str]
    transitional: dict[str, dict[str, str]]

    def paths(self, side: str) -> set[str]:
        return self.shared | self.transitional[side].keys() | {MANIFEST}

    def mode(self, path: str) -> int:
        return 0o755 if path in self.executable else 0o644

    @property
    def split(self) -> bool:
        return any(self.transitional.values())


def read_inventory(path: Path) -> Inventory:
    try:
        data = path.read_bytes()
    except FileNotFoundError:
        raise ValueError("missing inventory") from None
    return parse_inventory(data)


def parse_inventory(data: bytes) -> Inventory:
    obj = json_object(data)
    if set(obj) != {"version", "shared", "executable", "transitional"}:
        raise ValueError("unknown or missing required inventory field")
    if type(obj["version"]) is not int or obj["version"] != 1:
        raise ValueError("unsupported inventory version")
    frozen = obj["transitional"]
    if not isinstance(frozen, dict) or set(frozen) != set(SIDES):
        raise ValueError("transitional requires dvtp and dvtm")
    for group in ("shared", "executable"):
        paths = obj[group]
        if not isinstance(paths, list) or not all(literal_path(p) for p in paths):
            raise ValueError(f"{group} requires literal relative string paths")
        if len(set(paths)) != len(paths):
            raise ValueError(f"duplicate path in {group}")
    inv = Inventory(set(obj["shared"]), set(obj["executable"]), frozen)
    for side, entries in frozen.items():
        if not isinstance(entries, dict):
            raise ValueError(f"transitional/{side} requires a path to digest map")
        for path, digest in entries.items():
            if not literal_path(path) or path in inv.shared or path == MANIFEST:
                raise ValueError(f"{side}/{path}: invalid or duplicate path")
            if not isinstance(digest, str) or not re.fullmatch("[0-9a-f]{64}", digest):
                raise ValueError(f"{side}/{path}: invalid SHA256 digest")
    if not inv.shared or MANIFEST in inv.shared or inv.executable - inv.shared:
        raise ValueError("expected shared exports, including each executable, excluding the manifest")
    overlap = frozen["dvtp"].keys() & frozen["dvtm"].keys()
    if inv.split and overlap != {PHASE}:
        raise ValueError(f"only {PHASE} must have two transitional origins")
    return inv


class Export(NamedTuple):
    data: bytes
    mode: int

    @property
    def git_mode(self) -> int:
        # Git records the owner's execute bit. Keep the full mode for
        # source-to-copy checks, including files made with a private umask.
        return 0o755 if self.mode & 0o100 else 0o644


Packages = dict[str, dict[str, Export]]


def source_errors(origins: dict[Path, Path], inv: Inventory) -> list[str]:
    """Check declared ownership against the files actually consumed by this render."""
    errors = []
    sources = {src.relative_to(ROOT).as_posix() for dest, src in origins.items()
               if dest.name == "SKILL.md" or dest.parent.name == "agents"}
    roots = {p.relative_to(ROOT).as_posix() for p in (ROOT / "skills").rglob("SKILL.md")}
    agents = {f"agents/{p.name}" for p in (ROOT / "agents").iterdir() if p.is_file() or p.is_symlink()}
    for path in (roots | agents) - sources - REPOSITORY_ONLY:
        errors.append(f"{path}: unclassified source")
    for dest, origin in origins.items():
        side, path = dest.relative_to(OUT).as_posix().split("/", 1)
        if path == "bin/dvt-python":
            expected = "skills/commit-checks/hooks/dvt-python"
        elif path == "skills/process-phase/pytest/phase_selection.py":
            expected = "skills/phase/pytest/phase_selection.py"
        elif path == PHASE:
            expected = SKILLS["process-phase"]
        elif path.startswith("skills/"):
            _, skill, suffix = path.split("/", 2)
            if skill == "process-phase":
                # The generated roadmap reviewer never owns the stable export.
                roadmap = ROOT / SKILLS[CANONICAL["dvtp"]] / suffix
                owned = roadmap != ROOT / REVIEW_COPY and roadmap.is_file() and not roadmap.is_symlink()
                skill = CANONICAL["dvtp"] if owned else CANONICAL["dvtm"]
            expected = f"{SKILLS[skill]}/{suffix}"
        else:
            expected = path
        if origin != ROOT / expected or expected in REPOSITORY_ONLY:
            errors.append(f"{side}/{path}: unexpected source {origin.relative_to(ROOT)}")
        if MODES.get(dest) != origin.stat().st_mode & 0o777:
            errors.append(f"{side}/{path}: mode differs from source")
    for path in inv.shared - {CHECKSUM}:
        left, right = (origins.get(OUT / side / path) for side in SIDES)
        if left is None or left != right:
            errors.extend(f"{side}/{path}: missing or different shared source origins" for side in SIDES)
    return errors


def check_description(entry: dict, spec: dict, rendered: bool) -> None:
    """A later release can change descriptive text, but cannot introduce new fields."""
    if not isinstance(entry.get("description"), str):
        raise ValueError("wrong description")
    if not isinstance(entry.get("keywords"), list) or not all(isinstance(k, str) for k in entry["keywords"]):
        raise ValueError("wrong keywords")
    if rendered:
        for field in ("description", "keywords"):
            if entry[field] != spec[field]:
                raise ValueError(f"wrong {field}")


def metadata_errors(packages: Packages, marketplace: bytes, release: str, *, rendered: bool) -> list[str]:
    errors = []
    if not SEMVER.fullmatch(release):
        return ["devtools/PLUGIN_VERSION: invalid version"]
    for side in SIDES:
        try:
            actual = json_object(packages[side][MANIFEST].data)
            expected = manifest(side, PLUGINS[side], release)
            check_description(actual, expected, rendered)
            for field in (actual.keys() | expected.keys()) - {"description", "keywords"}:
                if field not in expected or actual.get(field) != expected[field]:
                    errors.append(f"{side}/{MANIFEST}: wrong {field}")
        except (KeyError, ValueError) as exc:
            errors.append(f"{side}/{MANIFEST}: missing or invalid manifest ({exc})")
    try:
        market = json_object(marketplace)
        if set(market) != {"name", "owner", "description", "plugins"} or not isinstance(market["description"], str):
            raise ValueError("unexpected or missing marketplace fields")
        entries = market.get("plugins")
        if market.get("name") != MARKETPLACE_NAME or market.get("owner") != OWNER or not isinstance(entries, list):
            raise ValueError("incorrect marketplace identity or plugins")
        if len(entries) != len(SIDES) or not all(isinstance(item, dict) for item in entries):
            raise ValueError("expected one entry per plugin")
        for side in SIDES:
            matches = [item for item in entries if item.get("name") == side]
            if len(matches) != 1 or matches[0].get("source") != f"./plugins/{side}":
                errors.append(f"{side}/marketplace.json: wrong name or source")
                continue
            entry = matches[0]
            if (set(entry) != {"name", "source", "description", "category", "keywords"}
                    or not isinstance(entry["category"], str)):
                errors.append(f"{side}/marketplace.json: unexpected or missing entry fields")
            try:
                check_description(entry, PLUGINS[side], rendered)
            except ValueError as exc:
                errors.append(f"{side}/marketplace.json: {exc}")
    except (KeyError, ValueError) as exc:
        errors.append(f"marketplace.json: {exc}")
    return errors


def header_scalar(value: str) -> str:
    """One nonempty scalar. Only a space outside quotes starts a trailing comment."""
    if value.startswith(("'", '"')):
        match = re.fullmatch(r"""('(?:[^']|'')+'|"(?:[^"\\]|\\.)+")(?: +#.*)?""", value)
        if not match:
            raise ValueError("invalid quoted frontmatter scalar")
        return json.loads(match[1]) if value.startswith('"') else match[1][1:-1].replace("''", "'")
    value = re.sub(r" +#.*", "", value)
    if (not value or value[0] in "#&*!|>{[%,@`]}" or ": " in value or value.endswith(":")
            or value.startswith(("- ", "? "))):
        raise ValueError("expected a simple frontmatter scalar")
    return value


def skill_fields(lines: list[str]) -> dict:
    """Read the documented skill header subset without interpreting nested mappings."""
    groups = []
    for line in lines:
        if "\t" in line:
            raise ValueError("use spaces in skill frontmatter")
        if not line.strip() or line.lstrip(" ").startswith("#"):
            continue
        if groups and line.startswith((" ", "- ")):
            groups[-1].append(line.rstrip(" "))
        else:
            groups.append([line.rstrip(" ")])

    pairs = []
    for line, *block in groups:
        match = re.fullmatch(r"([a-z][a-z-]*) *:(?: +(.*))?", line)
        if not match:
            raise ValueError("expected a top-level skill frontmatter field")
        field, raw = match[1], match[2] or ""
        value = re.sub(r"(?:^| +)#.*", "", raw)
        if field == "description" and re.fullmatch(r"[>|][+-]?", value):
            indent = re.match(" *", block[0])[0] if block else ""
            if not indent or not all(row.startswith(indent) for row in block):
                raise ValueError("expected an indented description")
            value = "\n".join(block)
        elif field == "allowed-tools" and not value:
            if not block:
                raise ValueError("expected an allowed-tools list")
            prefix = re.match(" *", block[0])[0] + "- "
            if not all(row.startswith(prefix) for row in block):
                raise ValueError("expected equally indented allowed-tools items")
            value = [header_scalar(row[len(prefix):].lstrip(" ")) for row in block]
        elif block:
            raise ValueError(f"unsupported block for {field}")
        elif field == "disable-model-invocation":
            if value not in {"true", "false"}:
                raise ValueError("expected a boolean disable-model-invocation")
        else:
            value = header_scalar(raw)
        pairs.append((field, value))
    return unique_fields(pairs)


def skill_parts(data: bytes, side: str, path: str) -> tuple[dict, bytes, bytes]:
    """Read the skill header and remove exactly the injected installation note."""
    text = data.decode("utf-8")
    head = FRONTMATTER.match(text)
    banner = note(side)
    if not head or not text.startswith(banner, head.end()) or text.count(banner) != 1:
        raise ValueError("missing, duplicate or misplaced installation banner")
    fields = skill_fields(head[0].splitlines()[1:-1])
    if fields.get("name") != Path(path).parent.name:
        raise ValueError("skill name differs from its directory")
    return fields, head[0].encode(), text[head.end() + len(banner):].encode()


def implicit_invocation(data: bytes) -> bool:
    """Read the closed YAML subset used by agents/openai.yaml. Reject extra fields."""
    lines = [re.sub(r"(?:^| +)#.*", "", line).rstrip(" ") for line in data.decode().splitlines()]
    policy = "\n".join(line for line in lines if line)
    setting = r"allow_implicit_invocation *: +(true|false)"
    match = (re.fullmatch(r"policy *:\n +" + setting, policy)
             or re.fullmatch(r"policy *: +\{ *" + setting + r" *\}", policy))
    if not match:
        raise ValueError("expected one boolean policy.allow_implicit_invocation")
    return match[1] == "true"


def forecast_link(body: bytes) -> bool:
    """Require an inline Markdown link in ordinary skill prose."""
    # Remove quote prefixes before checking fences inside quoted examples.
    prose = re.sub(rb"(?m)^(?: {0,3}> ?)+", b"", body.expandtabs(4))
    prose = re.sub(rb"(?ms)^ {0,3}(`{3,}|~{3,})[^\n]*\n.*?(?:^ {0,3}\1 *$|\Z)", b"\n", prose)
    prose = re.sub(rb"(?is)<!--.*?(?:-->|\Z)|<(code|pre)\b[^>]*>.*?(?:</\1>|\Z)|(`+).*?\2|<[^>]*>", b" ", prose)
    # A path in an image, escaped example or empty label gives no usable link.
    links = re.compile(rb"(?<![!\\])\[([^][]+)\]\(references/forecast\.md\)")
    return any(label.strip() for line in prose.splitlines() if not line.startswith(b"    ")
               for label in links.findall(line))


def union_controls(side: str, files: dict[str, Export]) -> list[str]:
    """Only the canonical roadmap entry may retain its original tool allowlist."""
    errors = []
    allowed = {"name", "description", "argument-hint", "disable-model-invocation"}
    # The original paired tree predates these entries. When present the
    # two clients must agree and neither may receive a tool grant.
    forecast = "skills/dependency-exposure/scripts/partition_forecast.py"
    reference = "skills/dependency-exposure/references/forecast.md"
    for entry in ("dependency-exposure", "gnd-existing-applications", "process-roadmap"):
        skill = f"skills/{entry}/SKILL.md"
        policy = f"skills/{entry}/agents/openai.yaml"
        if not any(path.startswith(f"skills/{entry}/") for path in files):
            continue
        try:
            fields, _, body = skill_parts(files[skill].data, side, skill)
            if (not fields.get("description") or fields.keys() - allowed or fields.get("disable-model-invocation") != "true"
                    or not body.strip() or implicit_invocation(files[policy].data)):
                raise ValueError("expected explicit invocation only")
            if entry == "dependency-exposure" and (forecast in files or reference in files or b"references/forecast.md" in body):
                if (forecast not in files or reference not in files or not forecast_link(body)
                        or b"partition_forecast.py" not in files[reference].data):
                    raise ValueError("incomplete forecast helper or instructions")
        except (KeyError, ValueError) as exc:
            errors.append(f"{side}/{skill}: missing or invalid invocation policy ({exc})")
    for origin, name in CANONICAL.items():
        path = f"skills/{name}/SKILL.md"
        try:
            fields, _, body = skill_parts(files[path].data, side, path)
            if not body.strip():
                raise ValueError("empty protocol body")
            explicit = fields.get("disable-model-invocation", "false")
            if explicit != ("true" if origin == "dvtp" else "false"):
                raise ValueError("wrong invocation policy")
            extra = fields.keys() - allowed
            if extra:
                tools = fields.get("allowed-tools")
                if (origin != "dvtp" or extra != {"allowed-tools"} or not isinstance(tools, str)
                        or hashlib.sha256(tools.encode()).hexdigest() != ROADMAP_TOOLS):
                    raise ValueError("unexpected protocol field or tool grant")
        except (KeyError, ValueError) as exc:
            errors.append(f"{side}/{path}: missing or invalid protocol ({exc})")
    try:
        fields, _, body = skill_parts(files[PHASE].data, side, PHASE)
        if "description" not in fields or fields.keys() - allowed or fields.get("disable-model-invocation", "false") != (
                "true" if side == "dvtp" else "false"):
            raise ValueError("unexpected alias permissions")
        targets = re.findall(r"(?<![\w.:-])(dvt[pm]):(process-(?:roadmap|milestone)-phase)(?![\w-]|[.:]\w)",
                             body.decode())
        if set(targets) != {(side, name) for name in CANONICAL.values()}:
            raise ValueError("expected both qualified continuations in the installed namespace")
    except (KeyError, ValueError) as exc:
        errors.append(f"{side}/{PHASE}: missing or invalid alias ({exc})")

    # These files have a closed two-level YAML schema. No other keys or grants.
    for entry, implicit in (("process-phase", side == "dvtm"), (CANONICAL["dvtp"], False),
                            (CANONICAL["dvtm"], True), ("route-roadmap-phase", True)):
        path = f"skills/{entry}/agents/openai.yaml"
        if entry == CANONICAL["dvtm"] and path not in files:
            continue  # The milestone default allows discovery without an override.
        try:
            if implicit_invocation(files[path].data) != implicit:
                raise ValueError(f"expected allow_implicit_invocation to be {implicit}")
        except (KeyError, ValueError) as exc:
            errors.append(f"{side}/{path}: missing or invalid invocation policy ({exc})")
    return errors


def peer_payload(data: bytes) -> bytes:
    """Only the five qualified helper references may change namespace in the union."""
    return re.sub(rb"`dvtp:(phase-(?:researcher|implementer|test-writer|verifier|code-reviewer))`",
                  rb"`dvtm:\1`", data)


def package_errors(packages: Packages, inv: Inventory) -> list[str]:
    errors = []
    for side, files in packages.items():
        required = inv.paths(side)
        for path in required - files.keys():
            errors.append(f"{side}/{path}: missing export")
        for path in files.keys() - required:
            errors.append(f"{side}/{path}: unregistered export")
        for path, export in files.items():
            if export.git_mode != inv.mode(path):
                errors.append(f"{side}/{path}: wrong mode, expected {inv.mode(path):o}")
            digest = inv.transitional[side].get(path)
            if digest and hashlib.sha256(export.data).hexdigest() != digest:
                errors.append(f"{side}/{path}: changed transitional SHA256 digest")
        if not inv.split:
            errors.extend(union_controls(side, files))

    for path in inv.shared & packages["dvtp"].keys() & packages["dvtm"].keys():
        if not inv.split and path in {PHASE, POLICY}:
            continue  # Validated by union_controls.
        payloads = []
        for side in SIDES:
            data = packages[side][path].data
            if Path(path).match("skills/*/SKILL.md"):
                try:
                    _, header, body = skill_parts(data, side, path)
                    data = header + body
                except ValueError as exc:
                    errors.append(f"{side}/{path}: {exc}")
            payloads.append(data)
        left, right = payloads
        if not inv.split and path.endswith(".md"):
            left = peer_payload(left)
        if left != right:
            errors.extend(f"{side}/{path}: shared payload differs" for side in SIDES)
    return errors


def parity_errors(wanted: dict[Path, bytes], *, inventory: Path, origins: dict[Path, Path],
                  release: str) -> list[str]:
    try:
        if inventory.is_symlink():
            raise ValueError("inventory must be a regular file")
        inv = read_inventory(inventory)
    except (OSError, ValueError) as exc:
        return [f"{INVENTORY}: {exc}"]
    packages: Packages = {side: {} for side in SIDES}
    for dest, data in wanted.items():
        if dest.is_relative_to(OUT):
            side, path = dest.relative_to(OUT).as_posix().split("/", 1)
            packages[side][path] = Export(data, MODES.get(dest, 0))
    errors = source_errors(origins, inv) + package_errors(packages, inv)
    if inv.split:
        errors.append(f"{INVENTORY}: the paired catalog allows no transitional exports")
    errors.extend(metadata_errors(packages, wanted[MARKETPLACE], release, rendered=True))
    return sorted(errors)


def build(*, release: str | None = None) -> dict[Path, bytes]:
    try:
        return render(version() if release is None else release)
    except (OSError, ValueError) as exc:
        raise SystemExit(f"plugin build: {exc}") from exc


def check_reviewer_paths() -> None:
    for relative in (REVIEW_SOURCE, REVIEW_COPY):
        path = ROOT / relative
        if path.resolve() != path or (path.exists() and not path.is_file()):
            raise ValueError(f"{relative}: expected a regular reviewer path")
    source, copy = ROOT / REVIEW_SOURCE, ROOT / REVIEW_COPY
    if not source.is_file() or not source.stat().st_mode & 0o111:
        raise ValueError(f"{REVIEW_SOURCE}: expected an executable reviewer")
    if copy.exists() and copy.stat().st_nlink != 1:
        raise ValueError(f"{REVIEW_COPY}: expected an independent copy")


def render(release: str) -> dict[Path, bytes]:
    if set(PLUGINS) != set(SIDES):
        raise SystemExit("expected exactly the dvtp and dvtm plugins")
    reject_tracked_caches(ROOT)
    check_reviewer_paths()
    MODES.clear()
    MODES.update(dict.fromkeys(GENERATED, 0o644))
    origins: dict[Path, Path] = {}
    hits: dict[str, int] = {}
    out = toolchain_outputs()
    out[ROOT / REVIEW_COPY] = (ROOT / REVIEW_SOURCE).read_bytes()
    MODES[ROOT / REVIEW_COPY] = (ROOT / REVIEW_SOURCE).stat().st_mode & 0o777
    for name, spec in PLUGINS.items():
        for dest, data in build_plugin(name, spec, hits, out, origins, release).items():
            out[OUT / name / dest] = data
    every = REWRITES + AGENT_REWRITES
    unused = [pattern for pattern, _ in every if not hits.get(pattern)]
    if unused:
        raise SystemExit("rewrites that matched nothing (update REWRITES):\n  " + "\n  ".join(unused))
    marketplace = {
        "name": MARKETPLACE_NAME,
        "owner": OWNER,
        "description": "Dev-tools skills for roadmap phases and milestones. Choose one plugin for the project.",
        "plugins": [{"name": name, "source": f"./plugins/{name}", "description": spec["description"],
                     "category": "development", "keywords": spec["keywords"]} for name, spec in PLUGINS.items()],
    }
    out[MARKETPLACE] = (json.dumps(marketplace, indent=2) + "\n").encode("utf-8")
    errors = parity_errors(out, inventory=ROOT / INVENTORY, origins=origins, release=release)
    if errors:
        raise SystemExit("\n".join(errors))
    return out


def wrong_mode(path: Path) -> bool:
    if path not in MODES:
        return False
    mode = path.stat().st_mode & 0o777
    if path in GENERATED:
        return bool(mode & 0o111)  # Generated files have no source's read/write permissions to copy.
    return mode != MODES[path]


def stale(wanted: dict[Path, bytes]) -> list[str]:
    present = {p for p in OUT.rglob("*") if p.is_file() and not SKIP & set(p.parts)} if OUT.is_dir() else set()
    names = [p for p in wanted if p.is_symlink() or not p.is_file() or p.read_bytes() != wanted[p]
             or wrong_mode(p)]
    return sorted(str(p.relative_to(ROOT)) for p in names + sorted(present - set(wanted)))


def git_bytes(root: Path, *args: str, data: bytes = b"") -> bytes:
    proc = subprocess.run(["git", "--no-replace-objects", *args], cwd=root, input=data, capture_output=True)
    if proc.returncode:
        raise ValueError(f"git {args[0]}: {proc.stderr.decode(errors='replace').strip()}")
    return proc.stdout


def reject_tracked_caches(root: Path) -> None:
    """Only untracked cache files may be omitted from the installed tree."""
    if (root / ".git").exists():  # An exported source archive has no index.
        for path in git_bytes(root, "ls-files", "-z", "--", "plugins").decode().split("\0"):
            if SKIP.intersection(path.split("/")):
                raise ValueError(f"{path}: tracked cache path is an unregistered export")


def git_packages(root: Path, revision: str) -> tuple[Packages, bytes | None]:
    """Read regular Git blobs without checkout filters, archive exclusions or Python imports."""
    market = MARKETPLACE.relative_to(ROOT).as_posix()
    version_file = VERSION_FILE.relative_to(ROOT).as_posix()
    tree = git_bytes(root, "ls-tree", "-rz", revision, "--", "plugins", INVENTORY, market, version_file)
    entries = []
    for item in tree.rstrip(b"\0").split(b"\0"):
        meta, _, name = item.partition(b"\t")
        mode, kind, oid = meta.split()
        if kind != b"blob" or mode not in {b"100644", b"100755"}:
            raise ValueError(f"{name!r}: expected a tracked regular file")
        entries.append((name.decode(), int(mode, 8) & 0o777, oid))
    batch = b"".join(oid + b"\n" for _, _, oid in entries)
    blobs = io.BytesIO(git_bytes(root, "cat-file", "--batch", data=batch))
    packages: Packages = {side: {} for side in SIDES}
    metadata = {}
    for name, mode, oid in entries:
        actual, kind, size = blobs.readline().split()
        data = blobs.read(int(size))
        if actual != oid or kind != b"blob" or blobs.read(1) != b"\n":
            raise ValueError(f"{name}: missing base blob")
        if name in {INVENTORY, market, version_file}:
            metadata[name] = data
        else:
            _, side, path = name.split("/", 2)
            if side not in packages:
                raise ValueError(f"{name}: unregistered base plugin")
            packages[side][path] = Export(data, mode)
    errors = metadata_errors(packages, metadata.get(market, b""), metadata.get(version_file, b"").decode().strip(),
                             rendered=False)
    if errors:
        raise ValueError("\n".join(sorted(errors)))
    return packages, metadata.get(INVENTORY)


def bootstrap_inventory(packages: Packages) -> Inventory:
    left, right = packages.values()
    shared = (left.keys() & right.keys()) - {PHASE, MANIFEST}
    executable = {p for p, export in left.items() if export.git_mode == 0o755}
    frozen = {side: {p: hashlib.sha256(export.data).hexdigest() for p, export in files.items()
                     if p not in shared and p != MANIFEST} for side, files in packages.items()}
    return Inventory(shared, executable, frozen)


def verify_bootstrap(inv: Inventory) -> None:
    modes = {path: inv.mode(path) for path in inv.shared}
    if fingerprint(modes) != INITIAL_SHARED_MODES or fingerprint(inv.transitional) != FROZEN_TRANSITIONS:
        raise ValueError(f"{INVENTORY}: unrecognized bootstrap minimum")


def disk_packages(candidate: Path) -> Packages:
    reject_tracked_caches(candidate)
    packages: Packages = {side: {} for side in SIDES}
    folder = candidate / "plugins"
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError("missing or linked plugins directory")
    for file in folder.rglob("*"):
        relative = file.relative_to(folder)
        if file.is_symlink():
            raise ValueError(f"{relative}: linked export")
        if file.is_dir() or SKIP.intersection(relative.parts):
            continue
        side = relative.parts[0]
        if side not in packages or len(relative.parts) < 2 or not file.is_file():
            raise ValueError(f"{relative}: unexpected export")
        packages[side][relative.relative_to(side).as_posix()] = Export(file.read_bytes(), file.stat().st_mode)
    return packages


def minimum_errors(before: Packages, after: Packages) -> list[str]:
    errors = []
    for side, files in before.items():
        for path, original in files.items():
            current = after[side].get(path)
            if current is None:
                errors.append(f"{side}/{path}: missing base export")
            elif current.git_mode != original.git_mode:
                errors.append(f"{side}/{path}: changed base mode")
    return errors


def transition_errors(before: Packages, parent: Inventory, after: Packages, proposed: Inventory) -> list[str]:
    """Allow exactly one complete migration. Once shared, ordinary paired edits resume."""
    errors = []
    if proposed.split:
        for side in SIDES:
            old, new = parent.transitional[side], proposed.transitional[side]
            for path in old.keys() | new.keys():
                if old.get(path) != new.get(path):
                    errors.append(f"{side}/{path}: changed transitional inventory or digest")
    elif parent.split:
        for side, name in CANONICAL.items():
            for path in parent.transitional[side]:
                target, expected = path, before[side][path].data
                if path == PHASE:
                    # Paired payload and invocation controls are checked separately.
                    target = f"skills/{name}/SKILL.md"
                    expected = expected.replace(b"name: process-phase\n", f"name: {name}\n".encode(), 1)
                if target not in after[side] or after[side][target].data != expected:
                    errors.append(f"{side}/{target}: missing or changed original payload from {path}")
    return errors


def migration_floor(root: Path, revision: str, before: Packages, parent: Inventory) -> tuple[Packages, Inventory]:
    """Use the first complete union reachable from HEAD and descended from the trusted split.

    The migration may be on a merge's second parent. Its inventory, packages
    and metadata are evidence only. Never run code from that commit.
    """
    if parent.split:
        history = git_bytes(root, "rev-list", "--reverse", "--topo-order", "--full-history",
                            "--ancestry-path", f"{revision}..HEAD", "--", INVENTORY)
        for commit in history.decode().splitlines():
            packages, data = git_packages(root, commit)
            if data is None:
                raise ValueError(f"missing migration {INVENTORY}")
            inventory = parse_inventory(data)
            if inventory.split:
                continue
            errors = minimum_errors(before, packages) + package_errors(packages, inventory)
            errors.extend(transition_errors(before, parent, packages, inventory))
            if errors:
                raise ValueError("invalid migration: " + "\n".join(sorted(errors)))
            return packages, inventory
    # A first, uncommitted migration must itself preserve the exact split.
    return before, parent


def parity_base_errors(*, base: str, candidate: Path) -> list[str]:
    """Compare the candidate as data only. Never render it or import its builder."""
    try:
        candidate = candidate.resolve()
        revision = git_bytes(candidate, "rev-parse", "--verify", "--end-of-options",
                             f"{base}^{{commit}}").decode().strip()
        before, data = git_packages(candidate, revision)
        after = disk_packages(candidate)
        errors = []
        if revision == HISTORICAL:
            # Retain the older tag's paths and modes. Its payloads predate the freeze.
            errors.extend(minimum_errors(before, after))
            revision = BOOTSTRAP
            before, data = git_packages(candidate, revision)
        if data is None:
            if revision not in {BOOTSTRAP, FIRST_RELEASE}:
                raise ValueError(f"missing base {INVENTORY}")
            parent = bootstrap_inventory(before)
            verify_bootstrap(parent)
        else:
            parent = parse_inventory(data)
        invalid = package_errors(before, parent)
        if invalid:
            return [f"invalid base: {error}" for error in sorted(invalid)]
        before, parent = migration_floor(candidate, revision, before, parent)
        errors.extend(minimum_errors(before, after))
        inventory = candidate / INVENTORY
        if inventory.resolve() != inventory:
            raise ValueError(f"{INVENTORY}: linked inventory")
        proposed = read_inventory(inventory)
        market = candidate / MARKETPLACE.relative_to(ROOT)
        version_file = candidate / VERSION_FILE.relative_to(ROOT)
        if market.resolve() != market or version_file.resolve() != version_file:
            raise ValueError("linked marketplace or version file")
        errors.extend(metadata_errors(after, market.read_bytes(), version_file.read_text().strip(), rendered=False))
        errors.extend(package_errors(after, proposed))
        errors.extend(transition_errors(before, parent, after, proposed))
        return sorted(errors)
    except (OSError, ValueError) as exc:
        return [f"parity base {base!r} ({INVENTORY}): {exc}"]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--check", action="store_true", help="report files a build would change; write nothing")
    parser.add_argument("--parity-base", metavar="REV", nargs="?", const="",
                        help="check installed exports against a trusted Git tree")
    args = parser.parse_args(argv)
    if args.parity_base is not None:
        if not args.check or not args.parity_base:
            raise SystemExit("expected --check --parity-base REV")
        errors = parity_base_errors(base=args.parity_base, candidate=Path.cwd())
        if errors:
            raise SystemExit("\n".join(errors))
        return 0
    wanted = build()
    if args.check:
        changed = stale(wanted)
        for path in changed:
            print(f"stale: {path}")
        if changed:
            print("run: python3 devtools/build_plugins.py", file=sys.stderr)
        return 1 if changed else 0
    write(wanted)
    return 0


def write(wanted: dict[Path, bytes]) -> None:
    """Write exactly the render checked by preflight."""
    check_reviewer_paths()
    changed = stale(wanted)
    for path in sorted(p for p in (OUT.rglob("*") if OUT.is_dir() else []) if p.is_file()):
        if path not in wanted and not SKIP.intersection(path.relative_to(OUT).parts):
            path.unlink()
    for path, data in wanted.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.is_symlink():
            path.unlink()
        if not path.is_file() or path.read_bytes() != data:
            path.write_bytes(data)
        if wrong_mode(path):
            path.chmod(MODES[path])
    for path in sorted((p for p in OUT.rglob("*") if p.is_dir()), reverse=True):
        if not any(path.iterdir()):
            path.rmdir()
    print(f"{len(changed)} file(s) written or removed" if changed else "plugins are up to date")


if __name__ == "__main__":
    sys.exit(main())
