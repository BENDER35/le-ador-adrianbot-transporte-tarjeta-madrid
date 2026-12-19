#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Pruebas unitarias del facilitador Python."""

import contextlib
import importlib.util
import io
import json
import pathlib
import sys
import unittest

RAIZ = pathlib.Path(__file__).resolve().parents[1]
RUTA = RAIZ / "Scrippts" / "python" / "facilitador.py"
spec = importlib.util.spec_from_file_location("facilitador", RUTA)
facilitador = importlib.util.module_from_spec(spec)
spec.loader.exec_module(facilitador)


class PruebasFacilitador(unittest.TestCase):
    def test_selftest_interno(self):
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            codigo = facilitador.main(["--json", "selftest"])
        self.assertEqual(codigo, 0)
        datos = json.loads(salida.getvalue())
        self.assertEqual(datos["resultado"], "OK")

    def test_flujos_principales(self):
        cita = facilitador.solicitar_cita("1", "clave-pin", "12345678Z", "2099-01-15", "10:30", "t")
        self.assertTrue(cita["codigo_cita"].startswith("CITA-"))
        tramite = facilitador.solicitar_tramite("telematico", "dnie", "12345678Z", True, "t")
        self.assertIn("codigo_qr", tramite["entrega_inmediata"])
        extravio = facilitador.reportar_extravio("12345678Z", "clave-movil", "TTP1", "t")
        self.assertEqual(len(extravio["acciones"]), 4)

    def test_metodos_identificacion_completos(self):
        ids = {m["id"] for m in facilitador.METODOS_IDENTIFICACION}
        self.assertTrue(
            {"certificado-digital", "clave-pin", "clave-permanente", "clave-movil",
             "usuario-contraseña", "sello-electronico"}.issubset(ids)
        )

    def test_validacion_rechaza_letra_incorrecta(self):
        with self.assertRaises(facilitador.ErrorFacilitador):
            facilitador.validar_documento("12345678A")

    def test_cli_error_devuelve_codigo(self):
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            codigo = facilitador.main(["--json", "cita", "--documento", "!!"])
        self.assertEqual(codigo, 2)
        self.assertEqual(json.loads(salida.getvalue())["estado"], "error")

    def test_cli_entrega_fisica(self):
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            codigo = facilitador.main([
                "--json", "entrega", "--documento", "12345678Z", "--soporte", "fisica", "--seed", "t"
            ])
        self.assertEqual(codigo, 0)
        datos = json.loads(salida.getvalue())
        self.assertEqual(datos["entrega"]["soporte"], "física")


if __name__ == "__main__":
    unittest.main(verbosity=2)
