# ADR-0007 — B: regolare la molla spostando il braccio di leva

- Stato: Proposta
- Data: 2026-11-30
- Requisiti: REC-03
- Analisi: ANL-001

## Contesto
La coppia che la molla deve dare attorno a O è proporzionale al peso dell'utente: circa 3,2 N·m per kg in M1 e 5,6 in M3.

## Decisione
La regolazione per 70–120 kg sposta il punto d'attacco della molla (braccio di leva da 0,7 a 1,2 volte quello di 100 kg) invece di cambiarne il precarico.

## Conseguenze
- Errore massimo circa 3 N·m su tutta la corsa, contro 69 N·m con il solo precarico.
- Serve una slitta o un attacco a più posizioni sulla sella o sulla culla.
- Tipo e taglia della molla da scegliere con RES-002.

## Note
- 2026-11-30: ANL-002 conferma la decisione (braccio da 0,79 a 1,15 volte quello di 100 kg) e la precisa in ADR-0008: attacco su un arco centrato sull'altro attacco in M1, così la regolazione non comprime la molla.
