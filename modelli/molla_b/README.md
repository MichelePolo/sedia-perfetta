# Molle della culla B

Codice di ANL-002. Versione dello script: 1.1.0 (2026-11-30): ingombri reali della seduta e del pattino (DES-002). Usa la geometria e la coppia richiesta di ANL-001 (`../culla_b`).

## Requisiti
Python 3.10+, numpy, scipy, matplotlib. Sul computer manca scipy: `pip install --user scipy` oppure eseguire altrove e copiare i risultati.

## Uso
```
python3 molla_b.py                       # seme 1, progressione 0,30 (circa 1 minuto)
python3 molla_b.py --progressione 0.42   # con la progressione misurata sulle molle comprate
python3 molla_b.py --seed 3              # altro seme dell'ottimizzatore
```
La progressione si misura così: forza a molla estesa F1 e a molla compressa F2, progressione = F2 / F1 − 1.

## Output
Lo script scrive direttamente in `risultati/` e `figure/`.

| File | Contenuto |
| --- | --- |
| `risultati/risultati_molla_b.json` | molle, attacchi, arco di regolazione, scatti 70–120 kg, spinta, attrito, blocco, sensibilità |
| `figure/molla_b_coppia.png` | coppia richiesta e data dalle molle; rapporto per ogni scatto |
| `figure/molla_b_attacchi.png` | attacchi, arco di regolazione, molle in M1 e M3 |

## Parametri da cambiare
In testa allo script: misure di catalogo (`CATALOGO`), numero di molle e forza massima (`N_MOLLE`, `F1_MAX_PER_MOLLA`), progressione, attrito, banda desiderata (`BANDA`), ingombri di A e C (`A_BOUNDS`, `C_BOUNDS`, `C_Y_MIN`), punto di spinta sullo schienale (`DIST_SPINTA`).
