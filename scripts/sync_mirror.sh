#!/usr/bin/env bash
# Sincronización bidireccional manual entre GitHub y GitLab.
# Los tokens se leen de GITHUB_TOKEN / GITLAB_TOKEN y nunca se escriben en .git/config.

set -euo pipefail

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$RAIZ"

GITHUB_SLUG="${GITHUB_SLUG:-BENDER35/le-ador-adrianbot-transporte-tarjeta-madrid}"
GITLAB_SLUG="${GITLAB_SLUG:-BENDER_5000/le-ador-adrianbot-transporte-tarjeta-madrid}"

url_github() {
  if [[ -n "${GITHUB_TOKEN:-}" ]]; then
    printf 'https://x-access-token:%s@github.com/%s.git' "$GITHUB_TOKEN" "$GITHUB_SLUG"
  else
    printf 'https://github.com/%s.git' "$GITHUB_SLUG"
  fi
}

url_gitlab() {
  if [[ -n "${GITLAB_TOKEN:-}" ]]; then
    printf 'https://oauth2:%s@gitlab.com/%s.git' "$GITLAB_TOKEN" "$GITLAB_SLUG"
  else
    printf 'https://gitlab.com/%s.git' "$GITLAB_SLUG"
  fi
}

git fetch --prune origin || true

empujar() {
  local destino="$1"
  # Empuja solo ramas y etiquetas reales; `--mirror` también intentaría empujar
  # refs remotos ocultos (origin/main, gitlab/main) y los servidores lo rechazan.
  git push --force "$destino" 'refs/heads/*:refs/heads/*'
  git push --force "$destino" 'refs/tags/*:refs/tags/*' || true
}

echo "GitHub -> GitLab"
empujar "$(url_gitlab)"

echo "GitLab -> GitHub"
empujar "$(url_github)"

echo "Mirror completado."
