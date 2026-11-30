"""
Sedia Perfetta — Architettura B — molla_b.py v1.1.0 (ANL-002)
Dimensionamento delle molle a gas della culla B sulla geometria di ANL-001.

Idea chiave: l'attacco fisso A della molla scorre su un arco di cerchio centrato sul punto
in cui si trova l'attacco mobile C quando la sedia è in M1. In M1 la lunghezza della molla
non cambia spostando A, quindi la regolazione non comprime la molla e si fa da seduti con
una leva a scatti (REC-03, ≤ 5 s). Cambia invece l'inclinazione della molla, cioè il suo
braccio attorno a O, e con il braccio la coppia: più braccio per chi pesa di più.

Cosa calcola
  1. Lavoro che le molle assorbono da M1 a M3 per 70, 100 e 120 kg.
  2. Attacco C sulla culla, forza F1 e posizioni di A sull'arco per 70–120 kg, con molle
     di catalogo (corsa e lunghezza fisse), perché la coppia segua quella richiesta.
  3. Scatti della leva di regolazione (uno ogni 10 kg).
  4. Spinta sullo schienale per lasciare M1, banda d'attrito, forza che il blocco deve reggere
     (una sola molla bloccabile, l'altra normale), coppia sul fine corsa M1 a sedia vuota.
  5. Sensibilità alla progressione della molla e alla temperatura.

Modello della molla a gas:  F(s) = F1 · (1 + p · s / S)
  F1 forza nominale a molla estesa, s compressione, S corsa, p progressione (F2/F1 − 1).

Unità: cm, gradi, N, N·m. Sistema di riferimento come in culla_b.py (origine in H, sedia in M1).

Uso:  python3 molla_b.py [--seed N] [--progressione P]       (circa 1 minuto)
      --progressione: rifà il calcolo con la progressione misurata sulle molle comprate.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import differential_evolution, minimize_scalar

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "culla_b"))
import culla_b as cb  # noqa: E402

VERSION = "1.1.0"
RESULTS_B = HERE.parent / "culla_b" / "risultati" / "risultati_culla_b.json"

# molle di catalogo (famiglia Camloc GS-B3 bloccabile: lunghezza estesa = 2 × corsa + 65 mm)
CATALOGO = [{"corsa_mm": 100, "lunghezza_estesa_mm": 265},
            {"corsa_mm": 150, "lunghezza_estesa_mm": 365}]
N_MOLLE = 2                       # una per lato della sella: una bloccabile, una normale
F1_MAX_PER_MOLLA = 1000.0         # N, taglia massima bloccabile della famiglia
PROGRESSIONE = 0.30
PROGRESSIONI = (0.15, 0.30, 0.50)
ATTRITO_PER_MOLLA = (30.0, 50.0)  # N, molle a spinta da 19–28 mm
TEMPERATURA = 0.034               # +3,4 % di forza ogni +10 °C
FATTORE_DINAMICO = 1.5            # sul carico che il blocco deve reggere
MARGINE_CORSA = 0.5               # cm lasciati liberi a fine corsa
PRECARICO_MIN = 0.3               # cm di compressione minima in M1
BANDA = (1.00, 1.12)              # rapporto coppia molla / coppia richiesta desiderato
MASSE = (70, 100, 120)
SCATTI = (70, 80, 90, 100, 110, 120)
DIST_SPINTA = 40.0                # cm sopra H lungo lo schienale, dove si spinge per reclinare

A_BOUNDS = ((-20.0, 22.0), (-42.0, -24.0))  # A sulla piastra laterale della sella
A_MIN_DIST_O = 28.8                         # A fuori dal pattino che ruota: R 25,4 + cuscinetto 2,35 + 1 cm
C_BOUNDS = ((-15.0, 31.0), (-24.0, -17.9))  # C sotto le guide della seduta (fondo a −16,3 cm) con l'asse Ø20
C_UNDER_ADAPTER = (-6.0, -20.5)             # da x = −6 cm in avanti c'è l'adattatore IF-1 (fondo a −17,3 cm): lì C sta sotto −20,5
C_Y_MIN = -26.5                             # C resta sopra la piastra centrale della sella per tutta la corsa


def load_geometry() -> cb.Geometry:
    g = json.loads(RESULTS_B.read_text())["ginocchia_ferme"]["geometria_cm"]
    return cb.Geometry(O=np.array(g["O_centro_binario"]), P=np.array(g["P_tirante_sulla_sella"]),
                       Q0=np.array(g["Q_tirante_sullo_schienale_M1"]), S=np.array(g["S_rulli_sulla_sella"]))


GEO = load_geometry()
SIM = cb.simulate(GEO)
ALPHA = np.asarray(SIM["alfa"])
T_REQ = {m: np.asarray(cb.required_torque(GEO, SIM, cb.Body(178, m))) for m in SCATTI}
_c, _s = np.cos(ALPHA * cb.DEG), np.sin(ALPHA * cb.DEG)


def cradle_path(C0):
    d = np.asarray(C0) - GEO.O
    return np.stack([GEO.O[0] + _c * d[0] - _s * d[1], GEO.O[1] + _s * d[0] + _c * d[1]], axis=1)


def a_on_arc(C0, L1, theta):
    return np.asarray(C0) + L1 * np.array([np.cos(theta * cb.DEG), np.sin(theta * cb.DEG)])


def spring(C0, A, F1, s0, S, p=None):
    """Lunghezza, braccio (m), compressione, forza totale e coppia verso M1 lungo la corsa."""
    C = cradle_path(C0)
    v = C - A
    L = np.linalg.norm(v, axis=1)
    u = v / L[:, None]
    arm = -((C[:, 0] - GEO.O[0]) * u[:, 1] - (C[:, 1] - GEO.O[1]) * u[:, 0]) / 100.0
    s = s0 + (L[0] - L)
    p = PROGRESSIONE if p is None else p
    F = F1 * (1.0 + p * s / S)
    return {"L": L, "arm": arm, "s": s, "F": F, "T": F * arm}


def inside(P, bounds):
    return bounds[0][0] <= P[0] <= bounds[0][1] and bounds[1][0] <= P[1] <= bounds[1][1]


def band_error(r):
    lo, hi = BANDA
    return 2000.0 * np.mean(np.maximum(0.0, lo - r) ** 2) + 100.0 * np.mean(np.maximum(0.0, r - hi) ** 2)


def evaluate(C0, F1, s0, theta, m, cat, p=None):
    S, Lext = cat["corsa_mm"] / 10.0, cat["lunghezza_estesa_mm"] / 10.0
    L1 = Lext - s0
    A = a_on_arc(C0, L1, theta)
    sp = spring(C0, A, F1, s0, S, p)
    pen = 0.0
    if not inside(A, A_BOUNDS) or np.linalg.norm(A - GEO.O) < A_MIN_DIST_O:
        pen += 1e3
    if sp["arm"].min() <= 0.02:
        pen += 1e4
    pen += 1e3 * max(0.0, sp["s"].max() - (S - MARGINE_CORSA)) ** 2
    return band_error(sp["T"] / T_REQ[m]) + pen, sp, A


def objective(x, cat):
    C0, F1, s0, th = x[0:2], x[2], x[3], x[4:7]
    if not inside(C0, C_BOUNDS) or cradle_path(C0)[:, 1].min() < C_Y_MIN:
        return 1e6
    if C0[0] > C_UNDER_ADAPTER[0] and C0[1] > C_UNDER_ADAPTER[1]:
        return 1e6
    e = sum(evaluate(C0, F1, s0, t, m, cat)[0] for t, m in zip(th, MASSE))
    span = abs(th[2] - th[0]) * cb.DEG * (cat["lunghezza_estesa_mm"] / 10.0 - s0)
    return e + 0.01 * max(0.0, span - 15.0) ** 2 + 1e-9 * F1 ** 2


def optimise(cat, seed):
    bounds = list(C_BOUNDS) + [(400.0, N_MOLLE * F1_MAX_PER_MOLLA), (PRECARICO_MIN, 1.5)] + [(-180.0, 0.0)] * 3
    res = differential_evolution(objective, bounds, args=(cat,), seed=seed, tol=1e-10,
                                 maxiter=1500, popsize=25, polish=True)
    return res


def theta_for(C0, F1, s0, m, cat, lo, hi):
    r = minimize_scalar(lambda t: evaluate(C0, F1, s0, t, m, cat)[0], bounds=(lo, hi), method="bounded",
                        options={"xatol": 1e-3})
    return float(r.x)


def push_lever():
    """Metri di spostamento del punto di spinta sullo schienale per radiante di α, lungo la normale."""
    phi = np.asarray(SIM["phi"])
    H = np.asarray(SIM["H"])
    t = (cb.TRUNK0 + phi) * cb.DEG
    P = H + DIST_SPINTA * np.stack([-np.sin(t), np.cos(t)], axis=1)
    dP = np.gradient(P, ALPHA * cb.DEG, axis=0) / 100.0
    n = np.stack([-np.cos(t), -np.sin(t)], axis=1)
    return np.sum(dP * n, axis=1)


def main(seed=1):
    runs = []
    for cat in CATALOGO:
        res = optimise(cat, seed)
        runs.append((res.fun, cat, res.x))
        print(f"corsa {cat['corsa_mm']} mm: errore {res.fun:.4f}")
    fun, cat, x = min(runs, key=lambda r: r[0])
    C0, F1, s0 = x[0:2], float(x[2]), float(x[3])
    S, Lext = cat["corsa_mm"] / 10.0, cat["lunghezza_estesa_mm"] / 10.0
    L1 = Lext - s0
    th_lo, th_hi = sorted((x[4], x[6]))
    th_lo, th_hi = th_lo - 15.0, th_hi + 15.0

    scatti = {}
    for m in SCATTI:
        th = theta_for(C0, F1, s0, m, cat, th_lo, th_hi)
        _, sp, A = evaluate(C0, F1, s0, th, m, cat)
        r = sp["T"] / T_REQ[m]
        scatti[m] = {"theta": th, "A": A, "sp": sp, "r": r}

    lever = push_lever()
    work = {m: float(np.trapezoid(T_REQ[m], ALPHA * cb.DEG)) for m in MASSE}
    arc_len = abs(scatti[120]["theta"] - scatti[70]["theta"]) * cb.DEG * L1

    def push_out_of_m1(m, friction_total):
        sp = scatti[m]["sp"]
        extra = sp["T"][0] - T_REQ[m][0] + friction_total * sp["arm"][0]
        return extra / lever[0]

    # bloccata una sola molla: regge il carico dinamico meno la spinta della molla libera
    lock = max(float(np.max(FATTORE_DINAMICO * T_REQ[m] / scatti[m]["sp"]["arm"] - scatti[m]["sp"]["F"] / N_MOLLE))
               for m in SCATTI)
    stop_m1 = max(float(scatti[m]["sp"]["T"][0]) for m in SCATTI)

    sens = {}
    for p in PROGRESSIONI:
        row = {}
        for m in MASSE:
            sp = spring(C0, scatti[m]["A"], F1, s0, S, p)
            rr = sp["T"] / T_REQ[m]
            row[str(m)] = [round(float(rr.min()), 3), round(float(rr.max()), 3)]
        sens[str(p)] = row

    sp100 = scatti[100]["sp"]
    summary = {
        "versione": VERSION,
        "lavoro_da_M1_a_M3_J": {str(m): round(w, 1) for m, w in work.items()},
        "molla": {
            "numero": N_MOLLE,
            "corsa_mm": cat["corsa_mm"],
            "lunghezza_estesa_mm": cat["lunghezza_estesa_mm"],
            "lunghezza_compressa_mm": cat["lunghezza_estesa_mm"] - cat["corsa_mm"],
            "F1_totale_N": round(F1),
            "F1_per_molla_N": round(F1 / N_MOLLE),
            "progressione": PROGRESSIONE,
            "bloccabili": 1,
            "precompressione_M1_mm": round(s0 * 10, 1),
            "lunghezza_M1_mm": round(L1 * 10, 1),
        },
        "attacco_C_culla_cm": C0.round(1).tolist(),
        "arco_di_regolazione": {
            "centro_cm": C0.round(1).tolist(),
            "raggio_cm": round(L1, 1),
            "lunghezza_70_120kg_cm": round(arc_len, 1),
        },
        "scatti": {str(m): {
            "theta_deg": round(v["theta"], 1),
            "A_cm": v["A"].round(1).tolist(),
            "braccio_M1_cm": round(float(v["sp"]["arm"][0] * 100), 1),
            "braccio_M3_cm": round(float(v["sp"]["arm"][-1] * 100), 1),
            "compressione_M3_mm": round(float(v["sp"]["s"][-1] * 10), 1),
            "forza_M3_per_molla_N": round(float(v["sp"]["F"][-1] / N_MOLLE)),
            "rapporto_min": round(float(v["r"].min()), 3),
            "rapporto_max": round(float(v["r"].max()), 3),
            "rapporto_da_5_gradi": [round(float(v["r"][ALPHA >= 5].min()), 3), round(float(v["r"][ALPHA >= 5].max()), 3)],
            "spinta_per_lasciare_M1_N": [round(push_out_of_m1(m, f * N_MOLLE)) for f in (0.0,) + ATTRITO_PER_MOLLA],
        } for m, v in scatti.items()},
        "leva_spinta_schienale_m_per_rad": {"M1": round(float(lever[0]), 2), "M3": round(float(lever[-1]), 2)},
        "banda_attrito_Nm": [round(f * N_MOLLE * float(np.mean(sp100["arm"])), 1) for f in ATTRITO_PER_MOLLA],
        "blocco_forza_molla_bloccabile_N": round(lock),
        "coppia_su_fine_corsa_M1_a_vuoto_Nm": round(stop_m1),
        "sensibilita_progressione": sens,
        "temperatura_rapporto_per_10C": TEMPERATURA,
    }
    (HERE / "risultati").mkdir(exist_ok=True)
    (HERE / "figure").mkdir(exist_ok=True)
    (HERE / "risultati" / "risultati_molla_b.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    plot(C0, L1, scatti, cat)
    print(json.dumps(summary, indent=2, ensure_ascii=False))


def plot(C0, L1, scatti, cat):
    cmap = plt.get_cmap("viridis")
    cols = {m: cmap(i / (len(SCATTI) - 1)) for i, m in enumerate(SCATTI)}

    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axs[0]
    for m in MASSE:
        ax.plot(ALPHA, T_REQ[m], color=cols[m], lw=2.2, label=f"{m} kg, richiesta")
        ax.plot(ALPHA, scatti[m]["sp"]["T"], color=cols[m], lw=1.2, ls="--", label=f"{m} kg, molle")
    ax.set_title("Coppia attorno a O")
    ax.set_xlabel("rotazione della seduta α [°]")
    ax.set_ylabel("[N·m]")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=7)
    ax = axs[1]
    for m in SCATTI:
        ax.plot(ALPHA, scatti[m]["r"], color=cols[m], lw=1.6, label=f"scatto {m} kg")
    ax.axhspan(*BANDA, color="0.9", zorder=0, label="banda desiderata")
    ax.axhline(1.0, color="0.4", lw=0.8)
    ax.set_title("Coppia delle molle / coppia richiesta")
    ax.set_xlabel("rotazione della seduta α [°]")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(HERE / "figure" / "molla_b_coppia.png", dpi=150)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 6))
    seat = np.array([[cb.SEAT_REAR_X, cb.SEAT_Y], [cb.SEAT_FRONT_X, cb.SEAT_Y]])
    for i, ls, name in ((0, "-", "M1"), (len(ALPHA) - 1, ":", "M3")):
        s_ = np.array([cb.cradle_point(GEO, q, ALPHA[i]) for q in seat])
        ax.plot(s_[:, 0], s_[:, 1], ls, color="tab:blue", lw=3, label=f"seduta {name}")
    th = np.linspace(scatti[70]["theta"], scatti[120]["theta"], 50) * cb.DEG
    ax.plot(C0[0] + L1 * np.cos(th), C0[1] + L1 * np.sin(th), color="0.4", lw=7, alpha=0.35,
            solid_capstyle="round", label="arco di regolazione di A")
    for m in (70, 120):
        A = scatti[m]["A"]
        C = cradle_path(C0)
        ax.plot([A[0], C[0, 0]], [A[1], C[0, 1]], "-", color=cols[m], lw=3, label=f"molla {m} kg, M1")
        ax.plot([A[0], C[-1, 0]], [A[1], C[-1, 1]], ":", color=cols[m], lw=3, label=f"molla {m} kg, M3")
    for m in SCATTI:
        ax.plot(*scatti[m]["A"], "o", color=cols[m], ms=5)
    ax.plot(*GEO.O, "kx", ms=10, mew=2)
    ax.annotate("O", GEO.O, xytext=(5, 5), textcoords="offset points")
    ax.plot(0, 0, "o", color="tab:red", ms=5)
    ax.annotate("H", (0, 0), xytext=(5, 5), textcoords="offset points")
    ax.plot(*C0, "s", color="k", ms=5)
    ax.annotate("C", C0, xytext=(-14, 5), textcoords="offset points")
    ax.axhline(cb.SADDLE_TOP_Y, color="0.85")
    ax.set_aspect("equal")
    ax.set_xlim(-35, 40)
    ax.set_ylim(-48, 8)
    ax.set_title(f"Molle della culla B (2 × corsa {cat['corsa_mm']} mm)")
    ax.set_xlabel("x [cm], avanti →")
    ax.set_ylabel("y [cm]")
    ax.legend(fontsize=7, loc="upper left")
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(HERE / "figure" / "molla_b_attacchi.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--progressione", type=float, default=PROGRESSIONE)
    args = ap.parse_args()
    PROGRESSIONE = args.progressione
    main(args.seed)
