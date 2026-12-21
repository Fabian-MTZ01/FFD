# Carcasa C v3: piezas para imprimir (Bambu Lab A1 mini, PETG)

Prototipo en PETG de la carcasa C (horizontal con visera y respaldo de batería). La versión final será de metal.
Medidas en mm. Todas las piezas caben en la cama de 180 × 180 × 180 mm.
Carcasa armada: 280 × 160 × 79 mm (101 mm de fondo con la visera).

**Esta versión reemplaza a las anteriores.** Usa solo los archivos de esta carpeta `carcasa_c_v3`.

## Carpetas

- `stl/`: una pieza por archivo, **ya orientada para imprimir**.
- `step/`: las mismas piezas en coordenadas de ensamble para SolidWorks. `ensamble_carcasa_c.step` trae todo armado.
- `imagenes/`: vistas del ensamble, explosionada, lateral, trasera, interior y detalle del machihembrado.
- `fuente/carcasa_c.py`: modelo paramétrico (CadQuery). Cambia una medida y se regeneran todas las piezas.
- `reporte.json`: tamaño de impresión y volumen de cada pieza.

## Piezas

| # | Pieza | Cant. | Tamaño en cama (mm) | Notas |
|---|---|---|---|---|
| 01–02 | Charola de batería, izquierda y derecha | 1 + 1 | 145 / 140 × 160 × 25 | Va pegada a la pared. Piso hacia la cama. |
| 03–04 | Placa divisoria, izquierda y derecha | 1 + 1 | 137 × 153 × 8 | Postes para la Pi y la tapa de 127 V, ranuras para cinchos. |
| 05–06 | Cuerpo, izquierdo y derecho | 1 + 1 | 145 / 140 × 160 × 48 | Pestaña trasera hacia la cama. |
| 07–08 | Bisel frontal, izquierdo y derecho | 1 + 1 | 155 / 130 × 160 × 27 | Cara frontal hacia la cama. |
| 09–10 | Visera, izquierda y derecha | 1 + 1 | 116 / 112 × 74 × 20 | Cara superior hacia la cama. |
| 11 | Base inclinada de la huella (35°) | 1 | 56 × 46 × 39 | Sin soportes. |
| 12 | Soporte de cámara | 1 | 48 × 24 × 12 | Única pieza con soportes (de árbol). |
| 13 | Empalme de cuerpo | 2 | 40 × 26 × 3 | |
| 14–15 | Empalmes del bisel (superior e inferior) | 1 + 1 | 40 × 18 / 40 × 9 × 3 | |
| 16 | Retén de pantalla | 4 | 10 × 18 × 3 | |
| 17 | Tapa de protección de 127 V | 1 | 84 × 41 × 33 | Tapa hacia la cama. Lleva "127 V" grabado. |

## Cómo se unen las mitades

- **Machihembrado** en charola, cuerpo, bisel y visera: lengüeta de 2 mm × 5 mm en la mitad izquierda y ranura con **0.2 mm de holgura por lado** en la derecha. Es un perfil cerrado, así que centra la unión en todas direcciones. La cara de la lengüeta que mira a la cama tiene un bisel de 45° para imprimir sin soportes.
- En el corte, las paredes se engruesan de 3 a 6 mm en una franja de 20 mm (la visera lleva un nervio bajo el voladizo).
- **Charola:** solo machihembrado. Queda fija con los 4 tornillos a la pared y los 8 tornillos que la unen al cuerpo.
- **Cuerpo y bisel:** machihembrado más placas de empalme (2 tornillos M3 a insertos por lado del corte).
- **Divisoria:** sin machihembrado (2 mm). Cada mitad queda fija con los tornillos de los postes y prensada por la pestaña del cuerpo.
- Arma sin pegamento. Si entra muy justa, lija la lengüeta; no agrandes la ranura.

## Ventilación

- Entrada de aire abajo: 8 ranuras bajo la pantalla y 3 bajo la fuente.
- Salida de aire: 6 ranuras en la pared lateral derecha (junto a la fuente) y 5 arriba, bajo la visera.
- Las ranuras son horizontales para que la lluvia no entre directo.

## Zona de 127 V

- La red entra **solo** por el prensaestopas PG9 de abajo a la derecha. Si el cable viene de una caja en la pared, llévalo por un tubo corto hasta ese prensaestopas.
- Debajo de la tapa van la conexión de fase, neutro y tierra (conectores tipo Wago 221 o bornera chica, unos 26 × 14 mm), el portafusible (unos 30 × 10 mm) y la entrada de la fuente.
- La tapa (pieza 17) se atornilla a 2 postes de la divisoria y deja la fase cubierta aunque quites el bisel.
- El PETG no es retardante al fuego. Para el prototipo, no lo dejes conectado sin vigilancia. En la versión de metal el chasis va a tierra.
- La conexión a 127 V debe hacerla un electricista con el circuito desenergizado.

## Interruptor anti-sabotaje

