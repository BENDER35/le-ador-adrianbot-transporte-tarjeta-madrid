# Guía Didáctica de Leñador Adrian-Bot

## Introducción

Esta guía te explicará cómo utilizar **Leñador Adrian-Bot** para gestionar tu tarjeta de transporte público de la Comunidad de Madrid, solicitar cita previa y resolver incidencias como el extravío.

## Idiomas soportados

- Español
- English
- Bable
- Andaluz
- Valencià
- Euskera
- Alemán
- Marroquí (Darija)
- Árabe

Selecciona tu idioma preferido en el menú de configuración.

## Pasos principales

### 1. Instalación

#### En Windows (.NET)

1. Asegúrate de tener instalado .NET 8 SDK.
2. Clona el repositorio: `git clone https://github.com/tu-usuario/leñador-adrianbot.git`
3. Abre la solución `Facilitador.sln` en Visual Studio 2022 o con `dotnet`.
4. Ejecuta: `dotnet run`.

#### En Linux (.NET o Java)

Para .NET:
```bash
sudo apt-get update
sudo apt-get install -y dotnet-sdk-8.0
cd leñador-adrianbot
dotnet restore
dotnet run
```

Para Java:
```bash
sudo apt-get install -y default-jdk
cd leñador-adrianbot/java
javac Facilitador.java
java Facilitador
```

#### En macOS

Igual que Linux con .NET SDK o bien usar Homebrew:
```bash
brew install dotnet8
```

#### En iOS / Android (Flutter)

1. Instala Flutter siguiendo la guía oficial.
2. Clona el repo y entra en la carpeta `flutter`.
3. Ejecuta `flutter pub get` y luego `flutter run` con tu dispositivo conectado.

### 2. Solicitud de cita previa

1. Abre la aplicación y ve a la sección **"Cita Previa"**.
2. Selecciona la oficina de gestión de la tarjeta (por ejemplo, "Oficina Central Madrid").
3. Elige fecha y hora disponible.
4. Confirma tus datos de identificación (DNI/NIE, número de teléfono, correo electrónico).
5. Recibirás un correo de confirmación con el código de cita.

### 3. Solicitud de trámite (presencial o telemático)

- **Presencial**: Tras obtener la cita, acude a la oficina con la documentación requerida (DNI, comprobante de residencia, foto).
- **Telemático**: La aplicación rellena automáticamente los formularios web usando los métodos de identificación admitidos (certificado digital, cl@ve, usuario y contraseña, etc.). Al finalizar, se genera un código de seguimiento y, si lo deseas, se solicita la entrega instantánea de la tarjeta digital.

### 4. Entrega instantánea de la tarjeta

- Una vez aprobado el trámite, la aplicación muestra un código QR / código de barras que puede ser escaneado en los validadores.
- También puedes solicitar la tarjeta física, que te será enviada a tu domicilio en un plazo de 2-3 días hábiles.

### 5. Gestión de extravío

Si pierdes tu tarjeta:

1. Dentro de la app, selecciona **"Extravío / Robo"**.
2. Ingresa tus datos de identificación y el número de serie antiguo (si lo tienes).
3. La aplicación bloqueará la tarjeta perdida y solicitará una nueva de forma inmediata.
4. Se te ofrecerá la opción de transferir el saldo y abonos a la nueva tarjeta.

### 6. Consultas de billetes y abonos

La sección **"Billetes y Abonos"** muestra:

- Tipos de billete único, 10-trip, tarjeta día, etc.
- Abonos por rango de edad (adulto, joven, senior, niño).
- Descuentos especiales para personas con discapacidad y familia numerosa.
- Validez y zonas geográficas.

### 7. Configuración de métodos de identificación

En la sección **"Identificación"** puedes añadir y gestionar:

- Certificado digital (firma electrónica).
- Cl@ve (clave permanente, registrada, o móvil).
- Usuario y contraseña del portal de la Comunidad de Madrid.
- Tarjeta de identidad electrónica (eDNI) con lector NFC.

La aplicación validará automáticamente el método seleccionado al conectar con la web de la tarjeta de transporte.

### 8. Ayuda y soporte

- Accede a la sección de **FAQ** dentro de la aplicación.
- Contacta mediante el formulario de soporte o al número de atención al cliente.
- Puedo reportar bugs o sugerir nuevas funciones en el repositorio de GitHub.

## Consejos rápidos

- Siempre mantén tu aplicación actualizada para tener los últimos métodos de seguridad.
- Si cambias de dispositivo, usa la función **"Respaldo / Restaurar"** para migrar tus datos.
- Para personas con discapacidad o familia numerosa, verifica los descuentos aplicables antes de solicitar un abono.

---

### Versiones en otros idiomas

Cada sección de esta guía está disponible en los idiomas listados arriba. Cambia el idioma en el menú principal para ver la traducción correspondiente.

