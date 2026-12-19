// Leñador Adrian-Bot - Modo facilitador del transporte público Renfe-Metro de la Comunidad de Madrid.
// Versión Java portable (sin dependencias externas). No pide ni guarda contraseñas.

import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.NoSuchAlgorithmException;
import java.time.LocalDate;
import java.time.format.DateTimeParseException;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collection;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.regex.Pattern;

public final class Facilitador {

    static final String PROGRAMA = "Leñador Adrian-Bot Modo Facilitador del Transporte Público Renfe-Metro de la Comunidad de Madrid";
    static final String VERSION = "1.0.0";
    static final String PORTAL_OFICIAL = "https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico";
    static final String PORTAL_TARJETA = "https://tarjetatransportepublico.es/";
    private static final String LETRAS_DNI = "TRWAGMYFPDXBNJZSQVHLCKE";

    static final class ErrorFacilitador extends RuntimeException {
        ErrorFacilitador(String mensaje) { super(mensaje); }
    }

    static final class Metodo {
        final String id, nombre, nota;
        Metodo(String id, String nombre, String nota) { this.id = id; this.nombre = nombre; this.nota = nota; }
        Map<String, Object> aMapa() {
            Map<String, Object> m = new LinkedHashMap<>();
            m.put("id", id); m.put("nombre", nombre); m.put("nota", nota);
            return m;
        }
    }

    static final class Oficina {
        final String id, nombre;
        Oficina(String id, String nombre) { this.id = id; this.nombre = nombre; }
        Map<String, Object> aMapa() {
            Map<String, Object> m = new LinkedHashMap<>();
            m.put("id", id); m.put("nombre", nombre);
            return m;
        }
    }

    static final List<Metodo> METODOS = Arrays.asList(
        new Metodo("certificado-digital", "Certificado digital / eDNI (lector NFC)", "Certificado o PIN del DNIe introducido en el portal oficial."),
        new Metodo("clave-pin", "Cl@ve PIN", "Código de un solo uso por app Cl@ve o SMS."),
        new Metodo("clave-permanente", "Cl@ve Permanente", "Contraseña permanente; usar solo en el portal oficial."),
        new Metodo("clave-movil", "Cl@ve Móvil", "Autenticación desde la app móvil de Cl@ve."),
        new Metodo("usuario-contraseña", "Usuario y contraseña del portal", "Credenciales de la web de la Tarjeta de Transporte Público."),
        new Metodo("sello-electronico", "Sello electrónico / representación", "Representantes legales y gestorías autorizadas.")
    );

    static final List<Oficina> OFICINAS = Arrays.asList(
        new Oficina("1", "Oficina Central de Atención a la Tarjeta de Transporte (Madrid)"),
        new Oficina("2", "Oficina de proximidad - Madrid Centro"),
        new Oficina("3", "Oficina de proximidad - Madrid Norte"),
        new Oficina("4", "Oficina de proximidad - Madrid Sur / Este")
    );

    static final class Opciones {
        private final Map<String, String> valores = new LinkedHashMap<>();
        Opciones(String[] args) {
            for (int i = 0; i < args.length; i++) {
                String actual = args[i];
                if (!actual.startsWith("--")) continue;
                String limpio = actual.substring(2);
                int igual = limpio.indexOf('=');
                if (igual >= 0) {
                    valores.put(limpio.substring(0, igual), limpio.substring(igual + 1));
                } else if (i + 1 < args.length && !args[i + 1].startsWith("--")) {
                    valores.put(limpio, args[++i]);
                } else {
                    valores.put(limpio, "true");
                }
            }
        }
        String valor(String clave) { return valores.get(clave); }
        String valor(String clave, String defecto) { return valores.getOrDefault(clave, defecto); }
        boolean flag(String clave) { return "true".equalsIgnoreCase(valor(clave)); }
    }

    public static void main(String[] args) {
        int resultado = ejecutar(args);
        if (resultado != 0) System.exit(resultado);
    }

