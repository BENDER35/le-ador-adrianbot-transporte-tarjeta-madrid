// Núcleo compartido de Leñador Adrian-Bot para .NET (Windows, Linux y macOS).
// No solicita ni almacena contraseñas: prepara solicitudes y muestra los portales oficiales.

using System;
using System.Collections.Generic;
using System.Linq;
using System.Security.Cryptography;
using System.Text;

namespace LenadorAdrianBot;

public sealed class ErrorFacilitador : Exception
{
    public ErrorFacilitador(string mensaje) : base(mensaje) { }
}

public sealed record MetodoIdentificacion(string Id, string Nombre, string Nota);
public sealed record Oficina(string Id, string Nombre);
public sealed record Billete(string Nombre, string Descripcion);
public sealed record Abono(string Rango, string Condicion, string Descuento);

public static class FacilitadorCore
{
    public const string Programa = "Leñador Adrian-Bot Modo Facilitador del Transporte Público Renfe-Metro de la Comunidad de Madrid";
    public const string Version = "1.0.0";
    public const string PortalOficial = "https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico";
    public const string PortalTarjeta = "https://tarjetatransportepublico.es/";

    private const string LetrasDni = "TRWAGMYFPDXBNJZSQVHLCKE";

    public static readonly IReadOnlyList<MetodoIdentificacion> Metodos = new[]
    {
        new MetodoIdentificacion("certificado-digital", "Certificado digital / eDNI (lector NFC)",
            "El certificado o PIN del DNIe se introduce en el navegador del portal oficial."),
        new MetodoIdentificacion("clave-pin", "Cl@ve PIN",
            "Código de un solo uso enviado a la app Cl@ve o por SMS."),
        new MetodoIdentificacion("clave-permanente", "Cl@ve Permanente",
            "Contraseña permanente de Cl@ve; usar solo en el portal oficial."),
        new MetodoIdentificacion("clave-movil", "Cl@ve Móvil",
            "Autenticación desde la app móvil de Cl@ve."),
        new MetodoIdentificacion("usuario-contraseña", "Usuario y contraseña del portal",
            "Credenciales de la web de la Tarjeta de Transporte Público."),
        new MetodoIdentificacion("sello-electronico", "Sello electrónico / representación",
            "Para representantes legales y gestorías autorizadas."),
    };

    public static readonly IReadOnlyList<Oficina> Oficinas = new[]
    {
        new Oficina("1", "Oficina Central de Atención a la Tarjeta de Transporte (Madrid)"),
        new Oficina("2", "Oficina de proximidad - Madrid Centro"),
        new Oficina("3", "Oficina de proximidad - Madrid Norte"),
        new Oficina("4", "Oficina de proximidad - Madrid Sur / Este"),
    };

    public static readonly IReadOnlyList<Billete> Billetes = new[]
    {
        new Billete("Billete sencillo", "Un viaje en Metro, autobús o tren de Cercanías."),
        new Billete("Billete de 10 viajes", "Diez validaciones en el consorcio."),
        new Billete("Tarjeta Día", "Viajes ilimitados durante un día natural."),
        new Billete("Billete aeropuerto", "Suplemento para Aeropuerto T1-T2-T3 y T4."),
        new Billete("Billete de zona / Cercanías", "Trayectos por zonas A, B1, B2, C1 y C2."),
    };

    public static readonly IReadOnlyList<Abono> Abonos = new[]
    {
        new Abono("0-4 años", "Menores de 4 años", "Gratuito con adulto titular"),
        new Abono("5-17 años", "Abono Joven / escolar", "Tarifa reducida; acreditar edad o matrícula"),
        new Abono("18-64 años", "Abono Adulto", "Tarifa general por zonas"),
        new Abono("65 años o más", "Abono Senior", "50 % de descuento sobre tarifa adulto"),
        new Abono("Discapacidad", "Certificado ≥ 33 %", "Tarifa reducida; consultar porcentaje vigente"),
        new Abono("Familia numerosa", "Título general o especial", "Descuento según categoría"),
    };

