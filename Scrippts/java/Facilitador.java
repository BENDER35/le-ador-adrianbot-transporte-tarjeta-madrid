// Leñador Adrian-Bot: Facilitador del Transporte Público Renfe-Metro de la Comunidad de Madrid
// Versión Java (cross-platform)

import java.util.Scanner;

public class Facilitador {

    // Enum de métodos de identificación
    enum MetodoIdentificacion {
        CERTIFICADO_DIGITAL, CLAVE, USUARIO_CONTRASEÑA, eDNI, CLAVE_POSTAL
    }

    // Scanner compartido
    private static final Scanner scanner = new Scanner(System.in);

    public static void main(String[] args) {
        System.out.println("=== Leñador Adrian-Bot Modo Facilitador del Transporte Público Renfe-Metro ===");
        System.out.println("1. Solicitar cita previa");
        System.out.println("2. Realizar trámite presencial o telemático");
        System.out.println("3. Reportar extravío de tarjeta");
        System.out.println("4. Solicitar entrega instantánea de tarjeta");
        System.out.println("5. Salir");

        String opcion = scanner.nextLine();

        switch (opcion) {
            case "1":
                solicitarCitaPrevia();
                break;
            case "2":
                realizarTramite();
                break;
            case "3":
                reportarExtravio();
                break;
            case "4":
                entregaInstantanea();
                break;
            case "5":
                return;
            default:
                System.out.println("Opción no válida.");
        }
    }

    private static void solicitarCitaPrevia() {
        System.out.println("--- Solicitud de cita previa ---");
        System.out.println("Seleccione la oficina:");
        System.out.println("1. Oficina Central Madrid");
        System.out.println("2. Oficinas distrito X");
        System.out.println("3. Oficinas distrito Y");
        System.out.println("Elija método de identificación:");
        System.out.println("1. Certificado digital");
        System.out.println("2. Cl@ve");
        System.out.println("3. Usuario y contraseña");
        System.out.println("4. eDNI (NFC)");

        String metodoStr = scanner.nextLine();
        MetodoIdentificacion metodo = MetodoIdentificacion.CERTIFICADO_DIGITAL;
        if (metodoStr != null) {
            try {
                int m = Integer.parseInt(metodoStr.trim());
                if (m >= 1 && m <= 4) {
                    switch (m) {
                        case 1: metodo = MetodoIdentificacion.CERTIFICADO_DIGITAL; break;
                        case 2: metodo = MetodoIdentificacion.CLAVE; break;
                        case 3: metodo = MetodoIdentificacion.USUARIO_CONTRASEÑA; break;
                        case 4: metodo = MetodoIdentificacion.eDNI; break;
                    }
                }
            } catch (NumberFormatException e) {
                // keep default
            }
        }
        System.out.println("Cita previa solicitada usando método " + metodo);
        System.out.println("Se le enviará un correo con la confirmación y código CITA-XXXXX");
    }

    private static void realizarTramite() {
        System.out.println("--- Trámite presencial o telemático ---");
        System.out.println("¿Presencial (p) o Telemático (t)?");
        String modo = scanner.nextLine();
        if (modo != null && modo.equalsIgnoreCase("t")) {
            System.out.println("Modo telemático seleccionado.");
            System.out.println("Método de identificación:");
            System.out.println("1. Certificado digital");
            System.out.println("2. Cl@ve");
            System.out.println("3. Usuario y contraseña");
            System.out.println("4. eDNI");
            String m = scanner.nextLine();
            MetodoIdentificacion metodo = MetodoIdentificacion.CERTIFICADO_DIGITAL;
            if (m != null) {
                try {
                    int mm = Integer.parseInt(m.trim());
                    if (mm >= 1 && mm <= 4) {
                        switch (mm) {
                            case 1: metodo = MetodoIdentificacion.CERTIFICADO_DIGITAL; break;
                            case 2: metodo = MetodoIdentificacion.CLAVE; break;
                            case 3: metodo = MetodoIdentificacion.USUARIO_CONTRASEÑA; break;
                            case 4: metodo = MetodoIdentificacion.eDNI; break;
                        }
                    }
                } catch (NumberFormatException e) {
                    // keep default
                }
            }
            System.out.println("Solicitud telemática enviada. Código de seguimiento: TRAMITE-XXXXX");
            System.out.println("¿Desea entrega instantánea? (s/n)");
            String resp = scanner.nextLine();
            if (resp != null && resp.equalsIgnoreCase("s")) entregaInstantanea();
        } else {
            System.out.println("Modo presencial seleccionado.");
            System.out.println("Recoja los datos (DNI, comprobante de residencia, foto) y acuda a la oficina.");
            System.out.println("Después de la visita, recibirá la tarjeta digital instantánea.");
        }
    }

    private static void reportarExtravio() {
        System.out.println("--- Reporte de extravío / robo de tarjeta ---");
        System.out.println("Introduzca DNI/NIE o número de tarjeta:");
        String identificador = scanner.nextLine();
        System.out.println("Método de identificación:");
        System.out.println("1. Certificado digital");
        System.out.println("2. Cl@ve");
        System.out.println("3. Usuario y contraseña");
        String m = scanner.nextLine();
        MetodoIdentificacion metodo = MetodoIdentificacion.CERTIFICADO_DIGITAL;
        if (m != null) {
            try {
                int mm = Integer.parseInt(m.trim());
                if (mm >= 1 && mm <= 3) {
                    switch (mm) {
                        case 1: metodo = MetodoIdentificacion.CERTIFICADO_DIGITAL; break;
                        case 2: metodo = MetodoIdentificacion.CLAVE; break;
                        case 3: metodo = MetodoIdentificacion.USUARIO_CONTRASEÑA; break;
                    }
                }
            } catch (NumberFormatException e) {
                // keep default
            }
        }
        System.out.println("Tarjeta identificada con método " + metodo + " bloqueada momentáneamente.");
        System.out.println("Solicitando nueva tarjeta de transporte...");
        System.out.println("Se transferirá el saldo y abonos de la tarjeta perdida a la nueva.");
        System.out.println("Se le notificará por correo cuando la nueva tarjeta esté lista.");
        System.out.println("Código de reporte: EXT-XXXXX");
    }

    private static void entregaInstantanea() {
        System.out.println("--- Entrega instantánea de tarjeta ---");
        System.out.println("Generando código QR para validador...");
        System.out.println("--- CÓDIGO QR SIMULADO ---");
        System.out.println("DATA_QR: TARJETA-MADRID-XXXXX");
        System.out.println("--- FIN CÓDIGO QR ---");
        System.out.println("Escanear este código en cualquier validador de Metro/Autobús.");
        System.out.println("¿Desea recibir la tarjeta física? (escriba 'física')");
        String destino = scanner.nextLine();
        if (destino != null && destino.equalsIgnoreCase("física"))
            System.out.println("Solicitud de tarjeta física en proceso. Entrega en 2-3 días hábiles.");
        else
            System.out.println("Tarjeta digital activa. ¡Disfrute del transporte!");
    }
}
