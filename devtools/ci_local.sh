#!/usr/bin/env bash
# Reproduce the milestone-close matrix locally: on a fresh
# clone of HEAD (committed files only), with PYTHONDONTWRITEBYTECODE unset and GND pinned.
#
#   devtools/ci_local.sh [job ...]
#   devtools/ci_local.sh parity   # focused PR check on the current tree, offline
#
# Jobs: macos-3.14 (on a Mac, directly), linux-3.11 and linux-3.14 (in a container, with
# podman or docker; CONTAINER=docker picks docker). With no job named, it runs every job this
# machine can run, at the same time. Each job's log, and the clone, are kept in a new folder
# under $TMPDIR, which the summary names. Exits 0 only when every job it ran exited 0.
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
    "devtools/plugin_parity.py": "b0437f85c29b33f53b92c37a51f65963472dfaec95681ee8fb04b903188daf59",
    "tests/fixtures/plugin-parity/cells.json": "2b8d9fea74e4abd9f4b5f023d66a2245d9f32b592794bcc9d9bae04062e794e4",
}.items():
    path = Path(name)
    if path.is_symlink() or not path.is_file() or sha256(path.read_bytes()).hexdigest() != expected:
        sys.exit(f"plugin parity: missing or unreviewed {name}")
PY
  expected='^plugin parity: 8 solo, 12 dual, 196 paths, 56 executable pairs, 0 skipped, sha256=[0-9a-f]{64}$'
  if ! report=$(python3 -I -S -B devtools/plugin_parity.py) || ! [[ $report =~ $expected ]]; then
    echo "plugin parity failed or returned incomplete evidence" >&2
    exit 1
  fi
  printf '%s\n' "$report"
  exit 0
fi
HEAD=$(git rev-parse HEAD) || exit 2
BASE=$(git rev-parse --verify -q origin/main) || { echo "ci_local: no origin/main here: git fetch origin" >&2; exit 2; }
[ -n "$(git status --porcelain)" ] && echo "ci_local: uncommitted changes are not in the run; CI sees commits only"

RUNTIME=${CONTAINER:-}
if [ -z "$RUNTIME" ]; then
  if command -v podman >/dev/null; then RUNTIME=podman; elif command -v docker >/dev/null; then RUNTIME=docker; fi
fi

JOBS="$*"
if [ -z "$JOBS" ]; then
  [ "$(uname)" = Darwin ] && JOBS="macos-3.14"
  if [ -n "$RUNTIME" ]; then JOBS="$JOBS linux-3.11 linux-3.14"
  else echo "ci_local: no podman or docker here: the Linux jobs are not run"; fi
fi

OUT=$(mktemp -d "${TMPDIR:-/tmp}/dev-tools-ci.XXXXXX")
echo '{}' > "$OUT/auth.json"  # pull public images anonymously, past any credential helper
git clone -q --no-hardlinks "$ROOT" "$OUT/src"
git -C "$OUT/src" checkout -q --detach "$HEAD"
git -C "$OUT/src" update-ref refs/remotes/origin/main "$BASE"
echo "ci_local: head $(git rev-parse --short "$HEAD"), base origin/main $(git rev-parse --short "$BASE"), in $OUT"

mac() {
  [ "$(uname)" = Darwin ] || { echo "macos-3.14 runs on a Mac only"; return 2; }
  cp -a "$OUT/src" "$OUT/macos"
  UV_TOOL_DIR="$OUT/tools" UV_TOOL_BIN_DIR="$OUT/bin" uv tool install -q --python 3.14 "$GND_PIN" || return 2
  cd "$OUT/macos" && env -u PYTHONDONTWRITEBYTECODE -u GND_COMMAND PATH="$OUT/bin:$PATH" PY=3.14 bash -c "$GATES"
}

linux() {  # $1: the Python version
  [ -n "$RUNTIME" ] || { echo "no podman or docker here"; return 2; }
  local auth=()
  [ "$RUNTIME" = podman ] && auth=(--authfile "$OUT/auth.json")  # docker reads DOCKER_CONFIG
  DOCKER_CONFIG="$OUT/docker" "$RUNTIME" run --rm ${auth[@]+"${auth[@]}"} -v "$OUT/src:/src:ro" \
    -e PY="$1" -e GATES="$GATES" -e GND_PIN="$GND_PIN" "docker.io/library/python:$1" bash -c '
      set -e; cp -a /src /work; cd /work
      pip install -q --root-user-action=ignore uv
      uv tool install -q --python "$PY" "$GND_PIN"; export PATH="$HOME/.local/bin:$PATH"
      apt-get -qq update >/dev/null && apt-get -qq install -y rsync zsh ripgrep libdigest-sha-perl >/dev/null
      git config --global user.name "dev-tools CI"; git config --global user.email ci@example.invalid
      git config --global init.defaultBranch main; git config --global --add safe.directory "*"
      bash -c "$GATES"'
}

PIDS=()
for name in $JOBS; do
  case $name in
    macos-3.14) mac ;;
    linux-3.11|linux-3.14) linux "${name#linux-}" ;;
    *) echo "unknown job $name (macos-3.14, linux-3.11, linux-3.14)"; false ;;
  esac > "$OUT/$name.log" 2>&1 &
  PIDS+=("$name:$!")
done

FAIL=0
for job in ${PIDS[@]+"${PIDS[@]}"}; do
  name=${job%%:*}
  wait "${job##*:}"; code=$?
  [ "$code" -ne 0 ] && FAIL=1
  echo "$name: exit $code, $(grep -E '[0-9]+ (passed|failed)' "$OUT/$name.log" | tail -1) ($OUT/$name.log)"
done
exit $FAIL
