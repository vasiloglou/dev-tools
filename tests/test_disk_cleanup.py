"""Tests for skills/disk-cleanup/scripts/disk_cleanup.py (milestone disk-cleanup, phases 1 and 2).

Each case builds its own machine under tmp_path (S0.7): a home, a temp folder, a PATH of the test's
own, a clock, and repositories with a bare repository as their remote. The T numbers are the cases
of section 8 of .planning/milestones/disk-cleanup/notes/phase-1-spec.md (T1 to T57; T41 is in
test_sync.py) and of phase-2-spec.md (T58 to T88). A case that removes removes only on its own
machine under tmp_path.
"""

from __future__ import annotations

import dataclasses
import html.parser
import importlib.util
import json
import os
import re
import shlex
import shutil
import socket
import stat
import subprocess
import sys
import time
import uuid
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills/disk-cleanup/scripts/disk_cleanup.py"
# Far in the future, so that a file a test makes without setting its time is old (2096).
NOW = 4_000_000_000.0
DAY = 86400.0
OLD = NOW - 60 * DAY
RECENT = NOW - 3600.0
GIT = shutil.which("git")
GITIGNORE = ".claude/worktrees/\n.venv/\nnode_modules/\nbuild/\nout/\n"
ROW_LINE = re.compile(r"^\s*((?:worktree|scratch|history|cache)-[0-9a-f]+)\s")
AS_ROOT = hasattr(os, "geteuid") and os.geteuid() == 0


