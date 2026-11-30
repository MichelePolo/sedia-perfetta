"""
Sedia Perfetta — Architettura B "culla a dondolo" — culla_b.py v1.0.0 (ANL-001)
Modello cinematico e statico 2D (vista laterale, unità: cm, gradi, kg).

Cosa calcola
  1. Verifica del concetto iniziale (centro del binario = cerniera dello schienale = punto H):
     con un tirante a terra il meccanismo è bloccato.
  2. Concetto corretto: la culla ruota attorno a un centro virtuale O (binario ad arco),
     lo schienale è incernierato nel punto H della culla, un tirante P-Q lo collega alla sella.
     È un quadrilatero articolato O-H-Q-P. Si ottimizza la geometria per:
       - rapporto di sincronizzazione: schienale +43° quando la seduta ruota di 15° (M1 -> M3)
       - rapporto il più possibile costante lungo la corsa
       - angolo di trasmissione lontano dai punti morti
       - ginocchia quasi ferme (i piedi restano a terra)
       - ingombri compatibili con sella, seduta e pistone
  3. Statica (lavori virtuali): coppia che la molla deve dare per 70, 100, 120 kg
     e qualità di una molla lineare con precarico regolabile.
  4. Stabilità in M3: baricentro rispetto alla linea di ribaltamento della base.

Sistema di riferimento (M1, alfa = 0): origine nel punto H (centro dell'anca),
x in avanti verso le ginocchia, y in alto. Angoli positivi = antiorari = reclinazione.

Modello del corpo: masse e baricentri dei segmenti da Winter (2009), lunghezze
proporzionali alla statura (Drillis e Contini). È un'approssimazione da progetto
concettuale, non una misura.

Uso:  python3 culla_b.py            (ottimizza, stampa il riepilogo, salva grafici e JSON)
      python3 culla_b.py --seed 3   (altro seme per l'ottimizzatore)
"""

from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, asdict
from pathlib import Path

import numpy as np
from scipy.optimize import differential_evolution

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

G = 9.81
DEG = np.pi / 180.0
OUT = Path(__file__).resolve().parent

# ---------------------------------------------------------------------------
# Dati di progetto (dalle specifiche v0.1 e dal design concettuale)
# ---------------------------------------------------------------------------
H0 = np.array([0.0, 0.0])          # punto H in M1
SEAT_Y = -10.0                     # superficie della seduta: H sta 10 cm sopra
SEAT_REAR_X, SEAT_FRONT_X = -13.0, 31.0   # seduta profonda a = 44 cm
SEAT_UNDER_Y = -14.0               # sotto della seduta (spessore 4 cm)
SADDLE_TOP_Y = -26.0               # quota dei rulli sulla sella
TRUNK0 = 10.0                      # schienale in M1: 10° dalla verticale (tronco-cosce 100°)
ALPHA_MAX = 15.0                   # rotazione della seduta da M1 a M3
TARGET_PHI = 43.0                  # rotazione assoluta dello schienale in M3 (tronco-cosce 128°)
ALPHAS = np.linspace(0.0, ALPHA_MAX, 61)

CASTER_RADIUS = 33.0               # raggio dei punti di contatto delle ruote (base da 70 cm)
TIP_RADIUS = CASTER_RADIUS * np.cos(36 * DEG)   # distanza minima dal centro alla linea di ribaltamento
CHAIR_MASS_CRADLE = 8.0            # kg di sedia che ruotano con la culla (stima)
CHAIR_MASS_FIXED = 7.0             # kg di base, pistone, sella (stima)


def rot(v: np.ndarray, a_deg: float) -> np.ndarray:
    a = a_deg * DEG
    c, s = np.cos(a), np.sin(a)
    return np.array([c * v[0] - s * v[1], s * v[0] + c * v[1]])


def angle_of(v: np.ndarray) -> float:
    return np.degrees(np.arctan2(v[1], v[0]))


