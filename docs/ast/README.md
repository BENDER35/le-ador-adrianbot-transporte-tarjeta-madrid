# Leñador Adrian-Bot · Mode facilitador del tresporte públicu Renfe-Metro de la Comunidá de Madrid

Aplicación multiplataforma pa preparar la **cita previa**, el trámite **presencial o telemáticu**, la **entrega instantánea** de la tarxeta de tresporte y l'**extravíu o robu**.

## Funciones
- Cita previa nes oficines de xestión de la Tarxeta de Tresporte Públicu.
- Trámite presencial (documentos) y telemáticu (códigos de seguimientu de muestra).
- Entrega instantánea: tarxeta dixital de muestra con QR y opción de tarxeta física.
- Extravíu/robu: bloquéu preparáu, nueva tarxeta y treslláu de saldu y abonu.
- Métodos d'identificación: certificáu dixital/eDNI, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, usuariu/contraseña y sellu electrónicu.

## Importante
Esti programa **non pide nin guarda contraseñes**; los códigos son de **muestra**. Pa tramitar de verdá, confirma nel portal oficial:
https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico

## Versiones
Windows (.NET 10), Linux (.NET 10 y Java), macOS (.NET 10 y Flutter), iOS y Android (Flutter).

## Prueba rápida
```bash
python3 Scrippts/python/facilitador.py --json selftest
dotnet run --project Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj -- --json selftest
cd Scrippts/java && javac Facilitador.java && java Facilitador --json selftest
```

## Espeyu y release
GitHub y GitLab sincronicen en dambos sentidos con GitHub Actions y GitLab CI. Les releases inclúin ZIP por plataforma, executables .NET y `Facilitador.jar`.
