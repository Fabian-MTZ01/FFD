"""Carcasa C (control de acceso) - piezas imprimibles en PETG para Bambu Lab A1 mini.

Ejes del ensamble (mm): x = ancho, y = alto, z = hacia fuera de la pared (pared en z = 0).
Capas: charola de batería z 0-25 | placa divisoria z 23-25 | cuerpo z 25-73 | bisel z 73-79 | visera arriba.

Uso:  python3 carcasa_c.py <carpeta_salida>
Genera un STEP (coordenadas de ensamble, para SolidWorks) y un STL (orientado para imprimir) por pieza,
más ensamble_carcasa_c.step con todo junto.
"""
import sys, os, json
import cadquery as cq

OUT = sys.argv[1] if len(sys.argv) > 1 else "salida"
os.makedirs(OUT, exist_ok=True)

# ---------------- parámetros ----------------
W, H, R = 280.0, 160.0, 12.0          # contorno exterior y radio de esquinas
T = 3.0                                # espesor de pared
IW, IH, IR = W - 2 * T, H - 2 * T, R - T   # contorno interior 274 x 154 r9
FLOOR = 3.0                            # piso de la charola
Z_TRAY, Z_BODY0, Z_BODY1 = 25.0, 25.0, 73.0
Z_DIV0 = 23.0                          # la divisoria apoya en los postes a z 23
BEZ_T = 6.0                            # espesor del bisel
SKIRT_D, SKIRT_T = 10.0, 2.5           # faldón del bisel que entra al cuerpo
CLR = 0.3                              # holgura por lado en ajustes deslizantes (PETG, A1 mini)
INS_D, INS_L = 4.0, 7.0                # barreno para inserto térmico M3 (M3 x 5.7 corto): Ø4.0, prof. 7
M3_CLR = 3.4                           # paso libre M3
M3_CSK = 6.6                           # avellanado para M3 cabeza plana
SPLIT_GAP = 0.1                        # se recorta 0.1 mm por lado en cada corte

SCREEN_C = (-35.0, -8.0)               # centro de la pantalla 7" (194 x 110 x 20)
SCREEN = (194.0, 110.0, 20.0)
CAM_C = (-35.0, 60.0)
FP_C = (100.0, -10.0)
TAMPER_X = 130.0                       # cara del cojín del interruptor anti-sabotaje (pared derecha)
CORD_IN, CORD_OUT = 1.2, 3.2           # ranura de empaque: de 1.2 a 3.2 mm desde el borde exterior, 1.5 de profundidad                  # sensor de huella R503 (brida Ø28, cuerpo Ø23.5)

BOSSES = [(sx * 132.5, sy * 72.5) for sx in (-1, 1) for sy in (-1, 1)] + \
         [(sx * 40.0, sy * 72.5) for sx in (-1, 1) for sy in (-1, 1)]


def rrect(w, h, r, z0, d, cx=0.0, cy=0.0):
    """Prisma de esquinas redondeadas entre z0 y z0+d."""
    s = cq.Workplane("XY").workplane(offset=z0).center(cx, cy).rect(w, h).extrude(d)
    if r > 0:
        s = s.edges("|Z").fillet(r)
    return s


def cyl(d, z0, h, x, y):
    return cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(d / 2).extrude(h)


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def frame(z0, d):
    """Marco hueco (paredes de 3 mm) con esquinas redondeadas."""
    return rrect(W, H, R, z0, d).cut(rrect(IW, IH, IR, z0 - 1, d + 2))


def hole_y(x, z, d, y0, y1):
    """Cilindro de eje y entre y0 y y1."""
    lo, hi = min(y0, y1), max(y0, y1)
    return cq.Workplane("XZ").workplane(offset=-hi).center(x, z).circle(d / 2).extrude(hi - lo)


def hole_z(x, y, d, z0, z1):
    return cyl(d, z0, z1 - z0, x, y)


def half(shape, side, at=0.0):
    """Corta una pieza en x = at. side = -1 conserva la izquierda, +1 la derecha."""
    big = 1000
    if side < 0:
        keep = box(-big, at - SPLIT_GAP, -big, big, -big, big)
    else:
        keep = box(at + SPLIT_GAP, big, -big, big, -big, big)
    return shape.intersect(keep)


TG_SHRINK, TG_CLR, TG_L = 2.0, 0.2, 5.0   # lengüeta: sección recortada 2 mm por lado; ranura 0.2 mm más holgada; 5 mm de largo