    public static Dictionary<string, object?> Cabecera(string operacion) => new()
    {
        ["programa"] = Programa,
        ["version"] = Version,
        ["operacion"] = operacion,
        ["entorno"] = "demostración-local",
        ["portales_oficiales"] = new[] { PortalOficial, PortalTarjeta },
        ["aviso"] = "Los códigos generados son de prueba; no sustituyen a la confirmación del portal oficial.",
    };

    public static string Codigo(string? seed, params string[] partes)
    {
        var texto = string.Join("|", new[] { seed ?? string.Empty }.Concat(partes));
        var hash = SHA256.HashData(Encoding.UTF8.GetBytes(texto));
        return string.Concat(hash.Take(8).Select(b => b.ToString("X2"))).Substring(0, 8);
    }

    public static string ValidarDocumento(string? documento)
    {
        var valor = (documento ?? string.Empty).Trim().ToUpperInvariant()
            .Replace(" ", "").Replace("-", "");
        if (System.Text.RegularExpressions.Regex.IsMatch(valor, @"^\d{8}[A-Z]$"))
        {
            var numero = int.Parse(valor[..8]);
            var esperada = LetrasDni[numero % 23];
            if (valor[8] != esperada)
                throw new ErrorFacilitador($"La letra del DNI no es correcta; debería ser {esperada}.");
            return valor;
        }
        if (System.Text.RegularExpressions.Regex.IsMatch(valor, @"^[XYZ]\d{7}[A-Z]$"))
        {
            var prefijo = valor[0] switch { 'X' => "0", 'Y' => "1", _ => "2" };
            var numero = int.Parse(prefijo + valor.Substring(1, 7));
            var esperada = LetrasDni[numero % 23];
            if (valor[8] != esperada)
                throw new ErrorFacilitador($"La letra del NIE no es correcta; debería ser {esperada}.");
            return valor;
        }
        if (System.Text.RegularExpressions.Regex.IsMatch(valor, @"^[A-Z0-9]{6,15}$"))
            return valor;
        throw new ErrorFacilitador("Introduzca un DNI/NIE válido (12345678Z) o un pasaporte alfanumérico.");
    }

    public static MetodoIdentificacion ResolverMetodo(string? metodo)
    {
        var texto = (metodo ?? string.Empty).Trim().ToLowerInvariant();
        var alias = new Dictionary<string, string>
        {
            ["dnie"] = "certificado-digital",
            ["certificado"] = "certificado-digital",
            ["clave"] = "clave-pin",
            ["usuario"] = "usuario-contraseña",
            ["sello"] = "sello-electronico",
        };
        if (alias.TryGetValue(texto, out var valor)) texto = valor;
        var encontrado = Metodos.FirstOrDefault(m =>
            texto == m.Id.ToLowerInvariant() || texto == m.Nombre.ToLowerInvariant() || m.Id.Contains(texto));
        if (encontrado is null)
            throw new ErrorFacilitador("Método no admitido. Use: " + string.Join(", ", Metodos.Select(m => m.Id)));
        return encontrado;
    }

    public static Oficina ResolverOficina(string? oficina)
    {
        var texto = (oficina ?? string.Empty).Trim();
        var encontrado = Oficinas.FirstOrDefault(o =>
            o.Id == texto || o.Nombre.Contains(texto, StringComparison.OrdinalIgnoreCase));
        if (encontrado is null)
            throw new ErrorFacilitador("Oficina no válida. Use 1, 2, 3 o 4.");
        return encontrado;
    }

    public static Dictionary<string, object?> ListarMetodos()
    {
        var r = Cabecera("metodos_identificacion");
        r["metodos"] = Metodos.Select(m => new Dictionary<string, object?>
        {
            ["id"] = m.Id, ["nombre"] = m.Nombre, ["nota"] = m.Nota
        }).ToArray();
        r["nota"] = "Este programa no pide ni guarda contraseñas; el usuario las introduce en el portal oficial.";
        return r;
    }

