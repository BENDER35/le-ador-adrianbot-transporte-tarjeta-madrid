#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera README, guía didáctica y descripción tarifaria en 9 idiomas."""

from __future__ import annotations

import pathlib

RAIZ = pathlib.Path(__file__).resolve().parents[1]
DOCS = RAIZ / "docs"

PORTAL = "https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico"

IDIOMAS: dict[str, dict[str, str]] = {
    "es": {
        "nombre": "Español",
        "readme": """# Leñador Adrian-Bot · Modo facilitador del transporte público Renfe-Metro de la Comunidad de Madrid

Aplicación multiplataforma de apoyo para preparar la **solicitud de cita previa**, el **trámite presencial o telemático**, la **entrega inmediata** de la tarjeta de transporte público y la **gestión de extravío o robo**.

## Funciones
- Cita previa en oficinas de gestión de la Tarjeta de Transporte Público.
- Trámite presencial (lista de documentación) y telemático (pasos y códigos de seguimiento de demostración).
- Entrega inmediata: tarjeta digital de demostración con QR y opción de tarjeta física.
- Extravío/robo: bloqueo preparado, nueva tarjeta y traslado de saldo y abono.
- Métodos de identificación: certificado digital/eDNI, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, usuario/contraseña y sello electrónico.

## Importante
Este programa **no pide ni guarda contraseñas** y los códigos que genera son de **demostración**. Para tramitar de verdad, confirma siempre en el portal oficial:
{PORTAL}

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
""",
        "guia": """# Guía didáctica · Español

1. **Identificación**: elige certificado digital/eDNI, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, usuario/contraseña o sello electrónico. Las credenciales se introducen en el portal oficial, nunca en este programa.
2. **Cita previa**: selecciona oficina, fecha (`AAAA-MM-DD`) y hora (`HH:MM`). Anota el código `CITA-...` y confirma en la web oficial.
3. **Trámite presencial**: reúne DNI/NIE, justificante de domicilio y foto; acude a la oficina con la cita.
4. **Trámite telemático**: elige el método de identificación, genera el código `TRAMITE-...` y completa el formulario en la web oficial.
5. **Entrega inmediata**: se muestra un QR de demostración. Para tarjeta física, indica la opción y confirma plazos en el portal.
6. **Extravío/robo**: aporta DNI/NIE y, si lo tienes, número de tarjeta; se prepara el bloqueo, la reposición y el traslado de saldo. Para bloquear de verdad usa el teléfono oficial.
7. **Billetes y abonos**: consulta `TRANSPORTE.md` antes de elegir abono por edad, discapacidad o familia numerosa.

Portal oficial: {PORTAL}

Aviso: es una herramienta de apoyo; no sustituye a la administración ni genera títulos válidos para viajar.
""",
        "transporte": """# Billetes, abonos y descuentos · Comunidad de Madrid

## Billetes
| Billete | Uso |
|---|---|
| Sencillo | Un viaje en Metro, autobús o Cercanías. |
| 10 viajes | Diez validaciones; conviene comparar con abono. |
| Tarjeta Día | Viajes ilimitados en un día natural. |
| Aeropuerto | Suplemento para T1-T2-T3 y T4. |
| Por zonas | Zonas A, B1, B2, C1, C2. |

## Abonos por edad
| Rango | Abono | Condición orientativa |
|---|---|---|
| 0-4 años | Infantil | Gratis con adulto titular. |
| 5-17 años | Joven/escolar | Tarifa reducida con acreditación. |
| 18-64 años | Adulto | Tarifa general por zonas. |
| 65 o más | Senior | 50 % de descuento sobre adulto. |

## Descuentos especiales
- **Discapacidad**: certificado ≥ 33 %; tarifa reducida, consultar porcentaje vigente.
- **Familia numerosa**: título general o especial; descuento según categoría y vigencia.

Los precios cambian por periodo y zonas; verifica siempre en {PORTAL}.
""",
    },
    "en": {
        "nombre": "English",
        "readme": """# Leñador Adrian-Bot · Public Transport Facilitator Mode (Renfe-Metro, Madrid)

Cross-platform helper to prepare an **appointment request**, an **in-person or online application**, **instant card delivery** and **lost/stolen card handling** for the Madrid public transport card.

## Features
- Appointment at transport card management offices.
- In-person checklist and online application with demo tracking codes.
- Instant delivery: demo digital card with QR code plus physical-card option.
- Lost/stolen card: prepared block, replacement and balance/pass transfer.
- Identification methods: digital certificate/eID, Cl@ve PIN, Cl@ve Permanent, Cl@ve Mobile, portal user/password and electronic seal.

## Important
This program **never asks for or stores passwords** and its codes are **for demonstration only**. Complete the real procedure at the official portal:
{PORTAL}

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
""",
        "guia": """# User guide · English

1. **Identification**: choose digital certificate/eID, Cl@ve PIN, Cl@ve Permanent, Cl@ve Mobile, user/password or electronic seal. Credentials belong in the official portal, never in this tool.
2. **Appointment**: pick office, date (`YYYY-MM-DD`) and time (`HH:MM`). Save the `CITA-...` code and confirm online.
3. **In-person application**: bring ID, proof of address and photo; attend with your appointment.
4. **Online application**: choose the identification method, generate the `TRAMITE-...` code and fill the official web form.
5. **Instant delivery**: a demo QR is shown. Choose the physical card option and confirm delivery times on the portal.
6. **Lost/stolen card**: provide ID and, if known, card number. Blocking, replacement and balance transfer are prepared; use the official phone line for a real block.
7. **Tickets and passes**: read `TRANSPORTE.md` before choosing by age, disability or large-family status.

Official portal: {PORTAL}

Note: this is a support tool; it does not replace the administration or issue travel-valid titles.
""",
        "transporte": """# Tickets, passes and discounts · Madrid

## Tickets
| Ticket | Use |
|---|---|
| Single | One trip on Metro, bus or commuter rail. |
| 10 trips | Ten validations; compare with a pass. |
| Day pass | Unlimited trips in one calendar day. |
| Airport | Supplement for T1-T2-T3 and T4. |
| By zone | Zones A, B1, B2, C1, C2. |

## Passes by age
| Range | Pass | Indicative condition |
|---|---|---|
| 0-4 | Child | Free with a paying adult. |
| 5-17 | Young/student | Reduced fare with proof. |
| 18-64 | Adult | Standard zoned fare. |
| 65+ | Senior | 50 % off the adult fare. |

## Special discounts
- **Disability**: certificate ≥ 33 %; reduced fare, check the current percentage.
- **Large family**: general or special title; discount depends on category and validity.

Fares change by period and zone; always check {PORTAL}.
""",
    },
    "ast": {
        "nombre": "Bable / Asturianu",
        "readme": """# Leñador Adrian-Bot · Mode facilitador del tresporte públicu Renfe-Metro de la Comunidá de Madrid

Aplicación multiplataforma pa preparar la **cita previa**, el trámite **presencial o telemáticu**, la **entrega instantánea** de la tarxeta de tresporte y l'**extravíu o robu**.

## Funciones
- Cita previa nes oficines de xestión de la Tarxeta de Tresporte Públicu.
- Trámite presencial (documentos) y telemáticu (códigos de seguimientu de muestra).
- Entrega instantánea: tarxeta dixital de muestra con QR y opción de tarxeta física.
- Extravíu/robu: bloquéu preparáu, nueva tarxeta y treslláu de saldu y abonu.
- Métodos d'identificación: certificáu dixital/eDNI, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, usuariu/contraseña y sellu electrónicu.

## Importante
Esti programa **non pide nin guarda contraseñes**; los códigos son de **muestra**. Pa tramitar de verdá, confirma nel portal oficial:
{PORTAL}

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
""",
        "guia": """# Guía didáctica · Bable

1. **Identificación**: ellige certificáu dixital/eDNI, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, usuariu/contraseña o sellu electrónicu. Les credenciales metense nel portal oficial, nunca equí.
2. **Cita previa**: escueyi oficina, data (`AAAA-MM-DD`) y hora (`HH:MM`). Anota'l códigu `CITA-...` y confirma na web.
3. **Trámite presencial**: lleva DNI/NIE, xustificante de domiciliu y foto; acude a la oficina cola cita.
4. **Trámite telemáticu**: ellige'l métodu, xenera'l códigu `TRAMITE-...` y rellena'l formulariu oficial.
5. **Entrega instantánea**: amuésase un QR de muestra. Pa tarxeta física, confirma los plazos nel portal.
6. **Extravíu/robu**: da'l DNI/NIE y, si lo tienes, el númberu de tarxeta; prepárase bloquéu, reposición y treslláu de saldu. Pa bloquiar de verdá, usa'l teléfonu oficial.
7. **Billetes y abonos**: llee `TRANSPORTE.md` primero d'escoyer abonu por edá, discapacidá o familia numberosa.

Portal oficial: {PORTAL}

Avisu: ferramienta d'ayuda; non sustitúi a l'alministración nin da títulos válidos pa viaxar.
""",
        "transporte": """# Billetes, abonos y descuentos · Bable

## Billetes
| Billete | Usu |
|---|---|
| Senciellu | Un viaxe en Metro, autobús o Cercaníes. |
| 10 viaxes | Diez validaciones; compara col abonu. |
| Tarxeta Día | Viaxes ilimitaos nun día natural. |
| Aeropuertu | Suplementu pa T1-T2-T3 y T4. |
| Por zones | Zones A, B1, B2, C1, C2. |

## Abonos por edá
| Rango | Abonu | Condición |
|---|---|---|
| 0-4 años | Infantil | Gratis con adultu titular. |
| 5-17 años | Mozo/escolar | Tarifa reducida con acreditación. |
| 18-64 años | Adultu | Tarifa xeneral por zones. |
| 65 o más | Senior | 50 % de descuentu sobre adultu. |

## Descuentos especiales
- **Discapacidá**: certificáu ≥ 33 %; tarifa reducida, consulta'l porcentaxe vixente.
- **Familia numberosa**: títulu xeneral o especial; descuentu según categoría.

Los precios camuden por periodu y zones; verifica siempre en {PORTAL}.
""",
    },
    "and": {
        "nombre": "Andaluz",
        "readme": """# Leñador Adrian-Bot · Modo facilitador del transporte público Renfe-Metro de la Comunidad de Madrid

Herramienta multiplataforma pa preparal la **cita previa**, el trámite **presencial o telemático**, la **entrega instantánea** de la tarjeta de transporte y el **extravío o robo**.

## Lo que hace
- Cita previa en las oficinas de gestión de la Tarjeta de Transporte Público.
- Trámite presencial (documentos) y telemático (códigos de seguimiento de muestra).
- Entrega instantánea: tarjeta digital de muestra con QR y opción de tarjeta física.
- Extravío/robo: bloqueo preparao, tarjeta nueva y traspaso de saldo y abono.
- Métodos d'identificación: certificado digital/eDNI, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, usuario/contraseña y sellu electrónicu.

## Importante
Este programa **no pide ni guarda contraseñas** y los códigos son de **muestra**. Pa tramital de verdá, confirma en el portal oficial:
{PORTAL}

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
""",
        "guia": """# Guía didáctica · Andaluz

1. **Identificación**: elige certificado digital/eDNI, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, usuario/contraseña o sellu electrónicu. Las claves se meten en el portal oficial, nunca aquí.
2. **Cita previa**: escoge oficina, fecha (`AAAA-MM-DD`) y hora (`HH:MM`). Apunta el código `CITA-...` y confirma en la web.
3. **Trámite presencial**: lleva el DNI/NIE, justificante de domicilio y foto; ve a la oficina con la cita.
4. **Trámite telemático**: elige el método, genera el código `TRAMITE-...` y rellena el formulario oficial.
5. **Entrega instantánea**: te sale un QR de muestra. Si quieres la física, confirma los plazos en el portal.
6. **Extravío/robo**: da el DNI/NIE y, si lo sabes, el número de tarjeta; se prepara el bloqueo, la nueva y el traspaso de saldo. Pa bloquear de verdá, llama al teléfono oficial.
7. **Billetes y abonos**: mira `TRANSPORTE.md` antes de elegir abono por edad, discapacidá o familia numerosa.

Portal oficial: {PORTAL}

Aviso: es una ayuda; no sustituye a la administración ni da títulos válidos pa viajar.
""",
        "transporte": """# Billetes, abonos y descuentos · Andaluz

## Billetes
| Billete | Pa qué sirve |
|---|---|
| Sencillo | Un viaje en Metro, autobús o Cercanías. |
| 10 viajes | Diez validaciones; compara con el abono. |
| Tarjeta Día | Viajes ilimitaos en un día natural. |
| Aeropuerto | Suplemento pa T1-T2-T3 y T4. |
| Por zones | Zones A, B1, B2, C1, C2. |

## Abonos por edad
| Rango | Abono | Condición |
|---|---|---|
| 0-4 años | Infantil | Gratis con adulto titular. |
| 5-17 años | Joven/escolar | Tarifa reducida con acreditación. |
| 18-64 años | Adulto | Tarifa general por zones. |
| 65 o más | Senior | 50 % de descuento sobre adulto. |

## Descuentos especiales
- **Discapacidá**: certificado ≥ 33 %; tarifa reducida, consulta el porcentaje vigente.
- **Familia numerosa**: título general o especial; descuento según categoría.

Los precios cambian por periodo y zones; compruébalo siempre en {PORTAL}.
""",
    },
    "va": {
        "nombre": "Valencià",
        "readme": """# Leñador Adrian-Bot · Mode facilitador del transport públic Renfe-Metro de la Comunitat de Madrid

Aplicació multiplataforma per a preparar la **cita prèvia**, el tràmit **presencial o telemàtic**, l'**entrega instantània** de la targeta de transport i la **pèrdua o robatori**.

## Funcions
- Cita prèvia a les oficines de gestió de la Targeta de Transport Públic.
- Tràmit presencial (documentació) i telemàtic (codi de seguiment de mostra).
- Entrega instantània: targeta digital de mostra amb QR i opció de targeta física.
- Pèrdua/robatori: bloqueig preparat, targeta nova i traspàs de saldo i abonament.
- Mètodes d'identificació: certificat digital/eDNI, Cl@ve PIN, Cl@ve Permanent, Cl@ve Mòbil, usuari/contrasenya i segell electrònic.

## Important
Este programa **no demana ni guarda contrasenyes**; els codis són de **mostra**. Per tramitar de debò, confirma al portal oficial:
{PORTAL}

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
""",
        "guia": """# Guia didàctica · Valencià

1. **Identificació**: tria certificat digital/eDNI, Cl@ve PIN, Cl@ve Permanent, Cl@ve Mòbil, usuari/contrasenya o segell electrònic. Les credencials s'introdueixen al portal oficial, no ací.
2. **Cita prèvia**: selecciona oficina, data (`AAAA-MM-DD`) i hora (`HH:MM`). Anota el codi `CITA-...` i confirma a la web.
3. **Tràmit presencial**: porta DNI/NIE, justificant de domicili i foto; acudix a l'oficina amb la cita.
4. **Tràmit telemàtic**: tria el mètode, genera el codi `TRAMITE-...` i emplena el formulari oficial.
5. **Entrega instantània**: es mostra un QR de mostra. Per a la targeta física, confirma els terminis al portal.
6. **Pèrdua/robatori**: aporta DNI/NIE i, si el saps, número de targeta; es prepara bloqueig, reposició i traspàs de saldo. Per bloquejar de debò, usa el telèfon oficial.
7. **Bitllets i abonaments**: llegix `TRANSPORTE.md` abans de triar abonament per edat, discapacitat o família nombrosa.

Portal oficial: {PORTAL}

Avis: eina d'ajuda; no substituïx l'administració ni genera títols vàlids per a viatjar.
""",
        "transporte": """# Bitllets, abonaments i descomptes · Valencià

## Bitllets
| Bitllet | Ús |
|---|---|
| Senzill | Un viatge en Metro, autobús o Rodalies. |
| 10 viatges | Deu validacions; compara amb l'abonament. |
| Targeta Dia | Viatges il·limitats en un dia natural. |
| Aeroport | Suplement per a T1-T2-T3 i T4. |
| Per zones | Zones A, B1, B2, C1, C2. |

## Abonaments per edat
| Rang | Abonament | Condició |
|---|---|---|
| 0-4 anys | Infantil | Gratis amb adult titular. |
| 5-17 anys | Jove/escolar | Tarifa reduïda amb acreditació. |
| 18-64 anys | Adult | Tarifa general per zones. |
| 65 o més | Sènior | 50 % de descompte sobre adult. |

## Descomptes especials
- **Discapacitat**: certificat ≥ 33 %; tarifa reduïda, consulta el percentatge vigent.
- **Família nombrosa**: títol general o especial; descompte segons categoria.

Els preus canvien per període i zones; verifica-ho sempre a {PORTAL}.
""",
    },
    "eu": {
        "nombre": "Euskara",
        "readme": """# Leñador Adrian-Bot · Garraio publikoa errazteko modua (Renfe-Metro, Madrilgo Erkidegoa)

Plataforma anitzeko aplikazioa, **hitordua eskatzeko**, **aurrez aurreko zein telematikoko izapidea**, **berehalako txartel-entrega** eta **txartelaren galera/lapurreta** kudeatzeko.

## Eginbideak
- Garraio-txartela kudeatzeko bulegoetan hitordua eskatzea.
- Aurrez aurreko izapidea (dokumentuen zerrenda) eta telematikoa (demo jarraipen-kodeak).
- Berehalako entrega: demo txartel digitala QRrekin eta txartel fisikoaren aukera.
- Galera/lapurreta: blokeoa, ordezko txartela eta saldo/abonu transferentzia prestatzen dira.
- Identifikazio-metodoak: ziurtagiri digitala/eNAN, Cl@ve PIN, Cl@ve Iraunkorra, Cl@ve Mugikorra, erabiltzaia/pasahitza eta zigilu elektronikoa.

## Garrantzitsua
Programa honek **ez du pasahitzik eskatzen ezta gordetzen**; sortutako kodeak **demo** dira. Benetako izapidea egiteko, erabili atari ofiziala:
{PORTAL}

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
""",
        "guia": """# Gida didaktikoa · Euskara

1. **Identifikazioa**: aukeratu ziurtagiri digitala/eNAN, Cl@ve PIN, Cl@ve Iraunkorra, Cl@ve Mugikorra, erabiltzaia/pasahitza edo zigilu elektronikoa. Kredentzialak atari ofizialean sartzen dira, hemen inoiz ez.
2. **Hitordua**: hautatu bulegoa, data (`AAAA-MM-DD`) eta ordua (`HH:MM`). Idatzi `CITA-...` kodea eta berretsi webgunean.
3. **Aurrez aurreko izapidea**: eraman NAN/AIZ, bizileku-egiaztagiria eta argazkia; joan hitorduarekin bulegora.
4. **Telematikoko izapidea**: hautatu metodoa, sortu `TRAMITE-...` kodea eta bete atariko formularioa.
5. **Berehalako entrega**: demo QR bat erakusten da. Txartel fisikoa nahi baduzu, egiaztatu epeak atarian.
6. **Galera/lapurreta**: eman NAN/AIZ eta, baduzu, txartel-zenbakia; blokeoa, ordezkoa eta saldo-transferentzia prestatzen dira. Benetan blokeatzeko erabili telefono ofiziala.
7. **Txartel eta abonuak**: irakurri `TRANSPORTE.md` adin, desgaitasun edo familia ugariaren arabera aukeratu aurretik.

Atari ofiziala: {PORTAL}

Oharra: laguntza-tresna da; ez du administrazioa ordezkatzen eta ez du bidaiatzeko baliozko titulurik sortzen.
""",
        "transporte": """# Txartelak, abonuak eta deskontuak · Madrilgo Erkidegoa

## Txartelak
| Txartela | Erabilera |
|---|---|
| Bakarra | Metro, autobus edo Cercanías bidaia bat. |
| 10 bidaia | Hamar balidazio; alderatu abonuarekin. |
| Eguneko txartela | Egun natural batean bidaia mugagabeak. |
| Aireportua | T1-T2-T3 eta T4rako gehigarria. |
| Eremuen arabera | A, B1, B2, C1, C2 eremuak. |

## Adinaren araberako abonuak
| Adin-tartea | Abonua | Baldintza |
|---|---|---|
| 0-4 urte | Haurra | Doan heldu batekin. |
| 5-17 urte | Gaztea/ikaslea | Tarifa murriztua egiaztagiriarekin. |
| 18-64 urte | Heldua | Eremuen araberako tarifa orokorra. |
| 65+ | Seniorra | Helduaren tarifaren % 50eko deskontua. |

## Deskontu bereziak
- **Desgaitasuna**: % 33ko edo gehiagoko ziurtagiria; tarifa murriztua, egiaztatu ehuneko indarrean dagoena.
- **Familia ugaria**: titulu orokorra edo berezia; kategoriaren araberako deskontua.

Prezioak aldizka aldatzen dira; egiaztatu beti {PORTAL} atarian.
""",
    },
    "de": {
        "nombre": "Deutsch",
        "readme": """# Leñador Adrian-Bot · Modus „Erleichterung des ÖPNV“ (Renfe-Metro, Madrid)

Plattformübergreifendes Hilfsprogramm für **Terminvereinbarung**, **Antrag vor Ort oder online**, **sofortige Ausstellung** der Verkehrskarte und **Verlust/Diebstahl**.

## Funktionen
- Termin in den Verwaltungsbüros der Verkehrskarte.
- Antrag vor Ort (Dokumentenliste) und online (Demo-Verfolgungscodes).
- Sofortige Ausstellung: demo digitale Karte mit QR sowie Option für die physische Karte.
- Verlust/Diebstahl: vorbereitete Sperrung, Ersatzkarte und Übertragung von Guthaben/Abo.
- Identifizierung: digitales Zertifikat/eID, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, Benutzername/Passwort und elektronisches Siegel.

## Wichtig
Dieses Programm **fragt keine Passwörter ab und speichert sie nicht**; die Codes sind **nur zur Demonstration**. Für den echten Antrag immer das offizielle Portal nutzen:
{PORTAL}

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
""",
        "guia": """# Benutzeranleitung · Deutsch

1. **Identifizierung**: Zertifikat/eID, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, Benutzername/Passwort oder elektronisches Siegel wählen. Zugangsdaten gehören ins offizielle Portal, nie in dieses Programm.
2. **Termin**: Büro, Datum (`JJJJ-MM-TT`) und Uhrzeit (`HH:MM`) wählen. Code `CITA-...` notieren und online bestätigen.
3. **Antrag vor Ort**: Ausweis, Wohnungsnachweis und Foto mitbringen und mit Termin erscheinen.
4. **Online-Antrag**: Methode wählen, Code `TRAMITE-...` erzeugen und das offizielle Formular ausfüllen.
5. **Sofortige Ausstellung**: Ein Demo-QR wird angezeigt. Für die physische Karte die Fristen im Portal prüfen.
6. **Verlust/Diebstahl**: Ausweis und ggf. Kartennummer angeben. Sperrung, Ersatzkarte und Guthabentransfer werden vorbereitet; die echte Sperrung erfolgt über die offizielle Rufnummer.
7. **Tickets und Abonnements**: vor der Wahl nach Alter, Behinderung oder Großfamilie `TRANSPORTE.md` lesen.

Offizielles Portal: {PORTAL}

Hinweis: Hilfstool; ersetzt nicht die Verwaltung und stellt keine fahrvaliden Titel aus.
""",
        "transporte": """# Tickets, Abonnements und Rabatte · Madrid

## Tickets
| Ticket | Nutzung |
|---|---|
| Einzelfahrausweis | Eine Fahrt in Metro, Bus oder Cercanías. |
| 10 Fahrten | Zehn Validierungen; mit Abo vergleichen. |
| Tageskarte | Unbegrenzte Fahrten an einem Kalendertag. |
| Flughafen | Zuschlag für T1-T2-T3 und T4. |
| Nach Zonen | Zonen A, B1, B2, C1, C2. |

## Abonnements nach Alter
| Alter | Abo | Bedingung |
|---|---|---|
| 0-4 | Kind | Kostenlos mit zahlendem Erwachsenen. |
| 5-17 | Jugend/Schule | Ermäßigter Tarif mit Nachweis. |
| 18-64 | Erwachsene | Allgemeiner Zonentarif. |
| 65+ | Senior | 50 % Rabatt auf Erwachsenentarif. |

## Sonderrabatte
- **Behinderung**: Nachweis ≥ 33 %; ermäßigter Tarif, aktuellen Prozentsatz prüfen.
- **Großfamilie**: allgemeiner oder besonderer Titel; Rabatt je Kategorie.

Preise ändern sich je Zeitraum und Zone; immer {PORTAL} prüfen.
""",
    },
    "ary": {
        "nombre": "Marruecí (Darija, llatí)",
        "readme": """# Leñador Adrian-Bot · Mode mâ3wna d l-transport l-3omomi (Renfe-Metro, Madrid)

Programm b-hzayt l-platformat bach i-jahhez **l-mot3ad l-3la cita**, l-**izapide b-l-7dor wla b-l-internet**, **l-taslîm f wa9t** d l-kart d transport, w **l-7yân w s-sar9**.

## L-khdma
- Cita f l-makâtib d tadbir l-kart d transport.
- Izapide b-l-7dor (wra7) w b-l-internet (kodwât d tajriba).
- Taslîm f wa9t: kart digitaliya d tajriba b QR w ikhtiyar kart fizikiya.
- L-7yân/s-sar9: blocage, kart jdida w naql d l-balance w l-abonnement.
- Tariqat d l-ta3rif: chahada digitaliya/eID, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, user/password w sello electrónico.

## Muhimm
Hada l-programm **ma kaytlab wla kaykhzen khatar l-3bor**; l-kodwât dyalo **tajribiyin**. L-izapide l-7a9iqi f l-portal l-rasmi:
{PORTAL}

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
""",
        "guia": """# Dlil d l-isti3mal · Darija

1. **Ta3rif**: ikhtar chahada digitaliya/eID, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, user/password wla sello electrónico. L-khatar kaydkhlo f l-portal l-rasmi, ma hna.
2. **Cita**: ikhtar l-maktab, t-tarikh (`AAAA-MM-DD`) w l-waqt (`HH:MM`). Kteb l-kod `CITA-...` w akked f l-web.
3. **Izapide b-l-7dor**: khod l-kart d l-huwiya, dali l-sukna w sura, w amshi l l-maktab b l-cita.
4. **Izapide b-l-internet**: ikhtar l-tariqa, khelleq l-kod `TRAMITE-...` w mla l-formulaire l-rasmi.
5. **Taslîm f wa9t**: kayban QR d tajriba. Ila bghiti kart fizikiya, akked l-ajl f l-portal.
6. **L-7yân/s-sar9**: 3ti l-kart d l-huwiya w, ila 3reft, r-qam d l-kart. Kaytjahhez l-blocage, l-kart jdida w naql d l-balance. L-blocage l-7a9iqi b l-tilifun l-rasmi.
7. **Billets w abonements**: qra `TRANSPORTE.md` qbel ma ikhtar abonnement 3la l-3omr, l-3a9a wla l-3a'ila l-kbira.

L-portal l-rasmi: {PORTAL}

Tanbih: hada wassila d mâwna, ma kay3awwedch l-idara w ma kaykhrejjch wra7 d safar s7i7.
""",
        "transporte": """# Billets, abonements w tkhfidat · Madrid

## Billets
| Billete | L-isti3mal |
|---|---|
| Wa7d | Safar wa7d f Metro, bus wla Cercanías. |
| 10 safarât | 3chra validasyon; qaren m3a l-abonnement. |
| Kart d nhar | Safar b-la 7sab f nhar kaml. |
| L-matâr | Ziyada l T1-T2-T3 w T4. |
| 3la l-minataq | A, B1, B2, C1, C2. |

## Abonements 3la l-3omr
| L-3omr | Abonement | L-charat |
|---|---|---|
| 0-4 | Sghir | Majani m3a kbir mwadi3. |
| 5-17 | Chbab/madrasa | Tarif mkhaffad b dali. |
| 18-64 | Kbir | Tarif 3am 3la l-minataq. |
| 65 w zid | Senior | 50 % tkhfid 3la tarif l-kbir. |

## Tkhfidat khass
- **L-3a9a**: chahada ≥ 33 %; tarif mkhaffad, shouf l-nisba l-dabza.
- **L-3a'ila l-kbira**: lqab 3am wla khass; tkhfid 3la l-fsla.

L-tsomirât kaytghayyro 3la l-waqt w l-minataq; shouf dima {PORTAL}.
""",
    },
    "ar": {
        "nombre": "العربية",
        "readme": """# لينادور أدريان-بوت · وضع تسهيل النقل العام (رينفي-مترو إقليم مدريد)

تطبيق متعدد المنصات لتحضير **طلب موعد**، و**إجراء المعاملة حضورياً أو إلكترونياً**، و**التسليم الفوري** لبطاقة النقل العام، ومعالجة **فقدان البطاقة أو سرقته**.

## الوظائف
- حجز موعد في مكاتب إدارة بطاقة النقل العام.
- المعاملة الحضورية (قائمة المستندات) والإلكترونية (رموز تتبع تجريبية).
- تسليم فوري: بطاقة رقمية تجريبية مع رمز QR وخيار البطاقة المادية.
- الفقدان/السرقة: تحضير الحظر وإصدار بطاقة جديدة ونقل الرصيد والاشتراك.
- طرق التحقق: الشهادة الرقمية/الهوية الإلكترونية، Cl@ve PIN، Cl@ve الدائم، Cl@ve عبر الهاتف، المستخدم/كلمة المرور، والختم الإلكتروني.

## مهم
هذا البرنامج **لا يطلب كلمات المرور ولا يخزنها**، والرموز التي يولدها **للعرض فقط**. لإتمام المعاملة الحقيقية استخدم البوابة الرسمية:
{PORTAL}

## الإصدارات
Windows (.NET 10)، Linux (.NET 10 و Java)، macOS (.NET 10 و Flutter)، iOS و Android (Flutter).

## اختبار سريع
```bash
python3 Scrippts/python/facilitador.py --json selftest
dotnet run --project Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj -- --json selftest
cd Scrippts/java && javac Facilitador.java && java Facilitador --json selftest
```

## المرآة والإصدار
تتزامن GitHub و GitLab في الاتجاهين عبر GitHub Actions و GitLab CI. تتضمن الإصدارات ملفات ZIP لكل منصة وملفات .NET التنفيذية و `Facilitador.jar`.
""",
        "guia": """# الدليل التعليمي · العربية

1. **التحقق**: اختر الشهادة الرقمية/الهوية الإلكترونية، أو Cl@ve PIN، أو Cl@ve الدائم، أو Cl@ve عبر الهاتف، أو المستخدم/كلمة المرور، أو الختم الإلكتروني. تُدخل البيانات في البوابة الرسمية فقط.
2. **الموعد**: اختر المكتب والتاريخ (`YYYY-MM-DD`) والوقت (`HH:MM`). دوّن الرمز `CITA-...` وأكد عبر الموقع.
3. **المعاملة الحضورية**: أحضر الهوية وإثبات السكن وصورة، واحضر مع الموعد.
4. **المعاملة الإلكترونية**: اختر طريقة التحقق، وأنشئ الرمز `TRAMITE-...`، ثم املأ الاستمارة الرسمية.
5. **التسليم الفوري**: يظهر رمز QR تجريبي. لطلب البطاقة المادية تحقق من المدد في البوابة.
6. **الفقدان/السرقة**: أدخل الهوية ورقم البطاقة إن توفر. تُحضّر عملية الحظر والاستبدال ونقل الرصيد. للحظر الحقيقي اتصل بالرقم الرسمي.
7. **التذاكر والاشتراكات**: راجع `TRANSPORTE.md` قبل اختيار الاشتراك حسب العمر أو الإعاقة أو الأسرة الكبيرة.

البوابة الرسمية: {PORTAL}

تنبيه: أداة مساعدة فقط؛ لا تحل محل الإدارة ولا تصدر صالحاً للسفر.
""",
        "transporte": """# التذاكر والاشتراكات والخصومات · إقليم مدريد

## التذاكر
| التذكرة | الاستخدام |
|---|---|
| مفردة | رحلة واحدة في المترو أو الحافلة أو قطار الضواحي. |
| 10 رحلات | عشر عمليات تحقق؛ قارن مع الاشتراك. |
| بطاقة اليوم | رحلات غير محدودة في يوم واحد. |
| المطار | رسوم إضافية للمباني T1-T2-T3 و T4. |
| حسب المناطق | المناطق A و B1 و B2 و C1 و C2. |

## الاشتراكات حسب العمر
| العمر | الاشتراك | الشرط |
|---|---|---|
| 0-4 | طفولي | مجاني مع بالغ مشترك. |
| 5-17 | شبابي/مدرسي | تعريفة مخفضة مع إثبات. |
| 18-64 | بالغ | التعريفة العامة حسب المنطقة. |
| 65+ | كبير السن | خصم 50 % من تعريفة البالغ. |

## خصومات خاصة
- **الإعاقة**: شهادة ≥ 33 %؛ تعريفة مخفضة، تحقق من النسبة الحالية.
- **الأسرة الكبيرة**: لقب عام أو خاص؛ الخصم حسب الفئة.

تتغير الأسعار حسب الفترة والمنطقة؛ تحقق دائماً من {PORTAL}.
""",
    },
}


def main() -> None:
    DOCS.mkdir(parents=True, exist_ok=True)
    indices = ["# Índice de documentación / Documentation index\n"]
    for codigo, datos in IDIOMAS.items():
        destino = DOCS / codigo
        destino.mkdir(parents=True, exist_ok=True)
        for nombre, plantilla in (
            ("README.md", datos["readme"]),
            ("GUIA.md", datos["guia"]),
            ("TRANSPORTE.md", datos["transporte"]),
        ):
            (destino / nombre).write_text(
                plantilla.replace("{PORTAL}", PORTAL).rstrip() + "\n", encoding="utf-8"
            )
        indices.append(
            f"- [{datos['nombre']}]({codigo}/README.md) · "
            f"[Guía]({codigo}/GUIA.md) · [Transporte]({codigo}/TRANSPORTE.md)"
        )
    (DOCS / "INDICE.md").write_text("\n".join(indices) + "\n", encoding="utf-8")
    print(f"Generados {len(IDIOMAS) * 3} documentos en {DOCS}")


if __name__ == "__main__":
    main()
