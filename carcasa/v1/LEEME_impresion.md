# Carcasa C: piezas para imprimir (Bambu Lab A1 mini, PETG)

Prototipo en PETG de la carcasa C (horizontal con visera y respaldo de batería). La versión final será de metal.
Medidas en mm. Todas las piezas caben en la cama de 180 × 180 × 180 mm.

## Carpetas

- `stl/`: una pieza por archivo, **ya orientada para imprimir** (cara correcta sobre la cama).
- `step/`: las mismas piezas en coordenadas de ensamble, para abrir en SolidWorks. `ensamble_carcasa_c.step` trae todo armado.
- `imagenes/`: vistas del ensamble, explosionada, lateral y trasera.
- `fuente/carcasa_c.py`: modelo paramétrico (CadQuery). Si cambias una medida aquí, se regeneran todas las piezas.
- `reporte.json`: tamaño de impresión y volumen de cada pieza.

## Piezas

| # | Pieza | Cant. | Tamaño en cama (mm) | Notas |
|---|---|---|---|---|
| 01–02 | Charola de batería, izquierda y derecha | 1 + 1 | 140 × 160 × 25 | Va pegada a la pared. Piso hacia la cama. |
| 03–04 | Placa divisoria, izquierda y derecha | 1 + 1 | 137 × 153 × 8 / 2 | Separa batería y electrónica. Trae postes para la Pi y ranuras para cinchos. |
| 05–06 | Cuerpo, izquierdo y derecho | 1 + 1 | 140 × 160 × 48 | Pestaña trasera hacia la cama. |
| 07–08 | Bisel frontal, izquierdo y derecho | 1 + 1 | 151 × 160 × 27 / 130 × 160 × 27 | Cara frontal hacia la cama. |
| 09–10 | Visera, izquierda y derecha | 1 + 1 | 112 × 74 × 20 | Cara superior hacia la cama. |
| 11 | Base inclinada de la huella (35°) | 1 | 56 × 46 × 39 | Base hacia la cama, sin soportes. |
| 12 | Soporte de cámara | 1 | 48 × 24 × 12 | Única pieza que necesita soportes (de árbol). |
| 13 | Empalme de pared de charola | 2 | 40 × 14 × 3 | |
| 14 | Empalme de piso de charola | 1 | 40 × 16 × 3 | |
| 15 | Empalme de cuerpo | 2 | 40 × 26 × 3 | |
| 16–17 | Empalmes del bisel (superior e inferior) | 1 + 1 | 40 × 18 / 40 × 9 × 3 | |
| 18 | Retén de pantalla | 4 | 10 × 18 × 3 | |

Las piezas grandes se partieron a la mitad (charola, divisoria y cuerpo en x = 0, bisel en x = 10, visera en el eje de la cámara).
Las mitades se unen a tope con placas de empalme atornilladas a insertos.

## Ajustes de impresión sugeridos (PETG, boquilla 0.4)

- Capa 0.2 mm, **4 perímetros** (las zonas de insertos necesitan pared sólida), relleno giroide 25 %.
- Boquilla 240–250 °C, cama 70 °C, ventilador 30–50 %. Usa barra de pegamento o placa texturizada para que el PETG no se pegue de más.
- Borde (brim) de 3 mm en charola, cuerpo y bisel para evitar que se levanten las esquinas.
- Las piezas ya vienen orientadas. Solo el soporte de cámara lleva soportes.

## Insertos de rosca (los instalas tú)

- Tipo: inserto térmico **M3 corto (M3 × 5.7, diámetro exterior 4.5–5.0)**.
- Barreno en el modelo: **Ø4.0 mm, 7 mm de profundidad** (sobra 1.3 mm para el plástico desplazado).
- Instálalos con cautín a 220–230 °C, sin empujar de más, y deja que enfríen antes de atornillar.
- Si tus insertos son de otra medida, cambia `INS_D` e `INS_L` en `carcasa_c.py` y vuelve a generar.

