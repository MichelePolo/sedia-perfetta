# ADR-0008 — B: due molle a gas, una bloccabile, attacco su un arco a scatti

- Stato: Proposta
- Data: 2026-11-30
- Requisiti: REC-03, REC-04, REC-07
- Analisi: ANL-002
- Ricerche: RES-002
- Precisa: ADR-0007
- Rivista: 2026-11-30 con ANL-002 1.1 e DES-002

## Contesto
La culla B chiede attorno a O da 228 N·m (70 kg, M1) a 676 N·m (120 kg, M3), cioè 87–148 J da M1 a M3 (ANL-001, ANL-002). La regolazione deve stare tra 70 e 120 kg e farsi da seduti in meno di 5 s (REC-03); serve anche un blocco in qualunque posizione (REC-04). Una molla a gas ha forza quasi costante: cambiarne il precarico non regola nulla, mentre cambiarne il braccio sì (ADR-0007).

## Decisione
1. Due molle a gas uguali, una per fianco della sella: corsa 100 mm, lunghezza 265 mm, F1 circa 705 N ciascuna (ANL-002 1.1). Una è bloccabile con blocco rigido in compressione di almeno 2 kN; l'altra è normale. Si blocca una sola molla, come consiglia McMaster-Carr per due molle in parallelo (RES-002).
2. Attacco mobile C sulla culla a x = −10,8 cm, y = −17,9 cm dall'anca in M1, su staffe dietro l'adattatore IF-1.
3. Attacco fisso A su un arco di raggio 26,2 cm centrato dove sta C in M1, lungo circa 10 cm: un asse Ø25 con cuscinetti 6005 in due asole ad arco delle piastre della sella, su un carrello con perno indice a molla e 6 scatti. Si regola con la sedia in M1.
4. Sblocco della molla bloccabile con cavo Bowden e pulsante o leva a portata di mano.

## Conseguenze
- In M1 spostare A non comprime le molle: la regolazione costa solo l'attrito delle rotelle e si fa da seduti.
- In M1 la sedia "tiene": per reclinare serve una spinta di 66–92 N sullo schienale tra 90 e 120 kg. Dopo i primi gradi le molle danno 0,96–1,09 volte la coppia richiesta e la seduta galleggia.
- Con gli ingombri reali di DES-002 l'arco copre circa 88–120 kg; per 70–88 kg serve una coppia di molle da circa 600 N, o molle con valvola di sfiato. REC-03 è rispettato solo nella fascia di Michele.
- Il blocco sta nella molla: il freno a frizione sui rulli di DES-001 v0.2 non serve più.
- Il fine corsa M1 deve reggere 491 N·m a sedia vuota: lo fa il perno E (ANL-003).
- La progressione reale della molla sposta il bilanciamento di circa ±10%: si compensa di uno scatto, poi si rifà il calcolo con il valore misurato.
- Costo stimato 170–250 € (RES-002), una parte importante del budget di 500 €.
- Scartate: una sola molla (oltre 1400 N, sopra la taglia bloccabile della famiglia scelta); molla a compressione con pomello (non scala con il peso, ANL-001, e il blocco resta da fare a parte); due molle bloccabili (sconsigliate da McMaster-Carr: bloccandosi in punti appena diversi si caricherebbero in modo diseguale).
