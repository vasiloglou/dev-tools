"""Use the selected Git directly in subprocess-heavy disposable projects."""
import os
from pathlib import Path
import shutil
import subprocess
import sys


def git_path(root):
    path = os.environ["PATH"]
    if sys.platform != "darwin" or shutil.which("git") != "/usr/bin/git" or os.pathsep in str(root):
        return path
    # /usr/bin/git launches the developer tool on every invocation. Expose
    # only that tool, without changing which Python or compiler a test sees.
    git = Path(subprocess.check_output(["/usr/bin/xcrun", "--find", "git"], text=True).strip())
    if not git.is_absolute() or git.name != "git" or not git.is_file() or not os.access(git, os.X_OK):
        raise ValueError("xcrun did not locate an executable Git")
    folder = root / "git-bin"
    folder.mkdir()
    (folder / "git").symlink_to(git)
    return str(folder) + os.pathsep + path
