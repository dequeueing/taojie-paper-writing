#!/usr/bin/env bash
set -euo pipefail

SKILL_NAME="taojie-paper-writing"
SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

TARGETS=(
  "${HOME}/.gemini/config/skills/${SKILL_NAME}"
  "${HOME}/.codex/skills/${SKILL_NAME}"
)

for DEST in "${TARGETS[@]}"; do
  mkdir -p "$(dirname "${DEST}")"
  if [[ "$(cd "${SRC_DIR}" && pwd -P)" == "$(mkdir -p "${DEST}" && cd "${DEST}" && pwd -P)" ]]; then
    echo "[skip] Source is already at ${DEST}"
    continue
  fi
  rsync -a --delete --exclude '.git' "${SRC_DIR}/" "${DEST}/"
  echo "[synced] ${SKILL_NAME} -> ${DEST}"
done
