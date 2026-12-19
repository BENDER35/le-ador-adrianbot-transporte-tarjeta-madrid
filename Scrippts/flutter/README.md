# Versión Flutter (iOS · Android · macOS)

Esta carpeta contiene una aplicación Flutter única para **iOS**, **Android** y **macOS**.
La lógica es la misma que en las versiones .NET/Java/Python: prepara cita previa,
trámite presencial/telemático, entrega inmediata y extravío, y muestra todos los
métodos de identificación admitidos por el portal oficial.

## Requisitos

- Flutter SDK 3.x con Dart 3.x
- iOS: Xcode 15+ (para generar el `.ipa`)
- Android: Android SDK + JDK 17 (para generar el `.apk`)
- macOS: Xcode para generar el `.app`

## Preparar los folders nativos (una sola vez)

La release incluye `lib/` y `pubspec.yaml`; los directorios `ios/`, `android/` y
`macos/` se generan con Flutter para no incluir binaries firmados:

```bash
cd Scrippts/flutter
flutter create --project-name lenador_adrianbot_transporte \
  --platforms=ios,android,macos .
flutter pub get
```

## Ejecutar

```bash
flutter run -t lib/main.dart                 # dispositivo seleccionado
flutter run -t lib/main.dart -d ios          # iOS
flutter run -t lib/main.dart -d android      # Android
flutter run -t lib/main.dart -d macos        # macOS
```

## Generar paquetes

```bash
# Android (APK de depuración para prueba)
flutter build apk --debug

# iOS (requiere macOS + Xcode; se firma con tu equipo Apple)
flutter build ipa --configuration Release

# macOS
flutter build macos --release
```

## Notas de seguridad

- La app **no pide contraseñas**; abre/copia el enlace del portal oficial para que el usuario se identifique allí.
- Los códigos `CITA-`, `TRAMITE-`, `EXT-` y `TTP-MAD-DEMO-` son de demostración y no son válidos en validadores reales.
- Para bloquear una tarjeta extraviada de verdad, use el portal o el teléfono oficial de atención.