- Microswitch **KW11-3Z** (20 × 10 × 6.4 mm, barrenos M2 a 9.5 mm) atornillado al cojín de la pared derecha, con la palanca hacia el frente.
- Un empujador en el faldón del bisel presiona la palanca al cerrar el bisel. Si no presiona lo suficiente, agrega una laminita de 0.5–1 mm.
- Conexión sugerida: COM a GND y NO a **GPIO25** con pull-up. Con el bisel puesto se lee 0; si alguien lo quita, se lee 1 y la Pi registra sabotaje.

## Empaque contra lluvia

- Ranura de 2 mm de ancho y 1.5 mm de profundidad en la cara trasera del bisel, que asienta sobre el canto del cuerpo.
- Usa cordón de **EPDM o silicón de Ø2 mm**, unos 0.9 m. Corta a medida y une las puntas con una gota de pegamento instantáneo.

## Ajustes de impresión sugeridos (PETG, boquilla 0.4)

- Capa 0.2 mm, **4 perímetros**, relleno giroide 25 %.
- Boquilla 240–250 °C, cama 70 °C, ventilador 30–50 %. Barra de pegamento o placa texturizada.
- Borde (brim) de 3 mm en charola, cuerpo y bisel.
- Para probar la holgura del machihembrado, imprime primero las dos mitades de la visera.

## Insertos de rosca (los instalas tú)

- Inserto térmico **M3 corto (M3 × 5.7, Ø exterior 4.5–5.0)**. Barreno: **Ø4.0 × 7 mm**.
- Cautín a 220–230 °C. Si tus insertos son de otra medida, cambia `INS_D` e `INS_L` en `carcasa_c.py`.

| Pieza | Insertos |
|---|---|
| Charola (postes del perímetro) | 8 |
| Cuerpo (empalmes y fijación de la visera) | 8 + 4 = 12 |
| Bisel (cámara, retenes, empalmes, tornillos inferiores) | 2 + 4 + 4 + 2 = 12 |
| Divisoria (postes de la tapa de 127 V) | 2 |
| Base de huella | 2 |
| **Total** | **36** |

## Tornillería

| Tornillo | Cant. | Dónde |
|---|---|---|
| M3 × 8 cabeza cilíndrica | 20 | Empalmes (12), soporte de cámara (2), retenes (4), bisel por abajo (2) |
| M3 × 10 cabeza cilíndrica | 10 | Cuerpo + divisoria a la charola (8), tapa de 127 V (2) |
| M3 × 10 cabeza plana | 4 | Visera |
| M3 × 12 cabeza cilíndrica | 2 | Base de huella, desde atrás del bisel |
| M2 × 12 autorroscante | 2 | Microswitch anti-sabotaje |
| M2.5 × 6 autorroscante | 4 | Raspberry Pi |
| M2 × 5 autorroscante | 4 | Camera Module |
| Pija 4 mm + taquete | 4 | Charola a la pared |

## Holguras usadas

- Ajuste deslizante: **0.3 mm por lado** (faldón del bisel, divisoria).
- Machihembrado: **0.2 mm por lado**.
- Pantalla: cajera 195 × 111 × 1 mm. Sensor R503: barreno Ø24.0. Disco de acrílico Ø24 × 2 en cajera Ø24.4 × 2.2.
- Paso M3: Ø3.4. Prensaestopas PG9: Ø15.5.

## Orden de armado

1. Instala los insertos.
2. Une las mitades de la charola (machihembrado) y atorníllala a la pared. Mete la batería y los módulos del respaldo con cinchos.
3. Coloca las mitades de la divisoria sobre los postes. Fija la Pi, la fuente, el relé, los conectores de red y el portafusible. Atornilla la tapa de 127 V.
4. Une las mitades del cuerpo (machihembrado + 2 empalmes) y atorníllalo sobre la divisoria a los 8 postes. Monta el microswitch.
5. Arma el bisel: une las mitades, pon el disco de acrílico y el soporte de cámara, la pantalla con sus 4 retenes, la base de huella con el sensor y el cordón de empaque.
6. Conecta los cables, mete el bisel hasta que cierren los ganchos y pon los 2 tornillos de abajo.
7. Atornilla la visera.

## Orden para desarmar

1. Quita los 4 tornillos de la visera y retírala. Las ventanas de los ganchos quedan debajo de ella.
2. Quita los 2 tornillos de abajo del bisel.
3. Empuja cada gancho hacia dentro por su ventana con un desarmador plano y jala el bisel hacia el frente. El interruptor anti-sabotaje se activa en este paso.

## Revisa antes de imprimir

- Medidas reales de tu pantalla (194 × 110 × 20), tu cámara (barrenos 21 × 12.5), tu microswitch y tus insertos.
- Que tu fuente, conectores y portafusible quepan en los espacios indicados.

## Para la versión de metal

- El metal bloquea el WiFi de la Pi: hará falta una antena externa o conexión por cable.
- La placa divisoria debe ser de lámina para que funcione como barrera entre batería y electrónica.

## Cambios desde la versión 2

- Se quitaron las placas de empalme de la charola (6 insertos y 6 tornillos menos).
- Se agregaron ventilas junto a la fuente, la tapa de 127 V, el soporte del interruptor anti-sabotaje y la ranura de empaque.
- La fuente se subió 18.5 mm para dejar lugar abajo a la zona de 127 V.
- Se quitó la entrada trasera de la red: ahora entra solo por abajo, directo a la zona protegida.