# ---------------------------------------------------------------------------
# Corpo
# ---------------------------------------------------------------------------
@dataclass
class Body:
    stature: float
    mass: float

    @property
    def m_hat(self) -> float:      # testa, braccia, tronco
        return 0.678 * self.mass

    @property
    def m_thighs(self) -> float:   # due cosce
        return 0.200 * self.mass

    @property
    def r_hat(self) -> float:      # baricentro HAT dall'anca, lungo il tronco
        return 0.626 * 0.288 * self.stature

    @property
    def r_thigh(self) -> float:    # baricentro della coscia dall'anca
        return 0.433 * 0.245 * self.stature

    @property
    def knee(self) -> np.ndarray:  # ginocchio, coscia orizzontale in M1
        return np.array([0.245 * self.stature, 0.0])


U_TRUNK0 = np.array([-np.sin(TRUNK0 * DEG), np.cos(TRUNK0 * DEG)])  # direzione del tronco in M1


# ---------------------------------------------------------------------------
# 1. Concetto iniziale: centro del binario = punto H
# ---------------------------------------------------------------------------
def check_original_concept(P: np.ndarray, Q0: np.ndarray) -> list[dict]:
    """Con O = H la cerniera dello schienale non si muove: il tirante P-Q fissa
    l'angolo assoluto dello schienale qualunque sia la rotazione della seduta."""
    sim = simulate(Geometry(O=H0.copy(), P=P, Q0=Q0), alphas=np.array([0.0, 7.5, 15.0]))
    return [{"alfa": float(a), "phi_schienale": round(float(phi), 3), "tronco_cosce": round(float(100.0 + phi - a), 1)}
            for a, phi in zip(sim["alfa"], sim["phi"])]


# ---------------------------------------------------------------------------
# 2. Quadrilatero O-H-Q-P
# ---------------------------------------------------------------------------
@dataclass
class Geometry:
    O: np.ndarray    # centro virtuale del binario (fisso)
    P: np.ndarray    # attacco del tirante sulla sella (fisso)
    Q0: np.ndarray   # attacco del tirante sulla leva dello schienale, in M1
    S: np.ndarray = None   # punto di contatto dei rulli sulla sella

    def __post_init__(self):
        if self.S is None:
            self.S = np.array([0.0, SADDLE_TOP_Y])

    @property
    def L(self) -> float:
        return float(np.linalg.norm(self.Q0 - self.P))

    @property
    def rho(self) -> float:          # leva dello schienale H-Q
        return float(np.linalg.norm(self.Q0 - H0))

    @property
    def crank(self) -> float:        # manovella della culla O-H
        return float(np.linalg.norm(H0 - self.O))

    @property
    def R_runner(self) -> float:     # raggio del binario sui rulli
        return float(np.linalg.norm(self.S - self.O))

    @property
    def support_angle(self) -> float:
        """Inclinazione della normale al binario nel punto dei rulli, dalla verticale.
        0° = i rulli portano il peso in pieno; oltre 40° serve un binario guidato robusto."""
        d = self.O - self.S
        if d[1] <= 0:
            return 180.0
        return float(np.degrees(np.arctan2(abs(d[0]), d[1])))


def circle_intersections(c0, r0, c1, r1):
    d = np.linalg.norm(c1 - c0)
    if d < 1e-9 or d > r0 + r1 or d < abs(r0 - r1):
        return []
    a = (r0**2 - r1**2 + d**2) / (2 * d)
    h2 = r0**2 - a**2
    h = np.sqrt(max(h2, 0.0))
    m = c0 + a * (c1 - c0) / d
    perp = np.array([-(c1 - c0)[1], (c1 - c0)[0]]) / d
    return [m + h * perp, m - h * perp]