def _cut_faces(shape, at):
    slab = shape.intersect(box(at - 0.005, at + 0.005, -1000, 1000, -1000, 1000))
    return slab.faces("<X").vals()


def _shrink(face, d):
    """Recorta una cara plana d mm hacia dentro (las que quedan más delgadas que 2d desaparecen)."""
    out = []
    try:
        outs = face.outerWire().offset2D(-d, "intersection")
    except Exception:
        return out
    inners = []
    for w in face.innerWires():
        try:
            inners += w.offset2D(d, "intersection")
        except Exception:
            pass
    for ow in outs:
        try:
            f = cq.Face.makeFromWires(ow, [iw for iw in inners if cq.Face.makeFromWires(ow).isInside(iw.Center())])
            if f.Area() > 1.0:
                out.append(f)
        except Exception:
            pass
    return out


def _prism(faces, at, x0, length):
    solids = []
    for f in faces:
        f2 = f.translate(cq.Vector(x0 - f.Center().x, 0, 0))
        solids.append(cq.Solid.extrudeLinear(f2, cq.Vector(length, 0, 0)))
    if not solids:
        return None
    w = cq.Workplane().add(solids[0])
    for so in solids[1:]:
        w = w.union(cq.Workplane().add(so))
    return w


def _taper(tongue, at, axis, sign):
    """Bisel a 45° en la cara de la lengüeta que mira a la cama, para imprimirla sin soportes."""
    bb = tongue.val().BoundingBox()
    lo, hi = (bb.zmin, bb.zmax) if axis == "z" else (bb.ymin, bb.ymax)
    m = lo if sign > 0 else -hi
    B = 500.0
    pts_u = [(at - 1, m - 1), (at + B, m + B - 1), (at + B, m + 3 * B), (at - 1, m + 3 * B)]
    pts = [(x, sign * u) for x, u in pts_u]
    if axis == "z":
        keep = cq.Workplane("XZ").polyline(pts).close().extrude(B, both=True)
    else:
        keep = cq.Workplane("XY").polyline(pts).close().extrude(B, both=True)
    return tongue.intersect(keep)


def _rect_face(at, y0, y1, z0, z1):
    return cq.Face.makeFromWires(cq.Wire.makePolygon([cq.Vector(at, y0, z0), cq.Vector(at, y1, z0), cq.Vector(at, y1, z1), cq.Vector(at, y0, z1)], close=True))


def split_tg(shape, at, up_axis="z", up_sign=1, rects=None):
    """Parte la pieza en x = at con machihembrado: lengüeta en la mitad izquierda, ranura en la derecha.
    rects: secciones de lengüeta dadas a mano (y0, y1, z0, z1) cuando el recorte automático no aplica."""
    if rects:
        d = TG_CLR
        t_faces = [_rect_face(at, *r) for r in rects]
        g_faces = [_rect_face(at, r[0] - d, r[1] + d, r[2] - d, r[3] + d) for r in rects]
    else:
        faces = _cut_faces(shape, at)
        t_faces = [g for f in faces for g in _shrink(f, TG_SHRINK)]
        g_faces = [g for f in faces for g in _shrink(f, TG_SHRINK - TG_CLR)]
    left, right = half(shape, -1, at), half(shape, +1, at)
    tongue = _prism(t_faces, at, at - SPLIT_GAP - 0.05, TG_L + SPLIT_GAP + 0.05)
    groove = _prism(g_faces, at, at, TG_L + 2 * TG_CLR)
    if tongue is not None:
        left = left.union(_taper(tongue, at, up_axis, up_sign))
    if groove is not None:
        right = right.cut(groove)
    return left, right


