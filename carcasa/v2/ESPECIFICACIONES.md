# Carcasa C · v2 (machihembrado)

- **Etiqueta:** `carcasa-v2`
- **Fecha:** 2026-12-21
- **Estado:** obsoleta (reemplazada por v3)
- **Basada en:** v1

Agrega machihembrado en los cortes para que las mitades encajen solas, sin escalón. Las placas de empalme se conservan para apretar.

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
| Unión de mitades | Machihembrado (lengüeta 2 × 5 mm, holgura 0.2 mm/lado, bisel 45° hacia la cama) + placas de empalme en charola, cuerpo y bisel |
| Refuerzo en el corte | Paredes de 3 → 6 mm en una franja de 20 mm; nervio bajo la visera |
| Insertos M3 | 40 (charola 14, cuerpo 12, bisel 12, base de huella 2) |
| Bisel | 2 ganchos de presión arriba + 2 tornillos abajo |
| Entrada de red | PG9 abajo y PG13.5 trasera opcional |
| Pieza más grande | 155 × 160 mm (bisel izquierdo) |

## Piezas (18 tipos, 23 piezas, 756.4 cm³ de material sólido)

Tamaños tal como van en la cama (mm), tomados de `reporte.json`.

| Archivo | Cant. | X × Y × Z | Volumen (cm³) |
|---|---|---|---|
| 01_charola_bateria_izq | 1 | 145.0 × 160.0 × 25.0 | 106.8 |
| 02_charola_bateria_der | 1 | 139.9 × 160.0 × 25.0 | 103.8 |
| 03_divisoria_izq | 1 | 136.6 × 153.4 × 8.0 | 41.5 |
| 04_divisoria_der | 1 | 136.6 × 153.4 × 2.0 | 40.5 |
| 05_cuerpo_izq | 1 | 145.0 × 160.0 × 48.0 | 79.8 |
| 06_cuerpo_der | 1 | 139.9 × 160.0 × 48.0 | 78.4 |
| 07_bisel_izq | 1 | 155.0 × 160.0 × 28.0 | 85.2 |
| 08_bisel_der | 1 | 130.1 × 160.0 × 28.0 | 108.8 |
| 09_visera_izq | 1 | 116.0 × 74.0 × 20.0 | 35.7 |
| 10_visera_der | 1 | 111.9 × 74.0 × 20.0 | 35.2 |
| 11_base_huella | 1 | 56.0 × 46.0 × 39.4 | 19.3 |
| 12_soporte_camara | 1 | 48.0 × 24.0 × 12.1 | 5.2 |
| 13_empalme_charola_pared | 2 | 40.0 × 14.0 × 3.0 | 1.6 |
| 14_empalme_charola_piso | 1 | 40.0 × 16.0 × 3.0 | 1.9 |
| 15_empalme_cuerpo | 2 | 40.0 × 26.0 × 3.0 | 3.0 |
| 16_empalme_bisel_sup | 1 | 40.0 × 18.0 × 3.0 | 2.1 |
| 17_empalme_bisel_inf | 1 | 40.0 × 9.0 × 3.0 | 1.0 |
| 18_reten_pantalla | 4 | 10.0 × 18.0 × 3.0 | 0.5 |

Detalle de impresión, tornillería y armado: [LEEME_impresion.md](LEEME_impresion.md).
