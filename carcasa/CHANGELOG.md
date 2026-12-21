# Historial de la carcasa C

Formato: lo más nuevo arriba. Cada versión tiene su etiqueta `carcasa-vN` y su carpeta `carcasa/vN/`.

## v3 · 2026-12-21 · actual

Revisión de diseño: quitar lo que sobraba y agregar lo que faltaba para calor y seguridad eléctrica.

- **Quitado:** placas de empalme de la charola (piezas `13_empalme_charola_pared` y `14_empalme_charola_piso`). Ahorra 6 insertos y 6 tornillos. La charola queda unida por machihembrado, 4 tornillos a la pared y 8 al cuerpo.
- **Quitado:** entrada trasera de la red (PG13.5). La red entra solo por el prensaestopas PG9 de abajo a la derecha.
- **Nuevo:** pieza `17_tapa_127v`, tapa con "127 V" grabado sobre conectores de red, portafusible y entrada de la fuente. Se atornilla a 2 postes nuevos de la divisoria.
- **Nuevo:** ventilas junto a la fuente (3 ranuras abajo, 6 en la pared lateral derecha).
- **Nuevo:** cojín para microswitch anti-sabotaje KW11-3Z en la pared derecha y empujador en el faldón del bisel (GPIO25).
- **Nuevo:** ranura de empaque de 2 × 1.5 mm en el bisel para cordón EPDM o silicón de Ø2 mm.
- **Cambio:** la fuente se movió a (92, 10.5), 18.5 mm más arriba, para dejar lugar a la zona de 127 V.
- **Cambio:** piezas renumeradas (empalmes de cuerpo y bisel, retén de pantalla y tapa quedan como 13 a 17).
- **Guía:** orden para desarmar (primero la visera), tornillería e insertos actualizados, notas para la versión de metal.

## v2 · 2026-12-21

- **Nuevo:** machihembrado en los cortes de charola, cuerpo, bisel y visera. Lengüeta de 2 × 5 mm en la mitad izquierda, ranura con 0.2 mm de holgura por lado en la derecha, bisel de 45° para imprimir sin soportes.
- **Cambio:** paredes engrosadas de 3 a 6 mm en una franja de 20 mm en el corte. Nervio bajo el voladizo de la visera.
- **Cambio:** las mitades izquierdas crecen unos 4–5 mm por la lengüeta (charola y cuerpo 140 → 145 mm, bisel 151 → 155 mm, visera 112 → 116 mm).
- Las placas de empalme se conservan: el machihembrado alinea y las placas aprietan.
- **Imágenes nuevas:** `detalle_bisel.jpg` y `detalle_cuerpo.jpg`.

## v1 · 2026-12-21

Primera versión imprimible en la Bambu Lab A1 mini.

- 18 tipos de pieza (23 piezas), todas dentro de la cama de 180 × 180 mm.
- Piezas grandes partidas (charola, divisoria y cuerpo en x = 0, bisel en x = 10, visera en el eje de la cámara) y unidas a tope con placas de empalme atornilladas.
- 40 barrenos de Ø4.0 × 7 mm para insertos térmicos M3 cortos.
- Bisel con 0.3 mm de holgura por lado y 2 ganchos de presión arriba.
- La placa trasera se integró a la charola de batería: la carcasa pasa de 290 × 170 a 280 × 160 mm.
