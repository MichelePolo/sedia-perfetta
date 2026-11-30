---
id: ANL-002
titolo: Molle della culla B
versione: 1.1.0
data: 2026-11-30
stato: completata
codice: modelli/molla_b/molla_b.py (1.1.0)
risultati: modelli/molla_b/risultati/risultati_molla_b.json
basata su: ANL-001
decisioni: ADR-0007, ADR-0008
ricerche: RES-002
---

# ANL-002 — Molle della culla B

Due molle a gas da 705 N con l'attacco sulla sella che scorre su un arco a scatti reggono bene da 88 a 120 kg: dopo i primi gradi la seduta è quasi in equilibrio, in M1 tiene ferma la postura di lavoro. Per 70–88 kg servono molle più deboli.

**Versione 1.1** — gli ingombri reali di DES-002 hanno abbassato il fondo dell'adattatore da −14 a −17,3 cm e vietato ad A di entrare nel cerchio che il pattino spazza ruotando. Con la v1.0 (C a −16,7 cm, molle da 727 N) l'arco copriva 70–120 kg; con gli ingombri veri no.

## Domande
1. Quanto lavoro devono assorbire le molle da M1 a M3?
2. Dove attaccarle, con quale forza e corsa, usando molle di catalogo?
3. Come regolarle per 70–120 kg da seduti, in meno di 5 s (REC-03)?
4. Quanta spinta serve per reclinare, quanta forza deve reggere il blocco (REC-04), quanto contano le incertezze sulla molla?

## Metodo
- Geometria e coppia richiesta attorno a O da ANL-001 (variante "ginocchia ferme"), corpo di 178 cm, da 70 a 120 kg.
- Molla a gas: F = F1 · (1 + p · s / S), progressione p = 0,30 (sensibilità 0,15–0,50).
- Due molle uguali, una bloccabile e una normale. Misure di catalogo: corsa 100 / 265 mm oppure 150 / 365 mm (RES-002).
- Attacco C sulla culla; attacco A sulla piastra della sella, su un arco di raggio uguale alla lunghezza della molla in M1 e centrato dove sta C in M1: in M1 spostare A cambia il braccio della molla ma non la sua lunghezza.
- Vincoli 1.1: C sotto le guide della seduta (y ≤ −17,9 cm) e, dove c'è l'adattatore, sotto −20,5 cm; C sopra la piastra centrale della sella (−26,5 cm) per tutta la corsa; A ad almeno 28,8 cm da O.
- Ottimizzazione con evoluzione differenziale; obiettivo: coppia delle molle tra 1,00 e 1,12 volte quella richiesta.

## Risultati

**1. Lavoro da M1 a M3**: 87 J a 70 kg, 124 J a 100 kg, 148 J a 120 kg.

**2. Molle e attacchi**

| Grandezza | v1.1 | v1.0 |
| --- | --- | --- |
| Molle | 2, corsa 100 mm, 265 mm, una bloccabile | uguale |
| Forza F1 per molla | 705 N | 727 N |
| Attacco C sulla culla | (−10,8; −17,9) cm | (−11,0; −16,7) cm |
| Arco di A | raggio 26,2 cm, 10,0 cm da 70 a 120 kg | 26,2 cm, 15,9 cm |
| Compressione in M3 | 78–95 mm | 64–95 mm |
| Blocco, molla bloccabile da sola | 1928 N in compressione | 1912 N |
| Fine corsa M1 a sedia vuota | 491 N·m | 507 N·m |
| Attrito attorno a O | 19–31 N·m | 18–31 N·m |

**3. Scatti**

| Scatto | Rapporto in M1 | Rapporto da 5° in poi | Spinta per lasciare M1 |
| --- | --- | --- | --- |
| 70 kg | 1,78 | 1,26–1,39 | 108–125 N |
| 80 kg | 1,57 | 1,10–1,22 | 89–106 N |
| 90 kg | 1,41 | 0,99–1,09 | 71–88 N |
| 100 kg | 1,37 | 0,99–1,07 | 71–90 N |
| 110 kg | 1,34 | 1,00–1,05 | 72–92 N |
| 120 kg | 1,29 | 0,96–1,01 | 66–87 N |

Rapporto = coppia delle molle / coppia richiesta. Spinta sullo schienale, 40 cm sopra l'anca, senza attrito → con 50 N di attrito per molla. Gli scatti 70 e 80 kg coincidono: A è già al limite del pattino.

**4. Comportamento**
- **M1 stabile**: in M1 le molle danno il 29–78% di coppia in più; per reclinare serve una spinta di 66–125 N.
- **Poi galleggia** per 88–120 kg: il rapporto resta tra 0,96 e 1,09, e l'attrito copre il piccolo difetto vicino a M3.
- **Sotto 88 kg** la sedia spinge troppo: per 70–88 kg serve una coppia di molle da circa 600 N, oppure molle con valvola di sfiato (RES-002).
- **Progressione**: con 0,15 il rapporto minimo a 100–120 kg scende a 0,85–0,89 (uno scatto in più); con 0,50 sale a 1,06–1,10 (uno in meno).
- **Temperatura**: circa ±3,4% ogni 10 °C.

## Limiti
- Modello piano; disposizione in larghezza e ingombri in DES-002 (B rev. A).
- Progressione, attrito e forza di blocco sono valori di catalogo o stime: si misurano sulle molle comprate e si rilancia lo script con `--progressione`.
- Corpo rigido e tronco solidale allo schienale, come in ANL-001.

## Riproduzione
```
cd modelli/molla_b
python3 molla_b.py                      # circa 1 minuto
python3 molla_b.py --progressione 0.42  # con la progressione misurata
```