# ---------------- charola de batería (pared trasera) ----------------
def charola():
    s = rrect(W, H, R, 0, Z_TRAY).cut(rrect(IW, IH, IR, FLOOR, Z_TRAY))
    # postes con inserto (aquí atornillan divisoria + cuerpo)
    for x, y in BOSSES:
        s = s.union(cyl(9, FLOOR - 0.01, Z_DIV0 - FLOOR + 0.01, x, y))
        s = s.cut(hole_z(x, y, INS_D, Z_DIV0 - INS_L, Z_DIV0 + 1))
    # postes de apoyo sin tornillo cerca del corte central (sostienen la divisoria)
    for x in (-6, 6):
        s = s.union(cyl(6, FLOOR - 0.01, Z_DIV0 - FLOOR + 0.01, x, 42))
    # banda de refuerzo de 6 mm en el corte (para el machihembrado)
    for sy in (-1, 1):
        yi = sy * IH / 2
        s = s.union(box(-10, 10, min(yi, yi - sy * 3), max(yi, yi - sy * 3), FLOOR - 0.01, Z_DIV0 - 0.5))
    # topes de la batería (260 x 75 x 19, centro y = -30) con holgura de 1 mm
    bx, by = 131.0, 38.5
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = sx * (bx + 1), sy * by - 30
            s = s.union(box(min(cx, cx - sx * 12), max(cx, cx - sx * 12), min(cy, cy + sy * 2), max(cy, cy + sy * 2), FLOOR - 0.01, FLOOR + 4)) \
                if abs(cx) < IW / 2 - 1 else s
            s = s.union(box(min(cx - sx * 0.01, cx + sx * 2), max(cx - sx * 0.01, cx + sx * 2), min(cy, cy - sy * 12), max(cy, cy - sy * 12), FLOOR - 0.01, FLOOR + 4)) \
                if abs(cx) + 2 < IW / 2 else s
    # anclas para cincho (puentes con túnel 4.5 x 2.2)
    for x, y in [(-65, 10.5), (65, 10.5), (-65, -70.5), (65, -70.5), (-100, 40), (-45, 40), (50, 62), (115, 30)]:
        a = box(x - 4, x + 4, y - 3, y + 3, FLOOR - 0.01, FLOOR + 5).cut(box(x - 5, x + 5, y - 2.25, y + 2.25, FLOOR + 1, FLOOR + 3.2))
        s = s.union(a)
    # fijación a la pared: 4 barrenos avellanados para pija de 4 mm
    for x, y in [(-120, 55), (120, 55), (-120, -55), (120, -55)]:
        s = s.cut(hole_z(x, y, 4.5, -1, FLOOR + 1))
        s = s.cut(cq.Workplane("XY").workplane(offset=FLOOR - 2.2).center(x, y).circle(2.25).workplane(offset=2.21).circle(4.5).loft())
    # chaflán exterior de la cara de pared
    try:
        s = s.faces("<Z").edges().chamfer(0.8)
    except Exception:
        pass
    return s


# ---------------- placa divisoria ----------------
def divisoria():
    s = rrect(IW - 2 * CLR, IH - 2 * CLR, IR - CLR, Z_DIV0, 2.0)
    for x, y in BOSSES:
        s = s.cut(hole_z(x, y, M3_CLR, Z_DIV0 - 1, Z_DIV0 + 3))
    for x, y, d in [(-60, 55, 16), (40, 15, 16), (-110, -55, 14)]:
        s = s.cut(hole_z(x, y, d, Z_DIV0 - 1, Z_DIV0 + 3))
    # postes para Raspberry Pi 4/5 (patrón 58 x 49, M2.5 autorroscante Ø2.2)
    px, py = SCREEN_C[0] - 42.5 + 3.5, SCREEN_C[1] - 28 + 3.5
    for dx in (0, 58):
        for dy in (0, 49):
            s = s.union(cyl(6, Z_DIV0 + 1.99, 6, px + dx, py + dy)).cut(hole_z(px + dx, py + dy, 2.2, Z_DIV0 + 0.5, Z_DIV0 + 9))
    # postes con inserto para la tapa de 127 V
    for x, y in TAPA_POSTES:
        s = s.union(cyl(8, Z_DIV0 + 1.99, 6, x, y)).cut(hole_z(x, y, INS_D, Z_DIV0 + 8 - INS_L, Z_DIV0 + 9))
    # ranuras para cinchos: fuente AC-DC, relé, reductor de la Pi, bornera
    slots = [(PSU_C[0] + dx, PSU_C[1] + y) for dx in (-31, 31) for y in (-30, 30)] + \
            [(-105 + dx, 30) for dx in (-17, 17)] + [(-35 + dx, -62) for dx in (-31, 31)] + \
            [(81 + dx, -59) for dx in (-16, 14)] + [(111 + dx, -59) for dx in (-10, 12)]
    for x, y in slots:
        s = s.cut(box(x - 1.5, x + 1.5, y - 2.5, y + 2.5, Z_DIV0 - 1, Z_DIV0 + 3))
    return s


