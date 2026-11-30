---
id: ANL-003
titolo: Verifiche strutturali dei pezzi autocostruiti
versione: 1.0.0
data: 2026-11-30
stato: completata per C; per B vale per la rev. A
codice: modelli/strutture/verifiche.py
risultati: modelli/strutture/risultati/risultati_verifiche.json
basata su: ANL-001, ANL-002 1.1, DES-002
---

# ANL-003 — Verifiche strutturali

Tutti i 16 pezzi verificati passano con il coefficiente richiesto; i più tirati sono il fissaggio dei braccioli (2,0), i rulli di B (2,2) e la dorsale (2,4, solo se in 6082-T6).

## Carichi di progetto
Propri, ispirati a BIFMA X5.11 ma non presi dalla norma, che qui non è citata: utente 120 kg con fattore dinamico 2; spinta di 1000 N sullo schienale, 400 mm sopra la sua base; 1000 N in verticale su un bracciolo. Coefficienti richiesti: 2 sullo snervamento dei metalli, 3 sulla rottura del legno. Le prove sul banco (COL-001) li confermano o li smentiscono.

## Metodo
- Pezzi comuni e di C: formule di trave e di rifollamento.
- B: statica piana completa lungo la corsa, per 70, 100 e 120 kg con le molle di ANL-002 1.1. Lo schienale si equilibra attorno a H con il tirante. La culla riceve pesi, spinta dello schienale in H e molle. Le reazioni dei rulli sono radiali verso O; quello che resta lo prende il perno E, tangenziale come fine corsa e radiale come antisollevamento.

## Risultati

| Verifica | Pezzo | Coefficiente |
| --- | --- | --- |
| Piastra della seduta, sbalzo oltre le guide | PZ-SED-01 | 21,5 |
| Dorsale 50 × 25 × 3 in 6082-T6, alla staffa IF-2 | PZ-SCH-03 | 2,4 |
| Perno indice IF-2 Ø10, taglio doppio | PZ-SCH-05 | 11,0 |
| Staffa IF-2, rifollamento | PZ-SCH-05 | 5,7 |
| Dorsale, rifollamento delle pareti | PZ-SCH-03 | 2,8 |
| Bracciolo, trazione sui dadi a graffe M6 | PZ-BRA-03 | 2,0 |
| Tirante M12, trazione | PZ-B-07 | 23,4 |
| Tirante M12, carico di punta | PZ-B-07 | 5,6 |
| Rullo a perno KR 47, statico | PZ-B-08 | 2,2 |
| Nastro d'acciaio sul pattino | PZ-B-01 | 3,1 |
| Asse C Ø20 | PZ-B-06 | 14,7 |
| Asse A Ø25 | PZ-B-05 | 3,0 |
| Braccio di P, tubo 40 × 40 × 4 | PZ-B-12 | 6,9 |
| Fiancata, rifollamento sul fine corsa | PZ-B-01 | 8,3 |
| Perno E Ø20 | PZ-B-04 | 3,2 |
| Cerniera H, boccola nel multistrato | PZ-B-02 | 3,8 |

**Forze in B (statiche, per lato)**: tirante da 221 a 1152 N; rullo più carico fino a 2770 N, con l'altro scarico in parte della corsa; perno E fino a 2770 N radiali in totale; cerniera H fino a 1519 N. A sedia vuota in M1 le molle spingono la culla sul fine corsa con 2,4 kN.

**Altezza della seduta** (pistone tutto basso → tutto alto, stime del cono a 240 mm con pistone corto e 280 mm con pistone normale):

| | Pistone corto | Pistone normale |
| --- | --- | --- |
| C | 39–49 cm | 43–53 cm |
| B | 42–52 cm | 46–56 cm |

## Come si è arrivati alla rev. A di B
- Con i rulli 6001 a 20° di distanza un rullo andava in trazione e l'altro superava di due volte il carico statico: rulli più distanti (235° e 262°, il massimo che il pattino consente sotto la seduta) e rulli a perno KR 47.
- Con la sella dentro le fiancate le molle e i rulli si incrociavano: sella spostata fuori dalle fiancate, molle dentro, staffe dell'asse C dietro l'adattatore.
- L'asse A a sbalzo Ø12 non reggeva: Ø25 appoggiato sulle due piastre.

## Limiti
- Valori di catalogo da confermare: C0 del rullo KR 47 (≥ 12 kN richiesti), tenuta dei dadi a graffe nel multistrato, lega della dorsale.
- Modello piano: niente torsione laterale, niente carichi asimmetrici (seduti su un lato), niente fatica. La vita a 10 anni (STR-04) si verifica solo con le prove cicliche di COL-001.

## Riproduzione
```
cd modelli/strutture
python3 verifiche.py
```
