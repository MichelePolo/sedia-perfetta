---
id: RES-002
titolo: Molle per la culla B
versione: 0.1.0
data consultazione: 2026-11-30
stato: bozza — ricerca interrotta il 30/11 alle 19:10, da completare
requisiti: REC-03, REC-04
analisi: ANL-001, ADR-0007
---

# RES-002 — Molle per la culla B

Requisito da ANL-001: coppia attorno a O di circa 3,2 N·m per kg in M1 e 5,6 in M3; per 100 kg, a 20 cm da O, 1600–2800 N. Tre famiglie candidate.

## 1. Molle a gas (le più promettenti)
- Forze standard da 10 a 5000 N ([Bansbach](https://www.globalspec.com/BansbachEasylift/ref/GasSpring_ForceDiagram.pdf)).
- La forza cresce comprimendo: nelle molle convenzionali di solito intorno al 30% ([Stabilus, via Scribd](https://www.scribd.com/document/85830150/GasSpring-157-160-En)); da 13% a 76% secondo taglia e corsa ([catalogo GS](https://cdn.shopify.com/s/files/1/0049/4855/7914/files/GS_Gas_Springs.pdf)).
- Sensibili alla temperatura: circa +3,4% ogni 10 °C ([ACE](https://ien.eu/uploads/tx_etim/Page_8_ACE__43560.pdf)).
- Prezzi RS: Camloc 200–2500 N, corsa 200 mm, 154,97 € + IVA la coppia ([RS](https://it.rs-online.com/web/p/molle-a-gas/0687023)); RS PRO corsa 60 mm, 91,03 € + IVA l'una ([RS](https://it.rs-online.com/web/p/molle-a-gas/2687066)).
- Idea forte: una **molla a gas bloccabile** fa da molla e da blocco (REC-04) in un solo pezzo, come nelle poltrone relax e nelle sedute da treno. Bansbach P-Modell bloccabile da 40 a 2600 N ([DirectIndustry](https://www.directindustry.com/prod/bansbach-easylift/product-6283-414957.html)); Stabilus Bloc-O-Lift, esempio con blocco a 2000 N in estensione e 5000 N in compressione ([Monroe](https://catalog.monroeengineering.com/cs/printitem/gas-springs-industrial/locking-gas-springs/732001-1)); Gastac 0971RL 500 N, corsa 75 mm, 15 $ da 50 pezzi ([Gastac](https://www.gastac.com/it/?p=4080)).

## 2. Molle a compressione in acciaio
- È la soluzione delle sedie sincronizzate commerciali: molle elicoidali con pomello che regola il carico ([brevetto US6361110](https://patents.google.com/patent/US6361110)).
- Su misura: Gutekunst produce molle fino a 12 mm di filo e offre il calcolatore gratuito WinFSB ([blog Federnshop](https://www.energiazero.org/cartelle/meccanica/molle/blog.federnshop.com-Informazioni%20molle%20di%20trazione.pdf)).

## 3. Elementi elastici in gomma a torsione (Rosta)
- Coppia proporzionale all'angolo, senza manutenzione. Il più piccolo (DR-S 11 × 20) dà 1,6 N·m a ±15° ([HVH](https://hvhindustrial.com/product/13393)).
- Da verificare le taglie grandi: la consultazione del catalogo è stata interrotta.

## Da fare
- [ ] Dimensionare attacchi e corsa della molla a gas sulla geometria di ANL-001 (forza nominale, progressione, braccio regolabile).
- [ ] Verificare prezzi e tempi delle molle bloccabili da 1000–1500 N (due molle in parallelo).
- [ ] Coppie delle taglie Rosta grandi.