# ---------------- cuerpo ----------------
def cuerpo():
    s = frame(Z_BODY0, Z_BODY1 - Z_BODY0)
    # pestaña trasera interior de 10 mm (se atornilla sobre la divisoria y los postes)
    ledge = rrect(IW + 0.02, IH + 0.02, IR, Z_BODY0, 3).cut(rrect(IW - 20, IH - 20, max(IR - 10, 1), Z_BODY0 - 1, 5))
    s = s.union(ledge)
    for x, y in BOSSES:
        s = s.cut(hole_z(x, y, M3_CLR, Z_BODY0 - 1, Z_BODY0 + 4))
    # cojines de empalme (corte en x = 0), paredes superior e inferior
    for sy in (-1, 1):
        yi = sy * IH / 2
        s = s.union(box(-20, 20, min(yi, yi - sy * 6), max(yi, yi - sy * 6), 32, 61))
        for x in (-10, 10):
            for z in (41, 53):
                s = s.cut(hole_y(x, z, INS_D, yi - sy * 6, yi - sy * (6 - INS_L)))
    # banda de refuerzo de 6 mm en el corte (para el machihembrado); termina antes del faldón del bisel
    for sy in (-1, 1):
        yi = sy * IH / 2
        s = s.union(box(-10, 10, min(yi, yi - sy * 3), max(yi, yi - sy * 3), Z_BODY0, 62))
    # cojines para tornillos de la visera (insertos desde la cara superior)
    for x in (-125, -55, 30, 65):
        s = s.union(box(x - 6, x + 6, IH / 2 - 6, IH / 2 + 0.01, 39, 51))
        s = s.cut(hole_y(x, 45, INS_D, H / 2 + 0.1, H / 2 - INS_L))
    # prensaestopas PG9 (Ø15.5) en la pared inferior
    for x in (100, -110):
        s = s.cut(hole_y(x, 45, 15.5, -H / 2 - 1, -IH / 2 + 1))
    # tornillos inferiores del bisel
    for x in (-100, 70):
        s = s.cut(hole_y(x, 69, M3_CLR, -H / 2 - 1, -IH / 2 + 1))
    # ventilas inferiores y superiores (bajo la visera)
    for x in (-80, -70, -60, -50, -40, 30, 40, 50):
        s = s.cut(box(x - 1.5, x + 1.5, -H / 2 - 1, -IH / 2 + 1, 35, 61))
    for x in (-110, -100, -90, -80, -70):
        s = s.cut(box(x - 1.5, x + 1.5, IH / 2 - 1, H / 2 + 1, 35, 61))
    # ventilas junto a la fuente: abajo (entrada de aire) y pared lateral derecha (salida)
    for x in (70, 80, 120):
        s = s.cut(box(x - 1.5, x + 1.5, -H / 2 - 1, -IH / 2 + 1, 35, 61))
    for y in (-40, -30, -20, -10, 0, 10):
        s = s.cut(box(IW / 2 - 1, W / 2 + 1, y - 1.5, y + 1.5, 35, 61))
    # cojín para interruptor anti-sabotaje KW11-3Z (20 x 10 x 6.4, barrenos M2 a 9.5 mm)
    s = s.union(box(TAMPER_X, IW / 2 + 0.01, 20, 44, 40, 55.5))
    for dy in (-4.75, 4.75):
        s = s.cut(cq.Workplane("YZ").workplane(offset=TAMPER_X - 0.01).center(32 + dy, 47).circle(0.9).extrude(INS_L))
    # ventanas para los ganchos del bisel (pared superior)
    for x in (-100, 60):
        s = s.cut(box(x + 14 - 0.3, x + 19 + 0.3, IH / 2 - 1, H / 2 + 1, 63.7, 68.3))
    # redondeo de aristas exteriores frontal y trasera
    try:
        s = s.faces(">Z").edges().fillet(1.2)
    except Exception:
        pass
    return s


