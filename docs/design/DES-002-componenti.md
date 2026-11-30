---
id: DES-002
titolo: Componenti e soluzioni costruttive
versione: 1.0.0
data: 2026-11-30
stato: C pronta da costruire; B rev. A, da verificare con il modello 1:1
basato su: SRS v0.2, DES-001 v0.3, ANL-001, ANL-002 1.1, ANL-003
decisioni: ADR-0008, ADR-0009, ADR-0010
disegni: cad/ (parametri.py, genera.py, dxf/, stl/, tavole/)
distinta: distinta/distinta.csv, docs/acquisti/ACQ-001-piano-acquisti.md
---

# DES-002 — Componenti e soluzioni costruttive

La sedia ha 8 moduli comuni e due blocchi di reclinazione: C, con meccanismo comprato, è pronta da costruire; B ha tutti i pezzi disegnati e verificati a resistenza, ma tre ingombri vanno chiusi sul modello 1:1 prima di tagliare l'acciaio.

Ordine di lavoro deciso (ADR-0009): prima C con i moduli comuni, che diventa la sedia di tutti i giorni; poi B, che riusa seduta, schienale, braccioli e poggiatesta grazie alle interfacce IF-1…IF-5.

## 1. Albero dei pezzi

Codici `PZ-<modulo>-nn`. C = comprato, F = fresato CNC, L = tagliato al laser, S = stampato 3D, O = officina (taglio e foratura a mano), T = sartoria.

| Modulo | Pezzi | Come |
| --- | --- | --- |
| Seduta (SED) | 01 piastra 500 × 460 · 02 bordo a cascata ×5 · 03 gommapiuma 25 + 15 mm · 04 barretta indice · 05 guide ×4 · 06 fodera · 07 angolari-guida 20 × 20 ×2 | F, S, C, O, S, T, O |
| Schienale (SCH) | 01 montanti ×2 · 02 traverse ×3 · 03 dorsale 50 × 25 × 3 · 04 calza in rete 3D · 05 staffa IF-2 ×2 piastre | F, F, O, T, F o L |
| Lombare (LOM) | 01 cursore · 02 cuscino ×2 metà · 03 pomello della sporgenza | S |
| Poggiatesta (TES) | 01 stelo 20 × 20 · 02 morsetto · 03 guscio ×2 metà · 04 fodera di lana | O, S, S, T |
| Braccioli (BRA) | 01 braccioli regolabili (coppia) · 02 barre di adattamento ×2 · 03 ricevitori ×2 · 04 cuscinetti in sughero (facoltativi) | C, O, O, C |
| Base (BAS) | 01 base a 5 razze · 02 pistone classe 4 · 03 ruote morbide frenate ×5 | C |
| Pouf (POU) | 01 coperchio · 02 fianchi ×2 · 03 fronte e retro ×2 · 04 gommapiuma 60 mm · 05 fodera | F, C, T |
| C | 01 meccanismo sincronizzato con ferro dello schienale · 02 adattatore IF-1 | C, F |
| B | 01 fiancate-pattino ×4 · 02 orecchie della cerniera H ×4 · 03 piastre laterali della sella ×2 · 04 piastra centrale · 05 carrelli di A ×2 · 06 staffe dell'asse C ×4 · 07 tiranti ×2 · 08 rulli a perno ×4 · 09 bracci della forcella ×2 · 10 piastra con cono · 11 adattatore IF-1 · 12 bracci di P ×2 · 20–22 molle e sblocco | F, F, L, L, L, L, C, C, F o L, C, F, O, C |

Tutte le quote stanno in `cad/parametri.py`; `cad/genera.py` produce 23 DXF, 7 STL e le tavole. Il multistrato di comuni, C e B entra in un pannello 1250 × 2500 ([tavola](../../cad/tavole/nesting_multistrato.png)).

## 2. Interfacce