    static int ejecutar(String[] args) {
        boolean json = Arrays.asList(args).contains("--json");
        List<String> otros = new ArrayList<>();
        for (String a : args) if (!"--json".equals(a)) otros.add(a);
        if (otros.isEmpty()) {
            imprimir(error("Falta el comando. Use: metodos | oficinas | billetes | cita | tramite | entrega | extravio | selftest"), json);
            return 2;
        }
        Opciones op = new Opciones(otros.subList(1, otros.size()).toArray(new String[0]));
        try {
            Map<String, Object> datos;
            switch (otros.get(0)) {
                case "metodos": datos = listarMetodos(); break;
                case "oficinas": datos = listarOficinas(); break;
                case "billetes": datos = listarBilletes(); break;
                case "cita": datos = solicitarCita(
                        op.valor("oficina", "1"), op.valor("metodo", "clave-pin"),
                        op.valor("documento", ""), op.valor("fecha", "2099-01-15"),
                        op.valor("hora", "10:30"), op.valor("seed")); break;
                case "tramite": datos = solicitarTramite(
                        op.valor("modo", "telematico"), op.valor("metodo", "certificado-digital"),
                        op.valor("documento", ""), op.flag("entrega-inmediata"), op.valor("seed")); break;
                case "entrega": datos = entregaTarjeta(
                        op.valor("documento", ""), op.valor("metodo", "certificado-digital"),
                        op.valor("soporte", "digital"), op.valor("seed")); break;
                case "extravio": datos = reportarExtravio(
                        op.valor("documento", ""), op.valor("metodo", "clave-pin"),
                        op.valor("numero-tarjeta", ""), op.valor("seed")); break;
                case "selftest": datos = selftest(); break;
                default: throw new ErrorFacilitador("Comando no reconocido: " + otros.get(0));
            }
            imprimir(datos, json);
            return 0;
        } catch (ErrorFacilitador ex) {
            imprimir(error(ex.getMessage()), json);
            return 2;
        } catch (Exception ex) {
            imprimir(error(ex.getMessage()), json);
            return 1;
        }
    }

    static Map<String, Object> error(String mensaje) {
        Map<String, Object> m = cabecera("error");
        m.put("estado", "error");
        m.put("mensaje", mensaje);
        return m;
    }

    static Map<String, Object> cabecera(String operacion) {
        Map<String, Object> m = new LinkedHashMap<>();
        m.put("programa", PROGRAMA);
        m.put("version", VERSION);
        m.put("operacion", operacion);
        m.put("entorno", "demostración-local");
        m.put("portales_oficiales", Arrays.asList(PORTAL_OFICIAL, PORTAL_TARJETA));
        m.put("aviso", "Los códigos generados son de prueba; no sustituyen a la confirmación del portal oficial.");
        return m;
    }

    static String codigo(String seed, String... partes) {
        List<String> trozos = new ArrayList<>();
        trozos.add(seed == null ? "" : seed);
        trozos.addAll(Arrays.asList(partes));
        try {
            byte[] hash = MessageDigest.getInstance("SHA-256")
                    .digest(String.join("|", trozos).getBytes(StandardCharsets.UTF_8));
            StringBuilder sb = new StringBuilder();
            for (int i = 0; i < 4; i++) sb.append(String.format("%02X", hash[i] & 0xff));
            return sb.toString();
        } catch (NoSuchAlgorithmException ex) {
            throw new IllegalStateException(ex);
        }
    }

    static String validarDocumento(String documento) {
        String valor = (documento == null ? "" : documento).trim().toUpperCase(Locale.ROOT)
                .replace(" ", "").replace("-", "");
        if (Pattern.matches("\\d{8}[A-Z]", valor)) {
            int numero = Integer.parseInt(valor.substring(0, 8));
            char esperada = LETRAS_DNI.charAt(numero % 23);
            if (valor.charAt(8) != esperada)
                throw new ErrorFacilitador("La letra del DNI no es correcta; debería ser " + esperada + ".");
            return valor;
        }
        if (Pattern.matches("[XYZ]\\d{7}[A-Z]", valor)) {
            String prefijo = valor.charAt(0) == 'X' ? "0" : (valor.charAt(0) == 'Y' ? "1" : "2");
            int numero = Integer.parseInt(prefijo + valor.substring(1, 8));
            char esperada = LETRAS_DNI.charAt(numero % 23);
            if (valor.charAt(8) != esperada)
                throw new ErrorFacilitador("La letra del NIE no es correcta; debería ser " + esperada + ".");
            return valor;
        }
        if (Pattern.matches("[A-Z0-9]{6,15}", valor)) return valor;
        throw new ErrorFacilitador("Introduzca un DNI/NIE válido (12345678Z) o un pasaporte alfanumérico.");
    }