def simulate(geo: Geometry, alphas=ALPHAS):
    """Restituisce le posizioni lungo la corsa, o None se il meccanismo si blocca."""
    out = {"alfa": [], "phi": [], "H": [], "Q": [], "mu": []}
    q_prev = geo.Q0.copy()
    for a in alphas:
        H = geo.O + rot(H0 - geo.O, a)
        sols = circle_intersections(H, geo.rho, geo.P, geo.L)
        if not sols:
            return None
        Q = min(sols, key=lambda s: np.linalg.norm(s - q_prev))
        if np.linalg.norm(Q - q_prev) > 5.0:        # salto di ramo
            return None
        phi = angle_of(Q - H) - angle_of(geo.Q0 - H0)
        phi = (phi + 180) % 360 - 180
        v1, v2 = H - Q, geo.P - Q
        mu = np.degrees(np.arccos(np.clip(v1 @ v2 / (np.linalg.norm(v1) * np.linalg.norm(v2)), -1, 1)))
        out["alfa"].append(a)
        out["phi"].append(phi)
        out["H"].append(H)
        out["Q"].append(Q)
        out["mu"].append(mu)
        q_prev = Q
    for k in out:
        out[k] = np.array(out[k])
    return out


def cradle_point(geo: Geometry, p0: np.ndarray, a: float) -> np.ndarray:
    return geo.O + rot(p0 - geo.O, a)


VARIANTS = {
    # ginocchia quasi ferme: i piedi restano a terra in M1-M2 (come i meccanismi commerciali)
    "ginocchia_ferme": {"knee_m2": 2.0, "knee_m3": 4.5, "w_spring": 0.3},
    # autobilanciata: la seduta si alza mentre lo schienale scende, la molla quasi non serve
    "autobilanciata": {"knee_m2": 99.0, "knee_m3": 99.0, "w_spring": 30.0},
}


def decode(x: np.ndarray) -> Geometry:
    return Geometry(O=x[0:2], P=x[2:4], Q0=x[4:6], S=np.array([x[6], SADDLE_TOP_Y]))


def objective(x: np.ndarray, body: Body, variant: str) -> float:
    cfg = VARIANTS[variant]
    geo = decode(x)
    if geo.L < 8 or geo.rho < 6 or geo.R_runner < 15:
        return 1e6
    sim = simulate(geo)
    if sim is None:
        return 1e6
    phi = sim["phi"]
    ratio = np.gradient(phi, sim["alfa"])
    if np.any(ratio <= 0.5):
        return 1e5
    i_mid = len(ALPHAS) // 2
    e_target = (phi[-1] - TARGET_PHI) ** 2
    e_linear = 50.0 * (np.std(ratio) / np.mean(ratio)) ** 2
    e_linear += 20.0 * np.mean(np.maximum(0.0, ratio - 3.2) ** 2 + np.maximum(0.0, 2.0 - ratio) ** 2)  # REC-01
    mu_dev = np.maximum(0.0, np.abs(sim["mu"] - 90.0) - 45.0)          # fuori da 45°..135°
    e_mu = 2.0 * np.sum(mu_dev**2) / len(mu_dev)
    e_support = 5.0 * max(0.0, geo.support_angle - 35.0) ** 2           # i rulli devono portare il peso
    knee_m2 = cradle_point(geo, body.knee, ALPHAS[i_mid])[1] - body.knee[1]
    knee_m3 = cradle_point(geo, body.knee, ALPHA_MAX)[1] - body.knee[1]
    e_knee = 5.0 * (max(0.0, abs(knee_m2) - cfg["knee_m2"]) ** 2 + max(0.0, abs(knee_m3) - cfg["knee_m3"]) ** 2)
    rear_under = cradle_point(geo, np.array([SEAT_REAR_X, SEAT_UNDER_Y]), ALPHA_MAX)
    e_pack = 5.0 * max(0.0, (SADDLE_TOP_Y + 4.0) - rear_under[1]) ** 2   # retro seduta sopra la sella
    q_low = np.min(sim["Q"][:, 1])
    e_q = 5.0 * max(0.0, -34.0 - q_low) ** 2                             # tirante sopra le razze
    T = required_torque(geo, sim, body) / body.mass                      # N·m per kg
    # la molla ideale: piccola, sempre positiva (ritorno dolce verso M1)
    e_spring = cfg["w_spring"] * (np.mean(T**2) + 10.0 * np.mean(np.minimum(T, 0.0) ** 2))
    return e_target + e_linear + e_mu + e_support + e_knee + e_pack + e_q + e_spring