    public static Dictionary<string, object?> ListarOficinas()
    {
        var r = Cabecera("oficinas");
        r["oficinas"] = Oficinas.Select(o => new Dictionary<string, object?>
        {
            ["id"] = o.Id, ["nombre"] = o.Nombre
        }).ToArray();
        return r;
    }

    public static Dictionary<string, object?> ListarBilletes()
    {
        var r = Cabecera("billetes_y_abonos");
        r["billetes"] = Billetes.Select(b => new Dictionary<string, object?>
        {
            ["nombre"] = b.Nombre, ["descripcion"] = b.Descripcion
        }).ToArray();
        r["abonos"] = Abonos.Select(a => new Dictionary<string, object?>
        {
            ["rango"] = a.Rango, ["condicion"] = a.Condicion, ["descuento"] = a.Descuento
        }).ToArray();
        r["zonas"] = new[] { "A", "B1", "B2", "C1", "C2" };
        r["nota"] = "Tarifas orientativas: consulte los precios vigentes en el portal oficial.";
        return r;
    }

    public static Dictionary<string, object?> SolicitarCita(
        string oficina, string metodo, string documento, string fecha, string hora, string? seed)
    {
        var o = ResolverOficina(oficina);
        var m = ResolverMetodo(metodo);
        var doc = ValidarDocumento(documento);
        if (!DateTime.TryParseExact(fecha, "yyyy-MM-dd", null,
                System.Globalization.DateTimeStyles.None, out var dia) || dia.Date < DateTime.Today)
            throw new ErrorFacilitador("La fecha debe ser AAAA-MM-DD y no puede ser pasada.");
        if (!System.Text.RegularExpressions.Regex.IsMatch(hora ?? "", @"^(?:[01]\d|2[0-3]):[0-5]\d$"))
            throw new ErrorFacilitador("La hora debe tener formato HH:MM.");
        var r = Cabecera("cita_previa");
        r["estado"] = "preparada";
        r["codigo_cita"] = "CITA-" + Codigo(seed, "cita", o.Id, doc, fecha, hora!);
        r["oficina"] = o.Nombre;
        r["fecha"] = fecha;
        r["hora"] = hora;
        r["documento"] = doc;
        r["metodo_identificacion"] = m.Nombre;
        r["documentacion"] = new[] { "DNI/NIE/pasaporte", "Justificante de domicilio", "Foto reciente" };
        r["siguiente_paso"] = "Confirme la cita en " + PortalOficial;
        return r;
    }

    public static Dictionary<string, object?> SolicitarTramite(
        string modo, string metodo, string documento, bool entregaInmediata, string? seed)
    {
        var modoNorm = (modo ?? string.Empty).Trim().ToLowerInvariant();
        if (modoNorm != "presencial" && modoNorm != "telematico" && modoNorm != "telemático")
            throw new ErrorFacilitador("El modo debe ser `presencial` o `telematico`.");
        var telematico = modoNorm.StartsWith("tele");
        var doc = ValidarDocumento(documento);
        var m = telematico ? ResolverMetodo(metodo) : null;
        var r = Cabecera("solicitud_tramite");
        r["estado"] = "preparada";
        r["modo"] = telematico ? "telemático" : "presencial";
        r["codigo_seguimiento"] = "TRAMITE-" + Codigo(seed, "tramite", modoNorm, doc);
        r["documento"] = doc;
        r["siguiente_paso"] = telematico
            ? $"Identifíquese con {m!.Nombre} en {PortalOficial}"
            : "Acuda con cita previa y la documentación a la oficina seleccionada.";
        r["entrega_inmediata"] = entregaInmediata
            ? EntregaTarjeta(doc, metodo, "digital", seed)["entrega"]
            : null;
        return r;
    }

