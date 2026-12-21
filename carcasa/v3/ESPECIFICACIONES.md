# Carcasa C · v3

- **Etiqueta:** `carcasa-v3`
- **Fecha:** 2026-12-21
- **Estado:** **actual**
- **Basada en:** v2
- **Archivos en la computadora de Fabian:** `Solid-Auto\carcasa_c_v3\`

Revisión de diseño: quita los empalmes de la charola y agrega ventilación, protección de 127 V, interruptor anti-sabotaje y empaque contra lluvia.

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
| Unión de mitades | Machihembrado en charola, cuerpo, bisel y visera; placas de empalme solo en cuerpo y bisel |
| Insertos M3 | 36 (charola 8, cuerpo 12, bisel 12, divisoria 2, base de huella 2) |
| Fuente AC-DC | Centro en (92, 10.5), 18.5 mm más arriba que en v2 |
| Entrada de red | Solo PG9 abajo a la derecha (se quitó la trasera) |
| Zona 127 V | Tapa impresa `17_tapa_127v` sobre Wago 221, portafusible y entrada de la fuente |
| Ventilación | Entrada: 8 ranuras bajo la pantalla + 3 bajo la fuente. Salida: 6 en pared derecha + 5 bajo la visera |
| Anti-sabotaje | Microswitch KW11-3Z (20 × 10 × 6.4, M2 a 9.5 mm) en pared derecha; COM a GND, NO a GPIO25 con pull-up |
| Empaque | Ranura 2 × 1.5 mm en el bisel, cordón EPDM/silicón Ø2 mm, unos 0.9 m |
| Pieza más grande | 155 × 160 mm (bisel izquierdo) |

## Piezas (17 tipos, 21 piezas, 754.0 cm³ de material sólido)

Tamaños tal como van en la cama (mm), tomados de `reporte.json`.

| Archivo | Cant. | X × Y × Z | Volumen (cm³) |
|---|---|---|---|
| 01_charola_bateria_izq | 1 | 145.0 × 160.0 × 25.0 | 102.1 |
| 02_charola_bateria_der | 1 | 139.9 × 160.0 × 25.0 | 101.3 |
| 03_divisoria_izq | 1 | 136.6 × 153.4 × 8.0 | 41.5 |
| 04_divisoria_der | 1 | 136.6 × 153.4 × 8.0 | 41.6 |
| 05_cuerpo_izq | 1 | 145.0 × 160.0 × 48.0 | 79.8 |
| 06_cuerpo_der | 1 | 139.9 × 160.0 × 48.0 | 78.9 |
| 07_bisel_izq | 1 | 155.0 × 160.0 × 28.0 | 83.9 |
| 08_bisel_der | 1 | 130.1 × 160.0 × 28.0 | 108.5 |
| 09_visera_izq | 1 | 116.0 × 74.0 × 20.0 | 35.7 |
| 10_visera_der | 1 | 111.9 × 74.0 × 20.0 | 35.2 |
| 11_base_huella | 1 | 56.0 × 46.0 × 39.4 | 19.3 |
| 12_soporte_camara | 1 | 48.0 × 24.0 × 12.1 | 5.2 |
| 13_empalme_cuerpo | 2 | 40.0 × 26.0 × 3.0 | 3.0 |
| 14_empalme_bisel_sup | 1 | 40.0 × 18.0 × 3.0 | 2.1 |
| 15_empalme_bisel_inf | 1 | 40.0 × 9.0 × 3.0 | 1.0 |
| 16_reten_pantalla | 4 | 10.0 × 18.0 × 3.0 | 0.5 |
| 17_tapa_127v | 1 | 83.5 × 40.5 × 33.3 | 9.9 |

## Pendiente

- Conversión a archivos nativos de SolidWorks (SLDPRT/SLDASM).
- Para la versión de metal: antena WiFi externa o cable, y divisoria de lámina.

Detalle de impresión, tornillería, armado y desarmado: [LEEME_impresion.md](LEEME_impresion.md).
