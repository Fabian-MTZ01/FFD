# FFD · Sistema de control de asistencias

Administrador de asistencias para empresas con reconocimiento facial, huella y teclado numérico en pantalla, basado en Raspberry Pi.

Este repositorio guarda las versiones de los prototipos de la carcasa junto con sus especificaciones.

## Carcasa C (horizontal con visera y respaldo de batería)

| Versión | Fecha | Etiqueta | Estado | Resumen |
|---|---|---|---|---|
| [v3](carcasa/v3/ESPECIFICACIONES.md) | 2026-12-21 | `carcasa-v3` | **Actual** | Ventilas junto a la fuente, tapa de 127 V, anti-sabotaje, empaque. 36 insertos. |
| [v2](carcasa/v2/ESPECIFICACIONES.md) | 2026-12-21 | `carcasa-v2` | Obsoleta | Machihembrado en los cortes de las piezas partidas. 40 insertos. |
| [v1](carcasa/v1/ESPECIFICACIONES.md) | 2026-12-21 | `carcasa-v1` | Obsoleta | Primera versión imprimible. Mitades a tope con placas de empalme. 40 insertos. |

Historial de cambios: [carcasa/CHANGELOG.md](carcasa/CHANGELOG.md).

## Cómo está organizado

```
carcasa/
  CHANGELOG.md            historial de versiones
  v1/ v2/ v3/             una carpeta por versión, nunca se sobrescribe
    ESPECIFICACIONES.md   ficha técnica de la versión
    LEEME_impresion.md    guía de impresión y armado
    stl/                  piezas orientadas para imprimir
    step/                 piezas en coordenadas de ensamble (SolidWorks)
    imagenes/             vistas del ensamble
    fuente/carcasa_c.py   modelo paramétrico (CadQuery)
    reporte.json          tamaño y volumen de cada pieza
```

## Reglas de versionado

- Cada versión nueva va en su propia carpeta `carcasa/vN/`. Las anteriores no se modifican.
- Cada versión lleva una etiqueta de git `carcasa-vN`. Para descargar exactamente esa versión: `git checkout carcasa-vN`.
- Un cambio que altera la geometría de alguna pieza sube el número de versión. Un arreglo solo de documentación no.
- Toda versión nueva agrega su entrada en `carcasa/CHANGELOG.md` y su `ESPECIFICACIONES.md`.
