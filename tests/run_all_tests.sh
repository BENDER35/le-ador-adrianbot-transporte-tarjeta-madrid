#!/usr/bin/env bash
set -euo pipefail

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$RAIZ"

echo "[1/5] Pruebas unitarias Python"
python3 -m unittest discover -s tests -v

echo "[2/5] Python selftest"
python3 Scrippts/python/facilitador.py --json selftest >/dev/null

echo "[3/5] Compilación .NET (Windows, Linux, macOS)"
dotnet build Scrippts/dotnet/Windows/FacilitadorWindows/FacilitadorWindows.csproj -v q --nologo
dotnet build Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj -v q --nologo
dotnet build Scrippts/dotnet/macOS/FacilitadorMacOS/FacilitadorMacOS.csproj -v q --nologo

echo "[4/5] .NET selftest"
dotnet run --project Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj --no-build -- --json selftest >/dev/null

echo "[5/5] Java compile + selftest"
(
  cd Scrippts/java
  javac Facilitador.java
  java Facilitador --json selftest >/dev/null
)

echo "Todas las pruebas han terminado correctamente."
