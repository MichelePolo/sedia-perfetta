---
id: RES-002
titolo: Molle per la culla B
versione: 0.2.1
data consultazione: 2026-11-30
stato: molle a gas completate; preventivi da chiedere
requisiti: REC-03, REC-04
analisi: ANL-001, ANL-002
decisioni: ADR-0007, ADR-0008
---

# RES-002 — Molle per la culla B

Le molle a gas sono la scelta (ANL-002, ADR-0008): servono due molle da circa 705 N (ANL-002 1.1), corsa 100 mm, lunghezza 265 mm, una bloccabile rigida in compressione (≥ 2 kN) e una normale. Costo stimato 170–250 €.

## 1. Molle a gas
- Forze standard da 10 a 5000 N ([Bansbach](https://www.globalspec.com/BansbachEasylift/ref/GasSpring_ForceDiagram.pdf)).
- La forza cresce comprimendo: nelle molle convenzionali di solito intorno al 30% ([Stabilus, via Scribd](https://www.scribd.com/document/85830150/GasSpring-157-160-En)); da 13% a 76% secondo taglia e corsa ([catalogo GS](https://cdn.shopify.com/s/files/1/0049/4855/7914/files/GS_Gas_Springs.pdf)).
- Sensibili alla temperatura: circa +3,4% ogni 10 °C ([ACE](https://ien.eu/uploads/tx_etim/Page_8_ACE__43560.pdf)).
- Attrito delle molle a spinta: da 10 a 50 N secondo il diametro, circa 40 N per il tubo da 28 mm ([ACE](https://ien.eu/uploads/tx_etim/Page_8_ACE__43560.pdf)).
- Esistono molle con valvola di sfiato: la forza si può solo abbassare, in piccoli passi, senza smontarle ([McMaster-Carr](https://www.mcmaster.com/product/65145K83/)).
- Prezzi RS: Camloc 200–2500 N, corsa 200 mm, 154,97 € + IVA la coppia ([RS](https://it.rs-online.com/web/p/molle-a-gas/0687023)); RS PRO corsa 60 mm, 91,03 € + IVA l'una ([RS](https://it.rs-online.com/web/p/molle-a-gas/2687066)).

## 2. Molle a gas bloccabili
- Una molla bloccabile fa da molla e da blocco (REC-04) in un solo pezzo, come nelle poltrone relax e nei sedili dei treni.
- Tipi Bansbach: B con blocco elastico; K rigido in estensione e quasi rigido in compressione; KX rigido nei due versi, 0–2600 N, corsa 20–250 mm ([GlobalSpec](https://www.globalspec.com/FeaturedProducts/Detail/BansbachEasylift/Bansbach_Lockable_Gas_Springs/356807/1)).
- Suspa: blocco rigido in compressione fino a 3,6 volte F1 (massimo 6500 N) o 5,8 volte F1, secondo il modello ([Suspa](https://www.suspa.com/us/products/lockable-gas-springs/rigid-locking)). Per 705 N fanno circa 2540 N, sopra i 1928 N richiesti (ANL-002 1.1).
- Stabilus Bloc-O-Lift: esempio con blocco a 3000 N in compressione, 551–600 N, corsa 76–100 mm, 351–400 mm di lunghezza ([Monroe](https://catalog.monroeengineering.com/item/gas-springs-industrial/locking-gas-springs/732125-1?plpver=30)); altro esempio con blocco a 2000 N in estensione e 5000 N in compressione ([Monroe](https://catalog.monroeengineering.com/cs/printitem/gas-springs-industrial/locking-gas-springs/732001-1)).
- Camloc GS-B3: blocco in qualunque punto della corsa, corsa 100 mm, lunghezza 265 mm, 150–1000 N, tubo 28 mm, attacco M10 × 1 ([RS](https://uk.rs-online.com/web/p/gas-struts/1946523)). La sorella da 100–600 N costa 122,78 € IVA inclusa ([RS](https://it.rs-online.com/web/p/molle-a-gas/1946520)); la versione da 1000 N è a 107,41 £ ([Essentra](https://essentracomponents.com/en-gb/p/locking-gas-springs)).
- Due molle in parallelo: McMaster-Carr consiglia di usarne una bloccabile e una normale ([McMaster-Carr](https://www.mcmaster.com/product/65145K83/)).
- Gastac 0971RL: 500 N, corsa 75 mm, 15 $ da 50 pezzi ([Gastac](https://www.gastac.com/it/?p=4080)).

## 3. Sblocco a distanza
- Bansbach offre sblocchi a cavo Bowden o idraulici, anche per azionare due molle con un pulsante ([GlobalSpec](https://www.globalspec.com/FeaturedProducts/Detail/BansbachEasylift/207147/Release_Systems)).
- Cavo Bowden Bansbach BE5.1 con pulsante: 29,99 $ da 1000 mm ([Zoro](https://zoro.com/bansbach-easylift-bowden-wire-release-1000mm-plastic-be51-003/i/G1199256)); 40,99 $ da 750 mm con pulsante in alluminio ([Zoro](https://zoro.com/bansbach-easylift-bowden-wire-release-750mm-aluminum-be51-008/i/G2716183)).
- Testa di sblocco per cavo, ricambio generico: 7,99–11,30 € ([eBay](https://www.ebay.de/str/ausmachinegasfedern)).

## 4. Distinta per il prototipo (ANL-002)

| Voce | Candidato | Prezzo indicativo | Da verificare |
| --- | --- | --- | --- |
| Molla bloccabile, 705 N, 100 / 265 mm | Camloc GS-B3 150–1000 N (RS 194-6523) o Bansbach K/KX su misura | 100–125 € | blocco rigido in compressione ≥ 2 kN; come si ordina la forza |
| Molla normale, 705 N, stessa lunghezza | stesso fornitore della bloccabile | 40–75 € | lunghezza uguale entro 2 mm; stessa progressione |
| Sblocco | cavo Bowden con pulsante, 750–1000 mm | 30–45 € | compatibile con la testa della molla |
| Totale | | 170–245 € | |

## 5. Alternative non scelte
- **Molle a compressione in acciaio**: è la soluzione delle sedie sincronizzate commerciali, con pomello che regola il carico ([brevetto US6361110](https://patents.google.com/patent/US6361110)). Il precarico non scala con il peso (ANL-001) e il blocco va fatto a parte. Su misura: Gutekunst produce molle fino a 12 mm di filo e offre il calcolatore gratuito WinFSB ([blog Federnshop](https://www.energiazero.org/cartelle/meccanica/molle/blog.federnshop.com-Informazioni%20molle%20di%20trazione.pdf)).
- **Elementi in gomma a torsione (Rosta)**: coppia proporzionale all'angolo, senza manutenzione; il più piccolo (DR-S 11 × 20) dà 1,6 N·m a ±15° ([HVH](https://hvhindustrial.com/product/13393)). Servirebbero taglie grandi o una leva; non approfondito.

## Da fare
- [x] Dimensionare attacchi e corsa della molla a gas sulla geometria di ANL-001 (ANL-002).
- [x] Prezzi delle molle bloccabili (sezione 2): l'idea di due molle bloccabili è sostituita da una bloccabile e una normale.
- [ ] Chiedere a RS o Camloc il blocco in compressione del GS-B3 e se la forza si ordina su misura.
- [ ] Preventivo Bansbach per una coppia da 705 N, corsa 100 mm, 265 mm: una K o KX e una normale.
- [ ] Coppie delle taglie Rosta grandi: rimandato, non serve per ADR-0008.
