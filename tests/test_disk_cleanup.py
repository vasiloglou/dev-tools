"""Tests for skills/disk-cleanup/scripts/disk_cleanup.py (milestone disk-cleanup, phase 1).

Each case builds its own machine under tmp_path (S0.7): a home, a temp folder, a PATH of the test's
own, a clock, and repositories with a bare repository as their remote. The T numbers are the cases
of section 8 of .planning/milestones/disk-cleanup/notes/phase-1-spec.md. T41 is in test_sync.py.
"""

from __future__ import annotations

import dataclasses
import importlib.util
import json
import os
import re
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
        self.git_env = {**self.env, "PATH": os.pathsep.join([str(self.bin), "/usr/bin", "/bin"]),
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
    box.stub("uv", f"echo {cache}")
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
    box.stub("uv", f'[ "$1 $2" = "cache dir" ] && echo {cache}')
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
    box.stub("uv", f"echo {box.root / 'nowhere'}")
    assert rows(box.scan(), "cache") == []


def test_t27_npm_is_found_without_running_it_and_unlinked(box):
    marker = box.root / "npm-ran"
    box.stub("npm", f"/usr/bin/touch {marker}")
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
    box.stub("uv", f"/bin/sleep 5; echo {box.root}")
    started = time.monotonic()
    assert box.dc.cache_rows(box.machine, box.settings(), [], frozenset(), ask_seconds=1) == []
    assert time.monotonic() - started < 4


def test_t53_a_cache_in_use_unknown_or_holding_a_clone(box):
    cache = box.entry(box.root / "uvcache")
    box.stub("uv", f"echo {cache}")
    box.set(cwds=frozenset({str(cache)}))
    assert one(box.scan(), "cache", cache)["tier"] == "keep"
    box.set(cwds=None, liveness="unknown")
    assert one(box.scan(), "cache", cache)["tier"] == "review"
    box.set(cwds=frozenset(), liveness="lsof")
    box.repo("cloned", parent=cache)
    assert one(box.scan(), "cache", cache)["tier"] == "review"


def test_t54_homebrews_cache_is_unlinked_not_cleaned_by_brew(box):
    cache = box.entry(box.root / "brewcache")
    box.stub("brew", f"echo {cache}")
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
        env = {k: v for k, v in os.environ.items()
               if not k.endswith("_CACHE") and k not in {"UV_CACHE_DIR", "PIP_CACHE_DIR", "XDG_CACHE_HOME"}}
        env["HOME"] = str(home)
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
        box.stub(name, f"/usr/bin/touch {markers / ('host-' + name)}", folder=host)
    cache = box.home / ".cache" / "uv"
    box.stub("uv", f"/usr/bin/touch {markers / 'uv'}; echo {cache}")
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

@pytest.mark.parametrize("plugin", ["dvt-phase", "dvt-milestone"])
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
    box.stub("brew", f"printf '%s\\n' '{spaced}'")
    assert [r["path"] for r in rows(box.scan(kinds=("cache",)), "cache")] == [str(spaced)]
    box.stub("brew", f"printf '%s\\nmore\\n' '{box.home / 'Caches' / 'brew'}'")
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
    box.stub("uv", f"echo {main}")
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


def test_r1_f14_the_skill_says_git_deletes_ignored_files_without_asking():
    text = (SCRIPT.parents[1] / "SKILL.md").read_text()
    assert "refuses if the worktree changed since the scan" not in text
    assert "deletes its ignored files" in text
