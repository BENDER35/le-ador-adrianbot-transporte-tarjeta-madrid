# Leñador Adrian-Bot · Mode mâ3wna d l-transport l-3omomi (Renfe-Metro, Madrid)

Programm b-hzayt l-platformat bach i-jahhez **l-mot3ad l-3la cita**, l-**izapide b-l-7dor wla b-l-internet**, **l-taslîm f wa9t** d l-kart d transport, w **l-7yân w s-sar9**.

## L-khdma
- Cita f l-makâtib d tadbir l-kart d transport.
- Izapide b-l-7dor (wra7) w b-l-internet (kodwât d tajriba).
- Taslîm f wa9t: kart digitaliya d tajriba b QR w ikhtiyar kart fizikiya.
- L-7yân/s-sar9: blocage, kart jdida w naql d l-balance w l-abonnement.
- Tariqat d l-ta3rif: chahada digitaliya/eID, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, user/password w sello electrónico.

## Muhimm
Hada l-programm **ma kaytlab wla kaykhzen khatar l-3bor**; l-kodwât dyalo **tajribiyin**. L-izapide l-7a9iqi f l-portal l-rasmi:
https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico

## L-versionat
Windows (.NET 10), Linux (.NET 10 w Java), macOS (.NET 10 w Flutter), iOS w Android (Flutter).

## Tajriba sri3a
```bash
python3 Scrippts/python/facilitador.py --json selftest
dotnet run --project Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj -- --json selftest
cd Scrippts/java && javac Facilitador.java && java Facilitador --json selftest
```

## Mirror w release
GitHub w GitLab kaytajam3o b-jiha w jiha b GitHub Actions w GitLab CI. L-release fih ZIP kull platforma, executables .NET w `Facilitador.jar`.