# ---------------- bisel frontal ----------------
def bisel():
    z0 = Z_BODY1
    s = rrect(W, H, R, z0, BEZ_T)
    try:
        s = s.faces(">Z").edges().fillet(2.5)
    except Exception:
        pass
    # faldón que entra al cuerpo (holgura 0.3 por lado)
    so = (IW - 2 * CLR, IH - 2 * CLR, IR - CLR)
    skirt = rrect(*so, z0 - SKIRT_D, SKIRT_D + 0.01).cut(rrect(so[0] - 2 * SKIRT_T, so[1] - 2 * SKIRT_T, so[2] - SKIRT_T, z0 - SKIRT_D - 1, SKIRT_D + 2))
    s = s.union(skirt)
    yo = so[1] / 2   # 76.7 cara exterior del faldón
    yi = yo - SKIRT_T
    # ventana de pantalla con chaflán frontal de 2 mm
    wx, wy = 160.0, 92.0
    s = s.cut(rrect(wx, wy, 4, z0 - 1, BEZ_T + 2, *SCREEN_C))
    s = s.cut(cq.Workplane("XY").workplane(offset=z0 + BEZ_T - 2).center(*SCREEN_C).rect(wx, wy)
              .workplane(offset=2.01).rect(wx + 4, wy + 4).loft())
    # cajera para el vidrio de la pantalla (194 x 110 + 1 mm), 1 mm de profundidad
    s = s.cut(rrect(SCREEN[0] + 1, SCREEN[1] + 1, 1, z0 - SKIRT_D - 1, SKIRT_D + 2, *SCREEN_C))
    # cámara: ventana Ø14 con chaflán y cajera Ø24.4 x 2.2 para disco de acrílico
    s = s.cut(hole_z(*CAM_C, 14, z0 - 1, z0 + BEZ_T + 1))
    s = s.cut(cq.Workplane("XY").workplane(offset=z0 + BEZ_T - 1.5).center(*CAM_C).circle(7).workplane(offset=1.51).circle(8.5).loft())
    s = s.cut(hole_z(*CAM_C, 24.4, z0 - 1, z0 + 2.2))
    # postes del soporte de cámara
    for dx in (-20, 20):
        x, y = CAM_C[0] + dx, CAM_C[1]
        s = s.union(cyl(8, z0 - 6, 6.01, x, y)).cut(hole_z(x, y, INS_D, z0 - 6.1, z0 - 6 + INS_L))
    # abertura para el sensor de huella y barrenos de la base inclinada
    s = s.cut(rrect(40, 30, 5, z0 - 1, BEZ_T + 2, *FP_C))
    for dx in (-22, 22):
        s = s.cut(hole_z(FP_C[0] + dx, FP_C[1], M3_CLR, z0 - 1, z0 + BEZ_T + 1))
    # postes para retenes de la pantalla (altura hasta la cara trasera de la pantalla)
    zb = z0 - 1 - SCREEN[2]      # 52
    for x in (-95, 35):
        for y in (SCREEN_C[1] + SCREEN[1] / 2 + 5, SCREEN_C[1] - SCREEN[1] / 2 - 5):
            s = s.union(cyl(8, zb, z0 - zb + 0.01, x, y)).cut(hole_z(x, y, INS_D, zb - 0.1, zb + INS_L))
    # cojines de empalme detrás de las barras superior e inferior (corte en x = 10)
    for y0, y1 in ((50.0, 72.0), (-73.5, -64.0)):
        s = s.union(box(-10, 30, y0, y1, z0 - 6, z0 + 0.01))
        for x in (0, 20):
            s = s.cut(hole_z(x, (y0 + y1) / 2, INS_D, z0 - 6.1, z0 - 6 + INS_L))
    # bloques con inserto en el faldón inferior (tornillos por abajo)
    for x in (-100, 70):
        s = s.union(box(x - 5, x + 5, -yi - 0.01, -yi + 6, z0 - SKIRT_D, z0))
        s = s.cut(hole_y(x, 69, INS_D, -yo - 0.1, -yo + INS_L))
    # ranura para cordón de empaque EPDM Ø2 (asienta en el canto frontal del cuerpo)
    ring = rrect(W - 2 * CORD_IN, H - 2 * CORD_IN, R - CORD_IN, z0 - 0.01, 1.51).cut(
        rrect(W - 2 * CORD_OUT, H - 2 * CORD_OUT, R - CORD_OUT, z0 - 1, 3))
    s = s.cut(ring)
    # empujador del interruptor anti-sabotaje (presiona la palanca al cerrar el bisel)
    s = s.union(box(TAMPER_X - 5, so[0] / 2 - SKIRT_T + 0.01, 24, 40, 57.5, z0 - SKIRT_D + 0.01))
    # ganchos de presión en el faldón superior: lengüeta de 20 mm con diente de 1.2 mm
    for x in (-100, 60):
        s = s.cut(box(x - 0.5, x + 20, yi - 1, yo + 1, z0 - 3.0 - 1.0, z0 - 3.0))     # ranura longitudinal z 69-70
        s = s.cut(box(x + 20, x + 21, yi - 1, yo + 1, z0 - SKIRT_D - 1, z0 - 3.0))    # ranura transversal
        tooth = (cq.Workplane("YZ").workplane(offset=x + 14)
                 .polyline([(yo - 0.01, z0 - SKIRT_D + 1), (yo + 1.2, z0 - SKIRT_D + 4.0), (yo + 1.2, z0 - SKIRT_D + 5.0), (yo - 0.01, z0 - SKIRT_D + 5.0)])
                 .close().extrude(5))
        s = s.union(tooth)
    return s


