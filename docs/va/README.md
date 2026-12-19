# Leñador Adrian-Bot · Mode facilitador del transport públic Renfe-Metro de la Comunitat de Madrid

Aplicació multiplataforma per a preparar la **cita prèvia**, el tràmit **presencial o telemàtic**, l'**entrega instantània** de la targeta de transport i la **pèrdua o robatori**.

## Funcions
- Cita prèvia a les oficines de gestió de la Targeta de Transport Públic.
- Tràmit presencial (documentació) i telemàtic (codi de seguiment de mostra).
- Entrega instantània: targeta digital de mostra amb QR i opció de targeta física.
- Pèrdua/robatori: bloqueig preparat, targeta nova i traspàs de saldo i abonament.
- Mètodes d'identificació: certificat digital/eDNI, Cl@ve PIN, Cl@ve Permanent, Cl@ve Mòbil, usuari/contrasenya i segell electrònic.

## Important
Este programa **no demana ni guarda contrasenyes**; els codis són de **mostra**. Per tramitar de debò, confirma al portal oficial:
https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico

## Versions
Windows (.NET 10), Linux (.NET 10 i Java), macOS (.NET 10 i Flutter), iOS i Android (Flutter).

## Prova ràpida
```bash
python3 Scrippts/python/facilitador.py --json selftest
dotnet run --project Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj -- --json selftest
cd Scrippts/java && javac Facilitador.java && java Facilitador --json selftest
```

## Mirall i release
GitHub i GitLab se sincronitzen en els dos sentits amb GitHub Actions i GitLab CI. Les releases inclouen ZIP per plataforma, executables .NET i `Facilitador.jar`.
