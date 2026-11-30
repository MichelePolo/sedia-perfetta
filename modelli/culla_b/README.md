# Modello cinematico e statico della culla B

Codice di ANL-001. Versione dello script: 1.0.0 (2026-11-30).

## Requisiti
Python 3.10+, numpy, scipy, matplotlib.

## Uso
```
python3 culla_b.py                              # entrambe le varianti, seme 1 (circa 5 minuti)
python3 culla_b.py --variant ginocchia_ferme    # solo la variante scelta (circa 2–3 minuti)
python3 culla_b.py --seed 3                     # altro seme dell'ottimizzatore
```

## Output
Lo script scrive nella propria cartella; dopo ogni esecuzione spostare i file in `risultati/` e `figure/`.

| File | Contenuto |
| --- | --- |
| `risultati_culla_b.json` | geometria, cinematica, coppie della molla, regolazioni, stabilità |
| `culla_b_<variante>_meccanismo.png` | quadrilatero O-H-Q-P in M1, M2, M3 |
| `culla_b_<variante>_curve.png` | tronco-cosce, rapporto, trasmissione, coppia della molla |
| `culla_b_confronto_varianti.png` | coppia e sollevamento del ginocchio delle due varianti |

## Parametri da cambiare
In testa allo script: quote della seduta (`SEAT_*`), quota dei rulli (`SADDLE_TOP_Y`), angoli di M1 e M3 (`TRUNK0`, `ALPHA_MAX`, `TARGET_PHI`), base (`CASTER_RADIUS`), masse della sedia (`CHAIR_MASS_*`), limiti per variante (`VARIANTS`) e campi di ricerca (`BOUNDS`).
