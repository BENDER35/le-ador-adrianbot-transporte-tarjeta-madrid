# Leñador Adrian-Bot · Modo facilitador del transporte público Renfe-Metro de la Comunidad de Madrid

Herramienta multiplataforma de **apoyo** para preparar gestiones de la **Tarjeta de Transporte Público de la Comunidad de Madrid**:

- Solicitud de **cita previa** en oficinas de gestión de la tarjeta.
- Solicitud de trámite **presencial** y **telemático**.
- Preparación de la **entrega inmediata** de la tarjeta (digital de demostración con QR y opción de tarjeta física).
- Gestión de **extravío/robo**: bloqueo preparado, reposición y traslado de saldo y abono.
- **Todos los métodos de identificación** contemplados en el portal: certificado digital/eDNI (NFC), Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, usuario/contraseña y sello electrónico o representación.
- Consulta de billetes, abonos por franja de edad y descuentos por discapacidad y familia numerosa.

> [!IMPORTANT]
> Este proyecto **no pide ni almacena contraseñas** y los códigos que genera (`CITA-`, `TRAMITE-`, `EXT-`, `TTP-MAD-DEMO-`) son **de demostración**. Para tramitar de verdad, confirma siempre en el portal oficial de la Comunidad de Madrid:
> https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico

## Estado

