---
id: ACQ-001
titolo: Piano di acquisto
versione: 1.0.0
data prezzi: 2026-11-30
stato: da confermare con i preventivi segnati "stima"
distinta: distinta/distinta.csv (righe A-nn, una per voce, con quantità, prezzo, stato del prezzo e fonte)
decisioni: ADR-0002, ADR-0009
---

# ACQ-001 — Piano di acquisto

La prima sedia (moduli comuni + C) costa circa 490 € con il percorso economico e circa 800 € comprando tutto nuovo; B aggiunge circa 570 €, più 215 € facoltativi per una seconda base e il modello 1:1.

## Totali

| Traccia | Totale | Note |
| --- | --- | --- |
| Moduli comuni | 612 € | pannello intero di betulla, fresatura CNC, pouf incluso |
| C | 186 € | meccanismo, base, pistone, ruote |
| B | 568 € | molle, laser, rulli, assi, tiranti, piastra con cono |
| B, facoltativi | 215 € | seconda base con pistone e ruote (126 €), multistrato per il modello 1:1 (89 €) |

**Percorso economico per C, circa 490 €** (ADR-0009): sedia donatrice sincronizzata usata al posto di meccanismo, base, pistone e braccioli (circa 60 €), mezzo pannello di betulla (85 €), sagome 1:1 e taglio in falegnameria invece della CNC, pouf e feltro dopo.

Lo stato del prezzo sta nella distinta: "verificato" ha una pagina di riferimento; "stima" va confermato con un preventivo prima dell'ordine. Tutti i prezzi sono del 30/11/2026.

## Prezzi verificati

| Voce | Prezzo | Fonte |
| --- | --- | --- |
| Rete 3D elastica 8 mm | 35,90 €/m | [Extremtextil](https://www.extremtextil.de/en/fabrics/spacer-fabrics/3d-mesh) |
| Rete 3D 6 mm | 46,90 €/m | [Extremtextil](https://www.extremtextil.de/en/fabrics/spacer-fabrics/3d-mesh) |
| Braccioli regolabili, coppia | 37,99 € + IVA | [Bruneau](https://www.bruneau.it/en/eshop/made_in_italy/accessori-per-sedie/196106506o-jmbpr) |
| Base a 5 razze in metallo, 200 kg | 42,99 € | [Trovaprezzi](https://www.trovaprezzi.it/prezzo_arredamento-ufficio_ricambio_base_sedia_ufficio.aspx) |
| Pistone classe 4 | da 16,40 € | RES-001 |
| Ruote morbide frenate a vuoto, 5 | 5 × 12,50 CHF | [Galaxus](https://www.galaxus.ch/it/s4/product/doerner-helmer-sedia-girevole-parquetdouble-castor-ruote-rotelle-13046309) |
| Piastra inclinabile con leva (per il cono di B) | 19,90 € | [eBay](https://www.ebay.de/itm/204634654001) |
| Molla bloccabile Camloc GS-B3, sblocco | RES-002 | RES-002 |
| Multistrato di pioppo 18 mm per il modello 1:1 | 88,68 € | [ManoMano](https://www.manomano.it/cat/piano+tavolo+legno+rovere) |

## Da chiedere prima di ordinare
1. **Verona FabLab** (Grezzana, fresatura CNC e stampa 3D, [scheda](https://fablabs.io/labs/veronafablab)): costo orario della fresa, se fornisce la betulla, tempi. Mandare i DXF di `cad/dxf` in betulla e la tavola `cad/tavole/nesting_multistrato.png`.
2. **Meccanismo di C**: verificare sulla scheda o dal vivo portata ≥ 120 kg, interasse 148–150 × 200 mm, ferro dello schienale incluso, blocco multiplo. Un esempio di ricambio generico con fori 148 × 200 è lo YM8340 ([scheda](https://www.bestbuy.ca/en-ca/product/syncro-mechanism-replacement-chair-part-component-for-office-chairs-and-stools/14869680)).
3. **Laser per B**: preventivo per 9 pezzi in S235 da 5 mm, 0,15 m² (DXF PZ-B-03/04/05/06), solo dopo il modello 1:1.
4. **Rulli KR 47 PP**: C0 dal catalogo, richiesto ≥ 12 kN.
5. **Molle di B**: forza 705 N; per chi pesa 70–88 kg una seconda coppia da circa 600 N (ANL-002 1.1).

## Ordine degli acquisti
1. Materiali di C e dei moduli comuni, sedia donatrice o meccanismo: il meccanismo fissa l'adattatore IF-1, quindi si misura prima di fresare.
2. Filamenti, rete, gommapiuma, minuteria.
3. Dopo due settimane d'uso di C: pioppo per il modello 1:1 di B.
4. Dopo il modello 1:1: laser, rulli, molle, assi di B.
