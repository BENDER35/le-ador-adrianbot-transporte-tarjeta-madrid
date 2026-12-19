# Leñador Adrian-Bot · Modus „Erleichterung des ÖPNV“ (Renfe-Metro, Madrid)

Plattformübergreifendes Hilfsprogramm für **Terminvereinbarung**, **Antrag vor Ort oder online**, **sofortige Ausstellung** der Verkehrskarte und **Verlust/Diebstahl**.

## Funktionen
- Termin in den Verwaltungsbüros der Verkehrskarte.
- Antrag vor Ort (Dokumentenliste) und online (Demo-Verfolgungscodes).
- Sofortige Ausstellung: demo digitale Karte mit QR sowie Option für die physische Karte.
- Verlust/Diebstahl: vorbereitete Sperrung, Ersatzkarte und Übertragung von Guthaben/Abo.
- Identifizierung: digitales Zertifikat/eID, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, Benutzername/Passwort und elektronisches Siegel.

## Wichtig
Dieses Programm **fragt keine Passwörter ab und speichert sie nicht**; die Codes sind **nur zur Demonstration**. Für den echten Antrag immer das offizielle Portal nutzen:
https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico

## Versionen
Windows (.NET 10), Linux (.NET 10 und Java), macOS (.NET 10 und Flutter), iOS/Android (Flutter).

## Schnelltest
```bash
python3 Scrippts/python/facilitador.py --json selftest
dotnet run --project Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj -- --json selftest
cd Scrippts/java && javac Facilitador.java && java Facilitador --json selftest
```

## Spiegelung und Release
GitHub und GitLab werden über GitHub Actions und GitLab CI bidirektional synchronisiert. Releases enthalten ZIPs pro Plattform, .NET-Executables und `Facilitador.jar`.