| Interfaccia | Soluzione | Senza attrezzi |
| --- | --- | --- |
| IF-1 seduta | due angolari 20 × 20 sotto la piastra scorrono in 4 guide in PETG sull'adattatore; un perno a molla entra nella barretta indice: 6 posizioni ogni 20 mm (SED-02, corsa 100 mm) | sì: si tira il perno e si sfila la seduta |
| IF-2 schienale | la dorsale entra tra due piastre in alluminio da 6 mm: perno a sfera Ø10 come cerniera, perno a molla Ø10 su 5 fori a 0°, 5°, 10°, 15°, 20° | sì |
| IF-3 lombare | cursore stampato sulla dorsale, 10 fori ogni 10 mm (LOM-01, 17–26 cm), sporgenza 0–40 mm con una vite M8 a pomello (LOM-02) | sì |
| IF-4 poggiatesta | stelo 20 × 20 in un morsetto sulla traversa alta, 12 fori ogni 20 mm (TES-02, 70–92 cm) | sì |
| IF-5 braccioli | barra 40 × 6 in un ricevitore a due angolari sotto la seduta, perno con pomello: larghezza in 7 passi da 20 mm (BRA-03) | sì |

In C il ferro del meccanismo dà 20° circa di reclinazione; per arrivare a M3 (circa 128°) si aggiungono 15° con il foro d'angolo di IF-2.

## 3. Soluzioni per modulo

Ogni riga risponde a uno dei criteri chiesti all'inizio del progetto.

### Seduta
| Criterio | Soluzione |
| --- | --- |
| Design | piastra piana con fessure di ventilazione; forma ischiatica data dalla gommapiuma a due strati, con lo strato alto scavato sotto il coccige (SED-06) |
| Manutenzione | nessuna parte mobile oltre alle guide; una goccia di lubrificante secco l'anno |
| Sostituzione | fodera con cerniera, gommapiuma sciolta, bordo in 5 segmenti avvitati |
| Durata | multistrato e alluminio oltre 15 anni; gommapiuma HR 5–7 anni, poi si cambia da sola |
| Resistenza | coefficiente 21 sulla flessione con 2 × 120 kg (ANL-003) |
| Mobilità | si sfila in un gesto e pesa circa 4 kg |
| Contatto | tessuto 3D 6 mm traspirante (MIC-01); bordo anteriore morbido in TPU (SED-04) |
| Tatto | maglia tiepida e asciutta, nessun bordo duro percepibile (MIC-04) |
| Aspetto | betulla a vista sul bordo, fodera grigia |
| Ambiente | legno FSC, niente colla tra materiali diversi (MAN-03), tessuto in poliestere monomateriale riciclabile |

### Schienale
| Criterio | Soluzione |
| --- | --- |
| Design | due montanti in betulla con il profilo della lordosi, tre traverse, rete 3D tesa a calza: alto 712 mm (aφ), largo 480 |
| Manutenzione | si ritende la calza con il cordino in basso |
| Sostituzione | la calza si sfila dall'alto e si lava a 40 °C (MIC-06) |
| Durata | telaio oltre 15 anni; rete 5 anni circa |
| Resistenza | dorsale 50 × 25 × 3 in 6082-T6 con coefficiente 2,4 a 1000 N; con 6060-T6 scende a 1,6: chiedere 6082 |
| Mobilità | si toglie con il perno a sfera di IF-2 |
| Contatto | la rete segue la schiena; il cuscino lombare la spinge da dietro senza toccare la pelle |
| Tatto | maglia elastica e traspirante |
| Aspetto | montanti a vista, linea continua con la seduta (EST-01) |
| Ambiente | legno, alluminio e poliestere separabili |

### Lombare e poggiatesta
| Criterio | Soluzione |
| --- | --- |
| Design | lombare 300 × 104 mm (a/φ³), poggiatesta 280 × 168 mm (a/φ²), gusci curvi stampati |
| Manutenzione e sostituzione | pezzi stampati: si ristampano dai file STL; fodera in feltro sfilabile |
| Durata e resistenza | PETG con 5 perimetri; carichi bassi; da provare sul banco (COL-001) |
| Contatto e tatto | lana sul poggiatesta, tiepida e non scivolosa (MIC-05) |
| Ambiente | PETG marcato secondo ISO 11469 (AMB-01), lana |

### Braccioli
Si comprano regolabili in altezza (BRA-02) perché un 4D autocostruito costerebbe più tempo che denaro. Larghezza (BRA-03) e smontaggio senza attrezzi (BRA-01) li dà il nostro adattatore. Il fissaggio va con dadi a graffe M6 e non con inserti: coefficiente 2 su 1000 N, da provare (ANL-003). Profondità e rotazione (BRA-04) dipendono dal modello comprato. Cuscinetti in sughero facoltativi (MIC-05, EST-05).