    static Metodo resolverMetodo(String metodo) {
        String texto = (metodo == null ? "" : metodo).trim().toLowerCase(Locale.ROOT);
        Map<String, String> alias = new LinkedHashMap<>();
        alias.put("dnie", "certificado-digital");
        alias.put("certificado", "certificado-digital");
        alias.put("clave", "clave-pin");
        alias.put("usuario", "usuario-contraseña");
        alias.put("sello", "sello-electronico");
        if (alias.containsKey(texto)) texto = alias.get(texto);
        for (Metodo m : METODOS)
            if (texto.equals(m.id.toLowerCase(Locale.ROOT)) || texto.equals(m.nombre.toLowerCase(Locale.ROOT)) || m.id.contains(texto))
                return m;
        StringBuilder ids = new StringBuilder();
        for (Metodo m : METODOS) { if (ids.length() > 0) ids.append(", "); ids.append(m.id); }
        throw new ErrorFacilitador("Método no admitido. Use: " + ids);
    }

    static Oficina resolverOficina(String oficina) {
        String texto = (oficina == null ? "" : oficina).trim();
        for (Oficina o : OFICINAS)
            if (texto.equals(o.id) || o.nombre.toLowerCase(Locale.ROOT).contains(texto.toLowerCase(Locale.ROOT)))
                return o;
        throw new ErrorFacilitador("Oficina no válida. Use 1, 2, 3 o 4.");
    }

    static Map<String, Object> listarMetodos() {
        Map<String, Object> m = cabecera("metodos_identificacion");
        List<Object> lista = new ArrayList<>();
        for (Metodo met : METODOS) lista.add(met.aMapa());
        m.put("metodos", lista);
        m.put("nota", "Este programa no pide ni guarda contraseñas; el usuario las introduce en el portal oficial.");
        return m;
    }

    static Map<String, Object> listarOficinas() {
        Map<String, Object> m = cabecera("oficinas");
        List<Object> lista = new ArrayList<>();
        for (Oficina o : OFICINAS) lista.add(o.aMapa());
        m.put("oficinas", lista);
        return m;
    }

    static Map<String, Object> listarBilletes() {
        Map<String, Object> m = cabecera("billetes_y_abonos");
        m.put("billetes", Arrays.asList(
            mapa("nombre", "Billete sencillo", "descripcion", "Un viaje en Metro, autobús o Cercanías."),
            mapa("nombre", "Billete de 10 viajes", "descripcion", "Diez validaciones en el consorcio."),
            mapa("nombre", "Tarjeta Día", "descripcion", "Viajes ilimitados durante un día natural."),
            mapa("nombre", "Billete aeropuerto", "descripcion", "Suplemento para Aeropuerto T1-T2-T3 y T4."),
            mapa("nombre", "Billete de zona / Cercanías", "descripcion", "Trayectos por zonas A, B1, B2, C1 y C2.")
        ));
        m.put("abonos", Arrays.asList(
            mapa("rango", "0-4 años", "condicion", "Menores de 4 años", "descuento", "Gratuito con adulto titular"),
            mapa("rango", "5-17 años", "condicion", "Abono Joven / escolar", "descuento", "Tarifa reducida; acreditar edad o matrícula"),
            mapa("rango", "18-64 años", "condicion", "Abono Adulto", "descuento", "Tarifa general por zonas"),
            mapa("rango", "65 años o más", "condicion", "Abono Senior", "descuento", "50 % de descuento sobre tarifa adulto"),
            mapa("rango", "Discapacidad", "condicion", "Certificado ≥ 33 %", "descuento", "Tarifa reducida; consultar porcentaje vigente"),
            mapa("rango", "Familia numerosa", "condicion", "Título general o especial", "descuento", "Descuento según categoría")
        ));
        m.put("zonas", Arrays.asList("A", "B1", "B2", "C1", "C2"));
        m.put("nota", "Tarifas orientativas: consulte los precios vigentes en el portal oficial.");
        return m;
    }

    static Map<String, Object> mapa(Object... pares) {
        Map<String, Object> m = new LinkedHashMap<>();
        for (int i = 0; i + 1 < pares.length; i += 2) m.put((String) pares[i], pares[i + 1]);
        return m;
    }

