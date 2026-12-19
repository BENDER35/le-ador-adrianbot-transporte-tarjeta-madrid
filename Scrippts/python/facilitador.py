#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Leñador Adrian-Bot - Modo facilitador del transporte público Renfe-Metro de la Comunidad de Madrid.

CLI portable sin dependencias externas. No sustituye al portal oficial: prepara y
valida las solicitudes, genera códigos de seguimiento de demostración y muestra
las rutas oficiales. NUNCA pide ni almacena contraseñas.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import re
import secrets
import sys
from typing import Any, Dict, List, Optional

PROGRAMA = (
    "Leñador Adrian-Bot Modo Facilitador del Transporte Público "
    "Renfe-Metro de la Comunidad de Madrid"
)
VERSION = "1.0.0"

PORTAL_OFICIAL = "https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico"
PORTAL_TARJETA = "https://tarjetatransportepublico.es/"

METODOS_IDENTIFICACION: List[Dict[str, str]] = [
    {
        "id": "certificado-digital",
        "nombre": "Certificado digital / eDNI (lector NFC)",
        "nota": "Requiere certificado válido o DNIe y PIN; el secreto se introduce en el navegador del portal oficial.",
    },
    {
        "id": "clave-pin",
        "nombre": "Cl@ve PIN",
        "nota": "Código de un solo uso enviado a la app Cl@ve o por SMS.",
    },
    {
        "id": "clave-permanente",
        "nombre": "Cl@ve Permanente",
        "nota": "Contraseña permanente de Cl@ve; se usa en el portal oficial, nunca en este script.",
    },
    {
        "id": "clave-movil",
        "nombre": "Cl@ve Móvil",
        "nota": "Autenticación desde la app móvil de Cl@ve.",
    },
    {
        "id": "usuario-contraseña",
        "nombre": "Usuario y contraseña del portal",
        "nota": "Credenciales de la web de la Tarjeta de Transporte Público.",
    },
    {
        "id": "sello-electronico",
        "nombre": "Sello electrónico / representación",
        "nota": "Para representantes legales y gestorías autorizadas.",
    },
]

OFICINAS: List[Dict[str, str]] = [
    {"id": "1", "nombre": "Oficina Central de Atención a la Tarjeta de Transporte (Madrid)"},
    {"id": "2", "nombre": "Oficina de proximidad - Madrid Centro"},
    {"id": "3", "nombre": "Oficina de proximidad - Madrid Norte"},
    {"id": "4", "nombre": "Oficina de proximidad - Madrid Sur / Este"},
]

BILLETES = [
    {"nombre": "Billete sencillo", "descripcion": "Un viaje en Metro, autobús o tren de Cercanías."},
    {"nombre": "Billete de 10 viajes", "descripcion": "Diez validaciones en el consorcio; conviene comparar con el abono."},
    {"nombre": "Tarjeta Día", "descripcion": "Viajes ilimitados durante un día natural en las zonas contratadas."},
    {"nombre": "Billete aeropuerto", "descripcion": "Suplemento específico para las estaciones de Aeropuerto T1-T2-T3 y T4."},
    {"nombre": "Billete de zona / Cercanías", "descripcion": "Trayectos según zonas A, B1, B2, C1 y C2."},
]

ABONOS = [
    {"rango": "0-4 años", "condicion": "Menores de 4 años", "descuento": "Gratuito con adulto titular"},
    {"rango": "5-17 años", "condicion": "Abono Joven / escolar", "descuento": "Tarifa reducida; obligatorio acreditar edad o matrícula"},
    {"rango": "18-64 años", "condicion": "Abono Adulto", "descuento": "Tarifa general por zonas"},
    {"rango": "65 años o más", "condicion": "Abono Senior", "descuento": "Descuento del 50 % sobre la tarifa adulto"},
    {"rango": "Discapacidad", "condicion": "Certificado de discapacidad ≥ 33 %", "descuento": "Tarifa reducida; consulte porcentaje vigente"},
    {"rango": "Familia numerosa", "condicion": "Título general o especial vigente", "descuento": "Descuento según categoría; acredite el título"},
]

LETRAS_DNI = "TRWAGMYFPDXBNJZSQVHLCKE"


class ErrorFacilitador(Exception):
    """Error de validación con mensaje orientativo."""


