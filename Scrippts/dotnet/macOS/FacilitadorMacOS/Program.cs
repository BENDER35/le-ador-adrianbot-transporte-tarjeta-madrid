// Leñador Adrian-Bot: Facilitador del Transporte Público Renfe-Metro de la Comunidad de Madrid
// Versión .NET 10 (o compatible)
// Soporta solicitud presencial/telemático, cita previa, extravío y entrega instantánea.

using System;
using System.Collections.Generic;

namespace FacilitadorWindows
{
    // Clase que representa los métodos de identificación admitidos
    public enum MetodoIdentificacion
    {
        CertificadoDigital,
        Clave,
        UsuarioContraseña,
        eDNI,
        ClavePostal,
        // Otros métodos según web de la tarjeta
    }

    // Clase principal del bot
    public class LeñadorAdrianBot
    {
        // Diccionario de mensajes en varios idiomas (esquema simple)
        private static readonly Dictionary<string, string> Mensajes = new()
        {
            ["es"] = "",
            ["en"] = "",
            ["eu"] = "",
            ["gl"] = "",
            ["es-ca"] = "",
            ["de"] = "",
            ["ar"] = "",
            ["mar"] = ""
        };

        public static void Main(string[] args)
        {
            Console.WriteLine("=== Leñador Adrian-Bot Modo Facilitador del Transporte Público Renfe-Metro ===");
            Console.WriteLine("1. Solicitar cita previa");
            Console.WriteLine("2. Realizar trámite presencial o telemático");
            Console.WriteLine("3. Reportar extravío de tarjeta");
            Console.WriteLine("4. Solicitar entrega instantánea de tarjeta");
            Console.WriteLine("5. Salir");

            var opcion = Console.ReadLine();

            switch (opcion)
            {
                case "1":
                    SolicitarCitaPrevia();
                    break;
                case "2":
                    RealizarTramite();
                    break;
                case "3":
                    ReportarExtravio();
                    break;
                case "4":
                    EntregaInstantanea();
                    break;
                case "5":
                    return;
                default:
                    Console.WriteLine("Opción no válida.");
                    break;
            }
        }

        private static void SolicitarCitaPrevia()
        {
            Console.WriteLine("--- Solicitud de cita previa ---");
            Console.WriteLine("Por favor, seleccione la oficina de gestión:");
            Console.WriteLine("1. Oficina Central Madrid");
            Console.WriteLine("2. Oficinas distrito X");
            Console.WriteLine("3. Oficinas distrito Y");

            var oficina = Console.ReadLine();
            Console.WriteLine("Elija método de identificación:");
            Console.WriteLine("1. Certificado digital");
            Console.WriteLine("2. Cl@ve");
            Console.WriteLine("3. Usuario y contraseña");
            Console.WriteLine("4. eDNI (NFC)");

            var metodoStr = Console.ReadLine();
            MetodoIdentificacion metodo = MetodoIdentificacion.CertificadoDigital;
            if (int.TryParse(metodoStr, out int m) && m >= 1 && m <= 4)
                metodo = (MetodoIdentificacion)m;

            // Lógica simulada de petición al web service
            Console.WriteLine($"Cita previa solicitada para la oficina {oficina} usando método {metodo}");
            Console.WriteLine("Se le enviará un correo electrónico con la confirmación y código de cita.");
            Console.WriteLine("Por favor, anote el código: CITA-XXXXX");
        }

        private static void RealizarTramite()
        {
            Console.WriteLine("--- Trámite presencial o telemático ---");
            Console.WriteLine("¿Desea realizar el trámite presencial o telemático? (p/t)");
            var modo = Console.ReadLine();

            if (modo?.ToLower() == "t")
            {
                Console.WriteLine("Modo telemático seleccionado.");
                Console.WriteLine("Seleccione método de identificación:");
                Console.WriteLine("1. Certificado digital");
                Console.WriteLine("2. Cl@ve");
                Console.WriteLine("3. Usuario y contraseña");
                Console.WriteLine("4. eDNI");

                var m = Console.ReadLine();
                var metodo = m switch
                {
                    "1" => MetodoIdentificacion.CertificadoDigital,
                    "2" => MetodoIdentificacion.Clave,
                    "3" => MetodoIdentificacion.UsuarioContraseña,
                    "4" => MetodoIdentificacion.eDNI,
                    _ => MetodoIdentificacion.CertificadoDigital
                };

                Console.WriteLine("Procesando solicitud telemática con método " + metodo);
                // Aquí se conectaría a la web de la tarjeta de transporte
                Console.WriteLine("Solicitud enviada. Código de seguimiento: TRAMITE-XXXXX");
                Console.WriteLine("Si desea entrega instantánea, responda 's' a continuación.");
                var resp = Console.ReadLine();
                if (resp?.ToLower() == "s")
                    EntregaInstantanea();
            }
            else
            {
                Console.WriteLine("Modo presencial seleccionado.");
                Console.WriteLine("Recoja los datos necesarias (DNI, comprobante de residencia, foto) y acuda a la oficina.");
                Console.WriteLine("Después de la visita, el sistema le enviará la tarjeta digital instantánea.");
            }
        }

        private static void ReportarExtravio()
        {
            Console.WriteLine("--- Reporte de extravío / robo de tarjeta ---");
            Console.WriteLine("Introduzca su número de DNI/NIE o número de tarjeta si lo recuerda:");
            var identificador = Console.ReadLine();

            Console.WriteLine("Seleccione método de identificación para verificar la cuenta:");
            Console.WriteLine("1. Certificado digital");
            Console.WriteLine("2. Cl@ve");
            Console.WriteLine("3. Usuario y contraseña");

            var m = Console.ReadLine();
            var metodo = m switch
            {
                "1" => MetodoIdentificacion.CertificadoDigital,
                "2" => MetodoIdentificacion.Clave,
                "3" => MetodoIdentificacion.UsuarioContraseña,
                _ => MetodoIdentificacion.CertificadoDigital
            };

            // Simulación de bloqueo y solicitud de nueva tarjeta
            Console.WriteLine($"Tarjeta identificada con método {metodo} bloqueada momentáneamente.");
            Console.WriteLine("Solicitando nueva tarjeta de transporte...");
            Console.WriteLine("Se transferirá el saldo y abonos de la tarjeta perdida a la nueva.");
            Console.WriteLine("Se le notificará por correo cuando la nueva tarjeta esté lista.");
            Console.WriteLine("Código de reporte: EXT-XXXXX");
        }

        private static void EntregaInstantanea()
        {
            Console.WriteLine("--- Entrega instantánea de tarjeta ---");
            Console.WriteLine("Generando código QR / código de barrera para validador...");
            Console.WriteLine("Su tarjeta digital está lista para usar:");
            Console.WriteLine("--- CÓDIGO QR SIMULADO ---");
            Console.WriteLine("DATA_QR: TARJETA-MADRID-XXXXX");
            Console.WriteLine("--- FIN CÓDIGO QR ---");
            Console.WriteLine("Puede escanear este código en cualquier validador de Metro/Autobús.");
            Console.WriteLine("Si prefiere recibir la tarjeta física, indique 'física' y se le enviará a su domicilio.");
            var destino = Console.ReadLine();
            if (destino?.ToLower() == "física")
                Console.WriteLine("Solicitud de tarjeta física en proceso. Entrega en 2-3 días hábiles.");
            else
                Console.WriteLine("Tarjeta digital activa. ¡Disfrute del transporte!");
        }
    }
}