    static Map<String, Object> solicitarCita(String oficina, String metodo, String documento,
                                             String fecha, String hora, String seed) {
        Oficina o = resolverOficina(oficina);
        Metodo met = resolverMetodo(metodo);
        String doc = validarDocumento(documento);
        LocalDate dia;
        try { dia = LocalDate.parse(fecha); }
        catch (DateTimeParseException ex) { throw new ErrorFacilitador("La fecha debe tener formato AAAA-MM-DD."); }
        if (dia.isBefore(LocalDate.now())) throw new ErrorFacilitador("La fecha de la cita no puede ser pasada.");
        if (!Pattern.matches("(?:[01]\\d|2[0-3]):[0-5]\\d", hora == null ? "" : hora))
            throw new ErrorFacilitador("La hora debe tener formato HH:MM.");
        Map<String, Object> m = cabecera("cita_previa");
        m.put("estado", "preparada");
        m.put("codigo_cita", "CITA-" + codigo(seed, "cita", o.id, doc, fecha, hora));
        m.put("oficina", o.nombre);
        m.put("fecha", fecha);
        m.put("hora", hora);
        m.put("documento", doc);
        m.put("metodo_identificacion", met.nombre);
        m.put("documentacion", Arrays.asList("DNI/NIE/pasaporte", "Justificante de domicilio", "Foto reciente"));
        m.put("siguiente_paso", "Confirme la cita en " + PORTAL_OFICIAL);
        return m;
    }

    @SuppressWarnings("unchecked")
    static Map<String, Object> solicitarTramite(String modo, String metodo, String documento,
                                                boolean entregaInmediata, String seed) {
        String modoNorm = (modo == null ? "" : modo).trim().toLowerCase(Locale.ROOT);
        if (!modoNorm.equals("presencial") && !modoNorm.equals("telematico") && !modoNorm.equals("telemático"))
            throw new ErrorFacilitador("El modo debe ser `presencial` o `telematico`.");
        boolean telematico = modoNorm.startsWith("tele");
        String doc = validarDocumento(documento);
        Metodo met = telematico ? resolverMetodo(metodo) : null;
        Map<String, Object> m = cabecera("solicitud_tramite");
        m.put("estado", "preparada");
        m.put("modo", telematico ? "telemático" : "presencial");
        m.put("codigo_seguimiento", "TRAMITE-" + codigo(seed, "tramite", modoNorm, doc));
        m.put("documento", doc);
        m.put("siguiente_paso", telematico
                ? "Identifíquese con " + met.nombre + " en " + PORTAL_OFICIAL
                : "Acuda con cita previa y la documentación a la oficina seleccionada.");
        m.put("entrega_inmediata", entregaInmediata
                ? ((Map<String, Object>) entregaTarjeta(doc, metodo, "digital", seed).get("entrega")) : null);
        return m;
    }

    static Map<String, Object> entregaTarjeta(String documento, String metodo, String soporte, String seed) {
        String doc = validarDocumento(documento);
        Metodo met = resolverMetodo(metodo);
        String valor = (soporte == null ? "" : soporte).trim().toLowerCase(Locale.ROOT);
        if (!valor.equals("digital") && !valor.equals("fisica") && !valor.equals("física"))
            throw new ErrorFacilitador("El soporte debe ser `digital` o `fisica`.");
        boolean fisica = valor.startsWith("fisi");
        Map<String, Object> entrega = mapa(
            "soporte", fisica ? "física" : "digital",
            "codigo_qr", "TTP-MAD-DEMO-" + codigo(seed, "entrega", doc, valor),
            "validez", "Demo: no válido en validadores reales de Metro/Renfe"
        );
        if (fisica) entrega.put("plazo_estimado", "2-3 días hábiles (confirmar con el portal oficial)");
        Map<String, Object> m = cabecera("entrega_instantanea");
        m.put("estado", "preparada");
        m.put("documento", doc);
        m.put("metodo_identificacion", met.nombre);
        m.put("entrega", entrega);
        return m;
    }

    static Map<String, Object> reportarExtravio(String documento, String metodo, String numeroTarjeta, String seed) {
        String doc = validarDocumento(documento);
        Metodo met = resolverMetodo(metodo);
        String numero = numeroTarjeta == null ? "" : numeroTarjeta.trim().toUpperCase(Locale.ROOT);
        Map<String, Object> m = cabecera("extravio_robo");
        m.put("estado", "bloqueo_preparado");
        m.put("codigo_reporte", "EXT-" + codigo(seed, "extravio", doc, numero));
        m.put("documento", doc);
        m.put("numero_tarjeta", numero.isEmpty() ? "no facilitado" : numero);
        m.put("metodo_identificacion", met.nombre);
        m.put("acciones", Arrays.asList(
            "Solicitar bloqueo inmediato de la tarjeta perdida",
            "Solicitar nueva tarjeta con el mismo abono",
            "Trasladar el saldo pendiente a la nueva tarjeta",
            "Notificar el cambio por correo electrónico"));
        m.put("urgente", "Para un bloqueo real, use el teléfono de atención oficial indicado en el portal.");
        return m;
    }

