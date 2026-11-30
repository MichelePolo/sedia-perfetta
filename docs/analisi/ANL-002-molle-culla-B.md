---
id: ANL-002
titolo: Molle della culla B
versione: 1.0.0
data: 2026-11-30
stato: completata
codice: modelli/molla_b/molla_b.py
risultati: modelli/molla_b/risultati/risultati_molla_b.json
basata su: ANL-001
decisioni: ADR-0007, ADR-0008
ricerche: RES-002
---

# ANL-002 — Molle della culla B

Due molle a gas da 730 N, con l'attacco sulla sella che scorre su un arco a scatti, reggono da 70 a 120 kg: da 3–7° in poi la seduta è quasi in equilibrio, in M1 tiene ferma la postura di lavoro.

## Domande
1. Quanto lavoro devono assorbire le molle da M1 a M3?
2. Dove attaccarle, con quale forza e corsa, usando molle di catalogo?
3. Come regolarle per 70–120 kg da seduti, in meno di 5 s (REC-03)?
4. Quanta spinta serve per reclinare, quanta forza deve reggere il blocco (REC-04), quanto contano le incertezze sulla molla?

## Metodo
- Geometria e coppia richiesta attorno a O da ANL-001 (variante "ginocchia ferme"), corpo di 178 cm, da 70 a 120 kg.
- Molla a gas: F = F1 · (1 + p · s / S), con F1 forza a molla estesa, s compressione, S corsa, progressione p = 0,30 (sensibilità 0,15–0,50).
- Due molle uguali, una per fianco della sella. Misure di catalogo: corsa 100 mm con lunghezza 265 mm, oppure corsa 150 mm con 365 mm (famiglia Camloc GS-B3, RES-002).
- Attacco C sulla culla; attacco A sulla fiancata della sella, su un arco di cerchio di raggio uguale alla lunghezza della molla in M1 e centrato dove sta C in M1. Così, in M1, spostare A cambia il braccio della molla attorno a O ma non la sua lunghezza.
- Ottimizzazione con evoluzione differenziale (scipy) su C, F1, precompressione e posizione di A per 70, 100 e 120 kg. Obiettivo: coppia delle molle tra 1,00 e 1,12 volte quella richiesta. Vincoli: 5 mm di corsa libera a fine corsa, A sotto i rulli (y ≤ −27 cm), C sopra la sella per tutta la corsa (y ≥ −25 cm).
- Spinta per lasciare M1: lavori virtuali su un punto dello schienale 40 cm sopra l'anca, spinta perpendicolare. Attrito 30–50 N per molla. Blocco: si blocca una sola molla, che regge 1,5 volte il carico statico meno la spinta dell'altra.

## Risultati

**1. Lavoro da M1 a M3**: 87 J a 70 kg, 124 J a 100 kg, 148 J a 120 kg. A 100 kg le molle scelte ne assorbono 131.

**2. Molle e attacchi**

| Grandezza | Valore |
| --- | --- |
| Molle | 2 a gas, una bloccabile e una normale |
| Corsa e lunghezza | 100 mm; 265 mm estesa, 165 mm compressa |
| Forza F1 | 727 N per molla (1453 N in tutto); in M3 da 867 a 934 N per molla |
| Attacco C sulla culla | x = −11,0 cm, y = −16,7 cm (dietro e sotto l'anca) |
| Arco di A | raggio 26,2 cm, centro in C con la sedia in M1; 15,9 cm da 70 a 120 kg |
| Precompressione in M1 | 3 mm |
| Compressione in M3 | da 64 mm (70 kg) a 95 mm (120 kg) |
| Alternativa 150 mm / 365 mm | quasi equivalente (errore 2,60 contro 2,58) |

**3. Scatti di regolazione**

| Scatto | A (x; y) cm | Braccio M1 → M3 | Rapporto in M1 | Rapporto da 5° in poi | Spinta per lasciare M1 |
| --- | --- | --- | --- | --- | --- |
| 70 kg | 13,1; −27,0 | 23,8 → 22,6 cm | 1,54 | 0,99–1,17 | 74–88 N |
| 80 kg | 12,2; −28,8 | 25,7 → 25,2 cm | 1,46 | 0,98–1,12 | 72–88 N |
| 90 kg | 11,0; −30,9 | 27,9 → 28,0 cm | 1,42 | 0,99–1,10 | 73–90 N |
| 100 kg | 9,5; −33,1 | 30,0 → 30,8 cm | 1,38 | 0,99–1,07 | 73–91 N |
| 110 kg | 7,2; −35,5 | 32,2 → 33,5 cm | 1,35 | 0,99–1,06 | 73–93 N |
| 120 kg | 2,9; −38,9 | 34,6 → 35,5 cm | 1,33 | 0,98–1,05 | 76–97 N |

Rapporto = coppia delle molle / coppia richiesta. Spinta: senza attrito → con 50 N di attrito per molla.

- Il braccio va da 0,79 a 1,15 volte quello di 100 kg: conferma ADR-0007, che stimava 0,7–1,2.
- In M1 la forza delle molle su A è perpendicolare all'arco, quindi spostare A costa solo l'attrito. Ogni molla spinge circa 730 N: su A servono rotelle su cuscinetto, non un perno che striscia. Le due fiancate hanno un arco ciascuna e A è un unico asse trasversale mosso da una leva.

**4. Comportamento**
- **M1 stabile**: in M1 le molle danno il 33–54% di coppia in più. La sedia resta ferma mentre si lavora; per iniziare a reclinare serve una spinta di 72–97 N sullo schienale.
- **Poi galleggia**: oltre 3,5° (100 kg) o 7° (70 kg) il rapporto resta tra 0,98 e 1,17. L'attrito (18–31 N·m attorno a O) copre il piccolo difetto vicino a M3 (al massimo 12 N·m): la seduta resta dove la si lascia.
- **Perché non si fa meglio**: la coppia richiesta sale in fretta nei primi gradi (rapporto di sincronizzazione 3,9, ANL-001), quella di una molla a gas sale quasi in linea retta. Con ingombri più larghi il risultato non cambia.
- **Fine corsa M1**: a sedia vuota le molle lo spingono con fino a 507 N·m; serve un tampone in elastomero.
- **Blocco**: la molla bloccabile, da sola, deve reggere 1912 N in compressione senza cedere.
- **Progressione**: con 0,15 il rapporto minimo scende a 0,88–0,91 e la seduta tende ad affondare (uno scatto in più); con 0,50 sale a 1,09–1,10 e la seduta tende a tornare (uno scatto in meno).
- **Temperatura**: circa ±3,4% di forza ogni 10 °C, meno di mezzo scatto.

## Limiti
- Modello piano: le molle stanno ai fianchi della sella. Ingombri e collisioni con rulli e binario vanno verificati in CAD; in vista laterale la molla dello scatto 70 kg passa a 1–2 cm dai rulli.
- Progressione, attrito e forza di blocco sono valori di catalogo o stime: vanno misurati sulle molle comprate, poi si rilancia lo script con `--progressione`.
- Corpo rigido e tronco solidale allo schienale, come in ANL-001: la spinta reale dipende da come ci si appoggia.

## Riproduzione
```
cd modelli/molla_b
python3 molla_b.py                      # circa 1 minuto
python3 molla_b.py --progressione 0.42  # con la progressione misurata
```