# ---------------- visera ----------------
def visera():
    y0 = H / 2
    zr, zf = Z_BODY0 + 2, Z_BODY1 + BEZ_T + 22      # 27 a 101
    xl, xr = CAM_C[0] - 112, CAM_C[0] + 112
    s = box(xl, xr, y0, y0 + 4, zr, zf)
    s = s.edges("|Y").fillet(3.0)
    try:
        s = s.faces(">Y").edges().fillet(1.2)
    except Exception:
        pass
    # nervio bajo el voladizo en el corte (da grosor para el machihembrado)
    s = s.union(box(CAM_C[0] - 10, CAM_C[0] + 10, y0 - 4, y0 + 0.01, Z_BODY1 + BEZ_T + 1, zf - 3))
    # gotero frontal
    s = s.union(box(xl + 3, xr - 3, y0 - 4, y0 + 0.01, zf - 3, zf))
    # cartelas laterales bajo el voladizo
    zb = Z_BODY1 + BEZ_T
    for x in (xl, xr - 4):
        g = cq.Workplane("YZ").workplane(offset=x).polyline([(y0 + 0.01, zb), (y0 + 0.01, zf - 2), (y0 - 16, zb)]).close().extrude(4)
        s = s.union(g)
    # tornillos M3 cabeza plana avellanados
    for x in (-125, -55, 30, 65):
        s = s.cut(hole_y(x, 45, M3_CLR, y0 - 1, y0 + 5))
        s = s.cut(cq.Workplane("XZ").workplane(offset=-(y0 + 4.01)).center(x, 45).circle(M3_CSK / 2).workplane(offset=1.7).circle(1.7).loft())
    return s


# ---------------- base inclinada de la huella ----------------
def base_huella():
    import math
    ang = math.radians(35)
    z0 = Z_BODY1 + BEZ_T
    fx, fy = FP_C
    L, D = 56.0, 46.0                       # ancho (x) y alto (y) de la huella en el bisel
    t_top, t_bot = 8.0, 8.0 + D * math.tan(ang)
    prof = [(fy + D / 2, z0), (fy + D / 2, z0 + t_top), (fy - D / 2, z0 + t_bot), (fy - D / 2, z0)]
    solid = cq.Workplane("YZ").workplane(offset=fx - L / 2).polyline(prof).close().extrude(L)
    solid = solid.edges("|X").chamfer(1.5)
    try:
        solid = solid.edges("|Z").fillet(4)
    except Exception:
        pass
    inner = cq.Workplane("YZ").workplane(offset=fx - L / 2 + 3).polyline(
        [(fy + D / 2 - 3, z0 - 1), (fy + D / 2 - 3, z0 + t_top - 3), (fy - D / 2 + 3, z0 + t_bot - 3 - 0.9), (fy - D / 2 + 3, z0 - 1)]).close().extrude(L - 6)
    s = solid.cut(inner)
    # barreno del sensor Ø24.0 perpendicular a la cara inclinada
    cz = z0 + (t_top + t_bot) / 2
    n = cq.Vector(0, math.sin(ang), math.cos(ang))
    plane = cq.Plane(origin=(fx, fy, cz), xDir=(1, 0, 0), normal=n.toTuple())
    s = s.cut(cq.Workplane(plane).workplane(offset=-30).circle(12.0).extrude(60))
    # postes con inserto para fijar desde atrás del bisel
    for dx in (-22, 22):
        s = s.union(cyl(9, z0, 10, fx + dx, fy)).cut(hole_z(fx + dx, fy, INS_D, z0 - 0.1, z0 + INS_L))
    s = s.cut(box(fx - 20, fx + 20, fy - 15, fy + 15, z0 - 1, z0 + 2.5))   # paso de cables / cuerpo del sensor
    return s


