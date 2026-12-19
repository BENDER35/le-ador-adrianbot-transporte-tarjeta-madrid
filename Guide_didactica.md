# Guía didáctica · Leñador Adrian-Bot (transporte público de Madrid)

Guía en español. Las versiones en inglés, bable, andaluz, valenciano, euskera, alemán, darija marroquí y árabe están en [`docs/`](docs/INDICE.md).

## 1. Preparación

Instala la versión que corresponda a tu sistema (ver [README.md](README.md#uso-rápido)). No necesitas introducir credenciales en el programa: solo un DNI/NIE/pasaporte de prueba o el tuyo para generar el borrador.

```bash
python3 Scrippts/python/facilitador.py menu
```

## 2. Métodos de identificación

El portal oficial admite, según trámite, certificado digital o eDNI con NFC, Cl@ve PIN, Cl@ve Permanente, Cl@ve Móvil, usuario/contraseña y sello electrónico para representantes. El programa lista todos ellos con `metodos` y **nunca guarda secretos**:

```bash
python3 Scrippts/python/facilitador.py --json metodos
```

Cuando el asistente indique «confirme en el portal oficial», abre https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico y autentícate allí.

## 3. Cita previa

```bash
python3 Scrippts/python/facilitador.py --json cita \
  --oficina 1 --documento 12345678Z --metodo clave-pin \
  --fecha 2099-01-15 --hora 10:30 --seed ejemplo
```

Anota el código `CITA-...`. Lleva DNI/NIE, justificante de domicilio y foto reciente.

## 4. Trámite presencial o telemático

```bash
# Telemático
python3 Scrippts/python/facilitador.py --json tramite --modo telematico \
  --documento 12345678Z --metodo certificado-digital --entrega-inmediata

# Presencial
python3 Scrippts/python/facilitador.py --json tramite --modo presencial \
  --documento 12345678Z
```

El modo telemático genera un código `TRAMITE-...` de seguimiento de demostración; el presencial genera la lista de documentación y recuerda la cita.

## 5. Entrega inmediata

```bash
python3 Scrippts/python/facilitador.py --json entrega \
  --documento 12345678Z --metodo clave-permanente --soporte digital
```

Aparece un QR `TTP-MAD-DEMO-...` **no válido en validadores reales**. Si eliges `fisica`, se muestra un plazo orientativo de 2-3 días hábiles; confirma en el portal.

## 6. Extravío o robo

```bash
python3 Scrippts/python/facilitador.py --json extravio \
  --documento 12345678Z --metodo clave-movil --numero-tarjeta TTP000123
```

El asistente prepara: bloqueo, solicitud de nueva tarjeta, traslado de saldo y abono, y notificación. Para un bloqueo real usa el teléfono oficial que figura en el portal.

## 7. Billetes, abonos y descuentos

Consulta [`Descripcion_transporte.md`](Descripcion_transporte.md) o [`docs/es/TRANSPORTE.md`](docs/es/TRANSPORTE.md): billete sencillo, 10 viajes, Tarjeta Día, aeropuerto y zonas A/B1/B2/C1/C2; abonos infantil, joven, adulto y senior; descuentos por discapacidad (certificado ≥ 33 %) y familia numerosa.

## 8. Resolución de problemas

| Situación | Acción |
|---|---|
| «Método no admitido» | Usa los ids de `metodos`: `certificado-digital`, `clave-pin`, `clave-permanente`, `clave-movil`, `usuario-contraseña`, `sello-electronico`. |
| «Letra del DNI incorrecta» | Comprueba el documento; el programa valida el algoritmo de la letra. |
| «Fecha pasada» | Introduce una fecha futura en formato `AAAA-MM-DD`. |
| Código no válido en el metro | Es normal: los códigos son de demostración. Completa el trámite en el portal oficial. |