| Plataforma | Tecnología | Ruta | Probado |
|---|---|---|---|
| Windows | .NET 10 (C#) | `Scrippts/dotnet/Windows/FacilitadorWindows` | Compila y `selftest` OK |
| Linux | .NET 10 (C#) | `Scrippts/dotnet/Linux/FacilitadorLinux` | Compila y `selftest` OK |
| Linux / portable | Java 17+ | `Scrippts/java/Facilitador.java` | Compila y `selftest` OK |
| macOS | .NET 10 (C#) | `Scrippts/dotnet/macOS/FacilitadorMacOS` | Compila |
| macOS | Flutter | `Scrippts/flutter` | Código fuente listo para `flutter build macos` |
| iOS | Flutter | `Scrippts/flutter` | Código fuente listo para `flutter build ipa` |
| Android | Flutter | `Scrippts/flutter` | Código fuente listo para `flutter build apk` |
| Cualquiera | Python 3 estándar | `Scrippts/python/facilitador.py` | `unittest` OK |

> No se incluyen `.ipa` ni APK firmados: requieren certificados Apple y keystore de Android propios. Las releases entregan el proyecto Flutter y scripts de construcción.

## Uso rápido

### Python (sin dependencias)

```bash
python3 Scrippts/python/facilitador.py --json metodos
python3 Scrippts/python/facilitador.py --json cita \
  --documento 12345678Z --metodo clave-pin --fecha 2099-01-15 --hora 10:30
python3 Scrippts/python/facilitador.py --json tramite --modo telematico \
  --documento 12345678Z --metodo certificado-digital --entrega-inmediata
python3 Scrippts/python/facilitador.py --json extravio \
  --documento 12345678Z --metodo clave-movil --numero-tarjeta TTP000123
python3 Scrippts/python/facilitador.py menu
```

### .NET (Windows / Linux / macOS)

```bash
dotnet run --project Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj -- \
  --json selftest
dotnet run --project Scrippts/dotnet/Windows/FacilitadorWindows/FacilitadorWindows.csproj -- \
  cita --documento 12345678Z --metodo clave-permanente
dotnet run --project Scrippts/dotnet/macOS/FacilitadorMacOS/FacilitadorMacOS.csproj -- \
  --json billetes
```

### Java

```bash
cd Scrippts/java
javac Facilitador.java
java Facilitador --json selftest
java Facilitador --json entrega --documento 12345678Z --soporte fisica --seed prueba
```

### iOS / Android / macOS con Flutter

```bash
cd Scrippts/flutter
flutter create --project-name lenador_adrianbot_transporte \
  --platforms=ios,android,macos .
flutter pub get
flutter run -t lib/main.dart
flutter build apk --release      # Android
flutter build ipa --release      # iOS (macOS + Xcode)
flutter build macos --release    # macOS
```

## Documentación

- [Índice de idiomas](docs/INDICE.md)
- Español: [README](docs/es/README.md) · [Guía didáctica](docs/es/GUIA.md) · [Billetes y abonos](docs/es/TRANSPORTE.md)
- English: [README](docs/en/README.md) · [Guide](docs/en/GUIA.md) · [Tickets](docs/en/TRANSPORTE.md)
- Bable: [README](docs/ast/README.md) · [Guía](docs/ast/GUIA.md) · [Transporte](docs/ast/TRANSPORTE.md)
- Andaluz: [README](docs/and/README.md) · [Guía](docs/and/GUIA.md) · [Transporte](docs/and/TRANSPORTE.md)
- Valencià: [README](docs/va/README.md) · [Guia](docs/va/GUIA.md) · [Transport](docs/va/TRANSPORTE.md)
- Euskara: [README](docs/eu/README.md) · [Gida](docs/eu/GUIA.md) · [Txartelak](docs/eu/TRANSPORTE.md)
- Deutsch: [README](docs/de/README.md) · [Anleitung](docs/de/GUIA.md) · [Tickets](docs/de/TRANSPORTE.md)
- Marruecí (Darija): [README](docs/ary/README.md) · [Guía](docs/ary/GUIA.md) · [Transporte](docs/ary/TRANSPORTE.md)
- العربية: [README](docs/ar/README.md) · [الدليل](docs/ar/GUIA.md) · [التذاكر](docs/ar/TRANSPORTE.md)

Los archivos raíz `Guide_didactica.md` y `Descripcion_transporte.md` son los equivalentes en español; las versiones traducidas están en `docs/<idioma>/`.

## Pruebas

```bash
python3 -m unittest discover -s tests -v
python3 Scrippts/python/facilitador.py --json selftest
dotnet build Scrippts/dotnet/Windows/FacilitadorWindows/FacilitadorWindows.csproj
dotnet build Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj
dotnet build Scrippts/dotnet/macOS/FacilitadorMacOS/FacilitadorMacOS.csproj
(cd Scrippts/java && javac Facilitador.java && java Facilitador --json selftest)
```

Un único comando: `bash tests/run_all_tests.sh`.

## Mirror bidireccional

- GitHub: `https://github.com/BENDER35/le-ador-adrianbot-transporte-tarjeta-madrid`
- GitLab: `https://gitlab.com/BENDER_5000/le-ador-adrianbot-transporte-tarjeta-madrid`

La sincronización automática bidireccional **activa** se realiza con:

- `scripts/sync_mirror_auto.sh`: toma los tokens ya autenticados de `gh` y `glab` y llama a `scripts/sync_mirror.sh`. Está programado para ejecutarse cada 15 minutos en este entorno y empuja ramas y etiquetas en ambos sentidos.
- `scripts/sync_mirror.sh`: sincronización manual; empuja `refs/heads/*` y `refs/tags/*` (no refs remotos ocultos).
- `.gitlab-ci.yml`: job adicional GitLab → GitHub. En esta cuenta GitLab.com la cuota de CI está agotada (`ci_quota_exceeded`), por lo que el programador local es el mecanismo operativo.
- `tools/mirror-a-gitlab.yml.example`: plantilla GitHub Actions → GitLab. Se copia a `.github/workflows/mirror-a-gitlab.yml` cuando el token de GitHub tenga el permiso `workflow` (el token usado aquí no lo tiene, por lo que no se activó).

El bucle se corta solo: un push sin cambios no dispara nuevas ejecuciones. Para sincronizar a mano:

```bash
bash scripts/sync_mirror_auto.sh
```

## Releases

Las releases incluyen:

- `le-ador-adrianbot-source.zip` · `.tar.gz`
- `le-ador-adrianbot-windows-net10.zip` (+ `FacilitadorWindows.exe`)
- `le-ador-adrianbot-linux-net10.zip` (+ `FacilitadorLinux`)
- `le-ador-adrianbot-linux-java.zip` (+ `Facilitador.jar`)
- `le-ador-adrianbot-macos-net10.zip`
- `le-ador-adrianbot-ios-flutter.zip`
- `le-ador-adrianbot-android-flutter.zip`

## Licencia

MIT. Consulta [LICENSE](LICENSE).

---

## Versión para Linux de bajos recursos / equipos antiguos (release aparte)

Se publica una release separada **`v2026.12.20-lowres`** pensada para equipos con pocos recursos o hardware antiguo.

### Artefactos (según el proyecto)
- `*-linux-portable.zip` / `.tar.gz`: paquete portable para Linux (scripts/JAR/binarios incluidos cuando aplica).
- `*_all.deb` / `*_amd64.deb`: paquete Debian/Ubuntu.
- `*-windows-x64.zip`: ejecutable/paquete para Windows x64 (cuando aplica).
- `*-linux-x64.zip`, `*-linux-arm64.zip`, `*-linux-armhf.zip`: binarios Linux (cuando aplica).
- `*.jar`: ejecutable Java (requiere JRE 8+), opción ligera para equipos antiguos.

### Recomendaciones para equipos antiguos / bajos recursos
- Preferir el binario/script/ JAR más simple (menor RAM/CPU).
- En Linux usar `.deb` o el paquete portable `.tar.gz`.
- Evitar modos con historial completo o ejecución paralela masiva; usar opciones de límite cuando existan.
- No requiere GPU ni servicios en segundo plano.