BOUNDS = [
    (-30.0, 50.0), (-20.0, 50.0),   # O: centro virtuale del binario, ovunque sopra la sella
    (-12.0, 12.0), (-34.0, -24.0),  # P: sulla sella o sul pistone
    (-25.0, 5.0), (-30.0, -8.0),    # Q0: leva dello schienale sotto e dietro H
    (-8.0, 8.0),                    # S: rulli sulla sella, vicino all'asse del pistone
]


def optimise(body: Body, seed: int, variant: str) -> Geometry:
    res = differential_evolution(objective, BOUNDS, args=(body, variant), seed=seed, tol=1e-8,
                                 maxiter=500, popsize=25, polish=True)
    return decode(res.x)


# ---------------------------------------------------------------------------
# 3. Statica: coppia richiesta alla molla (lavori virtuali)
# ---------------------------------------------------------------------------
def potential(geo: Geometry, sim, body: Body) -> np.ndarray:
    V = []
    for a, phi, H in zip(sim["alfa"], sim["phi"], sim["H"]):
        com_hat = H + rot(body.r_hat * U_TRUNK0, phi)
        com_th = cradle_point(geo, np.array([body.r_thigh, 0.0]), a)
        com_ch = cradle_point(geo, np.array([9.0, SEAT_Y - 3.0]), a)
        y = (body.m_hat * com_hat[1] + body.m_thighs * com_th[1] + CHAIR_MASS_CRADLE * com_ch[1]) / 100.0
        V.append(G * y)
    return np.array(V)  # J


def required_torque(geo: Geometry, sim, body: Body) -> np.ndarray:
    """Coppia (N·m) che la molla deve esercitare sulla culla, attorno a O, per l'equilibrio
    in ogni posizione. Positiva = spinge la culla in avanti, verso M1."""
    V = potential(geo, sim, body)
    return -np.gradient(V, sim["alfa"] * DEG)


def fit_linear(alpha_deg, T):
    A = np.vstack([np.ones_like(alpha_deg), alpha_deg]).T
    coef, *_ = np.linalg.lstsq(A, T, rcond=None)
    return coef  # T0 [N·m], k [N·m/°]


# ---------------------------------------------------------------------------
# 4. Stabilità in M3
# ---------------------------------------------------------------------------
def com_x_m3(geo: Geometry, sim, body: Body) -> float:
    a, phi, H = sim["alfa"][-1], sim["phi"][-1], sim["H"][-1]
    com_hat = H + rot(body.r_hat * U_TRUNK0, phi)
    com_th = cradle_point(geo, np.array([body.r_thigh, 0.0]), a)
    com_ch = cradle_point(geo, np.array([9.0, SEAT_Y - 3.0]), a)
    m = body.m_hat + body.m_thighs + CHAIR_MASS_CRADLE + CHAIR_MASS_FIXED
    x = (body.m_hat * com_hat[0] + body.m_thighs * com_th[0] + CHAIR_MASS_CRADLE * com_ch[0]
         + CHAIR_MASS_FIXED * 0.0) / m
    return float(x)   # rispetto all'asse del pistone (x = 0)


