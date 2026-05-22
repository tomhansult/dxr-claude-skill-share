#!/usr/bin/env bash
# install.sh — kopiert alle SKILL.md-Verzeichnisse aus diesem Repo
# nach ~/.claude/skills/<skill-name>/
#
# Idempotent: existierende Skills werden überschrieben (für git-pull-Updates).
# Department-Layer wird beim Kopieren weggelassen.

set -euo pipefail

# Farben — wenn TTY, sonst keine Escape-Codes
if [[ -t 1 ]]; then
  GREEN=$'\033[0;32m'
  YELLOW=$'\033[0;33m'
  BLUE=$'\033[0;34m'
  BOLD=$'\033[1m'
  RESET=$'\033[0m'
else
  GREEN=""; YELLOW=""; BLUE=""; BOLD=""; RESET=""
fi

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="${HOME}/.claude/skills"

mkdir -p "$TARGET_DIR"

echo "${BOLD}Installing skills from:${RESET} ${REPO_DIR}"
echo "${BOLD}Target:${RESET} ${TARGET_DIR}"
echo ""

installed=0
overwritten=0

# Alle Verzeichnisse finden, die direkt eine SKILL.md enthalten.
# - Versteckte Verzeichnisse (.git, .vscode, etc.) ausschließen
# - Egal ob department/skill/SKILL.md oder skill/SKILL.md auf Top-Level
while IFS= read -r -d '' skill_md; do
  skill_dir="$(dirname "$skill_md")"
  skill_name="$(basename "$skill_dir")"
  target_path="${TARGET_DIR}/${skill_name}"

  if [[ -d "$target_path" ]]; then
    rm -rf "$target_path"
    cp -R "$skill_dir" "$target_path"
    echo "  ${YELLOW}↻${RESET} ${skill_name} ${BLUE}(overwritten)${RESET}"
    overwritten=$((overwritten + 1))
  else
    cp -R "$skill_dir" "$target_path"
    echo "  ${GREEN}✓${RESET} ${skill_name}"
  fi

  installed=$((installed + 1))
done < <(find "$REPO_DIR" \
  -type d \( -name ".git" -o -name "node_modules" -o -name ".?*" \) -prune -o \
  -type f -name "SKILL.md" -print0)

echo ""
if [[ $installed -eq 0 ]]; then
  echo "${YELLOW}No skills found.${RESET} Add a directory containing SKILL.md and rerun."
  exit 0
fi

echo "${BOLD}Installed ${installed} skill(s)${RESET} (${overwritten} overwritten) · Restart Claude Code"
