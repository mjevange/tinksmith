#!/usr/bin/env bash
# Grab-and-run: fetch TinkSmith to a temporary folder, start the wizard, clean up on exit.
# Nothing is installed; nothing is left behind.
#
#   curl -fsSL https://mjevange.github.io/tinksmith/run.sh | bash
#
# Pass arguments with `-s --`, e.g.:
#   curl -fsSL https://mjevange.github.io/tinksmith/run.sh | bash -s -- check /media/me/SDCARD
#
# Works from any shell (bash, zsh, fish). Prompts read /dev/tty directly, so the wizard works
# even though this script arrived over a pipe.
set -euo pipefail

REPO="${TINKSMITH_REPO:-https://github.com/mjevange/tinksmith}"

need() { command -v "$1" >/dev/null 2>&1 || { echo "error: required tool '$1' not found"; exit 1; }; }
need git
need python3
python3 -c 'import sys; sys.exit(sys.version_info < (3, 10))' \
  || { echo "error: TinkSmith needs Python 3.10 or newer"; exit 1; }

TMP="$(mktemp -d "${TMPDIR:-/tmp}/tinksmith.XXXXXX")"
cleanup() { rm -rf "$TMP"; }
trap cleanup EXIT

echo "Fetching TinkSmith (temporary, nothing installed)…"
git clone --depth 1 --quiet "$REPO" "$TMP/tinksmith"

# Run (not exec) so the cleanup trap still fires; keep the exit code.
set +e
if { : < /dev/tty; } 2>/dev/null; then
  PYTHONPATH="$TMP/tinksmith/src" python3 -m tinksmith "$@" < /dev/tty
else
  PYTHONPATH="$TMP/tinksmith/src" python3 -m tinksmith "$@"
fi
rc=$?
set -e
exit "$rc"
