#!/usr/bin/env bash
set -euo pipefail

KIT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC="$KIT_DIR/skills/design"

usage() {
  cat <<'EOF'
Install the design skill into a project (or globally).

  ./install.sh [TARGET_REPO]        install into TARGET_REPO/.claude/skills/design
                                    (default: current directory)
  ./install.sh --global             install into ~/.claude/skills/design
  ./install.sh TARGET --path DIR    install into TARGET/DIR instead
  ./install.sh --help

Claude Code users can skip this script entirely:

    /plugin marketplace add scanadi/design-skill
    /plugin install design@scanadi-design

For Codex, Cursor, Gemini CLI, or any AGENTS.md-based harness, install with this
script and add the pointer block it prints to your project's AGENTS.md.

After installing, ask your agent:

    run the design setup wizard

It detects the stack, asks what it can't detect, and writes
.claude/design-context.md — the file that binds the skill to that project.
EOF
}

REPO=""
SUBPATH=".claude/skills/design"

case "${1:-}" in
  --help|-h) usage; exit 0 ;;
  --global)  REPO="$HOME"; shift ;;
  "")        REPO="$(pwd)" ;;
  -*)        echo "error: unknown option $1" >&2; usage >&2; exit 1 ;;
  *)         REPO="${1%/}"; shift ;;
esac

if [ "${1:-}" = "--path" ]; then
  if [ -z "${2:-}" ]; then
    echo "error: --path needs a directory" >&2
    exit 1
  fi
  SUBPATH="${2#/}"; SUBPATH="${SUBPATH%/}"
fi

if [ ! -d "$SRC" ]; then
  echo "error: $SRC not found — run this script from inside the kit." >&2
  exit 1
fi

if [ ! -d "$REPO" ]; then
  echo "error: target directory does not exist: $REPO" >&2
  exit 1
fi

TARGET="$REPO/$SUBPATH"
PARENT="$(dirname "$TARGET")"

if [ -d "$TARGET" ]; then
  echo "A design skill already exists at:"
  echo "  $TARGET"
  printf 'Overwrite it? [y/N] '
  read -r reply
  case "$reply" in
    y|Y) rm -rf "$TARGET" ;;
    *)   echo "Aborted."; exit 1 ;;
  esac
fi

mkdir -p "$PARENT"
cp -R "$SRC" "$TARGET"
chmod +x "$TARGET/scripts/build-mockup-css.sh"

echo "Installed -> $TARGET"
echo
echo "Claude Code picks this up automatically."
echo
echo "For Codex / Cursor / Gemini CLI / other harnesses, add to your AGENTS.md:"
echo
echo "  ## Design work"
echo
echo "  For any UI mockup, prototype, wireframe, design exploration, or design"
echo "  review, read \`$SUBPATH/SKILL.md\` and follow it. It will load"
echo "  \`.claude/design-context.md\` (or run its setup wizard if that file is"
echo "  missing) before producing anything."
echo
echo "Then ask your agent: run the design setup wizard"
