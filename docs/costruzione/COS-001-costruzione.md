---
id: COS-001
titolo: Costruzione dei pezzi
versione: 1.0.0
data: 2026-11-30
disegni: cad/dxf (taglio), cad/stl (stampa), cad/tavole (anteprime)
---

# COS-001 — Costruzione dei pezzi

I pezzi si fanno in cinque lavorazioni: fresatura del multistrato, stampa 3D, officina sull'alluminio, sartoria, e solo per B taglio laser dell'acciaio. Prima di ogni taglio si rigenerano i file con `python3 cad/genera.py`.

## Attrezzi
Trapano a colonna o con guida, punte 3–20 mm, svasatore, maschi M6 e M8, seghetto per metalli, lima, levigatrice orbitale con grane 120–240, morsetti, squadra, calibro, chiave dinamometrica, macchina da cucire con ago per maglia.

## 1. Multistrato di betulla 18 mm (fresatura CNC)
| Pezzo | Quantità | Note |
| --- | --- | --- |
| PZ-SED-01 piastra della seduta | 1 | fessure passanti; fori Ø8 per i dadi a graffe dei braccioli; prefori Ø3 profondi 12 mm |
| PZ-SCH-01 montanti | 2 | venatura esterna lungo l'altezza; fori Ø7 per i bulloni delle traverse |
| PZ-SCH-02a/b/c traverse | 3 | fori Ø10 per i dadi a botte; foro di testa Ø7 × 40 a mano, con dima |
| PZ-POU-01/02/03 pouf | 5 | presa sul coperchio |
| PZ-C-02 adattatore di C | 1 | asole per il meccanismo, foro Ø12 per il perno indice |
| PZ-B-01 fiancate, PZ-B-02 orecchie, PZ-B-11 adattatore | 4 + 4 + 1 | solo per B, dopo il modello 1:1 |

Fresa Ø6 a due taglienti a compressione, passate da 6 mm, linguette di tenuta da 0,8 mm sui pezzi piccoli. Layer DXF: TAGLIO passante, FORI passanti, FORI_CIECHI da forare a mano alla profondità scritta. Senza CNC (ADR-0009) si stampano le tavole 1:1, si incollano sul pannello con colla spray rimovibile e si taglia con seghetto alternato e fresatrice a copiare.

**Finitura**: carta 180, spigoli arrotondati R2, due mani di olio a bassa emissione (AMB-03), niente vernici sui bordi del pattino di B.

## 2. Stampa 3D
| File | Materiale | Quantità | Impostazioni |
| --- | --- | --- | --- |
| PZ-SED-02 bordo a cascata | TPU 95A | 5 | in piedi sul profilo, 3 perimetri, giroide 25% |
| PZ-SED-05 guide della seduta | PETG | 4 | 5 perimetri, 50% |
| PZ-LOM-01 cursore lombare | PETG | 1 | 5 perimetri, 50%; foro trasversale Ø6,5 dopo la stampa |
| PZ-LOM-02 cuscino lombare, metà | PETG | 2 | sul lato lungo, 4 perimetri, 20% |
| PZ-LOM-03 pomelli | PETG | 3 | dado M8 a pressione |
| PZ-TES-02 morsetto del poggiatesta | PETG | 1 | 5 perimetri, 50% |
| PZ-TES-03 guscio del poggiatesta, metà | PETG | 2 | sul lato lungo, 4 perimetri, 20% |

Circa 380 g di PETG e 290 g di TPU. I pezzi che portano carico si stampano con gli strati perpendicolari alla forza: la stampa è più debole tra uno strato e l'altro.

## 3. Officina sull'alluminio
| Pezzo | Da | Lavoro |
| --- | --- | --- |
| PZ-SCH-03 dorsale | tubo 50 × 25 × 3, 6082-T6, L 510 | tagliare, forare con la dima PZ-SCH-03 (faccia anteriore e laterale), sbavare |
| PZ-SCH-05 staffa IF-2 | piastra 6 mm | fresare o tagliare a getto d'acqua; fori Ø10,2 alesati |
| PZ-TES-01 stelo | tubo 20 × 20 × 2, L 400 | 12 fori Ø6,5 ogni 20 mm |
| PZ-SED-04 barretta indice | piatto 20 × 4, L 140 | 6 fori Ø8,5 ogni 20 mm |
| Angolari-guida della seduta | angolare 20 × 20 × 2, 2 × 300 | 3 fori Ø4,5 svasati |
| PZ-BRA-02 barre dei braccioli | piatto 40 × 6, 2 × 260 | asole per la base del bracciolo, 7 fori Ø8,5 |
| PZ-BRA-03 ricevitori | angolare 30 × 30 × 3, 4 × 120 | fori come dalla dima |

Per stampare le dime 1:1: aprire il DXF, scala 1:1, controllare una quota con il calibro prima di forare.

## 4. Sartoria
- **Calza dello schienale**: rete 3D elastica 8 mm, un tubo cucito che si infila dall'alto sul telaio; tunnel in basso con cordino elastico per tenderla. Misure: perimetro del telaio, circa 1050 mm, meno 8% di pretensione; altezza 760 mm.
- **Fodera della seduta**: rete 3D 6 mm sopra, fascia laterale, fondo con cerniera.
- **Poggiatesta, cuscino lombare, pouf**: feltro di lana a fodera sfilabile.

## 5. Solo B: taglio laser e meccanica
- Laser S235 5 mm: PZ-B-03 ×2, PZ-B-04, PZ-B-05 ×2, PZ-B-06 ×4, dai DXF.
- Fori di precisione dopo il laser: Ø20 per i rulli, alesare; asole ad arco da controllare con il cuscinetto 6005.
- Assi C45: Ø25 × 450 (A), Ø20 × 300 (C), Ø20 × 100 × 2 (perni E), con gole per anelli elastici.
- Tiranti: barra M12 8.8 tagliata a 273 mm tra i centri delle teste a snodo, controdadi.
- Pattino: nastro d'acciaio 25 × 2 piegato a mano sul bordo R 254 e avvitato ogni 40 mm con viti a testa svasata.
- Niente saldature (ADR-0002): tutto imbullonato con classe 8.8 e dadi autobloccanti.

## 6. Controlli prima del montaggio
- Quote principali con il calibro: interassi dei fori di IF-2, passo dei fori indice, larghezza delle asole.
- Prova a secco di ogni interfaccia: deve entrare solo il pezzo giusto e solo nel verso giusto (MOB-02).
- Ogni pezzo stampato si marca con la sigla del materiale (AMB-01).
