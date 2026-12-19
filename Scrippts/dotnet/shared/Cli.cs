// CLI compartida para las versiones .NET de Windows, Linux y macOS.

using System;
using System.Collections.Generic;
using System.Linq;
using System.Text.Encodings.Web;
using System.Text.Json;

namespace LenadorAdrianBot;

public static class Cli
{
    private static readonly JsonSerializerOptions JsonOpciones = new()
    {
        WriteIndented = true,
        Encoder = JavaScriptEncoder.UnsafeRelaxedJsonEscaping,
    };

    public static int Run(string[] args)
    {
        var json = args.Contains("--json");
        var otros = args.Where(a => a != "--json").ToArray();
        if (otros.Length == 0)
        {
            Imprimir(new Dictionary<string, object?>
            {
                ["estado"] = "error",
                ["mensaje"] = "Falta el comando. Use: metodos | oficinas | billetes | cita | tramite | entrega | extravio | selftest",
                ["programa"] = FacilitadorCore.Programa,
            }, json);
            return 2;
        }

        var opciones = new Opciones(otros.Skip(1).ToArray());
        try
        {
            var datos = otros[0] switch
            {
                "metodos" => FacilitadorCore.ListarMetodos(),
                "oficinas" => FacilitadorCore.ListarOficinas(),
                "billetes" => FacilitadorCore.ListarBilletes(),
                "cita" => FacilitadorCore.SolicitarCita(
                    opciones.Valor("oficina", "1"),
                    opciones.Valor("metodo", "clave-pin"),
                    opciones.Valor("documento", ""),
                    opciones.Valor("fecha", "2099-01-15"),
                    opciones.Valor("hora", "10:30"),
                    opciones.Valor("seed")),
                "tramite" => FacilitadorCore.SolicitarTramite(
                    opciones.Valor("modo", "telematico"),
                    opciones.Valor("metodo", "certificado-digital"),
                    opciones.Valor("documento", ""),
                    opciones.Flag("entrega-inmediata"),
                    opciones.Valor("seed")),
                "entrega" => FacilitadorCore.EntregaTarjeta(
                    opciones.Valor("documento", ""),
                    opciones.Valor("metodo", "certificado-digital"),
                    opciones.Valor("soporte", "digital"),
                    opciones.Valor("seed")),
                "extravio" => FacilitadorCore.ReportarExtravio(
                    opciones.Valor("documento", ""),
                    opciones.Valor("metodo", "clave-pin"),
                    opciones.Valor("numero-tarjeta", ""),
                    opciones.Valor("seed")),
                "selftest" => FacilitadorCore.Selftest(),
                _ => throw new ErrorFacilitador("Comando no reconocido: " + otros[0]),
            };
            Imprimir(datos, json);
            return 0;
        }
        catch (ErrorFacilitador ex)
        {
            Imprimir(new Dictionary<string, object?>
            {
                ["estado"] = "error", ["mensaje"] = ex.Message, ["programa"] = FacilitadorCore.Programa
            }, json);
            return 2;
        }
        catch (Exception ex)
        {
            Imprimir(new Dictionary<string, object?>
            {
                ["estado"] = "error", ["mensaje"] = ex.Message, ["programa"] = FacilitadorCore.Programa
            }, json);
            return 1;
        }
    }

    private static void Imprimir(Dictionary<string, object?> datos, bool json)
    {
        if (json)
        {
            Console.WriteLine(JsonSerializer.Serialize(datos, JsonOpciones));
            return;
        }
        Console.WriteLine($"=== {datos.GetValueOrDefault("programa", FacilitadorCore.Programa)} ===");
        foreach (var par in datos)
        {
            if (par.Key == "programa") continue;
            if (par.Value is string texto)
                Console.WriteLine($"{par.Key}: {texto}");
            else
                Console.WriteLine($"{par.Key}: {JsonSerializer.Serialize(par.Value, JsonOpciones)}");
        }
    }

    private sealed class Opciones
    {
        private readonly Dictionary<string, string> _valores = new(StringComparer.OrdinalIgnoreCase);

        public Opciones(string[] args)
        {
            for (var i = 0; i < args.Length; i++)
            {
                var actual = args[i];
                if (!actual.StartsWith("--", StringComparison.Ordinal)) continue;
                var limpio = actual[2..];
                var igual = limpio.IndexOf('=');
                if (igual >= 0)
                {
                    _valores[limpio[..igual]] = limpio[(igual + 1)..];
                }
                else if (i + 1 < args.Length && !args[i + 1].StartsWith("--", StringComparison.Ordinal))
                {
                    _valores[limpio] = args[++i];
                }
                else
                {
                    _valores[limpio] = "true";
                }
            }
        }

        public string? Valor(string clave) => _valores.TryGetValue(clave, out var valor) ? valor : null;

        public string Valor(string clave, string defecto) => Valor(clave) ?? defecto;

        public bool Flag(string clave)
        {
            var valor = Valor(clave);
            return valor is not null && valor.Equals("true", StringComparison.OrdinalIgnoreCase);
        }
    }
}
