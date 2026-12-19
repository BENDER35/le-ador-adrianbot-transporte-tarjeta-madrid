# Versión Android

La versión para Android se entrega como proyecto Flutter en `Scrippts/flutter`.

## Generar y probar

```bash
cd Scrippts/flutter
flutter create --project-name lenador_adrianbot_transporte --platforms=android .
flutter pub get
flutter run -t lib/main.dart -d android
```

## Generar APK

```bash
flutter build apk --release          # universal
flutter build apk --split-per-abi    # APK por arquitectura
```

Los APK aparecen en `build/app/outputs/flutter-apk/`. Para publicar en Google Play,
genera un App Bundle con `flutter build appbundle --release` y fírmalo con tu keystore.

## Permisos

La app no necesita permisos especiales: solo copia al portapapeles el enlace del
portal oficial. No solicita credenciales ni almacena datos personales.