# ---------------- piezas pequeñas ----------------
def placa_empalme(w, h, holes, name_pos):
    """Placa de empalme 3 mm; holes en coords locales (u, v)."""
    p = cq.Workplane("XY").rect(w, h).extrude(3).edges("|Z").fillet(2)
    for u, v in holes:
        p = p.cut(cyl(M3_CLR, -1, 5, u, v))
    return p


def soporte_camara():
    z = Z_BODY1 - 6 - 3        # 64 a 67
    s = rrect(48, 24, 4, z, 3, *CAM_C)
    for dx in (-20, 20):
        s = s.cut(hole_z(CAM_C[0] + dx, CAM_C[1], M3_CLR, z - 1, z + 4))
    s = s.union(cyl(23.6, z + 2.99, Z_BODY1 + 0.1 - (z + 3), *CAM_C)).cut(hole_z(*CAM_C, 12, z - 1, Z_BODY1 + 1))   # anillo que aprieta el disco de acrílico
    # Camera Module 3: barrenos M2 a 21 mm (horizontal) y a +7.5 / -5.0 mm del lente (vertical), Ø1.8 autorroscante
    for dx in (-10.5, 10.5):
        for dy in (7.5, -5.0):
            s = s.union(cyl(5, z - 3, 3.01, CAM_C[0] + dx, CAM_C[1] + dy)).cut(hole_z(CAM_C[0] + dx, CAM_C[1] + dy, 1.8, z - 4, z + 1))
    return s


PSU_C = (92.0, 10.5)                   # fuente AC-DC 52 x 109 x 33.5, vertical, a la derecha
TAPA_POSTES = [(58.0, -62.0), (58.0, -46.0)]


def tapa_127v():
    """Tapa que cubre bornera, fusible y entrada de la fuente (lado derecho, abajo)."""
    zt0, zt1 = 59.5, 61.5          # placa superior
    x0, x1, y0, y1 = 63.5, IW / 2 - 0.5, -IH / 2 + 0.5, -36.0
    s = box(x0, x1, y0, y1, zt0, zt1)
    s = s.union(box(x0, x0 + 2, y0, y1, Z_BODY0 + 3.2, zt0 + 0.01))          # pared izquierda (libra la pestaña del cuerpo)
    s = s.union(box(x0, x1, y1 - 2, y1, Z_BODY0 + 3.2, zt0 + 0.01))          # pared superior
    s = s.cut(box(PSU_C[0] - 26.5, PSU_C[0] + 26.5, y1 - 3, y1 + 1, Z_DIV0 + 2, 59.1))   # paso del cuerpo de la fuente
    for x, y in TAPA_POSTES:                                                 # orejas sobre los postes
        s = s.union(box(x - 5, x0 + 0.01, y - 5, y + 5, Z_DIV0 + 8, Z_DIV0 + 10))
        s = s.union(cyl(10, Z_DIV0 + 8, 2, x, y)).cut(hole_z(x, y, M3_CLR, Z_DIV0 + 7, Z_DIV0 + 11))
    s = s.intersect(rrect(IW - 1, IH - 1, IR - 0.5, 0, 200))   # respeta las esquinas redondeadas del cuerpo
    try:
        txt = cq.Workplane("XY").workplane(offset=zt1 - 0.6).center((x0 + x1) / 2, (y0 + y1) / 2).text("127 V", 9, 0.61, kind="bold")
        s = s.cut(txt)
    except Exception:
        pass
    return s


def reten_pantalla(x, y, toward):
    z1 = Z_BODY1 - 1 - SCREEN[2]   # 52
    s = rrect(10, 18, 2, z1 - 3, 3, x, y + toward * 4)
    return s.cut(hole_z(x, y, M3_CLR, z1 - 4, z1 + 1))


# ---------------- construcción ----------------
parts = {}
ch = charola()
parts["01_charola_bateria_izq"], parts["02_charola_bateria_der"] = split_tg(ch, 0.0, "z", +1)
dv = divisoria()
parts["03_divisoria_izq"] = half(dv, -1, 0.0)
parts["04_divisoria_der"] = half(dv, +1, 0.0)
cu = cuerpo()
parts["05_cuerpo_izq"], parts["06_cuerpo_der"] = split_tg(cu, 0.0, "z", +1)
bz = bisel()
parts["07_bisel_izq"], parts["08_bisel_der"] = split_tg(bz, 10.0, "z", -1)
vs = visera()
parts["09_visera_izq"], parts["10_visera_der"] = split_tg(vs, CAM_C[0], "y", -1, rects=[(H / 2 - 2, H / 2 + 2, Z_BODY1 + BEZ_T + 3, Z_BODY1 + BEZ_T + 17)])
parts["11_base_huella"] = base_huella()
parts["12_soporte_camara"] = soporte_camara()

