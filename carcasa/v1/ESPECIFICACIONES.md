# Carcasa C · v1

- **Etiqueta:** `carcasa-v1`
- **Fecha:** 2026-12-21
- **Estado:** obsoleta (reemplazada por v2)
- **Archivos originales:** `Solid-Auto\carcasa_c\` en la computadora de Fabian

Primera versión imprimible. Las piezas grandes se parten para caber en la cama y las mitades se unen **a tope** con placas de empalme atornilladas.

## Base común

| Concepto | Valor |
|---|---|
| Concepto | Carcasa C: horizontal, con visera y módulo de respaldo de batería |
| Medidas armada | 280 × 160 × 79 mm (101 mm de fondo con la visera) |
| Impresora | Bambu Lab A1 mini (cama 180 × 180 × 180 mm) |
| Material | PETG, boquilla 0.4, capa 0.2, 4 perímetros, giroide 25 %, 240–250 °C / cama 70 °C |
| Insertos | Térmicos M3 corto (M3 × 5.7, Ø ext. 4.5–5.0), barreno Ø4.0 × 7 mm |
| Holguras | Deslizante 0.3 mm/lado; pantalla en cajera 195 × 111 × 1; R503 en barreno Ø24.0; paso M3 Ø3.4 |
| Componentes | Raspberry Pi, pantalla táctil 7" (194 × 110 × 20), sensor de huella R503 a 35°, Camera Module arriba, fuente IRM-60-15, batería LiFePO4 4S |
| Fuente CAD | `fuente/carcasa_c.py` (CadQuery, paramétrico) |
| Versión final | Metal (este prototipo es de PETG) |

## Lo propio de esta versión

| Concepto | Valor |
|---|---|
| Unión de mitades | A tope + placas de empalme de 3 mm (2 tornillos M3 por lado del corte) en charola, cuerpo y bisel |
| Cortes | Charola, divisoria y cuerpo en x = 0; bisel en x = 10; visera en el eje de la cámara |
| Insertos M3 | 40 (charola 14, cuerpo 12, bisel 12, base de huella 2) |
| Bisel | 2 ganchos de presión arriba + 2 tornillos abajo |
| Entrada de red | PG9 abajo y PG13.5 trasera opcional |
| Pieza más grande | 151 × 160 mm (bisel izquierdo) |

**Limitación conocida:** las caras del corte son planas, así que nada alinea las mitades antes de apretar y puede quedar escalón. Se corrigió en v2.

## Piezas (18 tipos, 23 piezas, 755.2 cm³ de material sólido)

Tamaños tal como van en la cama (mm), tomados de `reporte.json`.

| Archivo | Cant. | X × Y × Z | Volumen (cm³) |
|---|---|---|---|
| 01_charola_bateria_izq | 1 | 139.9 × 160.0 × 25.0 | 105.6 |
| 02_charola_bateria_der | 1 | 139.9 × 160.0 × 25.0 | 104.6 |
| 03_divisoria_izq | 1 | 136.6 × 153.4 × 8.0 | 41.5 |
| 04_divisoria_der | 1 | 136.6 × 153.4 × 2.0 | 40.5 |
| 05_cuerpo_izq | 1 | 139.9 × 160.0 × 48.0 | 78.0 |
| 06_cuerpo_der | 1 | 139.9 × 160.0 × 48.0 | 79.7 |
| 07_bisel_izq | 1 | 150.7 × 160.0 × 28.0 | 84.5 |
| 08_bisel_der | 1 | 130.1 × 160.0 × 28.0 | 110.3 |
| 09_visera_izq | 1 | 111.9 × 74.0 × 20.0 | 34.9 |
| 10_visera_der | 1 | 111.9 × 74.0 × 20.0 | 34.9 |
| 11_base_huella | 1 | 56.0 × 46.0 × 39.4 | 19.3 |
| 12_soporte_camara | 1 | 48.0 × 24.0 × 12.1 | 5.2 |
| 13_empalme_charola_pared | 2 | 40.0 × 14.0 × 3.0 | 1.6 |
| 14_empalme_charola_piso | 1 | 40.0 × 16.0 × 3.0 | 1.9 |
| 15_empalme_cuerpo | 2 | 40.0 × 26.0 × 3.0 | 3.0 |
| 16_empalme_bisel_sup | 1 | 40.0 × 18.0 × 3.0 | 2.1 |
| 17_empalme_bisel_inf | 1 | 40.0 × 9.0 × 3.0 | 1.0 |
| 18_reten_pantalla | 4 | 10.0 × 18.0 × 3.0 | 0.5 |

Detalle de impresión, tornillería y armado: [LEEME_impresion.md](LEEME_impresion.md).
