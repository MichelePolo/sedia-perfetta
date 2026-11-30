"""
Sedia Perfetta — verifiche strutturali v1.0.0 (ANL-003)

1. Culla B: statica completa lungo la corsa (tiranti, rulli, perno di fine corsa, cerniera H,
   assi delle molle) per 70, 100 e 120 kg con le molle di ANL-002.
2. Altezza della seduta di B e di C con i pezzi standard.
3. Verifiche a formula dei pezzi autocostruiti (seduta, dorsale, staffa IF-2, perni, tiranti,
   assi, pattini, braccioli), con un carico di progetto proprio ispirato a BIFMA X5.11.

Carichi di progetto (da confermare sulla norma, che qui non è citata):
  - utente 120 kg, fattore dinamico 2 sul peso statico;
  - spinta sullo schienale 1000 N a 400 mm sopra la base dello schienale;
  - carico verticale su un bracciolo 1000 N.
Coefficiente di sicurezza richiesto: ≥ 2 sullo snervamento dei metalli, ≥ 3 sulla rottura del legno.

Uso:  python3 verifiche.py      (pochi secondi)
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(ROOT / "modelli" / "culla_b"))
sys.path.insert(0, str(ROOT / "modelli" / "molla_b"))
sys.path.insert(0, str(ROOT / "cad"))
import culla_b as cb  # noqa: E402
import molla_b as mb  # noqa: E402
import parametri as pr  # noqa: E402

VERSION = "1.0.0"
G = 9.81
DYN = 2.0
SF_METAL, SF_WOOD = 2.0, 3.0

# resistenze (MPa)
MAT = {
    "S235": {"fy": 235.0},
    "acciaio 8.8": {"fy": 640.0},
    "C45": {"fy": 340.0},
    "Al 6082-T6": {"fy": 250.0},
    "Al 6060-T6": {"fy": 150.0},
    "betulla 18 mm, flessione": {"fu": 40.0},
    "betulla, rifollamento": {"fu": 20.0},
}


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def unit(v):
    return v / np.linalg.norm(v)


# --------------------------------------------------------------------------- 1. statica di B
def b_statics():
    sim = mb.SIM
    alpha = mb.ALPHA
    res = json.loads((ROOT / "modelli" / "molla_b" / "risultati" / "risultati_molla_b.json").read_text())
    C0 = np.array(res["attacco_C_culla_cm"])
    F1 = float(res["molla"]["F1_totale_N"])
    s0 = res["molla"]["precompressione_M1_mm"] / 10.0
    S = res["molla"]["corsa_mm"] / 10.0
    O = mb.GEO.O
    P = mb.GEO.P
    roll = [O + (pr.B_RUN_R / 10 + pr.B_BEARING["D"] / 20) * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
            for a in pr.B_ROLLERS_ANG]
    u_roll = [unit(O - r) for r in roll]
    E = O + pr.B_STOP["r"] / 10 * np.array([np.cos(np.radians(pr.B_STOP["ang"])), np.sin(np.radians(pr.B_STOP["ang"]))])
    t_E = np.array([-(E - O)[1], (E - O)[0]]) / np.linalg.norm(E - O)   # tangente (verso M3)
    out = {}
    for m in (70, 100, 120):
        body = cb.Body(178, m)
        A = np.array(res["scatti"][str(m)]["A_cm"])
        sp = mb.spring(C0, A, F1, s0, S)
        rows = []
        for i, a in enumerate(alpha):
            H, Q, phi = sim["H"][i], sim["Q"][i], sim["phi"][i]
            com_hat = H + cb.rot(body.r_hat * cb.U_TRUNK0, phi)
            com_th = cb.cradle_point(mb.GEO, np.array([body.r_thigh, 0.0]), a)
            com_ch = cb.cradle_point(mb.GEO, np.array([9.0, cb.SEAT_Y - 3.0]), a)
            W_hat = np.array([0.0, -body.m_hat * G])
            u_qp = unit(P - Q)
            # schienale: momento attorno a H
            T = -cross((com_hat - H) / 100, W_hat) / cross((Q - H) / 100, u_qp)
            F_rod = T * u_qp
            F_H = W_hat + F_rod                      # forza dello schienale sulla culla in H
            C = cb.cradle_point(mb.GEO, C0, a)
            F_s = sp["F"][i] * unit(C - A)
            loads = [(com_th, np.array([0.0, -body.m_thighs * G])),
                     (com_ch, np.array([0.0, -cb.CHAIR_MASS_CRADLE * G])),
                     (H, F_H), (C, F_s)]
            Fnet = sum(f for _, f in loads)
            M = sum(cross((p - O) / 100, f) for p, f in loads)
            # lo squilibrio lo prende il fine corsa in M1, altrimenti l'utente (forza tangenziale in E)
            F_E_t = -M / (np.linalg.norm(E - O) / 100)
            R = -(Fnet + F_E_t * t_E)
            f = np.linalg.solve(np.column_stack(u_roll), R)
            f_E_r = 0.0
            if f.min() < 0:      # un rullo si scaricherebbe: lavora il perno antisollevamento E (radiale)
                k = int(np.argmax(f))
                u_E = unit(E - O)
                sol = np.linalg.solve(np.column_stack([u_roll[k], u_E]), R)
                f = np.zeros(2)
                f[k], f_E_r = sol[0], sol[1]
            rows.append({"alfa": float(a), "tirante_N": float(T), "rulli_N": [float(f[0]), float(f[1])],
                         "fine_corsa_N": float(F_E_t), "E_radiale_N": float(f_E_r), "H_N": float(np.linalg.norm(F_H)),
                         "molle_N": float(sp["F"][i])})
        out[m] = rows
    # sedia vuota in M1, scatto 120 kg
    A = np.array(res["scatti"]["120"]["A_cm"])
    sp = mb.spring(C0, A, F1, s0, S)
    C = cb.cradle_point(mb.GEO, C0, 0.0)
    F_s = sp["F"][0] * unit(C - A)
    com_ch = cb.cradle_point(mb.GEO, np.array([9.0, cb.SEAT_Y - 3.0]), 0.0)
    W_ch = np.array([0.0, -cb.CHAIR_MASS_CRADLE * G])
    M = cross((C - O) / 100, F_s) + cross((com_ch - O) / 100, W_ch)
    empty = {"fine_corsa_N": float(abs(M) / (np.linalg.norm(E - O) / 100)), "coppia_Nm": float(abs(M))}
    return out, empty, roll, E


# --------------------------------------------------------------------------- 2. altezze della seduta
def seat_heights():
    # sommità del cono sopra il pavimento con il pistone tutto basso: pistone corto 240 mm, normale 280 mm (stime)
    cone_min = {"pistone corto": 240.0, "pistone normale": 280.0}
    stroke = 100.0
    b_above_cone = -100.0 - pr.B_CONE_Y            # seduta di B sopra il cono
    c_above_cone = 75 + pr.T_PLY + 12 + pr.T_PLY + 25   # meccanismo, adattatore, guide, piastra, gommapiuma sotto carico
    out = {}
    for k, h in cone_min.items():
        out[k] = {"B_mm": [h + b_above_cone, h + b_above_cone + stroke],
                  "C_mm": [h + c_above_cone, h + c_above_cone + stroke]}
    return out, b_above_cone, c_above_cone


# --------------------------------------------------------------------------- 3. verifiche a formula
def checks(bmax):
    W = 120 * G * DYN                      # 2354 N
    rows = []

    def add(name, part, stress, allow, unit_="MPa", note=""):
        sf = allow / stress if stress > 0 else float("inf")
        need = SF_WOOD if "betulla" in note else SF_METAL
        rows.append({"verifica": name, "pezzo": part, "sollecitazione": round(stress, 1), "ammissibile": round(allow, 2),
                     "unita": unit_, "coeff_sicurezza": round(sf, 1), "esito": "ok" if sf >= need else "NO",
                     "note": note})

    # seduta: sbalzo oltre le guide
    w = W / pr.SEAT_W
    over = pr.SEAT_W / 2 - pr.RAIL_X
    Mo = w * over ** 2 / 2
    Wsec = pr.SEAT_D * pr.T_PLY ** 2 / 6
    add("piastra della seduta, flessione sullo sbalzo", "PZ-SED-01", Mo / Wsec, MAT["betulla 18 mm, flessione"]["fu"],
        note="betulla 18 mm, carico 2 × 120 kg distribuito")
    # dorsale: momento alla staffa IF-2
    Fb, lever = 1000.0, 400.0 + 130.0
    Mb = Fb * lever
    b, h, t = pr.SPINE["sezione"][1], pr.SPINE["sezione"][0], pr.SPINE["sezione"][2]
    Wt = (b * h ** 3 - (b - 2 * t) * (h - 2 * t) ** 3) / (6 * h)
    add("dorsale 50×25×3, flessione alla staffa", "PZ-SCH-03", Mb / Wt, MAT["Al 6082-T6"]["fy"], note="Al 6082-T6; con 6060-T6 il coefficiente scende a 1,6")
    # staffa IF-2: perno indice
    Fi = Mb / pr.IF2_PIVOT_TO_INDEX
    add("perno indice IF-2 Ø10, taglio doppio", "PZ-SCH-05", Fi / (2 * np.pi * 5 ** 2), MAT["acciaio 8.8"]["fy"] * 0.58)
    add("staffa IF-2 6 mm, rifollamento del perno", "PZ-SCH-05", Fi / (2 * pr.T_ALU * 10), MAT["Al 6082-T6"]["fy"])
    add("dorsale, rifollamento delle pareti sul perno", "PZ-SCH-03", Fi / (2 * t * 10), MAT["Al 6082-T6"]["fy"])
    # braccioli: inserti o dadi a graffe
    Fa, la, sp_ = 1000.0, 150.0, 100.0
    add("bracciolo, trazione sul fissaggio M6", "PZ-BRA-03", Fa * la / sp_ / 1000, 3.0, unit_="kN",
        note="dadi a graffe M6 nel multistrato: tenuta stimata 3 kN, da provare")
    # B: tirante M12
    Tmax = DYN * max(max(abs(r["tirante_N"]) for r in rows_) for rows_ in bmax.values()) / 2
    core = 9.85
    I = np.pi * core ** 4 / 64
    L = np.linalg.norm(np.array(pr.B_Q0) - np.array(pr.B_P))
    Pcr = np.pi ** 2 * 210000 * I / L ** 2
    add("tirante M12, trazione", "PZ-B-07", Tmax / 84.3, MAT["acciaio 8.8"]["fy"])
    add("tirante M12, carico di punta", "PZ-B-07", Tmax / 1000, Pcr / 1000, unit_="kN", note="Euler, estremi a snodo")
    # B: rulli
    Rmax = DYN * max(max(max(r["rulli_N"]) for r in rows_) for rows_ in bmax.values())
    add("rullo a perno KR 47, carico statico", "PZ-B-08", Rmax / 1000, pr.B_BEARING["C0_N"] / 1000, unit_="kN",
        note="C0 minimo richiesto, da verificare sul catalogo")
    add("pattino, pressione sul nastro d'acciaio 25×2", "PZ-B-01", Rmax / (pr.B_BEARING["B"] * 3.0), MAT["S235"]["fy"],
        note="contatto stimato 24 × 3 mm")
    # B: asse C tra due staffe per lato (trave appoggiata, molla in mezzo) e asse A a sbalzo dalla sella
    Fs = DYN * max(max(r["molle_N"] for r in rows_) for rows_ in bmax.values()) / 2
    span = pr.B_Z["staffe_C"][1] - pr.B_Z["staffe_C"][0]
    d = pr.B_C_ROD_D
    add(f"asse C Ø{d:.0f}, flessione", "PZ-B-06", Fs * span / 4 / (np.pi * d ** 3 / 32), MAT["C45"]["fy"], note="C45")
    arm_a = pr.B_Z["sella"] - pr.B_Z["molle"]          # trave appoggiata sulle due piastre, molle a ±115
    d = pr.B_A_SHAFT["d"]
    add(f"asse A Ø{d:.0f}, flessione", "PZ-B-05", Fs * arm_a / (np.pi * d ** 3 / 32), MAT["C45"]["fy"], note="C45")
    # braccio di P: tubo quadro 40×40×4 a sbalzo dalla sella fino al tirante
    lp = pr.B_Z["tiranti"] - pr.B_Z["sella"]
    Wq = (40 ** 4 - 32 ** 4) / (6 * 40)
    add("braccio di P, tubo 40×40×4 a sbalzo", "PZ-B-12", Tmax * lp / Wq, MAT["S235"]["fy"])
    # B: perno di fine corsa sulla culla vuota
    Erad = max(max(abs(r["E_radiale_N"]) for r in rows_) for rows_ in bmax.values())
    Fe = max(r_empty["fine_corsa_N"] / 2, DYN * Erad / 2)
    add("fiancata, rifollamento sul fine corsa", "PZ-B-01", Fe / (2 * pr.T_PLY * pr.B_STOP["sleeve_d"]),
        MAT["betulla, rifollamento"]["fu"], note="betulla, manicotto Ø32")
    d = pr.B_STOP["pin_d"]
    add(f"perno E Ø{d:.0f} (fine corsa e antisollevamento), flessione", "PZ-B-04", Fe * 30 / (np.pi * d ** 3 / 32), MAT["C45"]["fy"], note="sbalzo 30 mm")
    # B: cerniera H
    Hmax = DYN * max(max(r["H_N"] for r in rows_) for rows_ in bmax.values()) / 2
    add("cerniera H, boccola 12×16 nel multistrato", "PZ-B-02", Hmax / (2 * pr.T_PLY * 16), MAT["betulla, rifollamento"]["fu"],
        note="betulla, boccola in bronzo flangiata")
    return rows


def plot(bmax):
    fig, axs = plt.subplots(1, 3, figsize=(13, 3.8))
    for m, col in ((70, "tab:blue"), (100, "tab:orange"), (120, "tab:green")):
        a = [r["alfa"] for r in bmax[m]]
        axs[0].plot(a, [r["tirante_N"] / 2 for r in bmax[m]], color=col, label=f"{m} kg")
        axs[1].plot(a, [r["rulli_N"][0] for r in bmax[m]], color=col, label=f"{m} kg, rullo posteriore")
        axs[1].plot(a, [r["rulli_N"][1] for r in bmax[m]], color=col, ls="--", label=f"{m} kg, rullo anteriore")
        axs[2].plot(a, [r["fine_corsa_N"] for r in bmax[m]], color=col, label=f"{m} kg")
    axs[0].set_title("Forza in ogni tirante (statica)")
    axs[1].set_title("Rulli inferiori, per lato (statica)")
    axs[2].set_title("Forza tangenziale in E (fine corsa / utente)")
    for ax in axs:
        ax.set_xlabel("rotazione della seduta α [°]")
        ax.set_ylabel("[N]")
        ax.grid(alpha=0.3)
        ax.legend(fontsize=7)
    fig.tight_layout()
    (HERE / "figure").mkdir(exist_ok=True)
    fig.savefig(HERE / "figure" / "verifiche_culla_b.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    bmax, r_empty, roll, E = b_statics()
    # i rulli sono due per lato: le forze del modello piano si dividono per 2
    for rows_ in bmax.values():
        for r in rows_:
            r["rulli_N"] = [v / 2 for v in r["rulli_N"]]
    heights, b_above, c_above = seat_heights()
    rows = checks(bmax)
    plot(bmax)
    summary = {
        "versione": VERSION,
        "carichi": {"utente_kg": 120, "fattore_dinamico": DYN, "spinta_schienale_N": 1000, "bracciolo_N": 1000},
        "culla_B": {str(m): {
            "tirante_per_lato_N": [round(min(r["tirante_N"] for r in v) / 2), round(max(r["tirante_N"] for r in v) / 2)],
            "rulli_per_lato_N": [round(min(min(r["rulli_N"]) for r in v)), round(max(max(r["rulli_N"]) for r in v))],
            "fine_corsa_max_N": round(max(abs(r["fine_corsa_N"]) for r in v)),
            "E_radiale_max_N": round(max(abs(r["E_radiale_N"]) for r in v)),
            "H_per_lato_max_N": round(max(r["H_N"] for r in v) / 2),
        } for m, v in bmax.items()},
        "culla_B_vuota_M1": {k: round(v) for k, v in r_empty.items()},
        "rulli_mm": [np.round(10 * r, 1).tolist() for r in roll],
        "perno_fine_corsa_mm": np.round(10 * E, 1).tolist(),
        "altezza_seduta": {k: {kk: [round(x) for x in vv] for kk, vv in v.items()} for k, v in heights.items()},
        "seduta_sopra_cono_mm": {"B": round(b_above), "C": round(c_above)},
        "verifiche": rows,
    }
    (HERE / "risultati").mkdir(exist_ok=True)
    (HERE / "risultati" / "risultati_verifiche.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({k: v for k, v in summary.items() if k != "verifiche"}, indent=1, ensure_ascii=False))
    for r in rows:
        print(f"{r['esito']:3} SF {r['coeff_sicurezza']:5}  {r['verifica']}  ({r['sollecitazione']} / {r['ammissibile']} {r['unita']})")
