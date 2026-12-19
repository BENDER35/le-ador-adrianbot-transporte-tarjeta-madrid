# Leñador Adrian-Bot · Public Transport Facilitator Mode (Renfe-Metro, Madrid)

Cross-platform helper to prepare an **appointment request**, an **in-person or online application**, **instant card delivery** and **lost/stolen card handling** for the Madrid public transport card.

## Features
- Appointment at transport card management offices.
- In-person checklist and online application with demo tracking codes.
- Instant delivery: demo digital card with QR code plus physical-card option.
- Lost/stolen card: prepared block, replacement and balance/pass transfer.
- Identification methods: digital certificate/eID, Cl@ve PIN, Cl@ve Permanent, Cl@ve Mobile, portal user/password and electronic seal.

## Important
This program **never asks for or stores passwords** and its codes are **for demonstration only**. Complete the real procedure at the official portal:
https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico

## Versions
- Windows: .NET 10 · Linux: .NET 10 and Java · macOS: .NET 10 and Flutter · iOS/Android: Flutter.

## Quick test
```bash
python3 Scrippts/python/facilitador.py --json selftest
dotnet run --project Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj -- --json selftest
cd Scrippts/java && javac Facilitador.java && java Facilitador --json selftest
```

## Mirror and release
GitHub and GitLab mirrors sync both ways via GitHub Actions and GitLab CI. Releases include per-platform ZIPs, .NET executables and `Facilitador.jar`.
