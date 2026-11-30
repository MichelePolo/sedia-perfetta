# Disegni costruttivi

Codice di DES-002. Versione: 1.0.0 (2026-11-30).

`parametri.py` è l'unica fonte delle quote: disegni (`genera.py`) e verifiche (`modelli/strutture/verifiche.py`) le leggono da qui. Le quote di B arrivano da ANL-001 e ANL-002 attraverso i loro file di risultati.

## Requisiti
Python 3.10+, numpy, scipy, matplotlib, shapely, ezdxf, trimesh, mapbox_earcut.

## Uso
```
python3 genera.py
```

## Output
| Cartella o file | Contenuto |
| --- | --- |
| `dxf/` | un DXF per pezzo, in mm. Layer TAGLIO (contorni e asole), FORI (passanti), FORI_CIECHI (prefori e inserti, profondità nel testo), TESTO (codice, materiale, quantità) |
| `stl/` | pezzi da stampare in 3D |
| `tavole/` | anteprime: pezzi comuni, C, B, vista laterale di B, nesting del multistrato su un pannello 1250 × 2500 |
| `ingombri.json` | elenco dei pezzi con ingombri e aree, pezzi stampati con volumi, nesting, verifica d'ingombro di B |

## Stato
- Pezzi comuni e C: pronti da tagliare dopo aver misurato il meccanismo comprato (interasse in `C_MECH_HOLES`).
- B: rev. A. `ingombri.json` segnala i bracci delle orecchie contro le piastre della sella: da chiudere sul modello 1:1 (DES-002 §5).