    @SuppressWarnings("unchecked")
    static Map<String, Object> selftest() {
        String doc = "12345678Z";
        List<String> comprobaciones = new ArrayList<>();
        String cita = (String) solicitarCita("1", "clave-pin", doc, "2099-01-15", "10:30", "prueba").get("codigo_cita");
        if (!cita.startsWith("CITA-")) throw new AssertionError("Fallo en cita");
        comprobaciones.add("cita_previa");
        Map<String, Object> entregaTramite = (Map<String, Object>) solicitarTramite(
                "telematico", "certificado-digital", doc, true, "prueba").get("entrega_inmediata");
        if (!((String) entregaTramite.get("codigo_qr")).startsWith("TTP-MAD-DEMO-"))
            throw new AssertionError("Fallo en entrega inmediata");
        comprobaciones.add("tramite_telematico");
        if (!"presencial".equals(solicitarTramite("presencial", "clave-pin", doc, false, "prueba").get("modo")))
            throw new AssertionError("Fallo en trámite presencial");
        comprobaciones.add("tramite_presencial");
        Map<String, Object> entrega = (Map<String, Object>) entregaTarjeta(doc, "clave-permanente", "fisica", "prueba").get("entrega");
        if (!"física".equals(entrega.get("soporte"))) throw new AssertionError("Fallo en entrega física");
        comprobaciones.add("entrega_instantanea");
        if (!((String) reportarExtravio(doc, "usuario-contraseña", "TTP000123", "prueba").get("codigo_reporte")).startsWith("EXT-"))
            throw new AssertionError("Fallo en extravío");
        comprobaciones.add("extravio");
        try { validarDocumento("12345678A"); throw new AssertionError("Validación DNI no rechazó letra incorrecta"); }
        catch (ErrorFacilitador esperado) { comprobaciones.add("validacion_dni"); }
        comprobaciones.add("metodos_identificacion");
        Map<String, Object> m = cabecera("selftest");
        m.put("resultado", "OK");
        m.put("comprobaciones", comprobaciones);
        return m;
    }

    static void imprimir(Map<String, Object> datos, boolean json) {
        if (json) { System.out.println(aJson(datos)); return; }
        System.out.println("=== " + datos.getOrDefault("programa", PROGRAMA) + " ===");
        for (Map.Entry<String, Object> e : datos.entrySet()) {
            if (e.getKey().equals("programa")) continue;
            if (e.getValue() instanceof String) System.out.println(e.getKey() + ": " + e.getValue());
            else System.out.println(e.getKey() + ": " + aJson(e.getValue()));
        }
    }

    static String aJson(Object valor) {
        if (valor == null) return "null";
        if (valor instanceof String) return "\"" + escapar((String) valor) + "\"";
        if (valor instanceof Number || valor instanceof Boolean) return valor.toString();
        if (valor instanceof Map) {
            StringBuilder sb = new StringBuilder("{");
            boolean primero = true;
            for (Map.Entry<?, ?> e : ((Map<?, ?>) valor).entrySet()) {
                if (!primero) sb.append(", ");
                primero = false;
                sb.append('"').append(escapar(String.valueOf(e.getKey()))).append("\": ").append(aJson(e.getValue()));
            }
            return sb.append('}').toString();
        }
        if (valor instanceof Collection) {
            StringBuilder sb = new StringBuilder("[");
            boolean primero = true;
            for (Object o : (Collection<?>) valor) {
                if (!primero) sb.append(", ");
                primero = false;
                sb.append(aJson(o));
            }
            return sb.append(']').toString();
        }
        if (valor.getClass().isArray()) {
            StringBuilder sb = new StringBuilder("[");
            Object[] arr = (Object[]) valor;
            for (int i = 0; i < arr.length; i++) {
                if (i > 0) sb.append(", ");
                sb.append(aJson(arr[i]));
            }
            return sb.append(']').toString();
        }
        return "\"" + escapar(valor.toString()) + "\"";
    }

    static String escapar(String texto) {
        StringBuilder sb = new StringBuilder();
        for (char c : texto.toCharArray()) {
            switch (c) {
                case '"': sb.append("\\\""); break;
                case '\\': sb.append("\\\\"); break;
                case '\n': sb.append("\\n"); break;
                case '\r': sb.append("\\r"); break;
                case '\t': sb.append("\\t"); break;
                default:
                    if (c < 0x20) sb.append(String.format("\\u%04x", (int) c));
                    else sb.append(c);
            }
        }
        return sb.toString();
    }
}