# ---------------------------------------------------------------------------
# Grafici
# ---------------------------------------------------------------------------
def plot_mechanism(geo: Geometry, sim, path: Path):
    fig, ax = plt.subplots(figsize=(8, 7))
    styles = [(0, "M1", "-", 1.0), (len(ALPHAS) // 2, "M2", "--", 0.7), (len(ALPHAS) - 1, "M3", ":", 1.0)]
    seat_pts = np.array([[SEAT_REAR_X, SEAT_Y], [SEAT_FRONT_X, SEAT_Y]])
    for i, name, ls, lw in styles:
        a, phi, H, Q = sim["alfa"][i], sim["phi"][i], sim["H"][i], sim["Q"][i]
        s = np.array([cradle_point(geo, p, a) for p in seat_pts])
        ax.plot(s[:, 0], s[:, 1], ls, color="tab:blue", lw=3 * lw, label=f"seduta {name}")
        back0 = np.array([[SEAT_REAR_X, SEAT_Y + 2], [SEAT_REAR_X - 71.2 * np.sin(TRUNK0 * DEG), SEAT_Y + 2 + 71.2 * np.cos(TRUNK0 * DEG)]])
        b = np.array([H + rot(p - H0, phi) for p in back0])   # lo schienale ruota di phi attorno a H
        ax.plot(b[:, 0], b[:, 1], ls, color="tab:orange", lw=3 * lw, label=f"schienale {name}")
        ax.plot([H[0], Q[0]], [H[1], Q[1]], ls, color="tab:orange", lw=1.5)
        ax.plot([geo.P[0], Q[0]], [geo.P[1], Q[1]], ls, color="tab:green", lw=2, label=f"tirante {name}")
        ax.plot(*H, "o", color="tab:red", ms=6)
    a_s = angle_of(geo.S - geo.O)
    th = np.linspace(a_s - 25, a_s + 25, 100) * DEG
    ax.plot(geo.O[0] + geo.R_runner * np.cos(th), geo.O[1] + geo.R_runner * np.sin(th), color="0.5", lw=2, label="binario")
    ax.plot(*geo.S, "o", color="0.3", ms=8, mfc="none", mew=2)
    ax.annotate("rulli", geo.S, xytext=(8, -14), textcoords="offset points")
    ax.plot(*geo.O, "x", color="k", ms=10, mew=2)
    ax.annotate("O (centro del binario)", geo.O, xytext=(5, 8), textcoords="offset points")
    ax.plot(*geo.P, "s", color="tab:green", ms=7)
    ax.annotate("P", geo.P, xytext=(6, -12), textcoords="offset points")
    ax.annotate("H", H0, xytext=(6, 6), textcoords="offset points")
    ax.axhline(SADDLE_TOP_Y, color="0.85", lw=1)
    ax.set_aspect("equal")
    ax.set_xlim(-55, 60)
    ax.set_ylim(-40, 75)
    ax.set_xlabel("x [cm], avanti →")
    ax.set_ylabel("y [cm]")
    ax.set_title("Culla B: quadrilatero O-H-Q-P in M1, M2, M3")
    ax.legend(fontsize=7, loc="upper right", ncol=3)
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def plot_curves(sim, torques: dict, fits: dict, path: Path):
    a = sim["alfa"]
    ratio = np.gradient(sim["phi"], a)
    fig, axs = plt.subplots(2, 2, figsize=(10, 7.5))
    ax = axs[0, 0]
    ax.plot(a, 100 + sim["phi"] - a, lw=2)
    ax.axhline(128, color="0.6", ls="--")
    ax.set_title("Angolo tronco-cosce")
    ax.set_xlabel("rotazione seduta α [°]")
    ax.set_ylabel("[°]")
    ax.grid(alpha=0.3)
    ax = axs[0, 1]
    ax.plot(a, ratio, lw=2)
    ax.axhspan(2.0, 3.0, color="tab:green", alpha=0.12, label="REC-01: da 2:1 a 3:1")
    ax.set_title("Rapporto di sincronizzazione dφ/dα")
    ax.set_xlabel("α [°]")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)
    ax = axs[1, 0]
    ax.plot(a, sim["mu"], lw=2)
    ax.axhspan(45, 135, color="tab:green", alpha=0.12, label="zona buona 45°–135°")
    ax.set_title("Angolo di trasmissione sul tirante")
    ax.set_xlabel("α [°]")
    ax.set_ylabel("[°]")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)
    ax = axs[1, 1]
    for kg, T in torques.items():
        (line,) = ax.plot(a, T, lw=2, label=f"{kg} kg richiesto")
        T0, k = fits[kg]
        ax.plot(a, T0 + k * a, ls="--", color=line.get_color(), lw=1, label=f"{kg} kg molla lineare")
    ax.set_title("Coppia della molla sulla culla (attorno a O)")
    ax.set_xlabel("α [°]")
    ax.set_ylabel("[N·m]")
    ax.legend(fontsize=7)
    ax.grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def analyse(geo: Geometry, ref: Body) -> tuple[dict, dict, dict, dict]:
    sim = simulate(geo)
    assert sim is not None, "geometria ottimizzata non valida"
    ratio = np.gradient(sim["phi"], sim["alfa"])
    i_mid = len(ALPHAS) // 2
    knee_m2 = cradle_point(geo, ref.knee, ALPHAS[i_mid])[1]
    knee_m3 = cradle_point(geo, ref.knee, ALPHA_MAX)[1]
    rear_under = cradle_point(geo, np.array([SEAT_REAR_X, SEAT_UNDER_Y]), ALPHA_MAX)

    torques, fits = {}, {}
    for kg in (70, 100, 120):
        T = required_torque(geo, sim, Body(ref.stature, kg))
        torques[kg] = T
        fits[kg] = fit_linear(sim["alfa"], T)
    # molla con rigidezza fissa (tarata a 100 kg) e solo precarico regolabile
    k100 = fits[100][1]
    preload_only = {}
    for kg, T in torques.items():
        T0 = np.mean(T - k100 * sim["alfa"])
        err = T - (T0 + k100 * sim["alfa"])
        preload_only[str(kg)] = {"precarico_Nm": round(float(T0), 1),
                                 "errore_max_Nm": round(float(np.max(np.abs(err))), 1)}

    # molla con braccio di leva regolabile: la coppia scala tutta in proporzione
    lever_adjust = {}
    for kg, T in torques.items():
        s = kg / 100.0
        err = T - s * torques[100]
        lever_adjust[str(kg)] = {"braccio_relativo": round(s, 2), "errore_max_Nm": round(float(np.max(np.abs(err))), 1)}

    stab = []
    for st in (160, 178, 200):
        for kg in (70, 120):
            x = com_x_m3(geo, sim, Body(st, kg))
            stab.append({"statura": st, "massa": kg, "baricentro_x_cm": round(x, 1),
                         "margine_cm": round(TIP_RADIUS - abs(x), 1)})

    summary = {
        "geometria_cm": {
            "O_centro_binario": geo.O.round(1).tolist(),
            "S_rulli_sulla_sella": geo.S.round(1).tolist(),
            "P_tirante_sulla_sella": geo.P.round(1).tolist(),
            "Q_tirante_sullo_schienale_M1": geo.Q0.round(1).tolist(),
            "lunghezza_tirante": round(geo.L, 1),
            "leva_schienale_HQ": round(geo.rho, 1),
            "distanza_O_H": round(geo.crank, 1),
            "raggio_binario": round(geo.R_runner, 1),
            "inclinazione_appoggio_rulli_deg": round(geo.support_angle, 1),
        },
        "cinematica": {
            "phi_schienale_M3_deg": round(float(sim["phi"][-1]), 1),
            "tronco_cosce_M2_deg": round(float(100 + sim["phi"][i_mid] - sim["alfa"][i_mid]), 1),
            "tronco_cosce_M3_deg": round(float(100 + sim["phi"][-1] - ALPHA_MAX), 1),
            "rapporto_min": round(float(ratio.min()), 2),
            "rapporto_max": round(float(ratio.max()), 2),
            "rapporto_medio": round(float(sim["phi"][-1] / ALPHA_MAX), 2),
            "trasmissione_min_deg": round(float(sim["mu"].min()), 1),
            "trasmissione_max_deg": round(float(sim["mu"].max()), 1),
            "spostamento_H_M3_cm": (sim["H"][-1] - H0).round(1).tolist(),
            "ginocchio_su_M2_cm": round(float(knee_m2), 1),
            "ginocchio_su_M3_cm": round(float(knee_m3), 1),
            "retro_seduta_sotto_M3_y_cm": round(float(rear_under[1]), 1),
        },
        "molla_coppia_attorno_O_Nm": {
            str(kg): {"M1": round(float(T[0]), 1), "M2": round(float(T[i_mid]), 1), "M3": round(float(T[-1]), 1),
                      "per_kg_M1": round(float(T[0] / kg), 2), "per_kg_M3": round(float(T[-1] / kg), 2),
                      "lineare_T0_Nm": round(float(fits[kg][0]), 1),
                      "lineare_k_Nm_per_grado": round(float(fits[kg][1]), 2),
                      "errore_lineare_max_Nm": round(float(np.max(np.abs(T - (fits[kg][0] + fits[kg][1] * sim["alfa"])))), 1)}
            for kg, T in torques.items()
        },
        "molla_solo_precarico_regolabile": preload_only,
        "molla_braccio_regolabile": lever_adjust,
        "stabilita_M3": {"raggio_ribaltamento_cm": round(float(TIP_RADIUS), 1), "casi": stab},
    }
    return summary, sim, torques, fits


