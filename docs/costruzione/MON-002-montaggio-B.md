---
id: MON-002
titolo: Montaggio della culla B (rev. A)
versione: 1.0.0
data: 2026-11-30
stato: da usare prima sul modello 1:1 in multistrato economico, poi sui pezzi definitivi
pezzi: DES-002 sezione 5, ADR-0008, ADR-0010
collaudo: COL-001
---

# MON-002 — Montaggio di B

B si monta due volte: prima il modello 1:1 in pioppo con assi provvisori, per chiudere gli ingombri aperti di DES-002; poi i pezzi in betulla e acciaio. Le molle si montano per ultime: sono precaricate e spingono con oltre 1,4 kN.

## 0. Modello 1:1
1. Tagliare fiancate, orecchie, adattatore e piastre della sella in pioppo 18 mm dai DXF (anche le piastre in acciaio, per ora in legno).
2. Montare tutto senza molle, con perni in tondino.
3. Muovere la culla a mano da M1 a M3 e segnare dove i pezzi si toccano, in particolare: bracci delle orecchie contro le piastre della sella; staffe dell'asse C contro la piastra centrale; braccioli contro le orecchie.
4. Correggere `cad/parametri.py`, rigenerare con `cad/genera.py`, aggiornare DES-002 (rev. B) e solo allora ordinare il laser.

## 1. Sella
1. Avvitare la piastra inclinabile comprata sotto la piastra centrale PZ-B-04 (4 viti M8 nelle asole) e bloccarne l'inclinazione al massimo: serve solo come cono con la leva dell'alzata.
2. Unire la piastra centrale alle due piastre laterali PZ-B-03 con 4 angolari 40 × 40 × 4 e bulloni M10 8.8.
3. Montare i 4 rulli a perno KR 47 dall'esterno, con dado M20 a coppia del catalogo; i rulli eccentrici, se disponibili, vanno davanti per regolare il gioco.
4. Montare i due perni E Ø20 con manicotto, i bracci di P (tubo 40 × 40 × 4) e i carrelli di A con l'asse Ø25 e i cuscinetti 6005 nelle asole.
5. Calzare la sella sul pistone.

## 2. Culla
1. Laminare le fiancate a due a due (viti, non colla: MAN-03) e avvitare il nastro d'acciaio sul bordo del pattino.
2. Unire le fiancate all'adattatore PZ-B-11 con angolari 30 × 30.
3. Avvitare le 4 staffe dell'asse C sotto il bordo posteriore dell'adattatore e infilare l'asse Ø20.
4. Montare orecchie e bracci delle orecchie; boccole in bronzo in H.
5. Calare la culla sulla sella: pattini sui rulli, perni E nelle asole. A mano deve rotolare da M1 a M3 senza punti duri.

## 3. Schienale e tiranti
1. Montare la forcella: due bracci PZ-B-09 con perno Ø12 in H e il tubo trasversale 50 × 25.
2. Avvitare le piastre IF-2 sul tubo trasversale e infilare la dorsale dello schienale comune.
3. Montare i tiranti M12 tra Q (bracci della forcella) e P (bracci della sella); regolarli a 273 mm tra i centri e controllare che in M1 lo schienale sia a 10° dalla verticale.

## 4. Molle
1. Portare la culla in M3 e bloccarla con un morsetto: le molle si montano più corte.
2. Montare la molla normale e quella bloccabile tra l'asse C e l'asse A, carrello allo scatto 100 kg.
3. Collegare il cavo di sblocco alla molla bloccabile e fissare il pulsante sotto il bordo della seduta, a destra.
4. Togliere il morsetto lasciando salire la culla piano fino a M1.

## 5. Moduli comuni
Seduta su IF-1, braccioli (in rev. A sulle orecchie, da disegnare dopo il modello 1:1), poggiatesta e lombare come in MON-001.

## 6. Regolazione su Michele
Scatto 100 kg; seduta 46–47 cm. Se in M3 la seduta affonda, uno scatto in più; se a metà corsa spinge indietro, uno in meno. Misurare F1 e F2 delle molle, rilanciare `molla_b.py --progressione` e riportare il risultato in ANL-002.
