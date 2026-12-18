# Leñador Adrian-Bot Modo Facilitador del Transporte Público Renfe-Metro de la Comunidad de Madrid

## Descripción general

**Leñador Adrian-Bot** es una aplicación multiplataforma diseñada para facilitar la solicitud y gestión de la tarjeta de transporte público de la Comunidad de Madrid, permitiendo:

- Solicitud de trámite **presencial** y **telemático**.
- Solicitud de **cita previa** para acceder a las oficinas de gestión de la tarjeta.
- Entrega **instantánea** de la tarjeta (digital o física).
- Soporte de todos los métodos de identificación en la web de la tarjeta de transporte.
- Gestión de **extravío** de la tarjeta.

El programa está organizado en varias versiones según el sistema operativo y lenguaje de programación:

- **Versión Windows** en .NET (C#)
- **Versión Linux** en .NET (C#)
- **Versión Linux** en Java
- **Versión macOS** (modo gráfico / consola)
- **Versión iOS** (Swift / Flutter)
- **Versión Android** (Kotlin / Flutter)

## Índice de secciones

1. [Guía didáctica](Guide_didactica.md)
2. [Descripción de billetes y abonos](Descripcion_transporte.md)
3. [Cómo compilar y ejecutar](#compilaci-n-y-ejecuci-n)
4. [Mirrors en GitHub y GitLab](#mirrors-en-github-y-gitlab)
5. [Descargas (release zip)](README.md#release-zip)

---

## Compilación y ejecución

### .NET (Windows)

```bash
cd leñador-adrianbot/Scrippts/dotnet/Windows
dotnet restore
dotnet run
```

### .NET (Linux)

```bash
cd leñador-adrianbot/Scrippts/dotnet/Linux
dotnet restore
dotnet run
```

### Java (Linux / Cross-platform)

```bash
cd leñador-adrianbot/Scrippts/java
javac Facilitador.java
java Facilitador
```

### macOS (consola .NET)

```bash
cd leñador-adrianbot/Scrippts/dotnet/macOS
dotnet restore
dotnet run
```

### iOS / Android (Flutter)

```bash
cd leñador-adrianbot/Scrippts/flutter
flutter pub get
flutter run   # para iOS o Android conectado
```

---

## Mirrors

- **GitHub**: `https://github.com/tu-usuario/leñador-adrianbot`
- **GitLab**: `https://gitlab.com/tu-usuario/leñador-adrianbot`

El mirror es **bidireccional**: los cambios realizados en uno se replican automáticamente al otro. Se utiliza un webhook y un script `sync_mirror.sh` que se ejecuta cada X minutos.

---

## Release (zip)

Puedes descargar la última versión compilada en formato zip desde la sección *Releases* del repositorio. Incluye todas las versiones de la aplicación para las plataformas soportadas.

---

### Idiomas soportados

- Español
- English
- Bable
- Andaluz
- Valencià
- Euskera
- Alemán
- Marroquí (Darija)
- Árabe

Cada archivo de documentación incluye traducciones en estos idiomas.

