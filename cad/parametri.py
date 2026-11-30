"""
Sedia Perfetta — parametri costruttivi v1.0.0 (DES-002)
Unica fonte delle quote usate dai disegni (cad/genera.py) e dalle verifiche (ANL-003).

Unità: mm. Per B le coordinate sono quelle del modello di ANL-001 (origine nell'anca H con la
sedia in M1, x in avanti, y in alto) moltiplicate per 10; la seduta è a y = −100.
Le quote libere dei moduli seguono la serie aurea di a = 440 mm (ADR-0005).
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PHI = (1 + 5 ** 0.5) / 2
A = 440.0                                   # modulo aureo

# ---------------------------------------------------------------- materiali
T_PLY = 18.0             # multistrato di betulla
T_STEEL = 5.0            # lamiera S235 tagliata al laser (sella di B)
T_ALU = 6.0              # piatto di alluminio 6082 (staffa IF-2)

# ---------------------------------------------------------------- seduta (comune)
SEAT_W, SEAT_D = 500.0, 460.0              # SED-03 ≥ 500; profondità 460 con 100 mm di corsa (SED-02)
SEAT_R_FRONT, SEAT_R_REAR = 60.0, 40.0
RAIL_X = 110.0                             # guide di scorrimento a ±110 mm dall'asse
RAIL_L = 300.0
SLIDE_STEPS = 6                            # posizioni di profondità, passo 20 mm
SLIDE_PITCH = 20.0
FOAM_T = 40.0                              # gommapiuma HR, 25 + 15 mm
WATERFALL_SEGMENTS = 5                     # bordo a cascata in TPU, 5 × 100 mm

# ---------------------------------------------------------------- schienale (comune)
BACK_H = A * PHI                           # 712 mm (SCH-01)
BACK_W = 480.0                             # SCH-04: 440–500
BACK_BOTTOM_ABOVE_SEAT = 100.0             # SCH-01: da 10 cm
RAIL_DEPTH = 45.0                          # profondità dei montanti
# profilo del bordo anteriore dei montanti: (u lungo l'altezza, avanzamento) in mm
RAIL_PROFILE = [(0, 0), (100, 20), (200, 14), (350, 0), (500, -6), (712, -2)]
CROSSBARS_U = (30.0, 360.0, 690.0)          # traverse: bassa, media (dorsale), alta (poggiatesta)
CROSSBAR_H = 60.0
SPINE = {"sezione": (50.0, 25.0, 3.0), "u_min": -130.0, "u_max": 380.0}   # tubo 50×25×3
LUMBAR_U = (70.0, 160.0)                   # LOM-01: 17–26 cm sopra la seduta
LUMBAR_PAD = (300.0, A / PHI ** 3)         # 300 × 104 mm
HEAD_PAD = (280.0, A / PHI ** 2)           # 280 × 168 mm
HEAD_STEM = (20.0, 20.0, 2.0, 400.0)       # tubo quadro, corsa 220 mm (TES-02: 70–92 cm)
IF2_PIVOT_TO_INDEX = 100.0                 # raggio dei fori d'angolo della staffa IF-2
IF2_ANGLES = (0, 5, 10, 15, 20)            # gradi aggiunti allo schienale (M3 con C)

# ---------------------------------------------------------------- braccioli e pouf (comuni)
ARM_BAR = (40.0, 6.0, 260.0)               # piatto di adattamento
ARM_WIDTH_STEPS = 7                        # distanza interna 42–54 cm, passo 20 mm per lato
POUF = (440.0, 440.0, 380.0)               # pouf: larghezza, profondità, altezza

# ---------------------------------------------------------------- C
C_MECH_HOLES = (150.0, 200.0)              # interasse fori del meccanismo (148–150 × 200, da verificare)
C_ADAPTER = (320.0, 300.0)

# ---------------------------------------------------------------- B (coordinate del modello × 10)
_b = json.loads((ROOT / "modelli" / "culla_b" / "risultati" / "risultati_culla_b.json").read_text())["ginocchia_ferme"]["geometria_cm"]
_m = json.loads((ROOT / "modelli" / "molla_b" / "risultati" / "risultati_molla_b.json").read_text())
B_O = tuple(10 * v for v in _b["O_centro_binario"])
B_P = tuple(10 * v for v in _b["P_tirante_sulla_sella"])
B_Q0 = tuple(10 * v for v in _b["Q_tirante_sullo_schienale_M1"])
B_H = (0.0, 0.0)
B_C = tuple(10 * v for v in _m["attacco_C_culla_cm"])
B_ARC_R = 10 * _m["arco_di_regolazione"]["raggio_cm"]
B_DETENTS = {int(k): v["theta_deg"] for k, v in _m["scatti"].items()}
B_RUN_R = 254.0                            # bordo esterno del pattino, su cui rotolano i rulli
B_RUN_BAND = 40.0                          # altezza radiale del pattino
B_RUN_ANG = (216.0, 266.0)                 # estensione del pattino (gradi attorno a O, sedia in M1); sopra 208° salirebbe sotto la seduta
B_BEARING = {"sigla": "KR 47 PP (rullo a perno)", "d": 20.0, "D": 47.0, "B": 24.0, "C0_N": 12000.0}   # C0 minimo richiesto: verificare sul catalogo
B_ROLLERS_ANG = (235.0, 262.0)             # rulli inferiori fissi sulla sella (ANL-003)
B_STOP = {"ang": 255.0, "r": 200.0, "pin_d": 20.0, "sleeve_d": 32.0}   # perno di fine corsa e antisollevamento
B_ALPHA_MAX = 15.0
B_SEAT_UNDER_Y = -173.0                    # sotto l'adattatore IF-1: seduta 100 + gommapiuma 25 + piastra 18 + guide 12 + adattatore 18
B_SEAT_X = (-130.0, 310.0)
B_CONE_Y = -280.0                          # sommità del cono del pistone (la sella lo abbraccia)
B_LIFT_X = 60.0
B_Z = {"molle": 115.0, "staffe_C": (95.0, 135.0), "adattatore": 140.0, "fiancate": (165.0, 201.0), "sella": 212.0,
       "orecchie": (255.0, 291.0), "forcella": 294.0, "tiranti": 305.0}
B_EAR_ARM = (-40.0, 80.0, 40.0)            # braccio delle orecchie sotto la seduta: x da, x a, altezza (mm)
B_A_SHAFT = {"d": 25.0, "cuscinetto": "6005-2RS", "D": 47.0}   # asse del carrello di A
B_C_ROD_D = 20.0                           # asse C tra due staffe per lato
B_SLOT_GUIDE_DR = -45.0                    # seconda asola del carrello di A, concentrica, 45 mm più interna
B_INDEX_DR = 40.0                          # fori indice del carrello, 40 mm più esterni dell'asola di A

SADDLE_STEEL_MASS_KG_M2 = 7850 * T_STEEL / 1000