def _codigo(seed: Optional[str], *partes: str, longitud: int = 8) -> str:
    """Genera un código estable si se da seed; aleatorio en caso contrario."""
    if seed:
        texto = "|".join([seed, *partes])
        return hashlib.sha256(texto.encode("utf-8")).hexdigest()[:longitud].upper()
    return secrets.token_hex((longitud + 1) // 2)[:longitud].upper()


def validar_documento(documento: str) -> str:
    """Valida DNI, NIE o pasaporte con formato básico. No comprueba su existencia real."""
    valor = (documento or "").strip().upper().replace(" ", "").replace("-", "")
    if re.fullmatch(r"\d{8}[A-Z]", valor):
        numero, letra = int(valor[:8]), valor[8]
        esperada = LETRAS_DNI[numero % 23]
        if letra != esperada:
            raise ErrorFacilitador(f"La letra del DNI no es correcta; debería ser {esperada}.")
        return valor
    if re.fullmatch(r"[XYZ]\d{7}[A-Z]", valor):
        prefijo = {"X": "0", "Y": "1", "Z": "2"}[valor[0]]
        numero, letra = int(prefijo + valor[1:8]), valor[8]
        esperada = LETRAS_DNI[numero % 23]
        if letra != esperada:
            raise ErrorFacilitador(f"La letra del NIE no es correcta; debería ser {esperada}.")
        return valor
    if re.fullmatch(r"[A-Z0-9]{6,15}", valor):
        return valor
    raise ErrorFacilitador("Introduzca un DNI/NIE válido (12345678Z) o un pasaporte alfanumérico.")


def resolver_metodo(metodo: str) -> Dict[str, str]:
    """Devuelve el método de identificación admitido por id o por nombre parcial."""
    texto = (metodo or "").strip().lower()
    alias = {
        "dnie": "certificado-digital",
        "certificado": "certificado-digital",
        "clave": "clave-pin",
        "usuario": "usuario-contraseña",
        "sello": "sello-electronico",
    }
    texto = alias.get(texto, texto)
    for item in METODOS_IDENTIFICACION:
        if texto in (item["id"], item["nombre"].lower()):
            return item
        if texto and texto in item["id"]:
            return item
    raise ErrorFacilitador(
        "Método no admitido. Use: " + ", ".join(m["id"] for m in METODOS_IDENTIFICACION)
    )


def resolver_oficina(oficina: str) -> Dict[str, str]:
    texto = (oficina or "").strip()
    for item in OFICINAS:
        if texto == item["id"] or texto.lower() in item["nombre"].lower():
            return item
    raise ErrorFacilitador("Oficina no válida. Use 1, 2, 3 o 4 (o `oficinas` para listar).")


def validar_fecha_hora(fecha: str, hora: str) -> None:
    try:
        dia = dt.date.fromisoformat(fecha)
    except ValueError as exc:
        raise ErrorFacilitador("La fecha debe tener formato AAAA-MM-DD.") from exc
    if dia < dt.date.today():
        raise ErrorFacilitador("La fecha de la cita no puede ser pasada.")
    if not re.fullmatch(r"(?:[01]\d|2[0-3]):[0-5]\d", hora or ""):
        raise ErrorFacilitador("La hora debe tener formato HH:MM (00:00-23:59).")


def cabecera(operacion: str) -> Dict[str, Any]:
    return {
        "programa": PROGRAMA,
        "version": VERSION,
        "operacion": operacion,
        "entorno": "demostración-local",
        "portales_oficiales": [PORTAL_OFICIAL, PORTAL_TARJETA],
        "aviso": "Los códigos generados son de prueba; no sustituyen a la confirmación del portal oficial.",
    }


def listar_metodos() -> Dict[str, Any]:
    respuesta = cabecera("metodos_identificacion")
    respuesta["metodos"] = METODOS_IDENTIFICACION
    respuesta["nota"] = "Este script no solicita ni guarda contraseñas; las introduce el usuario en el portal oficial."
    return respuesta


def listar_oficinas() -> Dict[str, Any]:
    respuesta = cabecera("oficinas")
    respuesta["oficinas"] = OFICINAS
    return respuesta


def listar_billetes() -> Dict[str, Any]:
    respuesta = cabecera("billetes_y_abonos")
    respuesta["billetes"] = BILLETES
    respuesta["abonos"] = ABONOS
    respuesta["zonas"] = ["A", "B1", "B2", "C1", "C2"]
    respuesta["nota"] = "Tarifas orientativas: consulte los precios vigentes en el portal oficial."
    return respuesta


def solicitar_cita(
    oficina: str,
    metodo: str,
    documento: str,
    fecha: str,
    hora: str,
    seed: Optional[str] = None,
) -> Dict[str, Any]:
    oficina_data = resolver_oficina(oficina)
    metodo_data = resolver_metodo(metodo)
    doc = validar_documento(documento)
    validar_fecha_hora(fecha, hora)
    codigo = _codigo(seed, "cita", oficina_data["id"], doc, fecha, hora)
    respuesta = cabecera("cita_previa")
    respuesta.update(
        {
            "estado": "preparada",
            "codigo_cita": f"CITA-{codigo}",
            "oficina": oficina_data["nombre"],
            "fecha": fecha,
            "hora": hora,
            "documento": doc,
            "metodo_identificacion": metodo_data["nombre"],
            "documentacion": ["DNI/NIE/pasaporte", "Justificante de domicilio", "Foto reciente"],
            "siguiente_paso": f"Confirme la cita en {PORTAL_OFICIAL}",
        }
    )
    return respuesta


def solicitar_tramite(
    modo: str,
    metodo: str,
    documento: str,
    entrega_inmediata: bool = False,
    seed: Optional[str] = None,
) -> Dict[str, Any]:
    modo_norm = (modo or "").strip().lower()
    if modo_norm not in ("presencial", "telematico", "telemático"):
        raise ErrorFacilitador("El modo debe ser `presencial` o `telematico`.")
    es_telematico = modo_norm.startswith("tele")
    doc = validar_documento(documento)
    metodo_data = resolver_metodo(metodo) if es_telematico else None
    codigo = _codigo(seed, "tramite", modo_norm, doc)
    respuesta = cabecera("solicitud_tramite")
    respuesta.update(
        {
            "estado": "preparada",
            "modo": "telemático" if es_telematico else "presencial",
            "codigo_seguimiento": f"TRAMITE-{codigo}",
            "documento": doc,
            "siguiente_paso": (
                f"Identifíquese con {metodo_data['nombre']} en {PORTAL_OFICIAL}"
                if es_telematico
                else "Acuda con cita previa y la documentación a la oficina seleccionada."
            ),
        }
    )
    if entrega_inmediata:
        respuesta["entrega_inmediata"] = entrega_tarjeta(doc, metodo or "certificado-digital", "digital", seed)["entrega"]
    else:
        respuesta["entrega_inmediata"] = None
    return respuesta


def entrega_tarjeta(
    documento: str,
    metodo: str,
    soporte: str = "digital",
    seed: Optional[str] = None,
) -> Dict[str, Any]:
    doc = validar_documento(documento)
    metodo_data = resolver_metodo(metodo)
    soporte_norm = (soporte or "").strip().lower()
    if soporte_norm not in ("digital", "fisica", "física"):
        raise ErrorFacilitador("El soporte debe ser `digital` o `fisica`.")
    fisica = soporte_norm.startswith("fisi")
    codigo = _codigo(seed, "entrega", doc, soporte_norm)
    entrega = {
        "soporte": "física" if fisica else "digital",
        "codigo_qr": f"TTP-MAD-DEMO-{codigo}",
        "validez": "Demo: no válido en validadores reales de Metro/Renfe",
    }
    if fisica:
        entrega["plazo_estimado"] = "2-3 días hábiles (confirmar con el portal oficial)"
    respuesta = cabecera("entrega_instantanea")
    respuesta.update(
        {
            "estado": "preparada",
            "documento": doc,
            "metodo_identificacion": metodo_data["nombre"],
            "entrega": entrega,
        }
    )
    return respuesta


def reportar_extravio(
    documento: str,
    metodo: str,
    numero_tarjeta: str = "",
    seed: Optional[str] = None,
) -> Dict[str, Any]:
    doc = validar_documento(documento)
    metodo_data = resolver_metodo(metodo)
    codigo = _codigo(seed, "extravio", doc, numero_tarjeta.upper().strip())
    respuesta = cabecera("extravio_robo")
    respuesta.update(
        {
            "estado": "bloqueo_preparado",
            "codigo_reporte": f"EXT-{codigo}",
            "documento": doc,
            "numero_tarjeta": numero_tarjeta.upper().strip() or "no facilitado",
            "metodo_identificacion": metodo_data["nombre"],
            "acciones": [
                "Solicitar bloqueo inmediato de la tarjeta perdida",
                "Solicitar nueva tarjeta con el mismo abono",
                "Trasladar el saldo pendiente a la nueva tarjeta",
                "Notificar el cambio por correo electrónico",
            ],
            "urgente": "Para un bloqueo real, use el teléfono de atención oficial indicado en el portal.",
        }
    )
    return respuesta


def selftest() -> Dict[str, Any]:
    """Ejecuta todos los flujos con datos de prueba y verifica invariantes."""
    doc = "12345678Z"
    comprobaciones: List[str] = []
    cita = solicitar_cita("1", "clave-pin", doc, "2099-01-15", "10:30", "prueba")
    assert cita["codigo_cita"].startswith("CITA-")
    comprobaciones.append("cita_previa")

    tramite = solicitar_tramite("telematico", "certificado-digital", doc, True, "prueba")
    assert tramite["entrega_inmediata"]["codigo_qr"].startswith("TTP-MAD-DEMO-")
    comprobaciones.append("tramite_telematico")

    presencial = solicitar_tramite("presencial", "clave-pin", doc, False, "prueba")
    assert presencial["modo"] == "presencial"
    comprobaciones.append("tramite_presencial")

    entrega = entrega_tarjeta(doc, "clave-permanente", "fisica", "prueba")
    assert entrega["entrega"]["soporte"] == "física"
    comprobaciones.append("entrega_instantanea")

    extravio = reportar_extravio(doc, "usuario-contraseña", "TTP000123", "prueba")
    assert extravio["codigo_reporte"].startswith("EXT-")
    comprobaciones.append("extravio")

    try:
        validar_documento("12345678A")
    except ErrorFacilitador:
        comprobaciones.append("validacion_dni")
    else:
        raise AssertionError("La validación del DNI no rechazó una letra incorrecta")

    assert len(METODOS_IDENTIFICACION) >= 6
    comprobaciones.append("metodos_identificacion")

    respuesta = cabecera("selftest")
    respuesta.update({"resultado": "OK", "comprobaciones": comprobaciones})
    return respuesta


def _formatear_human(data: Dict[str, Any]) -> str:
    lineas = [f"=== {data.get('programa', PROGRAMA)} ==="]
    if "operacion" in data:
        lineas.append(f"Operación: {data['operacion']}")
    for clave, valor in data.items():
        if clave in {"programa", "operacion", "portales_oficiales", "aviso"}:
            continue
        if isinstance(valor, (list, dict)):
            lineas.append(f"{clave}:")
            lineas.append(json.dumps(valor, ensure_ascii=False, indent=2))
        else:
            lineas.append(f"{clave}: {valor}")
    if "aviso" in data:
        lineas.append(f"Aviso: {data['aviso']}")
    return "\n".join(lineas)


def _imprimir(data: Dict[str, Any], json_mode: bool) -> None:
    print(json.dumps(data, ensure_ascii=False, indent=2) if json_mode else _formatear_human(data))


def _leer(mensaje: str) -> Optional[str]:
    try:
        return input(mensaje).strip()
    except EOFError:
        return None


def menu_interactivo(json_mode: bool) -> int:
    print(f"=== {PROGRAMA} v{VERSION} ===")
    print("1) Cita previa  2) Trámite  3) Extravío  4) Entrega inmediata  5) Métodos  6) Billetes/abonos  0) Salir")
    opcion = _leer("Seleccione una opción: ")
    if opcion is None:
        return 0
    try:
        if opcion == "1":
            datos = solicitar_cita(
                _leer("Oficina (1-4): ") or "1",
                _leer("Método (certificado-digital/clave-pin/...): ") or "clave-pin",
                _leer("DNI/NIE/pasaporte: ") or "",
                _leer("Fecha AAAA-MM-DD: ") or "2099-01-15",
                _leer("Hora HH:MM: ") or "10:30",
            )
        elif opcion == "2":
            datos = solicitar_tramite(
                _leer("¿Presencial o telemático? ") or "telematico",
                _leer("Método: ") or "certificado-digital",
                _leer("DNI/NIE/pasaporte: ") or "",
                (_leer("¿Entrega inmediata digital? (s/n): ") or "n").lower() in ("s", "si", "sí"),
            )
        elif opcion == "3":
            datos = reportar_extravio(
                _leer("DNI/NIE/pasaporte: ") or "",
                _leer("Método: ") or "clave-pin",
                _leer("Número de tarjeta (opcional): ") or "",
            )
        elif opcion == "4":
            datos = entrega_tarjeta(
                _leer("DNI/NIE/pasaporte: ") or "",
                _leer("Método: ") or "certificado-digital",
                _leer("Soporte (digital/fisica): ") or "digital",
            )
        elif opcion == "5":
            datos = listar_metodos()
        elif opcion == "6":
            datos = listar_billetes()
        elif opcion == "0":
            return 0
        else:
            raise ErrorFacilitador("Opción no válida.")
    except ErrorFacilitador as exc:
        _imprimir({"estado": "error", "mensaje": str(exc), "programa": PROGRAMA}, json_mode)
        return 2
    _imprimir(datos, json_mode)
    return 0


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="facilitador.py", description=PROGRAMA)
    parser.add_argument("--json", action="store_true", help="Salida JSON")
    parser.add_argument("--version", action="version", version=f"%(prog)s {VERSION}")
    sub = parser.add_subparsers(dest="comando", required=True)

    def comun(p: argparse.ArgumentParser) -> None:
        p.add_argument("--json", action="store_true", default=argparse.SUPPRESS, help="Salida JSON")

    p_metodos = sub.add_parser("metodos", help="Listar métodos de identificación admitidos")
    comun(p_metodos)

    p_oficinas = sub.add_parser("oficinas", help="Listar oficinas de gestión")
    comun(p_oficinas)

    p_billetes = sub.add_parser("billetes", help="Billetes, abonos y descuentos")
    comun(p_billetes)

    p_cita = sub.add_parser("cita", help="Preparar solicitud de cita previa")
    comun(p_cita)
    p_cita.add_argument("--oficina", default="1")
    p_cita.add_argument("--metodo", default="clave-pin")
    p_cita.add_argument("--documento", required=True)
    p_cita.add_argument("--fecha", default="2099-01-15")
    p_cita.add_argument("--hora", default="10:30")
    p_cita.add_argument("--seed", default=None)

    p_tramite = sub.add_parser("tramite", help="Preparar trámite presencial o telemático")
    comun(p_tramite)
    p_tramite.add_argument("--modo", choices=["presencial", "telematico"], default="telematico")
    p_tramite.add_argument("--metodo", default="certificado-digital")
    p_tramite.add_argument("--documento", required=True)
    p_tramite.add_argument("--entrega-inmediata", action="store_true")
    p_tramite.add_argument("--seed", default=None)

    p_entrega = sub.add_parser("entrega", help="Preparar entrega inmediata de tarjeta")
    comun(p_entrega)
    p_entrega.add_argument("--documento", required=True)
    p_entrega.add_argument("--metodo", default="certificado-digital")
    p_entrega.add_argument("--soporte", choices=["digital", "fisica"], default="digital")
    p_entrega.add_argument("--seed", default=None)

    p_extravio = sub.add_parser("extravio", help="Preparar bloqueo por extravío o robo")
    comun(p_extravio)
    p_extravio.add_argument("--documento", required=True)
    p_extravio.add_argument("--metodo", default="clave-pin")
    p_extravio.add_argument("--numero-tarjeta", default="")
    p_extravio.add_argument("--seed", default=None)

    p_selftest = sub.add_parser("selftest", help="Ejecutar pruebas internas")
    comun(p_selftest)

    p_menu = sub.add_parser("menu", help="Menú interactivo")
    comun(p_menu)
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    args = construir_parser().parse_args(argv)
    json_mode = bool(getattr(args, "json", False))
    try:
        if args.comando == "metodos":
            datos = listar_metodos()
        elif args.comando == "oficinas":
            datos = listar_oficinas()
        elif args.comando == "billetes":
            datos = listar_billetes()
        elif args.comando == "cita":
            datos = solicitar_cita(args.oficina, args.metodo, args.documento, args.fecha, args.hora, args.seed)
        elif args.comando == "tramite":
            datos = solicitar_tramite(args.modo, args.metodo, args.documento, args.entrega_inmediata, args.seed)
        elif args.comando == "entrega":
            datos = entrega_tarjeta(args.documento, args.metodo, args.soporte, args.seed)
        elif args.comando == "extravio":
            datos = reportar_extravio(args.documento, args.metodo, args.numero_tarjeta, args.seed)
        elif args.comando == "selftest":
            datos = selftest()
        elif args.comando == "menu":
            return menu_interactivo(json_mode)
        else:  # pragma: no cover - argparse impide llegar aquí
            raise ErrorFacilitador("Comando desconocido")
    except ErrorFacilitador as exc:
        _imprimir({"estado": "error", "mensaje": str(exc), "programa": PROGRAMA}, json_mode)
        return 2
    _imprimir(datos, json_mode)
    return 0


if __name__ == "__main__":
    sys.exit(main())
