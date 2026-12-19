# Leñador Adrian-Bot · Modo facilitador del transporte público Renfe-Metro de la Comunidad de Madrid

Herramienta multiplataforma pa preparal la **cita previa**, el trámite **presencial o telemático**, la **entrega instantánea** de la tarjeta de transporte y el **extravío o robo**.

## Lo que hace
- Cita previa en las oficinas de gestión de la Tarjeta de Transporte Público.
- Trámite presencial (documentos) y telemático (códigos de seguimiento de muestra).
- Entrega instantánea: tarjeta digital de muestra con QR y opción de tarjeta física.
- Extravío/robo: bloqueo preparao, tarjeta nueva y traspaso de saldo y abono.
- Métodos d'identificación: certificado digital/eDNI, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, usuario/contraseña y sellu electrónicu.

## Importante
Este programa **no pide ni guarda contraseñas** y los códigos son de **muestra**. Pa tramital de verdá, confirma en el portal oficial:
https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico

## Versiones
Windows (.NET 10), Linux (.NET 10 y Java), macOS (.NET 10 y Flutter), iOS y Android (Flutter).

## Prueba rápida
```bash
python3 Scrippts/python/facilitador.py --json selftest
dotnet run --project Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj -- --json selftest
cd Scrippts/java && javac Facilitador.java && java Facilitador --json selftest
```

## Espejo y release
GitHub y GitLab se sincronizan en los dos sentidos con GitHub Actions y GitLab CI. Las releases traen ZIP por plataforma, ejecutables .NET y `Facilitador.jar`.