### Base, pistone, ruote
Ricambi standard (MAN-01): base in metallo da 70 cm, pistone classe 4 (STR-06), ruote morbide frenate a vuoto EN 12529 per piastrelle e parquet (BAS-03, BAS-04). Un pistone corto porta il minimo della seduta di C a circa 39 cm (SED-01).

### Pouf
Cassa in betulla 440 × 440 × 380, gommapiuma 60 mm, fodera di lana; presa sul coperchio (MOB-05). Separato dalla sedia (GAM-01).

## 4. C — ibrida

| Pezzo | Soluzione |
| --- | --- |
| Meccanismo | sincronizzato generico con ferro dello schienale, interasse 148–150 × 200 mm, portata ≥ 120 kg, blocco multiplo; oppure da una sedia donatrice usata (criteri in DES-001) |
| Adattatore IF-1 | multistrato 320 × 300 con asole per interassi 140–160 × 200 |
| Altezza della seduta | da 39 a 49 cm con pistone corto, da 43 a 53 con pistone normale (ANL-003) |
| Rischio | la portata e l'angolo del meccanismo si verificano solo quando arriva: la staffa IF-2 recupera fino a 20° |

## 5. B — culla a dondolo, rev. A

**Disposizione in larghezza** (z dal centro): molle ±115 · staffe dell'asse C ±95 e ±135 · adattatore ±140 · fiancate-pattino ±165–201 · piastre della sella ±212 · orecchie della cerniera H ±255–291 · forcella dello schienale ±294 · tiranti ±305.

| Pezzo | Soluzione | Verifica (ANL-003) |
| --- | --- | --- |
| Pattino | bordo ad arco R 254 attorno a O sulle fiancate, rivestito con nastro d'acciaio 25 × 2 | pressione con coefficiente 3,1 |
| Rulli | 2 rulli a perno KR 47 per lato, a 235° e 262° attorno a O | 2,8 kN statici per rullo: coefficiente 2,2 con C0 12 kN |
| Antisollevamento e fine corsa | perno E Ø20 con manicotto Ø32 in un'asola ad arco delle fiancate | coefficiente 3,2; a sedia vuota spinge 2,4 kN |
| Sella | due piastre S235 da 5 mm fuori dalle fiancate, piastra centrale con finestre per le molle, sopra una piastra inclinabile comprata che dà cono e leva dell'alzata | — |
| Molle | due da 705 N, corsa 100, attacco C a (−108; −179) mm, attacco A su un arco a 6 scatti (ADR-0008) | asse A Ø25 coefficiente 3,0; asse C Ø20 coefficiente 14,7 |
| Tiranti | barra M12 8.8 con teste a snodo, 273 mm tra i centri | punta: coefficiente 5,6 |
| Cerniera H | boccole in bronzo 12 × 16 nelle orecchie | coefficiente 3,8 |

**Altezza della seduta**: da 42 a 52 cm con pistone corto, da 46 a 56 con pistone normale. Va bene per Michele, non per chi è alto 160 cm (SED-01): limite di B rev. A.

**Regolazione del peso**: con gli ingombri reali l'arco copre circa 88–120 kg; sotto, le molle restano troppo forti (rapporto 1,26–1,39 da 5° in poi). Per 70–88 kg serve una coppia di molle più deboli, circa 600 N, o molle con valvola di sfiato (ANL-002 1.1).

**Ingombri da chiudere sul modello 1:1** (`cad/ingombri.json`):
1. I bracci che portano le orecchie attraversano il piano della sella: in vista laterale toccano la piastra a fine corsa. Si risolve abbassando la sella dietro il rullo posteriore o portando le orecchie sull'adattatore.
2. Le staffe dell'asse C passano a 7,7 mm dalla piastra centrale: va bene, ma senza margine per le tolleranze.
3. In B i braccioli devono attaccarsi alle orecchie e non sotto la seduta: da disegnare dopo il punto 1.

## 6. Pesi stimati

| Insieme | Massa |
| --- | --- |
| Seduta con fodera | 4 kg |
| Schienale con dorsale, lombare e poggiatesta | 4 kg |
| Braccioli | 2 kg |
| C: meccanismo, adattatore, base, pistone, ruote | 7 kg |
| B: culla, sella in acciaio (6 kg), molle, base | 15 kg |

C arriva a circa 17 kg (STR-08: ≤ 20 kg); B a circa 25 kg, sopra il limite, soprattutto per la sella in acciaio.
