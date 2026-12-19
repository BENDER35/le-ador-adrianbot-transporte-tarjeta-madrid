# Versión iOS

La versión para iPhone/iPad se entrega como proyecto Flutter en `Scrippts/flutter`
(única base de código con Android y macOS).

## Generar y probar

```bash
cd Scrippts/flutter
flutter create --project-name lenador_adrianbot_transporte --platforms=ios .
flutter pub get
flutter run -t lib/main.dart -d ios
```

## Generar IPA

En un Mac con Xcode y tu equipo de desarrollador:

```bash
flutter build ipa --configuration Release
```

El IPA aparece en `build/ios/ipa/`. La firma y el entitlements dependen de tu cuenta Apple.

## Alternativa ligera (Swift)

Si prefieres un prototipo nativo sin Flutter, el mismo flujo puede implementarse
con `SwiftUI`; la lógica y los textos están documentados en `docs/*/GUIA.md`.
No se incluye un binario firmado porque requiere certificados Apple.