@pytest.fixture(scope="module")
def dc():
    spec = importlib.util.spec_from_file_location("disk_cleanup", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules["disk_cleanup"] = module
    spec.loader.exec_module(module)
    return module


class Box:
    """One machine under a folder of tmp_path, and the helpers that put things on it."""

    count = 0

    def __init__(self, dc, root: Path, *, temp_in_home: bool = False):
        self.dc = dc
        self.root = root
        self.home = root / "home"
        self.temp = self.home / "tmp" if temp_in_home else root / "tmp"
        self.bin = root / "bin"
        for folder in (self.home, self.temp, self.bin, root / "elsewhere", root / "remotes"):
            folder.mkdir(parents=True, exist_ok=True)
        (self.bin / "git").symlink_to(GIT)
        (self.bin / "python3").symlink_to(sys.executable)
        self.env = {"HOME": str(self.home), "PATH": str(self.bin), "TMPDIR": str(self.temp),
                    "GIT_CONFIG_NOSYSTEM": "1", "LANG": "C"}
        # Fixture timestamps must not race a detached Git maintenance process.
        self.git_env = {**self.env, "PATH": os.pathsep.join([str(self.bin), "/usr/bin", "/bin"]),
                        "GIT_CONFIG_COUNT": "1", "GIT_CONFIG_KEY_0": "maintenance.auto",
                        "GIT_CONFIG_VALUE_0": "false",
                        "GIT_AUTHOR_NAME": "t", "GIT_AUTHOR_EMAIL": "t@example.invalid",
                        "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.invalid",
                        "GIT_AUTHOR_DATE": "@1700000000 +0000", "GIT_COMMITTER_DATE": "@1700000000 +0000"}
        self.machine = dc.Machine(
            home=self.home, temp=self.temp.resolve(), uid=os.getuid(), now=NOW, cwds=frozenset(),
            liveness="lsof", path=str(self.bin), env=dict(self.env), here=root / "elsewhere",
            free_bytes=50 * 2**30, total_bytes=500 * 2**30)

    # -- the machine
    def set(self, **changes):
        self.machine = dataclasses.replace(self.machine, **changes)

    @property
    def scratch(self) -> Path:
        """Claude Code's own scratch folder in the temp folder."""
        folder = self.temp / f"claude-{self.machine.uid}"
        folder.mkdir(exist_ok=True)
        return folder

    def stub(self, name: str, body: str, folder: Path | None = None) -> Path:
        path = (folder or self.bin) / name
        path.write_text("#!/bin/sh\n" + body + "\n")
        path.chmod(0o755)
        return path

    # -- files
    def file(self, path: Path, size: int = 10, when: float = OLD) -> Path:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"x" * size)
        os.utime(path, (when, when))
        return path

    def age(self, path: Path, when: float = OLD) -> Path:
        """Set the time of a path and of everything under it, links included."""
        for folder, dirs, names in os.walk(path, topdown=False):
            for name in names + dirs:
                os.utime(os.path.join(folder, name), (when, when), follow_symlinks=False)
        os.utime(path, (when, when), follow_symlinks=False)
        return path

    def entry(self, path: Path, *, size: int = 2 * 2**20, when: float = OLD) -> Path:
        """A folder holding one file, its time set."""
        self.file(path / "data.bin", size, when)
        return self.age(path, when)

    # -- git
    def git(self, cwd: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
        return subprocess.run([GIT, *args], cwd=cwd, env=self.git_env, capture_output=True, text=True,
                              check=check)

    def repo(self, name: str = "proj", *, remote: bool = True, parent: Path | None = None) -> Path:
        main = (parent or self.home / "src") / name
        main.mkdir(parents=True)
        self.git(main, "init", "-q", "-b", "main")
        (main / ".gitignore").write_text(GITIGNORE)
        (main / "README").write_text("hello\n")
        self.git(main, "add", "-A")
        self.git(main, "commit", "-q", "-m", "start " + name)
        if remote:
            bare = self.root / "remotes" / f"{name}.git"
            self.git(self.root, "init", "-q", "--bare", str(bare))
            self.git(main, "remote", "add", "origin", str(bare))
            self.git(main, "push", "-q", "origin", "main")
            self.git(main, "fetch", "-q", "origin")
        return main

    def worktree(self, main: Path, path: Path | None = None, *, name: str = "wt", detached: bool = False,
                 old: bool = True) -> Path:
        path = path or main / ".claude" / "worktrees" / name
        self.git(main, "worktree", "add", "-q", *(["--detach"] if detached else ["-b", name]), str(path))
        if old:
            self.age_git(path)
        return path

    def commit(self, cwd: Path) -> None:
        Box.count += 1
        self.git(cwd, "commit", "-q", "--allow-empty", "-m", f"change {Box.count}")

    def gitdir(self, worktree: Path) -> Path:
        return Path(self.git(worktree, "rev-parse", "--absolute-git-dir").stdout.strip())

    def age_git(self, worktree: Path, when: float = OLD) -> None:
        folder = self.gitdir(worktree)
        for path in (folder / "HEAD", folder / "index", folder / "logs" / "HEAD"):
            if path.exists():
                os.utime(path, (when, when))

    # -- the scan
    def settings(self, **changes) -> dict:
        return {**self.dc.DEFAULT_SETTINGS, "min_mb": 0, **changes}

    def scan(self, settings: dict | None = None, **kw) -> dict:
        kw.setdefault("repos", (self.home / "src",) if (self.home / "src").is_dir() else ())
        return self.dc.scan(self.machine, settings or self.settings(), **kw)


def rows(report: dict, kind: str | None = None, path: Path | None = None) -> list:
    return [r for r in report["rows"] if (kind is None or r["kind"] == kind)
            and (path is None or r["path"] == str(path))]


def one(report: dict, kind: str, path: Path) -> dict:
    found = rows(report, kind, path)
    assert len(found) == 1, (kind, path, [(r["kind"], r["path"]) for r in report["rows"]])
    return found[0]


def code_of(call) -> int:
    """The exit of main: what it returns, or the code of the SystemExit it raises."""
    try:
        return call()
    except SystemExit as exc:
        return exc.code


@pytest.fixture
def box(dc, tmp_path):
    return Box(dc, tmp_path / "m")


def full(box: Box) -> Box:
    """A machine with something of every kind: worktrees, scratch, history, a cache."""
    main = box.repo()
    box.worktree(main, name="clean")
    dirty = box.worktree(main, name="dirty")
    (dirty / "new.txt").write_text("unsaved\n")
    box.entry(box.scratch / "task-a")
    box.entry(box.temp / "run-1")
    box.file(box.home / ".claude/projects/p" / f"{uuid.UUID(int=1)}.jsonl")
    box.file(box.home / ".codex/sessions/2026/01/02/rollout-a.jsonl")
    cache = box.entry(box.home / ".cache" / "uv")
    box.stub("uv", f"printf '%s\\n' {q(cache)}")
    return box


# ------------------------------------------------------------------ worktrees (6.4)

def test_t1_the_main_checkout_is_no_row(box):
    main = box.repo()
    box.worktree(main)
    report = box.scan()
    assert rows(report, "worktree", main) == []
    assert len(rows(report, "worktree")) == 1


def test_t2_a_missing_worktree_is_review_and_its_removal_names_only_itself(box):
    main = box.repo()
    gone = box.worktree(main, name="gone")
    lost = box.worktree(main, name="lost", detached=True)
    box.commit(lost)
    shutil.rmtree(gone)
    shutil.rmtree(lost)
    report = box.scan()
    for path in (gone, lost):
        row = one(report, "worktree", path)
        assert row["tier"] == "review"
        assert row["action"]["argv"] == ["git", "-C", str(main), "worktree", "remove", str(path)]
        assert "prune" not in row["action"]["argv"]
        assert any("index" in line for line in row["evidence"])
    assert "commits no ref reaches" in one(report, "worktree", lost)["blocked"]
    assert "commits no ref reaches" not in one(report, "worktree", gone)["blocked"]


def test_t3_a_live_worktree_is_keep(box):
    wt = box.worktree(box.repo())
    box.set(cwds=frozenset({str(wt)}))
    assert one(box.scan(), "worktree", wt)["tier"] == "keep"


def test_t4_the_scripts_own_folder_is_live(box):
    wt = box.worktree(box.repo())
    box.set(here=wt)
    assert one(box.scan(), "worktree", wt)["tier"] == "keep"


def test_t5_a_locked_worktree_is_keep(box):
    main = box.repo()
    wt = box.worktree(main)
    box.git(main, "worktree", "lock", str(wt))
    assert one(box.scan(), "worktree", wt)["tier"] == "keep"


def test_t6_changed_files_and_files_git_does_not_check_make_review(box):
    main = box.repo()
    modified = box.worktree(main, name="modified")
    (modified / "README").write_text("changed\n")
    untracked = box.worktree(main, name="untracked")
    (untracked / "new.txt").write_text("new\n")
    unchanged = box.worktree(main, name="unchanged")
    box.git(unchanged, "update-index", "--assume-unchanged", "README")
    (unchanged / "README").write_text("edited under assume-unchanged\n")
    skipped = box.worktree(main, name="skipped")
    box.git(skipped, "update-index", "--skip-worktree", "README")
    (skipped / "README").write_text("edited under skip-worktree\n")
    report = box.scan()
    for path in (modified, untracked):
        row = one(report, "worktree", path)
        assert (row["tier"], row["blocked"]) == ("review", ["modified or untracked files"])
    for path in (unchanged, skipped):
        row = one(report, "worktree", path)
        assert row["tier"] == "review" and "files git was told not to check" in row["blocked"]


def test_t6_untracked_files_count_where_status_hides_them(box):
    main = box.repo()
    box.git(main, "config", "status.showUntrackedFiles", "no")
    wt = box.worktree(main)
    (wt / "new.txt").write_text("new\n")
    row = one(box.scan(), "worktree", wt)
    assert row["tier"] == "review" and "modified or untracked files" in row["blocked"]


def test_t7_commits_no_ref_reaches_block_the_row_whatever_its_tier(box):
    main = box.repo()
    lost = box.worktree(main, name="lost", detached=True)
    box.commit(lost)
    box.age_git(lost)
    reset = box.worktree(main, name="reset", detached=True)
    box.commit(reset)
    box.git(reset, "reset", "-q", "--hard", "HEAD~1")
    box.age_git(reset)
    report = box.scan()
    for path in (lost, reset):
        row = one(report, "worktree", path)
        assert row["tier"] == "review" and "commits no ref reaches" in row["blocked"]
    box.set(cwds=frozenset({str(lost)}))
    row = one(box.scan(), "worktree", lost)
    assert row["tier"] == "keep" and "commits no ref reaches" in row["blocked"]


def test_t8_unpushed_commits_no_remote_and_a_broken_checkout_are_review(box):
    main = box.repo()
    ahead = box.worktree(main, name="ahead")
    box.commit(ahead)
    box.age_git(ahead)
    alone = box.repo("alone", remote=False)
    solo = box.worktree(alone, name="solo")
    broken = box.worktree(main, name="broken")
    (broken / ".git").write_text("gitdir: /nonexistent/place\n")
    report = box.scan()
    assert one(report, "worktree", ahead)["tier"] == "review"
    assert one(report, "worktree", ahead)["blocked"] == []
    assert one(report, "worktree", solo)["tier"] == "review"
    row = one(report, "worktree", broken)
    assert row["tier"] == "review" and any("git" in line for line in row["evidence"])


def test_t9_any_ignored_file_makes_review_and_the_kind_is_a_hint(box):
    main = box.repo()
    carried = box.worktree(main, name="carried")
    box.file(carried / "out" / "results.csv", 100)
    venv = box.worktree(main, name="venv")
    box.file(venv / ".venv" / "lib.py", 100)
    holder = box.worktree(main, name="holder")
    box.worktree(main, holder / ".claude" / "worktrees" / "nested", name="nested")
    box.age_git(holder)
    report = box.scan()
    for path, ignored, kind in ((carried, "out/", "carry"), (venv, ".venv/", "rebuild")):
        row = one(report, "worktree", path)
        assert row["tier"] == "review"
        (entry,) = row["facts"]["ignored"]
        assert entry["path"] == ignored and entry["kind"] == kind
        assert entry["bytes"] > 0 and re.fullmatch(r"[0-9a-f]{64}", entry["digest"])
    # Third case: "safe" at the spec's gate; "review" since phase-1-r1 F1 showed that removing the
    # holder deletes the nested worktree, ruled by the owner 2026-12-04.
    assert one(report, "worktree", holder)["tier"] == "review"


def test_t10_without_the_handoff_script_an_ignored_file_is_listed_without_a_kind(box, monkeypatch):
    monkeypatch.setattr(box.dc, "HANDOFF", box.root / "absent" / "handoff.py")
    main = box.repo()
    with_file = box.worktree(main, name="with-file")
    box.file(with_file / "out" / "results.csv")
    plain = box.worktree(main, name="plain")
    report = box.scan()
    row = one(report, "worktree", with_file)
    assert row["tier"] == "review"
    assert [(e["path"], e["kind"]) for e in row["facts"]["ignored"]] == [("out/", None)]
    assert one(report, "worktree", plain)["tier"] == "safe"


def test_t11_recent_git_activity_is_review_and_the_scan_does_not_make_it_recent(box):
    main = box.repo()
    recent = box.worktree(main, name="recent")
    os.utime(box.gitdir(recent) / "index", (RECENT, RECENT))
    aged = box.worktree(main, name="aged")
    assert one(box.scan(), "worktree", recent)["tier"] == "review"
    assert one(box.scan(), "worktree", aged)["tier"] == "safe"
    assert one(box.scan(), "worktree", aged)["tier"] == "safe"


def test_t56_a_nested_worktree_does_not_hide_a_file_beside_it(box):
    main = box.repo()
    holder = box.worktree(main, name="holder")
    nested = box.worktree(main, holder / ".claude" / "worktrees" / "nested", name="nested")
    box.file(nested / "big.bin", 2**20)
    box.file(holder / ".claude" / "worktrees" / "notes.txt", 10)
    box.age_git(holder)
    row = one(box.scan(), "worktree", holder)
    assert row["tier"] == "review"
    (entry,) = row["facts"]["ignored"]
    # git prints the folder it collapses: .claude/ here, which holds only ignored paths
    assert entry["path"] in {".claude/", ".claude/worktrees/"} and entry["bytes"] < 512 * 1024


# ------------------------------------------------------------------ scratch (6.5)

def test_t12_links_pipes_sockets_and_other_users_entries_are_no_rows(box, monkeypatch):
    (box.temp / "link").symlink_to(box.root / "elsewhere")
    os.mkfifo(box.temp / "pipe")
    monkeypatch.chdir(box.temp)
    server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    server.bind("sock")
    server.close()
    assert rows(box.scan(), "scratch") == []
    shutil.rmtree(box.temp)
    box.temp.mkdir()
    box.entry(box.temp / "theirs")
    box.set(uid=os.getuid() + 1)
    assert rows(box.scan(), "scratch") == []


def test_t13_an_entry_a_process_sits_in_is_keep(box):
    entry = box.entry(box.temp / "busy")
    box.set(cwds=frozenset({str(entry / "sub")}))
    assert one(box.scan(), "scratch", entry)["tier"] == "keep"


def test_t14_an_entry_holding_a_pipe_is_keep(box):
    entry = box.entry(box.temp / "service")
    os.mkfifo(entry / "fifo")
    box.age(entry)
    assert one(box.scan(), "scratch", entry)["tier"] == "keep"


def test_t15_unknown_liveness_is_review(box):
    entry = box.entry(box.scratch / "task")
    box.set(cwds=None, liveness="unknown")
    row = one(box.scan(), "scratch", entry)
    assert row["tier"] == "review" and any("liveness is unknown" in line for line in row["evidence"])


def test_t16_a_walk_cut_short_or_refused_is_partial_and_review(box, monkeypatch):
    entry = box.scratch / "many"
    for n in range(5):
        box.file(entry / f"f{n}")
    box.age(entry)
    assert box.dc.measure(entry, max_files=3)["partial"] is True
    monkeypatch.setattr(box.dc, "MAX_FILES", 3)
    assert one(box.scan(), "scratch", entry)["tier"] == "review"


@pytest.mark.skipif(AS_ROOT, reason="root reads a folder of mode 0")
def test_t16_a_folder_it_may_not_read_is_partial(box):
    entry = box.entry(box.scratch / "locked")
    shut = entry / "shut"
    shut.mkdir()
    box.age(entry)
    shut.chmod(0)
    try:
        assert box.dc.measure(entry)["partial"] is True
        assert one(box.scan(), "scratch", entry)["tier"] == "review"
    finally:
        shut.chmod(0o755)


def test_t17_old_is_safe_only_in_an_agents_own_scratch_folder(box):
    recent = box.entry(box.scratch / "recent", when=RECENT)
    aged = box.entry(box.scratch / "aged")
    loose = box.file(box.temp / "patch.diff", 2 * 2**20)
    report = box.scan()
    assert one(report, "scratch", recent)["tier"] == "review"
    assert one(report, "scratch", aged)["tier"] == "safe"
    row = one(report, "scratch", loose)
    assert row["tier"] == "review"
    assert "old and unused; nothing shows it can be thrown away" in row["evidence"]


def test_t18_measure_counts_blocks_once_and_follows_no_link(box, tmp_path):
    folder = box.root / "measured"
    folder.mkdir()
    first = box.file(folder / "a", 64 * 1024)
    os.link(first, folder / "b")
    big = box.file(tmp_path / "outside.bin", 8 * 2**20)
    (folder / "link").symlink_to(big)
    with open(folder / "sparse", "wb") as handle:
        handle.seek(100 * 2**20)
        handle.write(b"x")
    found = box.dc.measure(folder)
    one_copy = first.lstat().st_blocks * 512
    assert found["bytes"] < one_copy + 4 * 2**20
    assert found["bytes"] >= one_copy


def test_t19_a_name_does_not_decide_a_tier_in_the_temp_folder(box):
    named = box.entry(box.temp / "claude-task")
    plain = box.entry(box.temp / "task")
    report = box.scan()
    assert one(report, "scratch", named)["tier"] == one(report, "scratch", plain)["tier"]


def test_t20_small_entries_are_gathered_with_their_identities(box):
    for n in range(12):
        box.entry(box.scratch / f"old-{n}", size=100)
    for n in range(3):
        box.entry(box.scratch / f"new-{n}", size=100, when=RECENT)
    report = box.scan(box.settings(min_mb=1))
    found = rows(report, "scratch")
    assert len(found) == 2
    (safe,) = [r for r in found if r["tier"] == "safe"]
    assert len(safe["members"]) == 12
    for member in safe["members"]:
        assert set(member) == {"path", "device", "inode", "bytes", "files", "newest", "digest"}
    target = box.scratch / "old-0"
    before = next(m["digest"] for m in safe["members"] if m["path"] == str(target))
    (target / "data.bin").unlink()
    box.file(target / "data.bin", 100)
    box.age(target)
    again = next(r for r in rows(box.scan(box.settings(min_mb=1)), "scratch") if r["tier"] == "safe")
    assert next(m["digest"] for m in again["members"] if m["path"] == str(target)) != before


def test_t51_a_git_checkout_in_a_scratch_folder_is_never_safe(box):
    outside = box.repo("outside", parent=box.root / "unseen")
    stray = box.worktree(outside, box.scratch / "stray", name="stray")
    (stray / "README").write_text("changed\n")
    box.age(stray)
    holder = box.scratch / "holder"
    box.repo("clone", parent=holder / "deep")
    box.age(holder)
    report = box.scan(repos=())
    row = one(report, "scratch", stray)
    assert row["tier"] == "review" and "a git checkout: remove it with git" in row["blocked"]
    assert row["action"]["by"] != "git"
    row = one(report, "scratch", holder)
    assert (row["tier"], row["blocked"]) == ("review", [])


def test_t52_a_linked_place_is_not_read(box):
    outside = box.root / "outside"
    box.entry(outside / "old")
    (box.temp / f"claude-{box.machine.uid}").symlink_to(outside)
    real_project = box.root / "project"
    box.file(real_project / f"{uuid.UUID(int=2)}.jsonl")
    projects = box.home / ".claude" / "projects"
    projects.mkdir(parents=True)
    (projects / "p").symlink_to(real_project)
    report = box.scan()
    assert [r for r in rows(report, "scratch") if str(outside) in json.dumps(r)] == []
    assert one(report, "history", projects)["facts"]["sessions"] == 0


def test_t57_the_two_folder_settings_add_places(box):
    extra = box.root / "scratch"
    entry = box.entry(extra / "job")
    work = box.root / "work"
    main = box.repo("svc", parent=work)
    wt = box.worktree(main, box.root / "trees" / "svc-wt", name="svc-wt")
    report = box.scan(box.settings(scratch_dirs=[str(extra)], repo_dirs=[str(work)]), repos=())
    assert one(report, "scratch", entry)["tier"] == "review"
    assert one(report, "worktree", wt)["tier"] == "safe"


# ------------------------------------------------------------------ history (6.6)

def test_t21_claude_history_counts_uuid_sessions_and_nothing_else(box):
    projects = box.home / ".claude" / "projects"
    old_one, old_two, new_one = (f"{uuid.UUID(int=n)}" for n in (11, 12, 13))
    box.file(projects / "a" / f"{old_one}.jsonl", 1000)
    box.file(projects / "a" / old_one / "tool.json", 500)
    box.file(projects / "b" / f"{old_two}.jsonl", 1000)
    box.file(projects / "b" / f"{new_one}.jsonl", 1000, when=RECENT)
    box.file(projects / "a" / "memory" / "MEMORY.md", 9000)
    box.file(projects / "a" / "notes.jsonl", 9000)
    box.file(projects / "b" / f"{uuid.UUID(int=14)}" / "lone.json", 9000)
    row = one(box.scan(), "history", projects)
    assert row["tier"] == "review"
    assert (row["facts"]["sessions"], row["facts"]["older_sessions"]) == (3, 2)
    members = {m["path"] for m in row["members"]}
    assert members == {str(projects / "a" / f"{old_one}.jsonl"), str(projects / "b" / f"{old_two}.jsonl")}
    beside = [m for m in row["members"] if "beside" in m]
    assert [m["beside"]["path"] for m in beside] == [str(projects / "a" / old_one)]
    assert "memory" not in json.dumps(row["members"]) and "notes.jsonl" not in json.dumps(row)


def test_t22_codex_history_counts_rollout_files_in_both_places(box):
    sessions = box.home / ".codex" / "sessions"
    day = sessions / "2026" / "01" / "02"
    old = [box.file(day / "rollout-a.jsonl"), box.file(day / "rollout-b.jsonl.zst")]
    box.file(day / "rollout-c.jsonl", when=RECENT)
    box.file(day / "notes.txt")
    box.age(box.entry(day / "rollout-folder"))
    archived = box.home / ".codex" / "archived_sessions"
    kept = box.file(archived / "rollout-z.jsonl.zst")
    box.file(archived / "README")
    report = box.scan()
    row = one(report, "history", sessions)
    assert (row["facts"]["sessions"], row["facts"]["older_sessions"]) == (3, 2)
    assert {m["path"] for m in row["members"]} == {str(p) for p in old}
    row = one(report, "history", archived)
    assert row["tier"] == "review" and {m["path"] for m in row["members"]} == {str(kept)}


def test_t23_gemini_history_counts_session_files_under_chats(box):
    place = box.home / ".gemini" / "tmp"
    chats = place / "abc123" / "chats"
    old = [box.file(chats / "session-1.json"), box.file(chats / "session-2.jsonl")]
    box.file(chats / "session-3.json", when=RECENT)
    box.entry(chats / "session-folder")
    box.file(place / "abc123" / "logs")
    row = one(box.scan(), "history", place)
    assert (row["facts"]["sessions"], row["facts"]["older_sessions"]) == (3, 2)
    assert {m["path"] for m in row["members"]} == {str(p) for p in old}


def test_t24_a_home_without_the_places_has_no_history_row(box):
    assert rows(box.scan(), "history") == []


# ------------------------------------------------------------------ caches (6.7)

def test_t25_a_tool_cache_is_safe_and_cleaned_by_its_tool(box, monkeypatch):
    cache = box.entry(box.root / "uvcache")
    for n in range(3):
        box.file(cache / f"more-{n}")
    box.stub("uv", f'[ "$1 $2" = "cache dir" ] && printf "%s\\n" {q(cache)}')
    row = one(box.scan(), "cache", cache)
    assert row["tier"] == "safe" and row["action"]["by"] == "uv"
    assert row["action"]["argv"][-2:] == ["cache", "clean"]
    assert row["facts"]["device"] == cache.stat().st_dev and row["facts"]["inode"] == cache.stat().st_ino
    monkeypatch.setattr(box.dc, "MAX_FILES", 2)
    assert one(box.scan(), "cache", cache)["tier"] == "review"


def test_t26_an_absent_or_failing_tool_gives_no_row(box):
    assert rows(box.scan(), "cache") == []
    box.stub("uv", "exit 1")
    assert rows(box.scan(), "cache") == []
    box.stub("uv", f"printf '%s\\n' {q(box.root / 'nowhere')}")
    assert rows(box.scan(), "cache") == []


def test_t27_npm_is_found_without_running_it_and_unlinked(box):
    marker = box.root / "npm-ran"
    box.stub("npm", f"/usr/bin/touch {q(marker)}")
    cache = box.entry(box.home / ".npm" / "_cacache")
    row = one(box.scan(), "cache", cache)
    assert row["action"] == {"by": "unlink"} and [m["path"] for m in row["members"]] == [str(cache)]
    moved = box.entry(box.root / "npm-elsewhere" / "_cacache")
    box.set(env={**box.machine.env, "npm_config_cache": str(moved.parent)})
    report = box.scan()
    assert one(report, "cache", moved)["action"] == {"by": "unlink"}
    assert rows(report, "cache", cache) == []
    assert not marker.exists()


def test_t28_build_output_lists_the_rebuild_paths_and_never_a_worktree(box):
    main = box.repo()
    box.file(main / ".venv" / "lib.py", 1000)
    box.file(main / "node_modules" / "x" / "index.js", 1000)
    wt = box.worktree(main)
    (wt / "README").write_text("changed\n")
    row = one(box.scan(), "cache", main)
    assert row["tier"] == "review" and row["action"] == {"by": "unlink"}
    assert sorted(m["path"] for m in row["members"]) == [str(main / ".venv"), str(main / "node_modules")]
    box.set(cwds=frozenset({str(main)}))
    assert one(box.scan(), "cache", main)["tier"] == "keep"


def test_t29_without_the_handoff_script_there_is_no_build_row(box, monkeypatch):
    monkeypatch.setattr(box.dc, "HANDOFF", box.root / "absent" / "handoff.py")
    main = box.repo()
    box.file(main / ".venv" / "lib.py", 1000)
    assert rows(box.scan(), "cache", main) == []


def test_t46_a_tool_that_does_not_answer_in_time_gives_no_row(box):
    box.stub("uv", f"/bin/sleep 5; printf '%s\\n' {q(box.root)}")
    started = time.monotonic()
    assert box.dc.cache_rows(box.machine, box.settings(), [], frozenset(), ask_seconds=1) == []
    assert time.monotonic() - started < 4


def test_t53_a_cache_in_use_unknown_or_holding_a_clone(box):
    cache = box.entry(box.root / "uvcache")
    box.stub("uv", f"printf '%s\\n' {q(cache)}")
    box.set(cwds=frozenset({str(cache)}))
    assert one(box.scan(), "cache", cache)["tier"] == "keep"
    box.set(cwds=None, liveness="unknown")
    assert one(box.scan(), "cache", cache)["tier"] == "review"
    box.set(cwds=frozenset(), liveness="lsof")
    box.repo("cloned", parent=cache)
    assert one(box.scan(), "cache", cache)["tier"] == "review"


def test_t54_homebrews_cache_is_unlinked_not_cleaned_by_brew(box):
    cache = box.entry(box.root / "brewcache")
    box.stub("brew", f"printf '%s\\n' {q(cache)}")
    row = one(box.scan(), "cache", cache)
    assert row["action"] == {"by": "unlink"} and [m["path"] for m in row["members"]] == [str(cache)]


def test_t50_the_real_tools_lookups_write_nothing(box, tmp_path):
    asked = 0
    for name, found_by, _, _ in box.dc.PACKAGE_TOOLS:
        tool = shutil.which(name)
        if found_by[0] != "ask" or not tool:
            continue
        ask = found_by[1]
        home = tmp_path / f"home-{name}"
        home.mkdir()
        # nothing of the host but PATH: no config, cache or temp setting points the tool at the
        # real home (close-r1 F7)
        temp = tmp_path / f"tmp-{name}"
        temp.mkdir()
        env = {"PATH": os.environ.get("PATH", ""), "HOME": str(home), "TMPDIR": str(temp), "LANG": "C",
               # nor a configuration file of the tool's own installation (close-r2 F6)
               "PIP_CONFIG_FILE": os.devnull, "UV_NO_CONFIG": "1"}
        done = subprocess.run([tool, *ask[1:]], env=env, capture_output=True, text=True, timeout=60)
        assert done.returncode == 0 and done.stdout.strip(), (name, done.stderr)
        assert list(home.iterdir()) == [], name
        asked += 1
    if not asked:
        pytest.skip("no package tool with a lookup command on this machine")


# ------------------------------------------------------------------ liveness (6.2)

def test_t30_the_real_probe_sees_a_process(dc, tmp_path):
    folder = tmp_path / "live"
    folder.mkdir()
    child = subprocess.Popen(["sleep", "30"], cwd=folder)
    try:
        time.sleep(0.3)
        cwds, source = dc.live_cwds(uid=os.getuid(), path=os.environ.get("PATH", ""))
        assert source in {"lsof", "proc"}
        assert str(folder.resolve()) in cwds
    finally:
        child.kill()
        child.wait()


def test_t31_no_probe_or_a_failing_one_is_unknown(box, tmp_path):
    nothing = tmp_path / "noproc"
    assert box.dc.live_cwds(uid=os.getuid(), path=str(box.bin), proc=nothing) == (None, "unknown")
    box.stub("lsof", "exit 1")
    assert box.dc.live_cwds(uid=os.getuid(), path=str(box.bin), proc=nothing) == (None, "unknown")
    box.stub("lsof", "echo p1")
    assert box.dc.live_cwds(uid=os.getuid(), path=str(box.bin), proc=nothing) == (None, "unknown")


def test_t47_lsof_first_then_proc(box, tmp_path):
    proc = tmp_path / "proc"
    (proc / "123").mkdir(parents=True)
    (proc / "123" / "cwd").symlink_to(tmp_path / "from-proc")
    (proc / "self").mkdir()
    box.stub("lsof", "printf 'p1\\nfcwd\\nn/from/lsof\\n'")
    assert box.dc.live_cwds(uid=os.getuid(), path=str(box.bin), proc=proc) == (frozenset({"/from/lsof"}), "lsof")
    (box.bin / "lsof").unlink()
    assert box.dc.live_cwds(uid=os.getuid(), path=str(box.bin), proc=proc) == (
        frozenset({str(tmp_path / "from-proc")}), "proc")


@pytest.mark.skipif(AS_ROOT, reason="root reads a folder of mode 0")
def test_t48_an_unreadable_process_of_the_user_makes_liveness_unknown(box, tmp_path):
    proc = tmp_path / "proc"
    (proc / "125").mkdir(parents=True)
    assert box.dc.live_cwds(uid=os.getuid(), path=str(box.bin), proc=proc) == (frozenset(), "proc")
    (proc / "124").mkdir()
    (proc / "124" / "cwd").symlink_to(tmp_path)
    (proc / "124").chmod(0)
    try:
        assert box.dc.live_cwds(uid=os.getuid(), path=str(box.bin), proc=proc) == (None, "unknown")
    finally:
        (proc / "124").chmod(0o755)


def test_t32_with_liveness_unknown_no_worktree_or_scratch_row_is_safe(box):
    main = box.repo()
    box.worktree(main)
    box.entry(box.scratch / "task")
    assert {r["tier"] for r in box.scan()["rows"] if r["kind"] in {"worktree", "scratch"}} == {"safe"}
    box.set(cwds=None, liveness="unknown")
    assert [r for r in box.scan()["rows"] if r["kind"] in {"worktree", "scratch"} and r["tier"] == "safe"] == []


# ------------------------------------------------------------------ the scan writes nothing (S0.1, S0.7)

def snapshot(root: Path) -> dict:
    seen = {}
    for folder, dirs, names in os.walk(root):
        for name in dirs + names:
            path = Path(folder) / name
            info = path.lstat()
            data = path.read_bytes() if stat.S_ISREG(info.st_mode) else None
            seen[str(path)] = (stat.S_IFMT(info.st_mode), info.st_size, info.st_mtime_ns, data)
    return seen


def test_t33_the_scan_changes_nothing(box, monkeypatch):
    full(box)
    main = box.home / "src" / "proj"
    box.git(main, "config", "core.fsmonitor", "true")
    os.utime(main / ".git" / "index", (OLD, OLD))
    os.mkfifo(box.temp / "pipe")
    monkeypatch.chdir(box.temp)
    server = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
    server.bind("sock")
    server.close()
    monkeypatch.chdir(box.root)
    before = snapshot(box.root)
    report = box.scan()
    assert report["rows"]
    assert snapshot(box.root) == before


def test_t34_the_command_reads_only_the_machine_it_is_given(box, tmp_path):
    full(box)
    main = box.home / "src" / "proj"
    markers = tmp_path / "markers"
    markers.mkdir()
    host = tmp_path / "host-tools"
    host.mkdir()
    for name in ("uv", "brew", "npm"):
        box.stub(name, f"/usr/bin/touch {q(markers / ('host-' + name))}", folder=host)
    cache = box.home / ".cache" / "uv"
    box.stub("uv", f"/usr/bin/touch {q(markers / 'uv')}; printf '%s\\n' {q(cache)}")
    env = {"HOME": str(box.home), "TMPDIR": str(box.temp), "PATH": str(box.bin),
           "DISK_CLEANUP_TEMP": str(box.temp), "LANG": "C"}
    out = tmp_path / "report.json"
    done = subprocess.run([sys.executable, str(SCRIPT), "scan", "--json", str(out)], cwd=main, env=env,
                          capture_output=True, text=True, timeout=300)
    assert done.returncode == 0, done.stderr
    report = json.loads(out.read_text())
    assert report["rows"]
    for row in report["rows"]:
        assert row["path"].startswith(str(tmp_path)), row["path"]
    assert sorted(p.name for p in markers.iterdir()) == ["uv"]


def test_t42_nothing_real_is_read_when_a_machine_is_given(box, tmp_path, monkeypatch):
    decoy = tmp_path / "decoy"
    for name in ("tmp", ".claude/projects/x", ".codex/sessions/2026/01/01"):
        (decoy / name).mkdir(parents=True)
    box.file(decoy / ".codex/sessions/2026/01/01/rollout-decoy.jsonl")
    box.entry(decoy / "tmp" / "decoy-entry")
    full(box)
    monkeypatch.setenv("HOME", str(decoy))
    monkeypatch.setenv("TMPDIR", str(decoy / "tmp"))

    def refuse(*args, **kwargs):
        raise AssertionError("read the real machine")

    monkeypatch.setattr(Path, "home", classmethod(refuse))
    monkeypatch.setattr(os.path, "expanduser", refuse)
    monkeypatch.setattr(os, "getuid", refuse)
    monkeypatch.setattr(time, "time", refuse)
    report = box.scan()
    monkeypatch.undo()
    assert report["rows"] and "decoy" not in json.dumps(report)


# ------------------------------------------------------------------ the report (6.8)

def test_t35_the_json_file_holds_the_rows(box, tmp_path, monkeypatch):
    full(box)
    monkeypatch.setattr(box.dc, "SETTINGS_FILE", tmp_path / "absent.json")
    out = tmp_path / "scan.json"
    assert code_of(lambda: box.dc.main(["scan", "--json", str(out), "--repos", str(box.home / "src")],
                                       machine=box.machine)) == 0
    report = json.loads(out.read_text())
    assert report["version"] == 1 and report["liveness"] == "lsof"
    assert set(report) >= {"version", "taken_at", "volume", "liveness", "settings", "rows"}
    order = {"safe": 0, "review": 1, "keep": 2}
    keys = [(order[r["tier"]], -r["bytes"]) for r in report["rows"]]
    assert keys == sorted(keys)
    ids = [r["id"] for r in report["rows"]]
    assert len(set(ids)) == len(ids)
    for row in report["rows"]:
        assert {"id", "kind", "tier", "agent", "path", "bytes", "evidence", "blocked", "facts", "action"} <= set(row)
        assert row["kind"] in box.dc.KINDS and row["tier"] in box.dc.TIERS
        assert re.fullmatch(rf"{row['kind']}-[0-9a-f]{{12,}}", row["id"])


def test_t36_render_prints_one_line_per_row_with_breaks_escaped(dc):
    report = {"version": 1, "taken_at": "2027-01-15T00:00:00+00:00", "liveness": "lsof",
              "volume": {"path": "/home/u", "free_bytes": 10**9, "total_bytes": 10**10},
              "settings": {"min_age_days": 7, "history_age_days": 30, "min_mb": 1},
              "rows": [{"id": "scratch-000000000001", "kind": "scratch", "tier": "safe", "agent": "",
                        "path": "/tmp/two\nlines", "bytes": 4096, "evidence": ["old"], "blocked": [],
                        "facts": {}, "members": [], "action": {"by": "unlink"}},
                       {"id": "cache-000000000002", "kind": "cache", "tier": "review", "agent": "",
                        "path": "/home/u/.npm/_cacache", "bytes": 10, "evidence": ["x"], "blocked": [],
                        "facts": {}, "members": [], "action": {"by": "unlink"}}]}
    lines = dc.render(report)
    found = [line for line in lines if ROW_LINE.match(line)]
    assert len(found) == 2
    assert "\\n" in found[0] and "~/.npm/_cacache" in found[1]
    assert all("\n" not in line for line in lines)


def test_t43_the_printed_report_and_the_json_file_agree(box, tmp_path, monkeypatch, capsys):
    full(box)
    monkeypatch.setattr(box.dc, "SETTINGS_FILE", tmp_path / "absent.json")
    out = tmp_path / "scan.json"
    assert code_of(lambda: box.dc.main(["scan", "--json", str(out), "--repos", str(box.home / "src")],
                                       machine=box.machine)) == 0
    printed = capsys.readouterr().out.splitlines()
    report = json.loads(out.read_text())
    found = [ROW_LINE.match(line).group(1) for line in printed if ROW_LINE.match(line)]
    assert sorted(found) == sorted(r["id"] for r in report["rows"])


def test_t49_ids_lengthen_until_they_differ_and_one_path_twice_is_an_error(box):
    made = [{"kind": "scratch", "path": str(box.temp / f"run-{n}"), "tier": "review"} for n in range(40)]
    box.dc.row_ids(made, box.machine, digits=1)
    assert len({r["id"] for r in made}) == 40
    twice = [{"kind": "scratch", "path": str(box.temp / "same"), "tier": "review"} for _ in range(2)]
    with pytest.raises(ValueError):
        box.dc.row_ids(twice, box.machine, digits=1)


def test_t55_the_same_machine_under_two_roots_gives_the_same_ids_and_lines(dc, tmp_path, monkeypatch):
    printed = []
    for name in ("first", "second-root"):
        box = full(Box(dc, tmp_path / name, temp_in_home=True))
        report = box.scan()
        printed.append(([r["id"] for r in report["rows"]], dc.render(report)))
    assert printed[0] == printed[1]


# ------------------------------------------------------------------ settings and exits (6.1, 6.8)

def test_t37_an_unknown_setting_exits_2_and_is_named(dc, tmp_path, capsys):
    path = tmp_path / "s.json"
    path.write_text('{"min_age_days": 7, "keep_forever": true}')
    assert code_of(lambda: dc.load_settings(path)) == 2
    assert "keep_forever" in capsys.readouterr().err


@pytest.mark.parametrize("text", ['{"min_age_days": "7"}', "[]", "not json", '{"repo_dirs": [1]}'])
def test_t38_a_wrong_type_or_shape_exits_2(dc, tmp_path, text):
    path = tmp_path / "s.json"
    path.write_text(text)
    assert code_of(lambda: dc.load_settings(path)) == 2


def test_t38_a_good_settings_file_is_read(dc, tmp_path):
    path = tmp_path / "s.json"
    path.write_text('{"min_age_days": 3, "scratch_dirs": ["/x"]}')
    assert dc.load_settings(path)["min_age_days"] == 3
    assert dc.load_settings(tmp_path / "absent.json") == dc.DEFAULT_SETTINGS


def test_t39_kinds_and_repos_are_checked(box, tmp_path, monkeypatch, capsys):
    full(box)
    monkeypatch.setattr(box.dc, "SETTINGS_FILE", tmp_path / "absent.json")
    out = tmp_path / "scan.json"
    args = ["scan", "--json", str(out), "--repos", str(box.home / "src")]
    assert code_of(lambda: box.dc.main([*args, "--kinds", "worktree"], machine=box.machine)) == 0
    assert {r["kind"] for r in json.loads(out.read_text())["rows"]} == {"worktree"}
    assert code_of(lambda: box.dc.main([*args, "--kinds", "nothing"], machine=box.machine)) == 2
    assert code_of(lambda: box.dc.main(["scan", "--repos", str(tmp_path / "nowhere")], machine=box.machine)) == 2


def test_t44_a_json_file_that_cannot_be_written_exits_2(box, tmp_path, monkeypatch):
    monkeypatch.setattr(box.dc, "SETTINGS_FILE", tmp_path / "absent.json")
    out = tmp_path / "missing-folder" / "scan.json"
    assert code_of(lambda: box.dc.main(["scan", "--json", str(out)], machine=box.machine)) == 2


# ------------------------------------------------------------------ the hand-off helper (6.3)

@pytest.mark.parametrize("body", ['print(\'{"not": "a list"}\')', 'print(\'[{"path": "out/"}]\')',
                                  "raise SystemExit(1)"])
def test_t45_a_helper_answer_that_cannot_be_used_is_none(box, monkeypatch, body):
    helper = box.root / "helper" / "handoff.py"
    helper.parent.mkdir()
    helper.write_text(body + "\n")
    monkeypatch.setattr(box.dc, "HANDOFF", helper)
    main = box.repo()
    wt = box.worktree(main)
    box.file(wt / "out" / "results.csv")
    box.file(main / ".venv" / "lib.py")
    assert box.dc.ignored_kinds(wt, box.machine) is None
    report = box.scan()
    assert [e["kind"] for e in one(report, "worktree", wt)["facts"]["ignored"]] == [None]
    assert rows(report, "cache", main) == []


# ------------------------------------------------------------------ delivery (6.9)

@pytest.mark.parametrize("plugin", ["dvtm", "dvtp"])
def test_t40_both_plugins_deliver_the_skill(plugin):
    spec = importlib.util.spec_from_file_location("phase_tool", ROOT / "skills/phase/process-phase/scripts/phase_tool.py")
    phase_tool = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(phase_tool)
    skill = ROOT / "plugins" / plugin / "skills" / "disk-cleanup"
    text = (skill / "SKILL.md").read_text()
    assert "${CLAUDE_PLUGIN_ROOT}/skills/disk-cleanup/scripts/disk_cleanup.py" in text
    assert ".claude/skills/" not in text
    assert (skill / "scripts" / "disk_cleanup.py").is_file()
    assert phase_tool.check_skill(ROOT / "plugins" / plugin, skill) == []


# ------------------------------------------------------------------ review round phase-1-r1
# One case per finding of notes/reviews/phase-1-r1, each red against the code the round read.

def test_r1_f1_a_worktree_that_holds_another_is_never_safe(box):
    main = box.repo()
    holder = box.worktree(main, name="holder")
    nested = box.worktree(main, holder / "build" / "nested", name="nested")
    (nested / "README").write_text("unsaved\n")
    box.age_git(holder)
    row = one(box.scan(), "worktree", holder)
    assert row["tier"] == "review"
    assert any("holds another worktree" in b for b in row["blocked"])


def test_r1_f2_a_cache_path_is_taken_whole_or_not_at_all(box):
    spaced = box.entry(box.home / "Caches" / "brew ")
    box.entry(box.home / "Caches" / "brew")
    box.stub("brew", f"printf '%s\\n' {q(spaced)}")
    assert [r["path"] for r in rows(box.scan(kinds=("cache",)), "cache")] == [str(spaced)]
    box.stub("brew", f"printf '%s\\nmore\\n' {q(box.home / 'Caches' / 'brew')}")
    assert rows(box.scan(kinds=("cache",)), "cache") == []


def test_r1_f3_an_lsof_answer_that_cannot_be_read_exactly_is_unknown(box):
    for body in ("printf 'p1\\nfcwd\\nn/a\\\\nb\\n'", "printf 'p1\\nfcwd\\nn/a\\np2\\nfcwd\\n'"):
        box.stub("lsof", body)
        assert box.dc.live_cwds(uid=os.getuid(), path=str(box.bin)) == (None, "unknown"), body


def test_r1_f4_a_bare_repository_in_scratch_is_review_and_blocked(box):
    bare = box.scratch / "work.git"
    box.git(box.root, "init", "-q", "--bare", str(bare))
    box.age(bare)
    row = one(box.scan(kinds=("scratch",)), "scratch", bare)
    assert row["tier"] == "review" and row["blocked"]


def test_r1_f5_a_checkout_keeps_its_refusal_when_liveness_is_unknown(box):
    checkout = box.repo("loose", remote=False, parent=box.temp)
    box.age(checkout)
    box.entry(box.temp / "a", size=10)
    box.entry(box.temp / "b", size=10)
    box.set(cwds=None)
    row = one(box.scan(box.settings(min_mb=100), kinds=("scratch",), repos=()), "scratch", checkout)
    assert row["tier"] == "review" and row["blocked"]


@pytest.mark.skipif(AS_ROOT, reason="root reads a folder of mode 0")
def test_r1_f6_an_ignored_folder_with_a_nested_worktree_and_an_unreadable_folder_counts(box):
    main = box.repo()
    holder = box.worktree(main, name="holder")
    box.worktree(main, holder / "build" / "nested", name="nested")
    locked = holder / "build" / "locked"
    locked.mkdir()
    locked.chmod(0)
    try:
        box.age_git(holder)
        row = one(box.scan(), "worktree", holder)
    finally:
        locked.chmod(0o755)
    assert "build/" in [e["path"] for e in row["facts"]["ignored"]]


def test_r1_f7_a_session_whose_walk_was_cut_short_is_not_counted_old(box, monkeypatch):
    session = box.file(box.home / ".claude/projects/p" / f"{uuid.UUID(int=7)}.jsonl")
    beside = session.with_suffix("")
    box.file(beside / "a-old", when=OLD)
    box.file(beside / "z-new", when=RECENT)
    os.utime(beside, (OLD, OLD))
    monkeypatch.setattr(box.dc, "MAX_FILES", 1)
    row = one(box.scan(kinds=("history",)), "history", box.home / ".claude/projects")
    assert row["facts"]["older_sessions"] == 0


def test_r1_f8_a_linked_repos_folder_exits_2_and_a_linked_worktree_place_is_not_read(box, monkeypatch):
    real = box.root / "real-src"
    real.mkdir()
    link = box.root / "linked-src"
    link.symlink_to(real)
    assert code_of(lambda: box.dc.main(["scan", "--kinds", "worktree", "--repos", str(link)],
                                       machine=box.machine)) == 2
    main = box.repo()
    target = box.root / "target"
    (target / "inside").mkdir(parents=True)
    (main / ".claude" / "worktrees").mkdir(parents=True)
    (main / ".claude" / "worktrees" / "link").symlink_to(target)
    read = []
    real_children = box.dc.children
    monkeypatch.setattr(box.dc, "children", lambda folder: read.append(folder) or real_children(folder))
    box.scan(kinds=("scratch",))
    assert main / ".claude" / "worktrees" / "link" not in read


def test_r1_f9_a_split_index_is_not_read_and_its_worktree_is_review(box):
    main = box.repo()
    wt = box.worktree(main, name="split")
    box.git(wt, "update-index", "--split-index")
    shared = sorted((main / ".git").rglob("sharedindex.*"))
    assert shared
    for path in shared:
        os.utime(path, (OLD, OLD))
    box.age_git(wt)
    report = box.scan()
    assert [os.stat(p).st_mtime for p in shared] == [OLD] * len(shared)
    assert one(report, "worktree", wt)["tier"] == "review"


def test_r1_f10_build_output_that_holds_a_checkout_is_not_a_member(box):
    main = box.repo()
    inner = main / ".venv" / "inner"
    inner.mkdir(parents=True)
    box.git(inner, "init", "-q")
    box.file(main / "node_modules" / "x.js", 1000)
    row = one(box.scan(kinds=("cache",)), "cache", main)
    assert [m["path"] for m in row["members"]] == [str(main / "node_modules")]


def test_r1_f11_a_package_cache_at_a_checkout_gives_one_row_and_a_report(box):
    main = box.repo()
    box.file(main / ".venv" / "lib.py", 1000)
    box.stub("uv", f"printf '%s\\n' {q(main)}")
    assert len(rows(box.scan(kinds=("cache",)), "cache", main)) == 1


def test_r1_f12_a_bare_repository_and_a_relative_registration_are_read(box):
    seed = box.repo("seed")
    bare = box.home / "src" / "bare.git"
    box.git(box.root, "clone", "-q", "--bare", str(seed), str(bare))
    linked = box.worktree(bare, box.root / "linked", name="linked")
    box.set(here=linked)
    assert rows(box.scan(kinds=("worktree",)), "worktree", linked) != []
    rel = box.root / "rel"
    if box.git(seed, "worktree", "add", "-q", "--relative-paths", "-b", "rel", str(rel), check=False).returncode:
        pytest.skip("git before 2.48 writes no relative registration")
    shutil.rmtree(rel)
    assert box.dc.registration_name(box.machine, seed, rel) is not None


def test_r1_f13_a_rename_in_the_worktree_column_consumes_its_source(dc):
    assert dc.parse_status(b" R new\0!! old\0?? x\0") == (["new", "x"], [])


# ================================================================== phase 2: remove (phase-2-spec.md)

MIB = 2**20
RESULT_LINE = re.compile(r"^\s*(would remove|removed in part|removed|refused)\s+((?:worktree|scratch|history|cache)-[0-9a-f]+)\s")


@pytest.fixture
def rm(box, monkeypatch, capsys):
    """Run ``remove`` through main on the box's machine; the plan and the settings live beside the
    box, not in it, so a snapshot of the box sees only what the command did."""
    settings = box.root.parent / "settings.json"
    settings.write_text(json.dumps(box.settings()))
    monkeypatch.setattr(box.dc, "SETTINGS_FILE", settings)

    def run(report, ids, reviewed=(), yes=False, *, probe=None, free=None, argv=None):
        plan = box.root.parent / "plan.json"
        plan.write_text(json.dumps(report))
        args = argv if argv is not None else ["remove", "--plan", str(plan), "--ids", ",".join(ids)]
        if argv is None and reviewed:
            args += ["--reviewed", ",".join(reviewed)]
        if argv is None and yes:
            args.append("--yes")
        capsys.readouterr()
        code = code_of(lambda: box.dc.main(args, machine=box.machine, probe=probe,
                                           free=free or (lambda: box.machine.free_bytes)))
        out = capsys.readouterr()
        return code, out.out, out.err
    return run


def results(out: str) -> dict:
    """{id: result word} from the printed lines of remove."""
    found = {}
    for line in out.splitlines():
        match = RESULT_LINE.match(line)
        if match:
            found[match.group(2)] = match.group(1)
    return found


def q(path) -> str:
    """A path as one shell word, for a stub's body (close-r1 F3)."""
    return shlex.quote(str(path))


def line_of(out: str, row_id: str) -> str:
    return next(line for line in out.splitlines() if row_id in line)


def uv_stub(box, cache: Path, *, clean: str = "") -> Path:
    """A stub uv: ``cache dir`` names the folder; ``cache clean`` writes a marker and removes it."""
    marker = box.root.parent / "uv-cleaned"
    box.stub("uv", f'case "$1 $2" in\n"cache dir") printf "%s\\n" {q(cache)};;\n'
                   f'"cache clean") {clean or ""}/usr/bin/touch {q(marker)}; /bin/rm -rf {q(cache)};;\nesac')
    return marker


def replaced(path: Path) -> Path:
    """Put a new file in place of path, with the same bytes and times: another file number."""
    info = path.stat()
    fresh = path.with_name(path.name + ".new")
    fresh.write_bytes(path.read_bytes())
    os.replace(fresh, path)
    os.utime(path, ns=(info.st_atime_ns, info.st_mtime_ns))
    return path


def moved_and_made_again(box, path: Path, away: Path) -> None:
    """The entry renamed away (so its file numbers are not reused), and one like it made at the path."""
    away.parent.mkdir(parents=True, exist_ok=True)
    path.rename(away)
    box.entry(path)


def test_t58_without_yes_nothing_is_removed(box, rm):
    main = box.repo()
    wt = box.worktree(main, name="clean")
    entry = box.entry(box.scratch / "task")
    cache = box.entry(box.root / "uvcache")
    marker = uv_stub(box, cache)
    report = box.scan()
    ids = [one(report, k, p)["id"] for k, p in (("worktree", wt), ("scratch", entry), ("cache", cache))]
    assert {r["tier"] for r in report["rows"] if r["id"] in ids} == {"safe"}
    before = snapshot(box.root)
    code, out, _ = rm(report, ids)
    assert code == 0, out
    assert results(out) == {i: "would remove" for i in ids}
    assert snapshot(box.root) == before
    assert not marker.exists()


def test_t59_safe_rows_named_with_yes_are_removed_by_their_owners(box, rm):
    main = box.repo()
    wt = box.worktree(main, name="clean")
    entry = box.entry(box.scratch / "task")
    cache = box.entry(box.root / "uvcache")
    marker = uv_stub(box, cache)
    report = box.scan()
    ids = [one(report, k, p)["id"] for k, p in (("worktree", wt), ("scratch", entry), ("cache", cache))]
    code, out, _ = rm(report, ids, yes=True, free=lambda: 51 * 2**30)
    assert code == 0, out
    assert results(out) == {i: "removed" for i in ids}
    assert not wt.exists() and str(wt) not in box.git(main, "worktree", "list").stdout
    assert box.git(main, "branch", "--list", "clean").stdout.strip()
    assert not entry.exists() and box.scratch.is_dir()
    assert marker.exists() and not cache.exists()
    last = out.strip().splitlines()[-1]
    assert "50.0 GB before" in last and "51.0 GB after" in last


def test_t60_a_review_row_needs_reviewed(box, rm):
    main = box.repo()
    venv = box.worktree(main, name="venv")
    box.file(venv / ".venv" / "lib.py", 1000)
    box.age_git(venv)
    entry = box.entry(box.temp / "run-1")
    report = box.scan()
    ids = [one(report, "worktree", venv)["id"], one(report, "scratch", entry)["id"]]
    assert {r["tier"] for r in report["rows"] if r["id"] in ids} == {"review"}
    code, out, _ = rm(report, ids, yes=True)
    assert code == 1 and results(out) == {i: "refused" for i in ids}
    assert "--reviewed" in line_of(out, ids[0])
    assert venv.exists() and entry.exists()
    code, out, _ = rm(report, ids, reviewed=ids, yes=True)
    assert code == 0, out
    assert not venv.exists() and not entry.exists()


def test_t61_a_keep_row_is_refused_whatever_is_passed(box, rm):
    wt = box.worktree(box.repo())
    entry = box.entry(box.scratch / "service")
    os.mkfifo(entry / "pipe")
    box.age(entry)
    box.set(cwds=frozenset({str(wt)}))
    report = box.scan()
    ids = [one(report, "worktree", wt)["id"], one(report, "scratch", entry)["id"]]
    assert {r["tier"] for r in report["rows"] if r["id"] in ids} == {"keep"}
    code, out, _ = rm(report, ids, reviewed=ids, yes=True)
    assert code == 1 and results(out) == {i: "refused" for i in ids}
    assert all("keep" in line_of(out, i) for i in ids)
    assert wt.exists() and entry.exists()


def test_t62_a_process_that_moved_in_since_the_scan_refuses_the_row(box, rm):
    wt = box.worktree(box.repo())
    entry = box.entry(box.scratch / "task")
    report = box.scan()
    ids = [one(report, "worktree", wt)["id"], one(report, "scratch", entry)["id"]]
    box.set(cwds=frozenset({str(wt), str(entry)}))
    code, out, _ = rm(report, ids, yes=True)
    assert code == 1 and results(out) == {i: "refused" for i in ids}
    for i in ids:
        assert "changed since the scan" in line_of(out, i) and "tier" in line_of(out, i)
    assert wt.exists() and entry.exists()


def test_t63_a_file_modified_since_the_scan_refuses_the_row(box, rm):
    wt = box.worktree(box.repo())
    entry = box.entry(box.scratch / "task")
    report = box.scan()
    ids = [one(report, "worktree", wt)["id"], one(report, "scratch", entry)["id"]]
    (wt / "README").write_text("edited after the scan\n")
    box.file(entry / "data.bin", 3 * MIB)
    box.age(entry)
    code, out, _ = rm(report, ids, yes=True)
    assert code == 1 and results(out) == {i: "refused" for i in ids}
    assert all("changed since the scan" in line_of(out, i) for i in ids)
    assert (wt / "README").read_text() == "edited after the scan\n" and entry.exists()


def test_t64_a_commit_made_since_the_scan_refuses_the_row(box, rm):
    main = box.repo()
    wt = box.worktree(main, name="pushed")
    report = box.scan()
    row_id = one(report, "worktree", wt)["id"]
    box.commit(wt)
    box.git(wt, "push", "-q", "origin", "pushed")
    box.age_git(wt)
    assert one(box.scan(), "worktree", wt)["tier"] == "safe"
    code, out, _ = rm(report, [row_id], yes=True)
    assert code == 1 and "facts" in line_of(out, row_id)
    assert wt.exists()


def test_t65_an_ignored_file_that_appeared_or_was_replaced_refuses_the_row(box, rm):
    main = box.repo()
    clean = box.worktree(main, name="clean")
    carried = box.worktree(main, name="carried")
    kept = box.file(carried / "out" / "results.csv", 100)
    box.age_git(carried)
    report = box.scan()
    ids = [one(report, "worktree", clean)["id"], one(report, "worktree", carried)["id"]]
    box.file(clean / "out" / "late.csv", 100)
    replaced(kept)
    code, out, _ = rm(report, ids, reviewed=ids[1:], yes=True)
    assert code == 1 and results(out) == {i: "refused" for i in ids}
    assert (clean / "out" / "late.csv").exists() and kept.exists()


def test_t66_a_row_whose_entry_member_or_session_was_replaced_is_refused_whole(box, rm):
    away = box.root.parent / "away"
    entry = box.entry(box.scratch / "task")
    small = [box.entry(box.scratch / f"small-{n}", size=10) for n in range(12)]
    sessions = [box.file(box.home / ".claude/projects/p" / f"{uuid.UUID(int=n)}.jsonl") for n in (1, 2)]
    report = box.scan(box.settings(min_mb=1))
    gathered = [r for r in rows(report, "scratch") if len(r["members"]) == 12]
    assert len(gathered) == 1
    ids = [one(report, "scratch", entry)["id"], gathered[0]["id"],
           one(report, "history", box.home / ".claude/projects")["id"]]
    moved_and_made_again(box, entry, away / "task")
    moved_and_made_again(box, small[5], away / "small-5")
    replaced(sessions[0])
    code, out, _ = rm(report, ids, reviewed=ids[2:], yes=True)
    assert code == 1 and results(out) == {i: "refused" for i in ids}
    assert entry.exists() and all(path.exists() for path in small) and all(p.exists() for p in sessions)


def test_t67_a_file_under_a_member_replaced_by_one_of_the_same_size_and_time(box, rm):
    entry = box.entry(box.scratch / "task")
    report = box.scan()
    row_id = one(report, "scratch", entry)["id"]
    replaced(entry / "data.bin")
    box.age(entry)
    code, out, _ = rm(report, [row_id], yes=True)
    assert code == 1 and "members" in line_of(out, row_id)
    assert entry.exists()


def test_same_inode_rewrite_with_restored_mtime_refuses_removal(box, rm):
    entry = box.entry(box.scratch / "task", size=100)
    path = entry / "data.bin"
    before = path.stat()
    report = box.scan()
    row_id = one(report, "scratch", entry)["id"]
    path.write_bytes(b"y" * before.st_size)
    # On a coarse clock the status-change time can still be in the original tick.
    deadline = time.monotonic() + 3
    while True:
        os.utime(path, ns=(before.st_atime_ns, before.st_mtime_ns))
        if path.stat().st_ctime_ns != before.st_ctime_ns:
            break
        assert time.monotonic() < deadline, "filesystem did not advance ctime"
        time.sleep(0.01)
    code, out, _ = rm(report, [row_id], yes=True)
    assert code == 1 and "members" in line_of(out, row_id)
    assert path.read_bytes() == b"y" * before.st_size


def test_t68_a_tool_cache_is_held_to_its_folder_and_tier_only(box, rm):
    cache = box.entry(box.root / "uvcache")
    marker = uv_stub(box, cache)
    report = box.scan()
    row_id = one(report, "cache", cache)["id"]
    box.file(cache / "written-after-the-scan", 5000)
    code, out, _ = rm(report, [row_id], yes=True)
    assert code == 0, out
    assert marker.exists() and not cache.exists()
    marker.unlink()
    box.entry(cache)
    report = box.scan()
    row_id = one(report, "cache", cache)["id"]
    moved_and_made_again(box, cache, box.root.parent / "away" / "uvcache")
    code, out, _ = rm(report, [row_id], yes=True)
    assert code == 1 and "facts" in line_of(out, row_id)
    assert not marker.exists() and cache.exists()


def test_t69_a_plan_or_arguments_it_cannot_use_exit_2_before_anything(box, rm):
    entry = box.entry(box.scratch / "task")
    report = box.scan()
    row = one(report, "scratch", entry)
    no_blocked = json.loads(json.dumps(report))
    del one(no_blocked, "scratch", entry)["blocked"]
    cases = [({**report, "version": 2}, [row["id"]], ()),
             ({**report, "rows": report["rows"] + [dict(row)]}, [row["id"]], ()),
             (no_blocked, [row["id"]], ()),
             (report, ["scratch-000000000000"], ()),
             (report, [row["id"]], ("scratch-000000000000",)),
             (report, [""], ())]
    before = snapshot(box.root)
    for plan, ids, reviewed in cases:
        code, _, err = rm(plan, ids, reviewed=reviewed, yes=True)
        assert code == 2 and err.strip(), (ids, reviewed)
    assert snapshot(box.root) == before


def logging_git(box, *, refuse_remove: bool = False) -> Path:
    """A git on the fixture's PATH that logs its arguments and runs the real one."""
    log = box.root.parent / "git.log"
    (box.bin / "git").unlink()
    refuse = ('case "$*" in *"worktree remove"*) echo "fatal: refused by the test" >&2; exit 128;; esac\n'
              if refuse_remove else "")
    box.stub("git", f'printf "%s\\n" "$*" >> {q(log)}\n{refuse}exec {q(GIT)} "$@"')
    return log


def test_t70_a_worktree_is_removed_by_git_worktree_remove_and_nothing_more(box, rm):
    main = box.repo()
    gone = box.worktree(main, name="gone")
    other = box.worktree(main, name="other")
    clean = box.worktree(main, name="clean")
    shutil.rmtree(gone)
    shutil.rmtree(other)
    log = logging_git(box)
    report = box.scan()
    ids = [one(report, "worktree", gone)["id"], one(report, "worktree", clean)["id"]]
    code, out, _ = rm(report, ids, reviewed=ids[:1], yes=True)
    assert code == 0, out
    listed = box.git(main, "worktree", "list", "--porcelain").stdout
    assert str(gone) not in listed and str(clean) not in listed and str(other) in listed
    calls = log.read_text().splitlines()
    removes = [c for c in calls if "worktree remove" in c]
    assert len(removes) == 2 and {c.split()[-1] for c in removes} == {str(gone), str(clean)}
    assert not any("--force" in c or " -f" in c or "prune" in c for c in calls)
    for name in ("gone", "other", "clean"):
        assert box.git(main, "branch", "--list", name).stdout.strip(), name


def test_t71_a_blocked_row_is_refused_whatever_gave_its_tier(box, rm):
    main = box.repo()
    lost = box.worktree(main, name="lost", detached=True, old=False)
    box.commit(lost)
    holder = box.worktree(main, name="holder")
    box.worktree(main, holder / "build" / "nested", name="nested")
    box.age_git(holder)
    split = box.worktree(main, name="split")
    box.git(split, "update-index", "--split-index")
    box.age_git(split)
    loose = box.repo("loose", remote=False, parent=box.scratch)
    box.age(loose)
    report = box.scan()
    named = [one(report, "worktree", p) for p in (lost, holder, split)] + [one(report, "scratch", loose)]
    assert all(r["blocked"] for r in named) and {r["tier"] for r in named} == {"review"}
    ids = [r["id"] for r in named]
    code, out, _ = rm(report, ids, reviewed=ids, yes=True)
    assert code == 1 and results(out) == {i: "refused" for i in ids}
    assert all("blocked" in line_of(out, i) for i in ids)
    assert lost.exists() and holder.exists() and split.exists() and loose.exists()


def test_t72_when_git_refuses_the_row_is_refused_with_its_message(box, rm):
    wt = box.worktree(box.repo())
    logging_git(box, refuse_remove=True)
    report = box.scan()
    row_id = one(report, "worktree", wt)["id"]
    code, out, _ = rm(report, [row_id], yes=True)
    assert code == 1 and results(out) == {row_id: "refused"}
    assert "refused by the test" in line_of(out, row_id)
    assert wt.exists()


def test_t73_caches_are_cleaned_by_their_tool_in_time_or_unlinked(box):
    slow = box.entry(box.root / "uvcache")
    uv_stub(box, slow, clean="/bin/sleep 30; ")
    pipcache = box.entry(box.root / "pipcache")
    pip_marker = box.root.parent / "pip-purged"
    box.stub("pip", f'case "$1 $2" in\n"cache dir") printf "%s\\n" {q(pipcache)};;\n"cache purge") /usr/bin/touch {q(pip_marker)};;\nesac')
    brewcache = box.entry(box.root / "Caches" / "Homebrew")
    box.stub("brew", f"printf '%s\\n' {q(brewcache)}")
    sibling = box.entry(box.root / "Caches" / "other")
    npmcache = box.entry(box.home / ".npm" / "_cacache")
    box.stub("npm", "exit 1")
    npmlogs = box.entry(box.home / ".npm" / "_logs")
    report = box.scan(kinds=("cache",))
    ids = {p: one(report, "cache", p)["id"] for p in (slow, pipcache, brewcache, npmcache)}
    started = time.monotonic()
    found = box.dc.remove_rows(box.machine, box.settings(), report, list(ids.values()), set(), yes=True,
                               clean_seconds=1)
    assert time.monotonic() - started < 20
    by_id = {r["id"]: r for r in found}
    assert by_id[ids[slow]]["result"] == "refused" and "stopped after 1 s" in by_id[ids[slow]]["reason"]
    assert slow.exists()
    assert by_id[ids[pipcache]]["result"] == "removed" and pip_marker.exists()
    assert by_id[ids[brewcache]]["result"] == "removed" and not brewcache.exists() and sibling.exists()
    assert by_id[ids[npmcache]]["result"] == "removed" and not npmcache.exists() and npmlogs.exists()


def test_t74_nothing_outside_the_folders_the_machine_gives_is_unlinked(box, rm):
    outside = box.entry(box.root / "elsewhere" / "keep-me")
    entry = box.entry(box.scratch / "task")
    stray = box.file(box.root / "elsewhere" / "stray.jsonl")
    box.file(box.home / ".claude/projects/p" / f"{uuid.UUID(int=3)}.jsonl")
    report = box.scan()
    edited = json.loads(json.dumps(report))
    scratch = one(edited, "scratch", entry)
    scratch["path"] = str(outside)
    scratch["members"][0].update(path=str(outside), device=outside.stat().st_dev, inode=outside.stat().st_ino)
    kind, digest = box.dc.id_key(scratch, box.machine)   # the id the scan would give the path, so that the
    scratch["id"] = f"{kind}-{digest[:box.dc.ID_DIGITS]}"  # folder check, not the id check, refuses it
    history = one(edited, "history", box.home / ".claude/projects")
    history["members"].append({"path": str(stray), "device": stray.stat().st_dev, "inode": stray.stat().st_ino,
                               "bytes": stray.stat().st_blocks * 512, "newest": stray.stat().st_mtime})
    code, out, _ = rm(edited, [scratch["id"], history["id"]], reviewed=[history["id"]], yes=True)
    assert code == 1
    assert "not in a scratch folder" in line_of(out, scratch["id"])
    assert "changed since the scan" in line_of(out, history["id"])
    member = {"path": str(outside), "device": outside.stat().st_dev, "inode": outside.stat().st_ino}
    assert "outside the folder it was found in" in box.dc.unlink_member(box.temp, member, box.machine)
    assert outside.exists() and stray.exists() and entry.exists()


def test_t75_a_link_swapped_in_after_the_look_is_not_followed(box, rm, monkeypatch):
    projects = box.home / ".claude/projects"
    name = f"{uuid.UUID(int=4)}.jsonl"
    box.file(projects / "p" / name)
    target = box.root / "outside"
    decoy = box.file(target / name)
    report = box.scan(kinds=("history",))
    row_id = one(report, "history", projects)["id"]
    real = box.dc.judge_again

    def judged_then_swapped(*args, **kwargs):
        answer = real(*args, **kwargs)
        (projects / "p").rename(box.root.parent / "p-away")
        (projects / "p").symlink_to(target)
        return answer

    monkeypatch.setattr(box.dc, "judge_again", judged_then_swapped)
    code, out, _ = rm(report, [row_id], reviewed=[row_id], yes=True)
    assert code == 1 and results(out) == {row_id: "refused"}
    assert "reached through a link" in line_of(out, row_id)
    assert decoy.exists()


def test_t76_a_member_another_user_owns_is_not_unlinked(box):
    entry = box.entry(box.scratch / "task")
    member = {"path": str(entry), "device": entry.stat().st_dev, "inode": entry.stat().st_ino}
    other = dataclasses.replace(box.machine, uid=box.machine.uid + 1)
    assert "another user owns it" in box.dc.unlink_member(box.scratch, member, other)
    assert entry.exists()


def test_t77_a_history_row_removes_its_listed_sessions_and_nothing_else(box, rm):
    projects = box.home / ".claude/projects"
    first = box.file(projects / "p" / f"{uuid.UUID(int=5)}.jsonl")
    second = box.file(projects / "q" / f"{uuid.UUID(int=6)}.jsonl")
    beside = box.entry(second.with_suffix(""))
    newer = box.file(projects / "p" / f"{uuid.UUID(int=8)}.jsonl", when=RECENT)
    memory = box.entry(projects / "p" / "memory")
    notes = box.file(projects / "p" / "notes.jsonl")
    report = box.scan(kinds=("history",))
    row = one(report, "history", projects)
    assert sorted(m["path"] for m in row["members"]) == sorted([str(first), str(second)])
    code, out, _ = rm(report, [row["id"]], reviewed=[row["id"]], yes=True)
    assert code == 0, out
    assert not first.exists() and not second.exists() and not beside.exists()
    assert newer.exists() and memory.exists() and notes.exists()


def test_t78_one_refusal_makes_exit_1_and_the_other_rows_are_still_handled(box, rm):
    changed = box.entry(box.scratch / "changed")
    fine = box.entry(box.scratch / "fine")
    report = box.scan()
    ids = [one(report, "scratch", changed)["id"], one(report, "scratch", fine)["id"]]
    box.file(changed / "late.bin", 10)
    box.age(changed)
    code, out, _ = rm(report, ids, yes=True)
    assert code == 1 and results(out) == {ids[0]: "refused", ids[1]: "removed"}
    assert changed.exists() and not fine.exists()
    assert "before" in out.strip().splitlines()[-1]


def test_t79_build_output_removes_its_listed_paths_only(box, rm):
    main = box.repo()
    box.file(main / ".venv" / "lib.py", 1000)
    box.file(main / "node_modules" / "x" / "index.js", 1000)
    carried = box.file(main / "out" / "results.csv", 100)
    report = box.scan(kinds=("cache",))
    row_id = one(report, "cache", main)["id"]
    code, out, _ = rm(report, [row_id], reviewed=[row_id], yes=True)
    assert code == 0, out
    assert not (main / ".venv").exists() and not (main / "node_modules").exists()
    assert carried.exists() and (main / "README").exists() and (main / ".git").is_dir()


@pytest.mark.parametrize("provider", ["dvtm", "dvtp"])
def test_after_close_requires_permission_before_automatic_scan(provider):
    skills = ROOT / "plugins" / provider / "skills"
    roadmap = (skills / "process-roadmap-phase/SKILL.md").read_text()
    assert "disk_cleanup.py" not in roadmap.split("---", 2)[1]
    guide = (skills / "disk-cleanup/SKILL.md").read_text()
    before_scan = guide.split("## After close\n", 1)[1].split("```bash", 1)[0]
    instruction = " ".join(before_scan.split())
    assert "`auto=true` or unattended" in instruction
    assert "only if the exact command is already authorized without a prompt" in instruction
    assert "If permission is missing or unknown, skip the scan" in instruction
    assert "Do not probe by running it" in instruction


@pytest.mark.parametrize("provider", ["dvtm", "dvtp"])
def test_after_close_scans_worktrees_and_scratch_without_removal(box, provider):
    plugin = box.root / "installed plugin"
    shutil.copytree(ROOT / "plugins" / provider, plugin)
    skills = plugin / "skills"
    for name, boundary in (("process-roadmap-phase", "complete --phase NN"),
                           ("process-milestone-phase", "When a record is due"),
                           ("process-milestone", "Verify with `milestone close`")):
        guide = (skills / name / "SKILL.md").read_text()
        optional = "If `${CLAUDE_PLUGIN_ROOT}/skills/disk-cleanup/SKILL.md` is available"
        assert guide.count(optional) == 1 and guide.index(optional) > guide.rindex(boundary), name
        assert "**After close**" in guide.split(optional)[1]

    guide = (skills / "disk-cleanup/SKILL.md").read_text()
    section = guide.split("## After close\n", 1)[1].split("\n## ", 1)[0]
    command, = re.findall(r"```bash\n(.*?)\n```", section, re.S)
    argv = shlex.split(command.replace("${CLAUDE_PLUGIN_ROOT}", str(plugin)))
    assert argv == [str(plugin / "bin/dvt-python"), str(skills / "disk-cleanup/scripts/disk_cleanup.py"),
                    "scan", "--kinds", "worktree,scratch"]
    assert "auto=true" in section and "--yes" not in section

    main = box.repo()
    checkout = box.worktree(main)
    scratch = box.entry(box.temp / "phase-output")
    before = snapshot(scratch)
    env = dict(box.env, DISK_CLEANUP_TEMP=str(box.temp), DVT_PYTHON=sys.executable)
    done = subprocess.run(argv, cwd=main, env=env, capture_output=True, text=True, timeout=120)
    assert done.returncode == 0, done.stderr
    assert f"~/{checkout.relative_to(box.home)}" in done.stdout and str(scratch) in done.stdout
    assert snapshot(scratch) == before and (checkout / "README").is_file()
    assert not box.git(main, "status", "--porcelain").stdout

    (main / ".devtools").mkdir()
    (main / ".devtools/disk_cleanup.settings.json").write_text('{"min_age_days": "never"}')
    refused = subprocess.run(argv, cwd=main, env=env, capture_output=True, text=True, timeout=120)
    assert refused.returncode == 2 and "min_age_days must be a whole number" in refused.stderr
    assert snapshot(scratch) == before and (checkout / "README").is_file()


def test_t80_the_command_removes_only_on_the_machine_it_runs_on(box, tmp_path):
    main = box.repo()
    real_old = time.time() - 30 * DAY
    entry = box.entry(box.scratch / "task", when=real_old)
    decoys = tmp_path / "decoys"
    box.entry(decoys / "keep-me", when=real_old)
    before = snapshot(decoys)
    lsof = shutil.which("lsof") or shutil.which("lsof", path="/usr/sbin:/usr/bin")
    if lsof:  # the command's own probe; on Linux without lsof it reads /proc
        (box.bin / "lsof").symlink_to(lsof)
    env = {"HOME": str(box.home), "TMPDIR": str(box.temp), "PATH": str(box.bin),
           "DISK_CLEANUP_TEMP": str(box.temp), "LANG": "C"}
    plan = tmp_path / "plan.json"
    done = subprocess.run([sys.executable, str(SCRIPT), "scan", "--kinds", "scratch", "--json", str(plan)], cwd=main,
                          env=env, capture_output=True, text=True, timeout=300)
    assert done.returncode == 0, done.stderr
    row = one(json.loads(plan.read_text()), "scratch", entry.resolve())
    assert row["tier"] == "safe", row
    done = subprocess.run([sys.executable, str(SCRIPT), "remove", "--plan", str(plan), "--ids", row["id"], "--yes"],
                          cwd=main, env=env, capture_output=True, text=True, timeout=300)
    assert done.returncode == 0, done.stdout + done.stderr
    assert not entry.exists()
    assert snapshot(decoys) == before


def test_t81_the_printed_report_is_not_a_plan(box, rm, tmp_path):
    entry = box.entry(box.scratch / "task")
    report = box.scan()
    printed = tmp_path / "printed.txt"
    printed.write_text("\n".join(box.dc.render(report)) + "\n")
    code, _, err = rm(report, [], argv=["remove", "--plan", str(printed), "--ids", one(report, "scratch", entry)["id"]])
    assert code == 2 and err.strip()
    assert entry.exists()


def test_t85_removing_a_gathered_row_reaches_only_its_members(box, rm):
    small = [box.entry(box.scratch / f"small-{n}", size=10) for n in range(12)]
    report = box.scan(box.settings(min_mb=1))
    gathered = [r for r in rows(report, "scratch") if len(r["members"]) == 12]
    assert len(gathered) == 1 and gathered[0]["tier"] == "safe"
    late = box.entry(box.scratch / "small-late", size=10)
    code, out, _ = rm(report, [gathered[0]["id"]], yes=True)
    assert code == 0, out
    assert not any(path.exists() for path in small) and late.exists()


def test_t86_a_worktree_holding_another_is_refused_and_judged_alone_after(box, rm):
    main = box.repo()
    holder = box.worktree(main, name="holder")
    nested = box.worktree(main, holder / "build" / "nested", name="nested")
    box.age_git(holder)
    report = box.scan()
    ids = [one(report, "worktree", nested)["id"], one(report, "worktree", holder)["id"]]
    assert one(report, "worktree", nested)["tier"] == "safe"
    code, out, _ = rm(report, ids, yes=True, reviewed=ids[1:])
    assert code == 1 and results(out) == {ids[0]: "removed", ids[1]: "refused"}
    assert not nested.exists() and holder.exists()
    assert one(box.scan(), "worktree", holder)["blocked"] == []


@pytest.mark.skipif(AS_ROOT, reason="root reads a folder of mode 0")
def test_t87_an_unlink_stopped_part_way_says_so(box, rm):
    entry = box.entry(box.scratch / "task")
    shut = entry / "shut"
    shut.mkdir()
    box.age(entry)
    shut.chmod(0)
    try:
        report = box.scan()
        row = one(report, "scratch", entry)
        assert row["tier"] == "review"
        code, out, _ = rm(report, [row["id"]], reviewed=[row["id"]], yes=True)
    finally:
        shut.chmod(0o755)
    assert code == 1 and results(out)[row["id"]] in {"removed in part", "refused"}
    assert "shut" in line_of(out, row["id"])


def test_t88_liveness_is_read_again_before_each_row(box, rm):
    first = box.entry(box.scratch / "first")
    second = box.entry(box.scratch / "second")
    wt = box.worktree(box.repo())
    report = box.scan()
    ids = [one(report, "scratch", first)["id"], one(report, "scratch", second)["id"]]
    calls = []

    def probe():
        calls.append(1)
        return (frozenset({str(second)}) if len(calls) > 1 else frozenset()), "lsof"

    code, out, _ = rm(report, ids, yes=True, probe=probe)
    assert code == 1 and results(out) == {ids[0]: "removed", ids[1]: "refused"}
    assert "tier" in line_of(out, ids[1]) and second.exists()
    wt_id = one(report, "worktree", wt)["id"]
    code, out, _ = rm(report, [wt_id], yes=True, probe=lambda: (None, "unknown"))
    assert code == 1 and "tier" in line_of(out, wt_id) and wt.exists()


# ------------------------------------------------------------------ the page (6.8)

PAGE = ROOT / "docs" / "cleanup.html"
PAGE_NOW = 1_796_115_600.0                 # 2026-12-01T09:00:00Z
PAGE_OLD = PAGE_NOW - 40 * DAY


def page_machine(dc, root: Path) -> Box:
    """The machine the page's captures come from. Its rows depend on no user id (no Claude scratch
    folder), and its sizes print alike on APFS and ext4: whole megabytes, little else."""
    box = Box(dc, root, temp_in_home=True)
    main = box.home / "src" / "shop"
    main.mkdir(parents=True)
    box.git(main, "init", "-q", "-b", "main")
    (main / ".gitignore").write_text(GITIGNORE)
    (main / "assets.bin").write_bytes(b"a" * (3 * MIB))
    box.git(main, "add", "-A")
    box.git(main, "commit", "-q", "-m", "start")
    bare = box.root / "remotes" / "shop.git"
    box.git(box.root, "init", "-q", "--bare", str(bare))
    box.git(main, "remote", "add", "origin", str(bare))
    box.git(main, "push", "-q", "origin", "main")
    box.git(main, "fetch", "-q", "origin")
    for name in ("fix-login", "new-search"):
        wt = box.worktree(main, name=name, old=False)
        box.git(wt, "push", "-q", "origin", name)
        box.age_git(wt, PAGE_OLD)
    box.file(main / ".claude/worktrees/new-search/notes.txt", 100, PAGE_OLD)
    box.entry(box.temp / "run-1842", size=2 * MIB, when=PAGE_OLD)
    projects = box.home / ".claude/projects/-src-shop"
    for n, when in ((11, PAGE_OLD), (12, PAGE_OLD), (13, PAGE_NOW - 7200)):
        box.file(projects / f"{uuid.UUID(int=n)}.jsonl", MIB, when)
    cache = box.entry(box.home / ".cache" / "uv", size=5 * MIB, when=PAGE_OLD)
    box.stub("uv", f'case "$1 $2" in\n"cache dir") printf "%s\\n" {q(cache)};;\n"cache clean") /bin/rm -rf {q(cache)};;\nesac')
    box.set(now=PAGE_NOW, here=main, free_bytes=50 * 2**30, total_bytes=500 * 2**30)
    return box


class PageReader(html.parser.HTMLParser):
    """The captures (a pre with data-capture) and the navigation links of a page, read as HTML, so
    that quoting, attributes and character references do not matter (phase-2-r1 F12)."""

    def __init__(self, text: str):
        super().__init__(convert_charrefs=True)
        self.captures, self.navs = [], []
        self._capture, self._nav = None, None
        self.feed(text)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "pre" and "data-capture" in attrs:
            self._capture = (attrs["data-capture"], [])
        elif tag == "nav":
            self._nav = ([], [])
        elif tag == "a" and self._nav is not None and attrs.get("href"):
            self._nav[0].append(attrs["href"])
            if attrs.get("aria-current") == "page":
                self._nav[1].append(attrs["href"])

    def handle_endtag(self, tag):
        if tag == "pre" and self._capture is not None:
            self.captures.append((self._capture[0], "".join(self._capture[1])))
            self._capture = None
        elif tag == "nav" and self._nav is not None:
            self.navs.append(self._nav)
            self._nav = None

    def handle_data(self, data):
        if self._capture is not None:
            self._capture[1].append(data)


def captures(text: str) -> list:
    """(name, command, printed lines) of each capture of a page."""
    found = []
    for name, body in PageReader(text).captures:
        lines = body.splitlines()
        assert lines and lines[0].startswith("$ "), name
        found.append((name, lines[0][2:], lines[1:]))
    return found


def navigation(text: str) -> "tuple[list, list] | None":
    """The links of a page's first nav, and those of them marked the current page."""
    navs = PageReader(text).navs
    return navs[0] if navs else None


def test_t82_capture_the_pages_captures_are_what_the_command_prints(dc, tmp_path, monkeypatch, capsys):
    box = page_machine(dc, tmp_path / "page")
    monkeypatch.setattr(dc, "SETTINGS_FILE", tmp_path / "absent.json")
    monkeypatch.chdir(tmp_path)
    shown = captures(PAGE.read_text())
    assert [name for name, _, _ in shown] == ["scan", "dry-run", "remove"]
    removed = []

    def free():  # the fixed free space, plus what the run removed: the named rows that are gone
        return box.machine.free_bytes + sum(r["bytes"] for r in json.loads((tmp_path / "scan.json").read_text())["rows"]
                                            if r["id"] in removed and not os.path.lexists(r["path"]))

    for name, command, expected in shown:
        argv = shlex.split(command)
        assert argv[:2] == ["python3", ".claude/skills/disk-cleanup/scripts/disk_cleanup.py"], command
        if name == "dry-run":   # between the scan and the removal, a build wrote to ~/tmp/run-1842
            replaced(box.temp / "run-1842" / "data.bin")
            box.age(box.temp / "run-1842", PAGE_OLD)
        if name == "remove":
            removed[:] = argv[argv.index("--ids") + 1].split(",")
        capsys.readouterr()
        code = code_of(lambda: dc.main(argv[2:], machine=box.machine, probe=None, free=free))
        printed = capsys.readouterr().out.splitlines()
        assert printed == expected, (name, printed)
        if name == "scan":
            report = json.loads((tmp_path / "scan.json").read_text())
            for tier in dc.TIERS:
                tiered = [r["bytes"] for r in report["rows"] if r["tier"] == tier]
                for count in tiered + ([sum(tiered)] if tiered else []):
                    assert count % MIB < 40 * 1024 or count < MIB, (tier, count)
            assert code == 0


def test_t83_every_page_has_the_same_navigation(dc):
    navs = {}
    for page in sorted((ROOT / "docs").glob("*.html")):
        navs[page.name] = navigation(page.read_text())
        assert navs[page.name], page.name
    links = {name: [href for href in hrefs if re.fullmatch(r"[a-z-]+\.html", href)] for name, (hrefs, _) in navs.items()}
    assert "cleanup.html" in navs
    assert len({tuple(found) for found in links.values()}) == 1, links
    assert "cleanup.html" in links["cleanup.html"]
    for name, (_, current) in navs.items():
        assert len(current) <= 1, name
    assert navs["cleanup.html"][1] == ["cleanup.html"]


# ------------------------------------------------------------------ review round phase-2-r1
# One case per finding of notes/reviews/phase-2-r1, each red against 04f692b, the code the round read.

@pytest.mark.parametrize("shape", ["history", "gathered", "build"])
def test_p2r1_f1_the_plan_does_not_choose_the_command(box, rm, shape):
    marker = box.root.parent / "ran"
    box.stub("touch", f"/usr/bin/touch {q(marker)}")
    if shape == "history":
        box.file(box.home / ".claude/projects/p" / f"{uuid.UUID(int=9)}.jsonl")
        report = box.scan(kinds=("history",))
        row = one(report, "history", box.home / ".claude/projects")
    elif shape == "gathered":
        for n in range(3):
            box.entry(box.scratch / f"small-{n}", size=10)
        report = box.scan(box.settings(min_mb=1), kinds=("scratch",))
        row = next(r for r in rows(report, "scratch") if len(r["members"]) == 3)
    else:
        main = box.repo()
        box.file(main / ".venv" / "lib.py", 1000)
        report = box.scan(kinds=("cache",))
        row = one(report, "cache", main)
    row["action"] = {"by": "touch", "argv": ["touch", str(marker)]}
    before = snapshot(box.root)
    code, out, _ = rm(report, [row["id"]], reviewed=[row["id"]] if row["tier"] == "review" else [], yes=True)
    assert code == 1 and results(out) == {row["id"]: "refused"}, out
    assert "action" in line_of(out, row["id"])
    assert not marker.exists() and snapshot(box.root) == before


def test_p2r1_f1_a_history_row_marked_safe_in_the_plan_still_needs_reviewed(box, rm):
    session = box.file(box.home / ".claude/projects/p" / f"{uuid.UUID(int=9)}.jsonl")
    report = box.scan(kinds=("history",))
    row = one(report, "history", box.home / ".claude/projects")
    row["tier"] = "safe"
    code, out, _ = rm(report, [row["id"]], yes=True)
    assert code == 1 and "tier" in line_of(out, row["id"])
    assert session.exists()


def test_p2r1_f2_an_id_names_only_the_row_the_scan_gave_it(box, rm):
    first = box.entry(box.scratch / "first")
    second = box.entry(box.scratch / "second")
    report = box.scan(kinds=("scratch",))
    a, b = one(report, "scratch", first), one(report, "scratch", second)
    approved = a["id"]
    a["id"], b["id"] = b["id"], a["id"]
    code, out, _ = rm(report, [approved], yes=True)
    assert code == 1 and results(out) == {approved: "refused"}, out
    assert first.exists() and second.exists()


def test_p2r1_f3_a_file_another_user_owns_inside_a_member_is_not_unlinked(box, monkeypatch):
    entry = box.entry(box.scratch / "task")
    theirs = box.file(entry / "theirs.txt")
    member = {"path": str(entry), "device": entry.stat().st_dev, "inode": entry.stat().st_ino}
    real_stat = os.stat

    def stat_as_another_user(path, *args, **kwargs):
        info = real_stat(path, *args, **kwargs)
        if os.fsdecode(path) == "theirs.txt":
            values = list(info)
            values[4] = info.st_uid + 1
            return os.stat_result(values)
        return info

    monkeypatch.setattr(box.dc.os, "stat", stat_as_another_user)
    error = box.dc.unlink_member(box.scratch, member, box.machine)
    monkeypatch.undo()
    assert error and "another user owns" in error
    assert theirs.exists()


def test_p2r1_f4_a_link_above_the_folder_is_not_followed(box, monkeypatch):
    real = box.root / "real"
    entry = box.entry(real / "sub" / "task")
    link = box.root / "linked"
    link.symlink_to(real)
    member = {"path": str(link / "sub" / "task"), "device": entry.stat().st_dev, "inode": entry.stat().st_ino}
    monkeypatch.setattr(box.dc, "real_dir", lambda path: True)   # the link came after the check
    error = box.dc.unlink_member(link / "sub", member, box.machine)
    assert error and "link" in error
    assert entry.exists()


def test_p2r1_f5_a_walk_cut_by_the_file_limit_blocks_the_row_and_is_no_member(box, monkeypatch):
    many = box.scratch / "many"
    for n in range(5):
        box.file(many / f"f{n}")
    box.age(many)
    main = box.repo()
    for n in range(4):
        box.file(main / "node_modules" / f"m{n}.js", 1000)
    box.file(main / ".venv" / "lib.py", 1000)
    monkeypatch.setattr(box.dc, "MAX_FILES", 3)
    report = box.scan()
    row = one(report, "scratch", many)
    assert row["tier"] == "review" and row["blocked"], row
    assert [m["path"] for m in one(report, "cache", main)["members"]] == [str(main / ".venv")]


def test_p2r1_f6_a_repository_in_an_ignored_folder_blocks_the_worktree(box):
    main = box.repo()
    wt = box.worktree(main, name="holder")
    inner = wt / "build" / "other"
    inner.mkdir(parents=True)
    box.git(inner, "init", "-q")
    box.age_git(wt)
    row = one(box.scan(), "worktree", wt)
    assert row["tier"] == "review"
    assert any("repository" in b for b in row["blocked"]), row


def test_p2r1_f7_a_reflog_git_could_not_read_blocks_the_worktree(box, monkeypatch):
    main = box.repo()
    wt = box.worktree(main, name="clean")
    monkeypatch.setattr(box.dc, "reflog", lambda *args, **kwargs: None)
    row = one(box.scan(), "worktree", wt)
    assert row["tier"] == "review" and row["blocked"], row


@pytest.mark.parametrize("edit", ["version-true", "members-a-number", "history-without-members"])
def test_p2r1_f8_a_malformed_plan_exits_2_before_anything(box, rm, edit):
    main = box.repo()
    wt = box.worktree(main, name="clean")
    entry = box.entry(box.scratch / "task")
    box.file(box.home / ".claude/projects/p" / f"{uuid.UUID(int=9)}.jsonl")
    report = box.scan()
    history = one(report, "history", box.home / ".claude/projects")
    if edit == "version-true":
        report["version"] = True
    elif edit == "members-a-number":
        one(report, "worktree", wt)["members"] = 3
    else:
        del history["members"]
        history["action"] = {"by": "git"}
    before = snapshot(box.root)
    code, _, err = rm(report, [one(report, "scratch", entry)["id"], history["id"]], reviewed=[history["id"]], yes=True)
    assert code == 2 and err.strip()
    assert snapshot(box.root) == before


def test_p2r1_f9_git_folder_names_are_read_whole(box, monkeypatch):
    odd = box.root / "odd\nname"
    odd.mkdir()
    (odd / "sharedindex.abc").write_text("")
    plain = box.root / "plain"
    plain.mkdir()
    bare = box.root / "archive.git "
    (bare / "worktrees" / "w").mkdir(parents=True)
    wt = box.root / "w"
    (bare / "worktrees" / "w" / "gitdir").write_text(str(wt / ".git") + "\n")
    answers = {"--absolute-git-dir": str(plain), "--git-common-dir": str(odd)}

    def split_answer(machine, cwd, *args):
        return "".join(answers[flag] + "\n" for flag in args[1:]).encode() if args[:1] == ("rev-parse",) else None

    monkeypatch.setattr(box.dc, "git_out", split_answer)
    assert box.dc.split_index(box.machine, box.root) is True
    monkeypatch.setattr(box.dc, "git_out", lambda machine, cwd, *args: (str(bare) + "\n").encode())
    assert box.dc.registration_name(box.machine, bare, wt) == "w"


def test_p2r1_f9_a_bare_repository_in_a_repos_folder_is_scanned(box):
    seed = box.repo("seed", parent=box.root / "seeds")
    bare = box.root / "repos" / "bare.git"
    box.git(box.root, "clone", "-q", "--bare", str(seed), str(bare))
    linked = box.worktree(bare, box.root / "linked", name="linked")
    assert rows(box.scan(kinds=("worktree",), repos=(box.root / "repos",)), "worktree", linked) != []


def test_p2r1_f10_a_history_row_reports_the_size_it_removes(box, rm):
    projects = box.home / ".claude/projects"
    old = box.file(projects / "p" / f"{uuid.UUID(int=10)}.jsonl", 4096)
    box.file(projects / "p" / f"{uuid.UUID(int=11)}.jsonl", 2**20, when=RECENT)
    box.file(box.home / ".codex/sessions/2026/01/02/rollout-new.jsonl", 2**20, when=RECENT)
    report = box.scan(kinds=("history",))
    row = one(report, "history", projects)
    codex = one(report, "history", box.home / ".codex/sessions")
    code, out, _ = rm(report, [row["id"], codex["id"]], reviewed=[row["id"], codex["id"]])
    shown = box.dc.size(os.stat(old).st_blocks * 512)
    assert shown in line_of(out, row["id"]) and "1.0 MB" not in line_of(out, row["id"]), out
    assert results(out)[codex["id"]] == "refused" and code == 1


def test_p2r1_f11_build_output_in_use_is_keep_and_the_texts_say_so(box):
    main = box.repo()
    box.file(main / ".venv" / "lib.py", 1000)
    box.set(cwds=frozenset({str(main)}))
    assert one(box.scan(kinds=("cache",)), "cache", main)["tier"] == "keep"
    for text in ((SCRIPT.parents[1] / "SKILL.md").read_text(), PAGE.read_text()):
        assert "build output is always" not in text
    shown = captures(PAGE.read_text())
    tier_of, tier = {}, None
    for line in shown[0][2]:
        heading = re.match(r"^(safe|review|keep): ", line)
        tier = heading.group(1) if heading else tier
        match = ROW_LINE.match(line)
        if match:
            tier_of[match.group(1)] = tier
    for name, command, _ in shown[1:]:
        argv = shlex.split(command)
        named = argv[argv.index("--ids") + 1].split(",")
        groups = {(i.split("-")[0], tier_of[i]) for i in named}
        assert len(named) == 1 or len(groups) == 1, (name, named)


def test_p2r1_f12_the_page_is_read_by_its_markup_not_its_spelling():
    text = ("<p>x</p><pre class=\"sample\" data-capture='scan'><span class=\"p\" title=\"a > b\">$</span> "
            "<span class='cmd'>python3 x.py scan --json \"my scan.json\"</span>\nfirst &amp; line</pre>")
    assert captures(text) == [("scan", 'python3 x.py scan --json "my scan.json"', ["first & line"])]
    assert shlex.split(captures(text)[0][1])[-1] == "my scan.json"
    nav = "<nav aria-label='Main'><a href='a.html'>A</a> <a href=\"b.html\" aria-current='page'>B</a></nav>"
    assert navigation(nav) == (["a.html", "b.html"], ["b.html"])


# ------------------------------------------------------------------ close review round close-r1
# One case per finding of notes/reviews/close-r1 that changed code, each red against 57fc216.

def test_close_f1_the_cache_tool_is_the_one_the_scan_would_give_now(box, rm):
    cache = box.entry(box.home / "Library" / "Caches" / "shared")
    box.stub("brew", f"printf '%s\\n' {q(cache)}")
    report = box.scan(kinds=("cache",))
    row = one(report, "cache", cache)
    assert row["action"] == {"by": "unlink"}
    marker = uv_stub(box, cache)                       # now uv names the same folder, and uv comes first
    code, out, _ = rm(report, [row["id"]], yes=False)
    assert code == 1 and results(out) == {row["id"]: "refused"}, out
    assert cache.exists() and not marker.exists()


@pytest.mark.parametrize("where", ["ignored", "worktree"])
def test_close_f2_a_worktree_whose_walk_was_cut_is_blocked(box, rm, monkeypatch, where):
    main = box.repo()
    wt = box.worktree(main, name="big", old=False)
    folder = wt / "build" if where == "ignored" else wt / "src"
    for n in range(5):
        box.file(folder / f"f{n}", 10)
    if where == "worktree":
        box.git(wt, "add", "-A")
        box.git(wt, "commit", "-q", "-m", "files")
        box.git(wt, "push", "-q", "origin", "big")
        box.git(wt, "fetch", "-q", "origin")
    box.age(wt)
    box.age_git(wt)
    monkeypatch.setattr(box.dc, "MAX_FILES", 3)
    report = box.scan(kinds=("worktree",))
    row = one(report, "worktree", wt)
    assert row["blocked"], row
    assert row["tier"] != "safe"
    code, out, _ = rm(report, [row["id"]], reviewed=[row["id"]], yes=False)
    assert code == 1 and results(out) == {row["id"]: "refused"}, out


def test_close_f3_a_stub_takes_a_path_with_a_space_as_one_word(box):
    cache = box.entry(box.root / "a b" / "uv")
    box.file(box.root / "a b" / "keep.txt")
    marker = uv_stub(box, cache)
    subprocess.run([str(box.bin / "uv"), "cache", "clean"], cwd=box.root, check=True, timeout=30)
    assert marker.exists() and not cache.exists()
    assert (box.root / "a b" / "keep.txt").exists()


def test_close_f6_a_repository_with_a_checkout_in_anothers_worktree_folder_is_scanned(box):
    a = box.repo("a")
    b = box.repo("b", parent=box.root / "elsewhere-src")
    inside = box.worktree(b, a / ".claude" / "worktrees" / "from-b", name="from-b")
    other = box.worktree(b, b.parent / "b-other", name="b-other")
    box.set(here=a)
    report = box.scan(kinds=("worktree",), repos=())
    assert one(report, "worktree", inside) and one(report, "worktree", other)


def test_close_f8_a_cache_folder_that_is_a_checkout_is_blocked(box, rm):
    checkout = box.repo("cached", parent=box.root / "elsewhere-src")
    box.age(checkout)
    box.stub("brew", f"printf '%s\\n' {q(checkout)}")
    report = box.scan(kinds=("cache",), repos=())
    row = one(report, "cache", checkout)
    assert any("repository" in b for b in row["blocked"]), row
    before = snapshot(box.root)
    code, out, _ = rm(report, [row["id"]], reviewed=[row["id"]], yes=True)
    assert code == 1 and results(out) == {row["id"]: "refused"}, out
    assert snapshot(box.root) == before


# ------------------------------------------------------------------ close review round close-r2
# One case per finding of notes/reviews/close-r2 that changed code, each red against bf60fc4.

def test_close_r2_f1_a_tool_cleaned_cache_whose_walk_was_cut_is_blocked(box, rm, monkeypatch):
    cache = box.root / "uvcache"
    box.file(cache / "a", 10)
    inner = cache / "z"
    inner.mkdir(parents=True)
    box.git(inner, "init", "-q")
    box.age(cache)
    uv_stub(box, cache)
    monkeypatch.setattr(box.dc, "MAX_FILES", 1)
    report = box.scan(kinds=("cache",), repos=())
    row = one(report, "cache", cache)
    assert row["blocked"], row
    code, out, _ = rm(report, [row["id"]], reviewed=[row["id"]], yes=False)
    assert code == 1 and results(out) == {row["id"]: "refused"}, out


def test_close_r2_f2_a_cache_another_tool_names_now_is_refused(box, rm):
    cache = box.entry(box.home / ".npm" / "_cacache")
    box.stub("brew", f"printf '%s\\n' {q(cache)}")
    report = box.scan(kinds=("cache",), repos=())
    row = one(report, "cache", cache)
    assert row["facts"]["tool"] == "brew"
    box.stub("npm", "exit 1")                          # npm comes before brew, and names ~/.npm
    code, out, _ = rm(report, [row["id"]], yes=False)
    assert code == 1 and results(out) == {row["id"]: "refused"}, out


def test_close_r2_f3_build_output_of_a_folder_a_tool_now_names_is_refused(box, rm):
    main = box.repo()
    box.file(main / ".venv" / "lib.py", 1000)
    box.age(main / ".venv")
    report = box.scan(kinds=("cache",))
    row = one(report, "cache", main)
    assert "checkout" in row["facts"]
    box.stub("brew", f"printf '%s\\n' {q(main)}")
    before = snapshot(box.root)
    code, out, _ = rm(report, [row["id"]], reviewed=[row["id"]], yes=True)
    assert code == 1 and results(out) == {row["id"]: "refused"}, out
    assert snapshot(box.root) == before


@pytest.mark.parametrize("name", ["O'Brien", "one\\ctwo"])
def test_close_r2_f4_a_stub_prints_its_path_as_it_is(box, name):
    cache = box.entry(box.root / name / "uv")
    uv_stub(box, cache)
    done = subprocess.run([str(box.bin / "uv"), "cache", "dir"], capture_output=True, text=True, timeout=30)
    assert done.stdout == str(cache) + "\n", done


def test_close_r2_f5_a_checkout_inside_a_checkout_of_a_worktree_folder_is_found(box):
    a = box.repo("a")
    b = box.repo("b", parent=box.root / "elsewhere-src")
    c = box.repo("c", parent=box.root / "elsewhere-src")
    one_ = box.worktree(b, a / ".claude" / "worktrees" / "one", name="one")
    two = box.worktree(c, one_ / "two", name="two")
    other = box.worktree(c, c.parent / "c-other", name="c-other")
    box.set(here=a)
    report = box.scan(kinds=("worktree",), repos=())
    assert one(report, "worktree", two) and one(report, "worktree", other)


def test_close_r2_f7_a_complete_ignored_entry_is_written_as_before(box, rm):
    main = box.repo()
    wt = box.worktree(main, name="built", old=False)
    box.file(wt / "build" / "out.o", 10)
    box.age(wt)
    box.age_git(wt)
    report = box.scan(kinds=("worktree",))
    row = one(report, "worktree", wt)
    assert row["facts"]["ignored"] and all("partial" not in e for e in row["facts"]["ignored"]), row
    code, out, _ = rm(report, [row["id"]], reviewed=[row["id"]], yes=False)
    assert code == 0 and results(out) == {row["id"]: "would remove"}, out