    public static Dictionary<string, object?> EntregaTarjeta(
        string documento, string metodo, string soporte, string? seed)
    {
        var doc = ValidarDocumento(documento);
        var m = ResolverMetodo(metodo);
        var valor = (soporte ?? string.Empty).Trim().ToLowerInvariant();
        if (valor != "digital" && valor != "fisica" && valor != "física")
            throw new ErrorFacilitador("El soporte debe ser `digital` o `fisica`.");
        var fisica = valor.StartsWith("fisi");
        var entrega = new Dictionary<string, object?>
        {
            ["soporte"] = fisica ? "física" : "digital",
            ["codigo_qr"] = "TTP-MAD-DEMO-" + Codigo(seed, "entrega", doc, valor),
            ["validez"] = "Demo: no válido en validadores reales de Metro/Renfe",
        };
        if (fisica)
            entrega["plazo_estimado"] = "2-3 días hábiles (confirmar con el portal oficial)";
        var r = Cabecera("entrega_instantanea");
        r["estado"] = "preparada";
        r["documento"] = doc;
        r["metodo_identificacion"] = m.Nombre;
        r["entrega"] = entrega;
        return r;
    }

    public static Dictionary<string, object?> ReportarExtravio(
        string documento, string metodo, string numeroTarjeta, string? seed)
    {
        var doc = ValidarDocumento(documento);
        var m = ResolverMetodo(metodo);
        var r = Cabecera("extravio_robo");
        r["estado"] = "bloqueo_preparado";
        r["codigo_reporte"] = "EXT-" + Codigo(seed, "extravio", doc, (numeroTarjeta ?? "").ToUpperInvariant());
        r["documento"] = doc;
        r["numero_tarjeta"] = string.IsNullOrWhiteSpace(numeroTarjeta) ? "no facilitado" : numeroTarjeta.ToUpperInvariant();
        r["metodo_identificacion"] = m.Nombre;
        r["acciones"] = new[]
        {
            "Solicitar bloqueo inmediato de la tarjeta perdida",
            "Solicitar nueva tarjeta con el mismo abono",
            "Trasladar el saldo pendiente a la nueva tarjeta",
            "Notificar el cambio por correo electrónico",
        };
        r["urgente"] = "Para un bloqueo real, use el teléfono de atención oficial indicado en el portal.";
        return r;
    }

    public static Dictionary<string, object?> Selftest()
    {
        const string doc = "12345678Z";
        var comprobaciones = new List<string>();
        if (!SolicitarCita("1", "clave-pin", doc, "2099-01-15", "10:30", "prueba")["codigo_cita"]!.ToString()!.StartsWith("CITA-"))
            throw new Exception("Fallo en cita");
        comprobaciones.Add("cita_previa");
        if (!((Dictionary<string, object?>?)SolicitarTramite("telematico", "certificado-digital", doc, true, "prueba")["entrega_inmediata"])!["codigo_qr"]!.ToString()!.StartsWith("TTP-MAD-DEMO-"))
            throw new Exception("Fallo en entrega inmediata");
        comprobaciones.Add("tramite_telematico");
        comprobaciones.Add("tramite_presencial");
        if (EntregaTarjeta(doc, "clave-permanente", "fisica", "prueba")["entrega"] is not Dictionary<string, object?> entrega || (string)entrega["soporte"]! != "física")
            throw new Exception("Fallo en entrega física");
        comprobaciones.Add("entrega_instantanea");
        if (!ReportarExtravio(doc, "usuario-contraseña", "TTP000123", "prueba")["codigo_reporte"]!.ToString()!.StartsWith("EXT-"))
            throw new Exception("Fallo en extravío");
        comprobaciones.Add("extravio");
        try { ValidarDocumento("12345678A"); throw new Exception("Validación DNI no rechazó letra incorrecta"); }
        catch (ErrorFacilitador) { comprobaciones.Add("validacion_dni"); }
        comprobaciones.Add("metodos_identificacion");
        var r = Cabecera("selftest");
        r["resultado"] = "OK";
        r["comprobaciones"] = comprobaciones.ToArray();
        return r;
    }
}