| Pieza | Insertos |
|---|---|
| Charola (postes del perímetro, empalmes de pared y piso) | 8 + 4 + 2 = 14 |
| Cuerpo (empalmes de pared y fijación de la visera, por arriba) | 8 + 4 = 12 |
| Bisel (soporte de cámara, retenes de pantalla, empalmes, tornillos inferiores) | 2 + 4 + 4 + 2 = 12 |
| Base de huella | 2 |
| **Total** | **40** |

## Tornillería

| Tornillo | Cant. | Dónde |
|---|---|---|
| M3 × 8 cabeza cilíndrica | 26 | Empalmes (18), soporte de cámara (2), retenes de pantalla (4), bisel por abajo (2) |
| M3 × 10 cabeza cilíndrica | 8 | Cuerpo + divisoria a los postes de la charola |
| M3 × 10 cabeza plana | 4 | Visera (barrenos avellanados) |
| M3 × 12 cabeza cilíndrica | 2 | Base de huella, desde atrás del bisel |
| M2.5 × 6 autorroscante | 4 | Raspberry Pi en sus postes (barreno Ø2.2) |
| M2 × 5 autorroscante | 4 | Camera Module en el soporte (barreno Ø1.8) |
| Pija 4 mm + taquete | 4 | Charola a la pared (barrenos avellanados) |

## Holguras usadas (PETG en A1 mini)

- Ajuste deslizante: **0.3 mm por lado** (faldón del bisel dentro del cuerpo, divisoria dentro de la charola).
- Pantalla: cajera de 195 × 111 mm (1 mm más que el vidrio) y 1 mm de profundidad.
- Sensor de huella R503: barreno Ø24.0 para el cuerpo de Ø23.5; la brida de Ø28 apoya por fuera.
- Ventana de cámara: disco de acrílico de Ø24 × 2 mm en cajera de Ø24.4 × 2.2; el anillo del soporte lo aprieta con 0.1 mm de juego.
- Cortes de las mitades: 0.1 mm por lado para que cierren a tope sin forzar.
- Paso de tornillo M3: Ø3.4. Prensaestopas PG9: Ø15.5. Entrada trasera de red (PG13.5): Ø20.5.

## Ganchos de presión del bisel

En la parte superior del faldón hay 2 lengüetas de 20 mm con un diente de 1.2 mm que entra en una ventana del cuerpo (ventana 0.3 mm más grande por lado).
Abajo, el bisel se fija con 2 tornillos que entran por la pared inferior del cuerpo.
**Para desarmar:** quita los 2 tornillos de abajo, empuja cada diente hacia dentro por su ventana con un desarmador plano y jala el bisel hacia el frente.

## Orden de armado

1. Instala todos los insertos.
2. Une las mitades de la charola con sus 3 empalmes. Atorníllala a la pared (4 pijas). Mete la batería y los módulos del respaldo con cinchos.
3. Une las mitades de la divisoria apoyándolas en los postes. Fija la Raspberry Pi, la fuente, el relé y la bornera.
4. Une las mitades del cuerpo con sus 2 empalmes y atorníllalo sobre la divisoria a los 8 postes de la charola.
5. Arma el bisel: une las mitades, pon el disco de acrílico y el soporte de cámara, coloca la pantalla en su cajera y apriétala con los 4 retenes. Atornilla la base de huella desde atrás y mete el sensor.
6. Conecta los cables, mete el bisel en el cuerpo hasta que cierren los ganchos y pon los 2 tornillos de abajo.
7. Atornilla la visera arriba.

## Revisa antes de imprimir

- Medidas reales de tu pantalla (se usó 194 × 110 × 20 mm) y de los barrenos de tu cámara (se usó 21 × 12.5 mm).
- Tus insertos (Ø del barreno) y la holgura de tu impresora: imprime primero `17_empalme_bisel_inf` y un inserto de prueba.

## Cambios respecto a la página 3D

- La placa trasera se integró al piso de la charola, así que la carcasa mide 280 × 160 mm en lugar de 290 × 170.
- Fondo total de 79 mm, o 101 mm con la visera.