def plot_comparison(results: dict, path: Path):
    fig, axs = plt.subplots(1, 2, figsize=(10, 4))
    for name, (geo, sim, torques) in results.items():
        a = sim["alfa"]
        for kg, ls in ((70, ":"), (120, "-")):
            axs[0].plot(a, torques[kg], ls, lw=2, label=f"{name.replace('_', ' ')}, {kg} kg")
        knee = [cradle_point(geo, Body(178, 100).knee, x)[1] for x in a]
        axs[1].plot(a, knee, lw=2, label=name.replace("_", " "))
    axs[0].axhline(0, color="0.5", lw=1)
    axs[0].set_title("Coppia richiesta alla molla [N·m]")
    axs[0].set_xlabel("rotazione seduta α [°]")
    axs[0].legend(fontsize=7)
    axs[0].grid(alpha=0.3)
    axs[1].axhspan(-2, 2, color="tab:green", alpha=0.12, label="piedi a terra (±2 cm)")
    axs[1].set_title("Sollevamento del ginocchio [cm]")
    axs[1].set_xlabel("α [°]")
    axs[1].legend(fontsize=8)
    axs[1].grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--variant", choices=list(VARIANTS) + ["tutte"], default="tutte")
    args = ap.parse_args()

    ref = Body(178, 100)
    report = {"concetto_iniziale_O_uguale_H": check_original_concept(np.array([-5.0, -28.0]), np.array([-12.0, -15.0]))}
    plotted = {}
    names = list(VARIANTS) if args.variant == "tutte" else [args.variant]
    for name in names:
        geo = optimise(ref, args.seed, name)
        summary, sim, torques, fits = analyse(geo, ref)
        report[name] = summary
        plotted[name] = (geo, sim, torques)
        plot_mechanism(geo, sim, OUT / f"culla_b_{name}_meccanismo.png")
        plot_curves(sim, torques, fits, OUT / f"culla_b_{name}_curve.png")
    if len(plotted) > 1:
        plot_comparison(plotted, OUT / "culla_b_confronto_varianti.png")
    (OUT / "risultati_culla_b.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
