# Leñador Adrian-Bot · Modo facilitador del transporte público Renfe-Metro de la Comunidad de Madrid

Aplicación multiplataforma de apoyo para preparar la **solicitud de cita previa**, el **trámite presencial o telemático**, la **entrega inmediata** de la tarjeta de transporte público y la **gestión de extravío o robo**.

## Funciones
- Cita previa en oficinas de gestión de la Tarjeta de Transporte Público.
- Trámite presencial (lista de documentación) y telemático (pasos y códigos de seguimiento de demostración).
- Entrega inmediata: tarjeta digital de demostración con QR y opción de tarjeta física.
- Extravío/robo: bloqueo preparado, nueva tarjeta y traslado de saldo y abono.
- Métodos de identificación: certificado digital/eDNI, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, usuario/contraseña y sello electrónico.

## Importante
Este programa **no pide ni guarda contraseñas** y los códigos que genera son de **demostración**. Para tramitar de verdad, confirma siempre en el portal oficial:
https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico

## Versiones
- Windows: .NET 10 (`Scrippts/dotnet/Windows`)
- Linux: .NET 10 (`Scrippts/dotnet/Linux`) y Java (`Scrippts/java`)
- macOS: .NET 10 (`Scrippts/dotnet/macOS`) y Flutter
- iOS y Android: Flutter (`Scrippts/flutter`)

## Prueba rápida
```bash
python3 Scrippts/python/facilitador.py --json selftest
dotnet run --project Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj -- --json selftest
cd Scrippts/java && javac Facilitador.java && java Facilitador --json selftest
```

## Mirror y release
GitHub y GitLab se sincronizan en ambos sentidos mediante GitHub Actions y GitLab CI. Las releases incluyen ZIP por plataforma, ejecutables .NET y `Facilitador.jar`.
