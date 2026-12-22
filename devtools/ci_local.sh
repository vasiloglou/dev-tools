#!/usr/bin/env bash
# No arguments checks generated plugins and the component index on macOS.
# Use parity for offline installed behavior checks on the current tree.
# Use macos-3.11 or macos-3.14 for the full suite in a fresh clone of HEAD with pinned GND.
#
# The base the index is checked against is origin/main as this checkout last fetched it:
# run `git fetch origin` first. The tests that need the claude CLI run here when it is on
# PATH; CI skips them.
#
# Keep the gate commands below in step with gates.yml; tests/test_ci_local.py checks it.
set -uo pipefail

GND_PIN='get-nick-done[synth] @ git+https://github.com/vasiloglou/gnd-public@a3d23770ee9cff395b18614345e26040d0ffb7bf'
GATES='set -e
python3 devtools/build_plugins.py --check
bash devtools/ci_local.sh parity
python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict
python3 plugins/dvtp/skills/components/scripts/rules_check.py test --handoff --require
python3 plugins/dvtp/skills/components/scripts/rules_check.py test --search --require
python3 plugins/dvtp/skills/components/scripts/rules_check.py test --trials --require
python3 plugins/dvtp/skills/components/scripts/rules_check.py test --branches --require
SELECTION=""  # A local job runs all groups together.
uv run --no-project --python "$PY" --with pytest python -m pytest tests -v --tb=short -rfs --durations=10 -k "$SELECTION" -p no:cacheprovider'

ROOT=$(cd "$(dirname "$0")/.." && pwd)
cd "$ROOT"
if [ "$#" -eq 1 ] && [ "$1" = parity ]; then
  # Verify the reviewed program and selection before accepting any report.
  # Keep these independent of the copies in release_plugins.py.
  python3 -I -S -B - <<'PY' || exit 1
from hashlib import sha256
from pathlib import Path
import sys

for name, expected in {
    "devtools/plugin_parity.py": "b14160a31c835c5a2a7d648aab27d2d44e51b844594e14ff828e9202257f813d",
    "tests/fixtures/plugin-parity/cells.json": "e3c4ca9c3b4d6bbc2c7c0e6bdc65c6fb820d0e48fb86934d4737047ce5111d6c",
    "tests/fixtures/codex-protocol/0.179.0.json": "46316fd838fd66bafdc5c43b54834f7614743549c4c0a8a4d07551aa70828547",
}.items():
    path = Path(name)
    if path.is_symlink() or not path.is_file() or sha256(path.read_bytes()).hexdigest() != expected:
        sys.exit(f"plugin parity: missing or unreviewed {name}")
PY
  expected='^plugin parity: 8 solo, 12 dual, 208 paths, 61 executable pairs, 0 skipped, sha256=[0-9a-f]{64}$'
  if ! report=$(python3 -I -S -B devtools/plugin_parity.py) || ! [[ $report =~ $expected ]]; then
    echo "plugin parity failed or returned incomplete evidence" >&2
    exit 1
  fi
  printf '%s\n' "$report"
  exit 0
fi
[ "$(uname)" = Darwin ] || { echo "ci_local requires macOS" >&2; exit 2; }
if [ "$#" -eq 0 ]; then
  python3 devtools/build_plugins.py --check || exit 1
  exec python3 plugins/dvtm/skills/components/scripts/components_index.py --check --strict
fi
case "$*" in
  macos-3.11|macos-3.14) PY="${1#macos-}" ;;
  *) echo "usage: devtools/ci_local.sh [parity|macos-3.11|macos-3.14]" >&2; exit 2 ;;
esac
set -e
HEAD=$(git rev-parse HEAD) || exit 2
BASE=$(git rev-parse --verify -q origin/main) || { echo "ci_local: no origin/main here: git fetch origin" >&2; exit 2; }
[ -n "$(git status --porcelain)" ] && echo "ci_local: uncommitted changes are not in the run; CI sees commits only"

OUT=$(mktemp -d "${TMPDIR:-/tmp}/dev-tools-ci.XXXXXX")
git clone -q --no-hardlinks "$ROOT" "$OUT/src"
git -C "$OUT/src" checkout -q --detach "$HEAD"
git -C "$OUT/src" update-ref refs/remotes/origin/main "$BASE"
echo "ci_local: head $(git rev-parse --short "$HEAD"), base origin/main $(git rev-parse --short "$BASE"), in $OUT"

uv venv -q --python "$PY" "$OUT/venv"
UV_TOOL_DIR="$OUT/tools" UV_TOOL_BIN_DIR="$OUT/bin" uv tool install -q --python "$PY" "$GND_PIN"
cd "$OUT/src"
env -u PYTHONDONTWRITEBYTECODE -u GND_COMMAND PATH="$OUT/venv/bin:$OUT/bin:$PATH" PY="$PY" bash -c "$GATES"
