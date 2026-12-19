#!/usr/bin/env bash
# Compatibilidad: wrapper del script real en scripts/.
set -euo pipefail
RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec "$RAIZ/scripts/sync_mirror.sh" "$@"
