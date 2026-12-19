# Leñador Adrian-Bot · Garraio publikoa errazteko modua (Renfe-Metro, Madrilgo Erkidegoa)

Plataforma anitzeko aplikazioa, **hitordua eskatzeko**, **aurrez aurreko zein telematikoko izapidea**, **berehalako txartel-entrega** eta **txartelaren galera/lapurreta** kudeatzeko.

## Eginbideak
- Garraio-txartela kudeatzeko bulegoetan hitordua eskatzea.
- Aurrez aurreko izapidea (dokumentuen zerrenda) eta telematikoa (demo jarraipen-kodeak).
- Berehalako entrega: demo txartel digitala QRrekin eta txartel fisikoaren aukera.
- Galera/lapurreta: blokeoa, ordezko txartela eta saldo/abonu transferentzia prestatzen dira.
- Identifikazio-metodoak: ziurtagiri digitala/eNAN, Cl@ve PIN, Cl@ve Iraunkorra, Cl@ve Mugikorra, erabiltzaia/pasahitza eta zigilu elektronikoa.

## Garrantzitsua
Programa honek **ez du pasahitzik eskatzen ezta gordetzen**; sortutako kodeak **demo** dira. Benetako izapidea egiteko, erabili atari ofiziala:
https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico

## Bertsioak
Windows (.NET 10), Linux (.NET 10 eta Java), macOS (.NET 10 eta Flutter), iOS eta Android (Flutter).

## Proba azkarra
```bash
python3 Scrippts/python/facilitador.py --json selftest
dotnet run --project Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj -- --json selftest
cd Scrippts/java && javac Facilitador.java && java Facilitador --json selftest
```

## Ispilua eta release
GitHub eta GitLab bi norabidetan sinkronizatzen dira GitHub Actions eta GitLab CI bidez. Releaseek plataforma bakoitzeko ZIPak, .NET exekutagarriak eta `Facilitador.jar` dituzte.
