#!/usr/bin/env bash
# Construye los artefactos de release: ZIP por plataforma, ejecutables .NET y JAR.
set -euo pipefail

RAIZ="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$RAIZ"

ARTIFACTS="$RAIZ/artifacts"
rm -rf "$ARTIFACTS/stage" "$ARTIFACTS/release"
mkdir -p "$ARTIFACTS/stage" "$ARTIFACTS/release"

echo "Publicando ejecutables .NET"
dotnet publish Scrippts/dotnet/Windows/FacilitadorWindows/FacilitadorWindows.csproj \
  -c Release -r win-x64 --self-contained false -p:PublishSingleFile=true \
  -o "$ARTIFACTS/publish/win-x64" --nologo -v q
dotnet publish Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj \
  -c Release -r linux-x64 --self-contained false -p:PublishSingleFile=true \
  -o "$ARTIFACTS/publish/linux-x64" --nologo -v q
dotnet publish Scrippts/dotnet/macOS/FacilitadorMacOS/FacilitadorMacOS.csproj \
  -c Release -r osx-x64 --self-contained false -p:PublishSingleFile=true \
  -o "$ARTIFACTS/publish/osx-x64" --nologo -v q

echo "Compilando JAR portable"
(
  cd Scrippts/java
  javac Facilitador.java
  printf 'Main-Class: Facilitador\n' > "$ARTIFACTS/MANIFEST.MF"
  jar cfm "$ARTIFACTS/Facilitador.jar" "$ARTIFACTS/MANIFEST.MF" Facilitador*.class
)

copiar_fuentes() {
  local destino="$1"
  mkdir -p "$destino"
  while IFS= read -r archivo; do
    [[ -z "$archivo" ]] && continue
    mkdir -p "$destino/$(dirname "$archivo")"
    cp "$archivo" "$destino/$archivo"
  done < <(git ls-files -co --exclude-standard | awk '!/^artifacts\//')
}

empaquetar() {
  local nombre="$1" stage="$2"
  (cd "$stage" && zip -qr "$ARTIFACTS/release/$nombre.zip" .)
}

for plataforma in source windows-net10 linux-net10 linux-java macos-net10 ios-flutter android-flutter; do
  stage="$ARTIFACTS/stage/$plataforma"
  copiar_fuentes "$stage"
done

cp "$ARTIFACTS/publish/win-x64/FacilitadorWindows.exe" "$ARTIFACTS/stage/windows-net10/"
cp "$ARTIFACTS/publish/linux-x64/FacilitadorLinux" "$ARTIFACTS/stage/linux-net10/"
cp "$ARTIFACTS/Facilitador.jar" "$ARTIFACTS/stage/linux-java/"
cp "$ARTIFACTS/publish/osx-x64/FacilitadorMacOS" "$ARTIFACTS/stage/macos-net10/"
cp "$ARTIFACTS/publish/win-x64/FacilitadorWindows.exe" "$ARTIFACTS/release/"
cp "$ARTIFACTS/publish/linux-x64/FacilitadorLinux" "$ARTIFACTS/release/"
cp "$ARTIFACTS/Facilitador.jar" "$ARTIFACTS/release/"

for plataforma in source windows-net10 linux-net10 linux-java macos-net10 ios-flutter android-flutter; do
  empaquetar "le-ador-adrianbot-$plataforma" "$ARTIFACTS/stage/$plataforma"
done

(cd "$ARTIFACTS/stage/source" && tar -czf "$ARTIFACTS/release/le-ador-adrianbot-source.tar.gz" .)

echo "Artefactos generados en $ARTIFACTS/release"
ls -lh "$ARTIFACTS/release"
