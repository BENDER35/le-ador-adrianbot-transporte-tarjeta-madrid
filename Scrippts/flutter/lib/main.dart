// Leñador Adrian-Bot - versión Flutter para iOS, Android y macOS.
// Genera solicitudes de demostración y abre los portales oficiales.
// No solicita ni almacena contraseñas.

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

const String kPrograma =
    'Leñador Adrian-Bot Modo Facilitador del Transporte Público Renfe-Metro de la Comunidad de Madrid';
const String kPortal = 'https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico';

const List<String> kMetodos = <String>[
  'Certificado digital / eDNI (NFC)',
  'Cl@ve PIN',
  'Cl@ve Permanente',
  'Cl@ve Móvil',
  'Usuario y contraseña del portal',
  'Sello electrónico / representación',
];

const List<String> kOficinas = <String>[
  '1 - Oficina Central Madrid',
  '2 - Oficina proximidad Centro',
  '3 - Oficina proximidad Norte',
  '4 - Oficina proximidad Sur/Este',
];

void main() => runApp(const FacilitadorApp());

class FacilitadorApp extends StatelessWidget {
  const FacilitadorApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      title: 'Leñador Adrian-Bot · Transporte Madrid',
      theme: ThemeData(useMaterial3: true, colorSchemeSeed: const Color(0xFFC60C30)),
      home: const PantallaFacilitador(),
    );
  }
}

class PantallaFacilitador extends StatefulWidget {
  const PantallaFacilitador({super.key});

  @override
  State<PantallaFacilitador> createState() => _PantallaFacilitadorState();
}

class _PantallaFacilitadorState extends State<PantallaFacilitador> {
  final _documento = TextEditingController(text: '12345678Z');
  final _fecha = TextEditingController(text: '2099-01-15');
  final _hora = TextEditingController(text: '10:30');
  String _metodo = kMetodos.first;
  String _oficina = kOficinas.first;
  String _salida = 'Seleccione una operación. Los códigos son de demostración.';

  String _codigo(String prefijo) {
    final semilla = _documento.text + _metodo + DateTime.now().millisecondsSinceEpoch.toString();
    final hash = semilla.codeUnits.fold<int>(0, (acc, c) => (acc * 31 + c) & 0xFFFFFFFF);
    return '$prefijo-${hash.toRadixString(16).toUpperCase().padLeft(8, '0')}';
  }

  void _accion(String operacion) {
    setState(() {
      switch (operacion) {
        case 'cita':
          _salida = 'Cita previa preparada\n${_codigo('CITA')}\nOficina: $_oficina\n'
              'Método: $_metodo\nFecha: ${_fecha.text} ${_hora.text}\n'
              'Confirme en el portal oficial.';
          break;
        case 'tramite':
          _salida = 'Trámite telemático preparado\n${_codigo('TRAMITE')}\n'
              'Identifíquese con $_metodo en el portal oficial.';
          break;
        case 'presencial':
          _salida = 'Trámite presencial preparado\n${_codigo('TRAMITE')}\n'
              'Solicite cita y acuda a: $_oficina con DNI/NIE, empadronamiento y foto.';
          break;
        case 'entrega':
          _salida = 'Tarjeta digital de demostración\n${_codigo('TTP-MAD-DEMO')}\n'
              'No válida en validadores reales. Para tarjeta física, confirme en el portal.';
          break;
        case 'extravio':
          _salida = 'Extravío/robo registrado localmente\n${_codigo('EXT')}\n'
              'Bloquee de forma real desde el portal oficial o el teléfono de atención.';
          break;
        case 'metodos':
          _salida = 'Métodos admitidos:\n• ${kMetodos.join('\n• ')}\n'
              'Las credenciales se introducen siempre en el navegador oficial.';
          break;
        case 'billetes':
          _salida = 'Billetes: sencillo, 10 viajes, Tarjeta Día, aeropuerto y por zonas.\n'
              'Abonos: 0-4 gratis con adulto; 5-17 joven; 18-64 adulto; 65+ senior (50 %); '
              'discapacidad y familia numerosa con descuento según título vigente.\n'
              'Consulte tarifas actualizadas en el portal oficial.';
          break;
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Leñador Adrian-Bot · Transporte Madrid'),
        actions: [
          IconButton(
            tooltip: 'Abrir portal oficial',
            icon: const Icon(Icons.public),
            onPressed: () => _copiarEnlace(context),
          ),
        ],
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: <Widget>[
            const Text(kPrograma, style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold)),
            const SizedBox(height: 12),
            TextField(controller: _documento, decoration: const InputDecoration(labelText: 'DNI/NIE/pasaporte')),
            DropdownButtonFormField<String>(
              value: _metodo,
              decoration: const InputDecoration(labelText: 'Método de identificación'),
              items: kMetodos.map((m) => DropdownMenuItem(value: m, child: Text(m))).toList(),
              onChanged: (v) => setState(() => _metodo = v ?? kMetodos.first),
            ),
            DropdownButtonFormField<String>(
              value: _oficina,
              decoration: const InputDecoration(labelText: 'Oficina de gestión'),
              items: kOficinas.map((o) => DropdownMenuItem(value: o, child: Text(o))).toList(),
              onChanged: (v) => setState(() => _oficina = v ?? kOficinas.first),
            ),
            Row(children: <Widget>[
              Expanded(child: TextField(controller: _fecha, decoration: const InputDecoration(labelText: 'Fecha AAAA-MM-DD'))),
              const SizedBox(width: 8),
              Expanded(child: TextField(controller: _hora, decoration: const InputDecoration(labelText: 'Hora HH:MM'))),
            ]),
            const SizedBox(height: 16),
            Wrap(
              spacing: 8,
              runSpacing: 8,
              children: <Widget>[
                ElevatedButton(onPressed: () => _accion('cita'), child: const Text('Cita previa')),
                ElevatedButton(onPressed: () => _accion('tramite'), child: const Text('Trámite telemático')),
                ElevatedButton(onPressed: () => _accion('presencial'), child: const Text('Trámite presencial')),
                ElevatedButton(onPressed: () => _accion('entrega'), child: const Text('Entrega inmediata')),
                ElevatedButton(onPressed: () => _accion('extravio'), child: const Text('Extravío/robo')),
                OutlinedButton(onPressed: () => _accion('metodos'), child: const Text('Métodos')),
                OutlinedButton(onPressed: () => _accion('billetes'), child: const Text('Billetes y abonos')),
              ],
            ),
            const SizedBox(height: 16),
            Card(
              child: Padding(
                padding: const EdgeInsets.all(12),
                child: SelectableText(_salida),
              ),
            ),
            const SizedBox(height: 8),
            const Text('Aviso: aplicación de apoyo. No sustituye al portal oficial '
                'de la Comunidad de Madrid ni permite validar códigos de demo en Metro/Renfe.',
                style: TextStyle(fontSize: 12, fontStyle: FontStyle.italic)),
          ],
        ),
      ),
    );
  }

  Future<void> _copiarEnlace(BuildContext context) async {
    await Clipboard.setData(const ClipboardData(text: kPortal));
    if (context.mounted) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Enlace del portal oficial copiado al portapapeles')),
      );
    }
  }
}
