#!/usr/bin/env bash
# Sincronización automática bidireccional sin credenciales escritas en el repo.
# Toma los tokens de las sesiones ya autenticadas de `gh` y `glab`.

set -euo pipefail

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

if [[ -z "${GITHUB_TOKEN:-}" ]]; then
  GITHUB_TOKEN="$(gh auth token 2>/dev/null || true)"
  export GITHUB_TOKEN
fi

if [[ -z "${GITLAB_TOKEN:-}" ]]; then
  CONFIG_GLAB="${HOME}/.config/glab-cli/config.yml"
  if [[ -f "$CONFIG_GLAB" ]]; then
    GITLAB_TOKEN="$(sed -nE 's/^[[:space:]]*token[[:space:]]*[:=][[:space:]]*([^[:space:]]+).*/\1/p' "$CONFIG_GLAB" | head -n 1)"
    export GITLAB_TOKEN
  fi
fi

if [[ -z "${GITHUB_TOKEN:-}" || -z "${GITLAB_TOKEN:-}" ]]; then
  echo "Faltan tokens de GitHub o GitLab para sincronizar" >&2
  exit 1
fi

exec "$RAIZ/scripts/sync_mirror.sh" "$@"