# empalmes (posicionados en el ensamble)
emp = []
for sy in (-1, 1):
    yi = sy * (IH / 2 - 6)
    p = placa_empalme(40, 26, [(-10, -6), (-10, 6), (10, -6), (10, 6)], None).rotate((0, 0, 0), (1, 0, 0), 90).translate((0, yi + (3 if sy < 0 else 0), 47))
    emp.append(("13_empalme_cuerpo", p))
for y in (61.0, -68.75):
    h = 18 if y > 0 else 9
    p = placa_empalme(40, h, [(-10, 0), (10, 0)], None).translate((10, y, Z_BODY1 - 6 - 3))
    emp.append(("14_empalme_bisel_sup" if y > 0 else "15_empalme_bisel_inf", p))
retenes = []
for x in (-95, 35):
    retenes.append(reten_pantalla(x, SCREEN_C[1] + SCREEN[1] / 2 + 5, -1))
    retenes.append(reten_pantalla(x, SCREEN_C[1] - SCREEN[1] / 2 - 5, +1))

# piezas únicas para STL (una de cada tipo) + cantidades
tapa = tapa_127v()
singles = {
    "13_empalme_cuerpo": (emp[0][1], 2),
    "14_empalme_bisel_sup": (emp[2][1], 1),
    "15_empalme_bisel_inf": (emp[3][1], 1),
    "16_reten_pantalla": (retenes[0], 4),
    "17_tapa_127v": (tapa, 1),
}

# orientación de impresión (rotaciones respecto al ensamble)
PRINT_ROT = {
    "07_bisel_izq": ((0, 1, 0), 180), "08_bisel_der": ((0, 1, 0), 180),   # cara frontal sobre la cama
    "09_visera_izq": ((1, 0, 0), -90), "10_visera_der": ((1, 0, 0), -90),   # cara superior sobre la cama
    "12_soporte_camara": ((0, 1, 0), 180),
    "13_empalme_cuerpo": ((1, 0, 0), -90),
    "17_tapa_127v": ((0, 1, 0), 180),                                       # tapa sobre la cama
}

report = {}
assy = cq.Assembly(name="carcasa_c")
allparts = dict(parts)
allparts.update({k: v[0] for k, v in singles.items()})
qty = {k: 1 for k in parts}
qty.update({k: v[1] for k, v in singles.items()})
for name, shp in allparts.items():
    solid = shp.val() if len(shp.vals()) == 1 else shp.combine().val()
    cq.exporters.export(cq.Workplane().add(solid), os.path.join(OUT, name + ".step"))
    pr = shp
    if name in PRINT_ROT:
        ax, a = PRINT_ROT[name]
        pr = pr.rotate((0, 0, 0), ax, a)
    bb = pr.val().BoundingBox()
    pr = pr.translate((-(bb.xmin + bb.xmax) / 2, -(bb.ymin + bb.ymax) / 2, -bb.zmin))
    cq.exporters.export(pr, os.path.join(OUT, name + ".stl"), tolerance=0.05, angularTolerance=0.15)
    bb2 = pr.val().BoundingBox()
    report[name] = {"cantidad": qty[name], "x": round(bb2.xlen, 1), "y": round(bb2.ylen, 1), "z": round(bb2.zlen, 1),
                    "volumen_cm3": round(solid.Volume() / 1000, 1), "valida": solid.isValid()}
for name, shp in parts.items():
    assy.add(shp, name=name)
for n, p in emp:
    assy.add(p, name=n + "_%d" % len(assy.children))
for i, r in enumerate(retenes):
    assy.add(r, name="16_reten_pantalla_%d" % i)
assy.add(tapa, name="17_tapa_127v")
assy.save(os.path.join(OUT, "ensamble_carcasa_c.step"))
json.dump(report, open(os.path.join(OUT, "reporte.json"), "w"), indent=1, ensure_ascii=False)
for k, v in report.items():
    print(k, v)
