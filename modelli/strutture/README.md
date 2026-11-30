# Verifiche strutturali

Codice di ANL-003. Versione dello script: 1.0.0 (2026-11-30). Legge le quote da `cad/parametri.py` e i risultati di `culla_b` e `molla_b`.

## Uso
```
python3 verifiche.py
```

## Output
| File | Contenuto |
| --- | --- |
| `risultati/risultati_verifiche.json` | forze in B lungo la corsa, altezze della seduta, tabella delle verifiche con coefficienti di sicurezza |
| `figure/verifiche_culla_b.png` | forza nei tiranti, nei rulli e nel perno E lungo la corsa |

## Parametri da cambiare
In testa allo script: fattore dinamico (`DYN`), coefficienti richiesti (`SF_METAL`, `SF_WOOD`), resistenze dei materiali (`MAT`).
