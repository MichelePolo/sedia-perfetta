"""
Sedia Perfetta — disegni costruttivi v1.0.0 (DES-002)
Genera da cad/parametri.py:
  dxf/   un file per pezzo da tagliare (multistrato CNC, lamiera laser, alluminio) e dime di foratura
  stl/   pezzi da stampare in 3D
  tavole/ anteprime PNG e una tavola di nesting del multistrato
  ingombri.json  verifica d'ingombro di B in vista laterale lungo la corsa

Layer DXF: TAGLIO (contorni e asole, passante), FORI (fori passanti, cerchi), FORI_CIECHI (preforo o
inserto, profondità nel testo), TESTO (codice, materiale, quantità; non si taglia).

Uso:  python3 genera.py      (pochi secondi)
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import ezdxf
import numpy as np
import trimesh
from scipy.interpolate import PchipInterpolator
from shapely.affinity import rotate, translate
from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import unary_union

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

import parametri as pr  # noqa: E402

VERSION = "1.0.0"
HERE = Path(__file__).resolve().parent
OUT_DXF, OUT_STL, OUT_PNG = HERE / "dxf", HERE / "stl", HERE / "tavole"
PARTS: list[dict] = []
PRINTS: list[dict] = []


# --------------------------------------------------------------------------- primitive 2D
def rbox(x0, y0, x1, y1, r=0.0):
    b = box(x0 + r, y0 + r, x1 - r, y1 - r)
    return b.buffer(r, resolution=16) if r > 0 else box(x0, y0, x1, y1)


def stadium(p0, p1, w):
    return LineString([p0, p1]).buffer(w / 2, resolution=16)


def arc_pts(c, r, a0, a1, n=90):
    t = np.radians(np.linspace(a0, a1, n))
    return [(c[0] + r * math.cos(a), c[1] + r * math.sin(a)) for a in t]


def arc_band(c, r0, r1, a0, a1):
    return Polygon(arc_pts(c, r1, a0, a1) + arc_pts(c, r0, a1, a0))


def arc_slot(c, r, w, a0, a1):
    band = arc_band(c, r - w / 2, r + w / 2, a0, a1)
    ends = [Point(c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a))).buffer(w / 2) for a in (a0, a1)]
    return unary_union([band] + ends)


def polar(c, r, a):
    return (c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a)))


def part(code, name, mat, qty, outline, holes=(), blind=(), notes=""):
    PARTS.append({"code": code, "name": name, "mat": mat, "qty": qty, "outline": outline,
                  "holes": list(holes), "blind": list(blind), "notes": notes})


# --------------------------------------------------------------------------- pezzi comuni
def seat():
    o = rbox(-pr.SEAT_W / 2, -pr.SEAT_D / 2, pr.SEAT_W / 2, pr.SEAT_D / 2, 50)
    slots = [stadium((x, y), (x, y + 110), 16) for x in (-180, -40, 40, 180) for y in (-110, 30)]
    o = o.difference(unary_union(slots))
    tnuts = [(sx * 215, sy * 60, 8.0) for sx in (-1, 1) for sy in (-1, 1)]
    pilots = [(sx * pr.RAIL_X, y, 3.0, "preforo 12 mm, guida") for sx in (-1, 1) for y in (-150, 0, 150)]
    pilots += [(0, y, 3.0, "preforo 12 mm, barretta indice") for y in (-90, 30)]
    pilots += [(x, 215, 3.0, "preforo 12 mm, bordo a cascata") for x in (-200, -100, 0, 100, 200)]
    part("PZ-SED-01", "Piastra della seduta", "betulla 18 mm", 1, o, tnuts, pilots,
         "y verso il bordo anteriore; fori Ø8 per dadi a graffe M6 dei braccioli")
    bar = rbox(0, -10, 140, 10, 3)
    part("PZ-SED-04", "Barretta indice della profondità", "alluminio 20 × 4", 1, bar,
         [(20 + i * pr.SLIDE_PITCH, 0, 8.5) for i in range(pr.SLIDE_STEPS)] + [(5, 0, 4.5), (135, 0, 4.5)])


def rail_curve():
    u, f = zip(*pr.RAIL_PROFILE)
    return PchipInterpolator(u, f)


def backrest():
    f = rail_curve()
    u = np.linspace(0, pr.BACK_H, 120)
    front = [(float(f(x)), float(x)) for x in u]
    back = [(float(f(x)) - pr.RAIL_DEPTH, float(x)) for x in u[::-1]]
    o = Polygon(front + back)
    holes = [(float(f(c)) - pr.RAIL_DEPTH / 2, c + d, 7.0) for c in pr.CROSSBARS_U for d in (-15, 15)]
    part("PZ-SCH-01", "Montante dello schienale (sx e dx uguali)", "betulla 18 mm", 2, o, holes, (),
         "x in avanti, y lungo l'altezza; bulloni M6 × 70 verso le traverse")
    L = pr.BACK_W - 2 * pr.T_PLY
    for code, name, extra in (("PZ-SCH-02a", "Traversa bassa", [(0, -15, 6.5), (0, 15, 6.5)]),
                              ("PZ-SCH-02b", "Traversa media", [(0, -15, 6.5), (0, 15, 6.5)]),
                              ("PZ-SCH-02c", "Traversa alta", [(-25, 0, 5.0), (25, 0, 5.0)])):
        o = rbox(-L / 2, -pr.CROSSBAR_H / 2, L / 2, pr.CROSSBAR_H / 2, 4)
        h = [(sx * (L / 2 - 20), d, 10.0) for sx in (-1, 1) for d in (-15, 15)] + extra
        part(code, name, "betulla 18 mm", 1, o, h, (), "fori Ø10 per dadi a botte M6; foro di testa Ø7 × 40 sull'asse di ogni bullone")
    # dima della dorsale: vista frontale (25) e laterale (50)
    w, d, t = pr.SPINE["sezione"][1], pr.SPINE["sezione"][0], pr.SPINE["sezione"][2]
    u0, u1 = pr.SPINE["u_min"], pr.SPINE["u_max"]
    front = rbox(-w / 2, u0, w / 2, u1)
    side = rbox(60 - d / 2, u0, 60 + d / 2, u1)
    holes = [(0, c + dd, 6.5) for c in pr.CROSSBARS_U[:2] for dd in (-15, 15)]
    holes += [(60, -110, 10.2), (60, -110 + pr.IF2_PIVOT_TO_INDEX, 10.2)]
    holes += [(60, uu, 6.5) for uu in np.arange(pr.LUMBAR_U[0], pr.LUMBAR_U[1] + 1, 10)]
    part("PZ-SCH-03", "Dima di foratura della dorsale (tubo 50 × 25 × 3, L 510)", "alluminio 6082-T6", 1,
         unary_union([front, side]), holes, (), "a sinistra la faccia anteriore, a destra la faccia laterale; u = 0 alla base dello schienale")
    # staffa IF-2
    idx = [polar((0, 0), pr.IF2_PIVOT_TO_INDEX, 90 + a) for a in pr.IF2_ANGLES]
    slots = [stadium((-25, y), (25, y), 9) for y in (-60, -100)]
    hull = unary_union([Point(p).buffer(22) for p in [(0, 0)] + idx] + [s.buffer(13) for s in slots]).convex_hull
    o = hull.difference(unary_union(slots))
    part("PZ-SCH-05", "Piastra della staffa IF-2", "alluminio 6082-T6, 6 mm", 2, o,
         [(0, 0, 10.2)] + [(x, y, 10.2) for x, y in idx], (), f"perno Ø10 a sfera nel foro centrale; fori d'angolo {pr.IF2_ANGLES} gradi")
    # stelo del poggiatesta
    s = pr.HEAD_STEM
    part("PZ-TES-01", "Dima di foratura dello stelo (tubo 20 × 20 × 2, L 400)", "alluminio", 1,
         rbox(-s[0] / 2, 0, s[0] / 2, s[3]), [(0, 20 + 20 * i, 6.5) for i in range(12)], (), "fori di regolazione ogni 20 mm")


def arms_pouf_c():
    b = pr.ARM_BAR
    o = rbox(0, -b[0] / 2, b[2], b[0] / 2, 4)
    o = o.difference(unary_union([stadium((20, 0), (44, 0), 8.5), stadium((60, 0), (84, 0), 8.5)]))
    part("PZ-BRA-02", "Barra di adattamento del bracciolo", "alluminio 40 × 6", 2, o,
         [(130 + 20 * i, 0, 8.5) for i in range(pr.ARM_WIDTH_STEPS)], (), "asole a sinistra per la base del bracciolo comprato")
    ang = unary_union([rbox(0, 0, 120, 30), rbox(0, 40, 120, 70)])
    part("PZ-BRA-03", "Dima del ricevitore (2 angolari 30 × 30 × 3, L 120)", "alluminio", 2, ang,
         [(20, 15, 6.5), (100, 15, 6.5), (60, 55, 8.5)], (), "in basso l'ala verso la seduta, in alto l'ala del perno")
    W, D, H = pr.POUF
    top = rbox(0, 0, W, D, 20).difference(stadium((W / 2 - 60, D - 50), (W / 2 + 60, D - 50), 30))
    part("PZ-POU-01", "Pouf, coperchio", "betulla 18 mm", 1, top)
    part("PZ-POU-02", "Pouf, fianco", "betulla 18 mm", 2, rbox(0, 0, D, H - pr.T_PLY, 4))
    part("PZ-POU-03", "Pouf, fronte e retro", "betulla 18 mm", 2, rbox(0, 0, W - 2 * pr.T_PLY, H - pr.T_PLY, 4))
    aw, ad = pr.C_ADAPTER
    o = rbox(-aw / 2, -ad / 2, aw / 2, ad / 2, 20)
    mh = pr.C_MECH_HOLES
    o = o.difference(unary_union([stadium((sx * mh[0] / 2 - 10, sy * mh[1] / 2), (sx * mh[0] / 2 + 10, sy * mh[1] / 2), 9)
                                  for sx in (-1, 1) for sy in (-1, 1)]))
    part("PZ-C-02", "Adattatore IF-1 di C", "betulla 18 mm", 1, o, [(0, -60, 12.0)],
         [(sx * pr.RAIL_X + dx, y, 4.0, "preforo 14 mm, guida") for sx in (-1, 1) for dx in (-12, 12) for y in (-110, 110)],
         "asole per interassi 140–160 × 200; foro Ø12 per il perno indice a molla")


# --------------------------------------------------------------------------- B
def b_parts():
    O = pr.B_O
    top = pr.B_SEAT_UNDER_Y
    a0 = math.degrees(math.asin((top - O[1]) / pr.B_RUN_R))   # angolo dove il pattino incontra il piano
    a0 = 180 - a0
    a1 = pr.B_RUN_ANG[1]
    p_end = polar(O, pr.B_RUN_R, a1)
    outline = Polygon(arc_pts(O, pr.B_RUN_R, a0, a1) + [(200.0, p_end[1] + 30), (200.0, top)])
    st = pr.B_STOP
    slot = arc_slot(O, st["r"], st["sleeve_d"] + 0.5, st["ang"] - pr.B_ALPHA_MAX, st["ang"])
    cheek = outline.difference(slot)
    holes = [(x, top + 15, 6.5) for x in (40, 100, 170)]
    part("PZ-B-01", "Fiancata con pattino (2 strati per lato)", "betulla 18 mm", 4, cheek, holes, (),
         f"bordo ad arco R{pr.B_RUN_R:.0f} attorno a O ({O[0]:.0f}; {O[1]:.0f}), rivestito con nastro d'acciaio 25 × 2; asola del perno E")
    # orecchia: da H alla fiancata
    ear = unary_union([Point(0, 0).buffer(40), rbox(30, -215, 120, -175, 8),
                       Polygon([(-35, 0), (35, 0), (120, -175), (30, -215)])]).convex_hull
    part("PZ-B-02", "Orecchia della cerniera H (2 strati per lato)", "betulla 18 mm", 4, ear,
         [(0, 0, 16.0), (55, -195, 8.5), (100, -195, 8.5)], (), "boccola flangiata in bronzo 12 × 16 in H; distanziale 54 mm verso la fiancata")
    # sella
    rollers = [polar(O, pr.B_RUN_R + pr.B_BEARING["D"] / 2, a) for a in pr.B_ROLLERS_ANG]
    E = polar(O, st["r"], st["ang"])
    C0, R = pr.B_C, pr.B_ARC_R
    th = sorted(pr.B_DETENTS.values())
    marg = math.degrees((pr.B_A_SHAFT["D"] / 2) / R)
    sA = arc_slot(C0, R, pr.B_A_SHAFT["D"] + 0.5, th[0] - marg, th[-1] + marg)
    sG = arc_slot(C0, R + pr.B_SLOT_GUIDE_DR, 12.5, th[0], th[-1])
    P = pr.B_P
    lift = (pr.B_LIFT_X, pr.B_CONE_Y)
    pts = [Point(p).buffer(30) for p in rollers + [E, P]] + [sA.buffer(18), sG.buffer(14),
                                                            rbox(lift[0] - 80, lift[1] - 20, lift[0] + 80, lift[1] + 10)]
    plate = unary_union(pts).convex_hull.difference(unary_union([sA, sG]))
    idx_r = R + pr.B_INDEX_DR
    holes = [(x, y, pr.B_BEARING["d"] + 0.2) for x, y in rollers] + [(E[0], E[1], st["pin_d"] + 0.2), (P[0], P[1], 10.5)]
    holes += [(*polar(C0, idx_r, t), 10.2) for t in th]
    holes += [(lift[0] + dx, lift[1] - 5, 10.5) for dx in (-60, 60)]
    part("PZ-B-03", "Piastra laterale della sella", "acciaio S235, 5 mm, laser", 2, plate, holes, (),
         "asola grande: asse A con cuscinetti 6003; asola piccola: guida del carrello; fori indice degli scatti 70–120 kg")
    zi = pr.B_Z["sella"] - 5
    cross = rbox(0, -zi, 190, zi, 8)
    win = [rbox(20, sz * 140 if sz < 0 else 90, 165, sz * 90 if sz < 0 else 140, 10) for sz in (-1, 1)]
    bolts = [stadium((pr.B_LIFT_X + dx - 12, dz), (pr.B_LIFT_X + dx + 12, dz), 9) for dx in (-50, 50) for dz in (-60, 60)]
    cross = cross.difference(unary_union(win + bolts))
    part("PZ-B-04", "Piastra centrale della sella, in pianta (x avanti, y laterale)", "acciaio S235, 5 mm, laser", 1, cross,
         [(x, sz * (zi - 12), 8.5) for x in (15, 95, 175) for sz in (-1, 1)], (),
         "finestre per il passaggio delle molle; asole per la piastra a farfalla; fori ai bordi per gli angolari verso le piastre laterali")
    # carrello di A
    car = unary_union([Point(polar(C0, R, 0)).buffer(26), Point(polar(C0, R + pr.B_SLOT_GUIDE_DR, 0)).buffer(16),
                       Point(polar(C0, idx_r, 0)).buffer(18)]).convex_hull
    car = translate(rotate(car, 0, origin=C0), 0, 0)
    part("PZ-B-05", "Piastra del carrello di A (disegnata a 0°, si monta lungo l'asola)", "acciaio S235, 5 mm, laser", 2, car,
         [(*polar(C0, R, 0), 17.2), (*polar(C0, R + pr.B_SLOT_GUIDE_DR, 0), 12.2), (*polar(C0, idx_r, 0), 10.2)], (),
         "foro grande: asse A Ø17; medio: perno di guida Ø12; piccolo: perno indice a molla Ø10 con pomello; leva saldata NO: leva imbullonata")
    br = rbox(C0[0] - 24, C0[1] - 27, -20, top, 6)
    part("PZ-B-06", "Staffa dell'asse C, a sbalzo dietro l'adattatore", "acciaio S235, 5 mm, laser", 4, br,
         [(C0[0], C0[1], pr.B_C_ROD_D + 0.2), (-50, top - 16, 6.5), (-30, top - 16, 6.5)], (),
         "due per lato ai lati di ogni molla; si avvita a un angolare 30 × 30 sotto il bordo posteriore dell'adattatore")
    yoke = unary_union([Point(0, 0).buffer(28), Point(pr.B_Q0).buffer(20),
                        rbox(-25, 0, 25, 160, 6)]).convex_hull
    part("PZ-B-09", "Braccio della forcella dello schienale (leva H-Q)", "alluminio 6082-T6, 6 mm", 2, yoke,
         [(0, 0, 12.2), (pr.B_Q0[0], pr.B_Q0[1], 12.2), (0, 100, 8.5), (0, 140, 8.5)], (),
         f"H in (0; 0), Q in ({pr.B_Q0[0]:.0f}; {pr.B_Q0[1]:.0f}); in alto si imbullona al tubo trasversale 50 × 25")
    aw, ad = pr.C_ADAPTER
    o = rbox(-aw / 2, -ad / 2, aw / 2, ad / 2, 20)
    part("PZ-B-11", "Adattatore IF-1 di B", "betulla 18 mm", 1, o, [(0, -60, 12.0)],
         [(sx * pr.RAIL_X + dx, y, 4.0, "preforo 14 mm, guida") for sx in (-1, 1) for dx in (-12, 12) for y in (-110, 110)],
         "come PZ-C-02 ma senza asole del meccanismo; sotto si avvitano gli angolari delle fiancate e delle staffe C")
    return {"rollers": rollers, "E": E, "lift": lift, "cheek": cheek, "plate": plate}


# --------------------------------------------------------------------------- stampa 3D
def extrude(poly, h, name, mat, qty, notes, z0=0.0):
    m = trimesh.creation.extrude_polygon(poly, h)
    m.apply_translation([0, 0, z0])
    OUT_STL.mkdir(exist_ok=True)
    m.export(OUT_STL / f"{name}.stl")
    PRINTS.append({"code": name, "mat": mat, "qty": qty, "notes": notes,
                   "bbox_mm": [round(float(x), 1) for x in m.extents], "volume_cm3": round(float(m.volume) / 1000, 1)})


def prints():
    # bordo a cascata: profilo a C sopra il bordo di 18 mm, naso R25
    nose = Point(0, 0).buffer(25, resolution=32).intersection(box(0, -25, 25, 25))
    prof = unary_union([nose, box(-30, 21, 0, 25), box(-20, -25, 0, -21)]).difference(box(-30, -9, 0, 9)).difference(Point(0, 0).buffer(9))
    extrude(prof, 100, "PZ-SED-02_bordo_cascata", "TPU 95A", pr.WATERFALL_SEGMENTS,
            "stampare in piedi sul profilo; 3 perimetri, riempimento 25% giroide")
    guide = box(-15, 0, 15, 12).difference(box(-11, 2, 11, 12.1))
    extrude(guide, 60, "PZ-SED-05_guida_seduta", "PETG", 4, "canale per l'angolare 20 × 20; 5 perimetri, 50%")
    w, d = pr.SPINE["sezione"][1], pr.SPINE["sezione"][0]
    sleeve = box(-w / 2 - 4.5, -d / 2 - 4.5, w / 2 + 4.5, d / 2 + 4.5).difference(box(-w / 2 - 0.5, -d / 2 - 0.5, w / 2 + 0.5, d / 2 + 0.5))
    sleeve = unary_union([sleeve, box(-15, d / 2 + 4, 15, d / 2 + 16)])
    extrude(sleeve, 60, "PZ-LOM-01_cursore", "PETG", 1, "foro trasversale Ø6,5 per il perno a molla da forare dopo la stampa; vite M8 della sporgenza nel naso")
    pw, ph = pr.LUMBAR_PAD
    band = arc_band((0, -300), 300, 304, 90 - math.degrees((pw / 2) / 300), 90)
    extrude(band, ph, "PZ-LOM-02_cuscino_meta", "PETG", 2, "due metà da 150 mm unite con 3 viti M4; stampare sul lato lungo")
    knob = Point(0, 0).buffer(20, resolution=48).difference(Polygon([polar((0, 0), 7.5, a) for a in range(30, 390, 60)]))
    extrude(knob, 14, "PZ-LOM-03_pomello", "PETG", 3, "dado M8 inserito a pressione")
    clamp = box(-30, -25, 30, 25).difference(box(-10.5, -10.5, 10.5, 10.5))
    extrude(clamp, 40, "PZ-TES-02_morsetto", "PETG", 1, "si avvita alla traversa alta; foro Ø6,5 laterale per il perno a molla")
    hw, hh = pr.HEAD_PAD
    band = arc_band((0, -250), 250, 254, 90 - math.degrees((hw / 2) / 250), 90)
    extrude(band, hh, "PZ-TES-03_guscio_meta", "PETG", 2, "due metà; sopra va la fodera in feltro di lana")


# --------------------------------------------------------------------------- uscite
def write_dxf(p):
    doc = ezdxf.new("R2010", setup=True)
    doc.units = ezdxf.units.MM
    for name, col in (("TAGLIO", 1), ("FORI", 5), ("FORI_CIECHI", 3), ("TESTO", 7)):
        doc.layers.add(name, color=col)
    msp = doc.modelspace()
    geoms = getattr(p["outline"], "geoms", [p["outline"]])
    for g in geoms:
        for ring in [g.exterior] + list(g.interiors):
            msp.add_lwpolyline(list(ring.coords), close=True, dxfattribs={"layer": "TAGLIO"})
    for x, y, d in p["holes"]:
        msp.add_circle((x, y), d / 2, dxfattribs={"layer": "FORI"})
    for x, y, d, txt in p["blind"]:
        msp.add_circle((x, y), d / 2, dxfattribs={"layer": "FORI_CIECHI"})
    x0, y0, x1, y1 = p["outline"].bounds
    lines = [f"{p['code']} {p['name']}", f"{p['mat']} - quantita {p['qty']}", f"v{VERSION} - mm"]
    if p["blind"]:
        lines.append("fori ciechi: " + "; ".join(sorted({b[3] for b in p["blind"]})))
    for i, t in enumerate(lines):
        msp.add_text(t, height=6, dxfattribs={"layer": "TESTO"}).set_placement((x0, y0 - 12 - 9 * i))
    OUT_DXF.mkdir(exist_ok=True)
    doc.saveas(OUT_DXF / f"{p['code']}.dxf")


def draw(ax, p, dx=0.0, dy=0.0, label=True):
    geoms = getattr(p["outline"], "geoms", [p["outline"]])
    for g in geoms:
        for ring in [g.exterior] + list(g.interiors):
            xs, ys = ring.xy
            ax.plot(np.array(xs) + dx, np.array(ys) + dy, color="tab:red", lw=0.8)
    for x, y, d in p["holes"]:
        ax.add_patch(plt.Circle((x + dx, y + dy), d / 2, fill=False, color="tab:blue", lw=0.6))
    for x, y, d, _ in p["blind"]:
        ax.add_patch(plt.Circle((x + dx, y + dy), max(d / 2, 2), fill=False, color="tab:green", lw=0.6))
    if label:
        x0, y0, x1, y1 = p["outline"].bounds
        ax.text(x0 + dx, y0 + dy - 18, f"{p['code']} ×{p['qty']}", fontsize=6)


def sheet(codes, fname, title, cols=4):
    sel = [p for p in PARTS if p["code"] in codes]
    fig, ax = plt.subplots(figsize=(12, 8))
    x, y, rowh = 0.0, 0.0, 0.0
    width = 0.0
    for i, p in enumerate(sel):
        x0, y0, x1, y1 = p["outline"].bounds
        if i and i % cols == 0:
            x, y, rowh = 0.0, y - rowh - 60, 0.0
        draw(ax, p, x - x0, y - y1)
        x += (x1 - x0) + 60
        width = max(width, x)
        rowh = max(rowh, y1 - y0)
    ax.set_aspect("equal")
    ax.set_title(title)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(OUT_PNG / fname, dpi=140)
    plt.close(fig)


def nesting():
    """Disposizione a scaffale dei pezzi in multistrato su pannelli 1250 × 2500 (gap 12 mm)."""
    items = []
    for p in PARTS:
        if "betulla" in p["mat"]:
            for k in range(p["qty"]):
                x0, y0, x1, y1 = p["outline"].bounds
                w, h = x1 - x0, y1 - y0
                if w > h:
                    w, h = h, w
                items.append((h, w, p["code"]))
    items.sort(reverse=True)
    W, H, gap = 1250.0, 2500.0, 12.0
    sheets, cur = [], []
    x = y = shelf = 0.0
    for h, w, code in items:
        if x + w + gap > W:
            x, y, shelf = 0.0, y + shelf + gap, 0.0
        if y + h + gap > H:
            sheets.append(cur)
            cur, x, y, shelf = [], 0.0, 0.0, 0.0
        cur.append((x + gap, y + gap, w, h, code))
        x += w + gap
        shelf = max(shelf, h)
    sheets.append(cur)
    fig, axs = plt.subplots(1, len(sheets), figsize=(5 * len(sheets), 8))
    axs = np.atleast_1d(axs)
    for ax, s in zip(axs, sheets):
        ax.add_patch(plt.Rectangle((0, 0), W, H, fill=False, lw=1.5))
        for x0, y0, w, h, code in s:
            ax.add_patch(plt.Rectangle((x0, y0), w, h, fill=False, color="tab:red", lw=0.6))
            ax.text(x0 + 4, y0 + 10, code.replace("PZ-", ""), fontsize=5)
        ax.set_xlim(-20, W + 20)
        ax.set_ylim(-20, H + 20)
        ax.set_aspect("equal")
        ax.axis("off")
    fig.suptitle("Multistrato di betulla 18 mm: ingombri su pannelli 1250 × 2500 (disposizione indicativa)")
    fig.tight_layout()
    fig.savefig(OUT_PNG / "nesting_multistrato.png", dpi=130)
    plt.close(fig)
    used = sum(w * h for s in sheets for *_, w, h, _c in [(0, 0, it[2], it[3], it[4]) for it in s])
    return {"pannelli": len(sheets), "area_ingombri_m2": round(used / 1e6, 2),
            "pezzi": len(items), "ultimo_pannello_altezza_usata_mm": round(max(it[1] + it[3] for it in sheets[-1]))}


def b_clearance(geo):
    """In vista laterale: l'adattatore della culla (tutta la larghezza) ruota attorno a O e non deve
    toccare la sella, i rulli, il perno E; la culla non deve scendere sotto il cono."""
    O = pr.B_O
    # pezzi della culla che attraversano il piano della sella (z = ±212): i bracci delle orecchie
    x0, x1, h = pr.B_EAR_ARM
    arm = box(x0, pr.B_SEAT_UNDER_Y - h, x1, pr.B_SEAT_UNDER_Y)
    # pezzi della culla nel piano delle molle (z = ±115): staffe C, contro la piastra centrale
    brackets = [p["outline"] for p in PARTS if p["code"] == "PZ-B-06"][0]
    center = box(0, pr.B_CONE_Y - 5, 190, pr.B_CONE_Y)
    out_arm, out_br = [], []
    for a in np.linspace(0, pr.B_ALPHA_MAX, 16):
        out_arm.append(round(rotate(arm, a, origin=O).distance(geo["plate"]), 1))
        out_br.append(round(rotate(brackets, a, origin=O).distance(center), 1))
    return {"bracci_orecchie_contro_sella_min_mm": min(out_arm), "staffe_C_contro_piastra_centrale_min_mm": min(out_br),
            "nota": "0 = i pezzi si toccano in vista laterale; vanno spostati o sagomati (DES-002, B rev. A)"}


def overview(geo):
    fig, ax = plt.subplots(figsize=(9, 7))
    O = pr.B_O
    for a, ls in ((0, "-"), (pr.B_ALPHA_MAX, ":")):
        c = rotate(geo["cheek"], a, origin=O)
        xs, ys = c.exterior.xy
        ax.plot(xs, ys, ls, color="tab:brown", lw=1.2, label=f"fiancata, α = {a:.0f}°")
    xs, ys = geo["plate"].exterior.xy
    ax.fill(xs, ys, color="0.85", label="piastra della sella")
    for r in geo["rollers"]:
        ax.add_patch(plt.Circle(r, pr.B_BEARING["D"] / 2, color="tab:blue"))
    ax.add_patch(plt.Circle(geo["E"], pr.B_STOP["sleeve_d"] / 2, color="tab:purple"))
    ax.plot(*pr.B_P, "ko")
    ax.annotate("P", pr.B_P, xytext=(6, -10), textcoords="offset points")
    ax.plot(*O, "kx")
    ax.annotate("O", O, xytext=(5, 5), textcoords="offset points")
    ax.plot(0, 0, "o", color="tab:red")
    ax.annotate("H", (0, 0), xytext=(5, 5), textcoords="offset points")
    ax.plot(*pr.B_C, "s", color="k")
    ax.annotate("C", pr.B_C, xytext=(-14, 6), textcoords="offset points")
    ax.add_patch(plt.Rectangle((pr.B_LIFT_X - 25, pr.B_CONE_Y - 200), 50, 200, color="0.6", alpha=0.5))
    ax.text(pr.B_LIFT_X + 30, pr.B_CONE_Y - 120, "pistone", fontsize=8)
    ax.axhline(-100, color="tab:green", lw=0.8)
    ax.text(-200, -95, "seduta", fontsize=8, color="tab:green")
    ax.set_aspect("equal")
    ax.set_xlim(-220, 330)
    ax.set_ylim(-480, 60)
    ax.grid(alpha=0.3)
    ax.legend(fontsize=7, loc="lower left")
    ax.set_title("B in vista laterale: fiancata, sella, rulli, perno E (mm)")
    fig.tight_layout()
    fig.savefig(OUT_PNG / "B_vista_laterale.png", dpi=150)
    plt.close(fig)


def main():
    OUT_PNG.mkdir(exist_ok=True)
    seat()
    backrest()
    arms_pouf_c()
    geo = b_parts()
    prints()
    for p in PARTS:
        write_dxf(p)
    sheet([p["code"] for p in PARTS if p["code"].split("-")[1] in ("SED", "SCH", "TES", "BRA", "POU")],
          "tavola_comuni.png", "Pezzi comuni (mm)", cols=5)
    sheet(["PZ-C-02"], "tavola_C.png", "Pezzi di C (mm)", cols=2)
    sheet([p["code"] for p in PARTS if p["code"].startswith("PZ-B")], "tavola_B.png", "Pezzi di B (mm)", cols=4)
    overview(geo)
    nest = nesting()
    clear = b_clearance(geo)
    summary = {"versione": VERSION,
               "pezzi_da_tagliare": [{k: v for k, v in p.items() if k in ("code", "name", "mat", "qty", "notes")} |
                                     {"ingombro_mm": [round(p["outline"].bounds[2] - p["outline"].bounds[0]),
                                                      round(p["outline"].bounds[3] - p["outline"].bounds[1])],
                                      "area_cm2": round(p["outline"].area / 100)} for p in PARTS],
               "pezzi_da_stampare": PRINTS, "nesting": nest, "ingombri_B": clear}
    (HERE / "ingombri.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"nesting": nest, "ingombri_B": clear,
                      "pezzi": len(PARTS), "stampe": len(PRINTS)}, indent=1))


if __name__ == "__main__":
    main()
