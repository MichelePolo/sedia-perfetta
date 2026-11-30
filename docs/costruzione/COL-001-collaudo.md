---
id: COL-001
titolo: Collaudo e prove sul banco
versione: 1.0.0
data: 2026-11-30
riferimenti: SRS v0.2 sezione collaudo (T1–T5), ANL-003
---

# COL-001 — Collaudo

Ogni sedia passa le prove di carico (T4) e di ribaltamento (T5) sul banco prima che qualcuno ci si sieda, poi le prove d'uso T1–T3 su Michele. I carichi sono quelli propri di ANL-003, ispirati a BIFMA X5.11; non sostituiscono una certificazione.

## Banco di prova
- Sacchi di sabbia o di pellet da 10 kg, un dinamometro a molla da 50 kg, una cinghia a cricchetto, un metro, un goniometro digitale.
- Pavimento piano; sedia legata a un punto fisso per le prove di spinta.
- Ogni prova si registra in `prove/AAAA-MM-GG_Tn.md` (data, sedia, carico, esito, foto).

## T4 — Carichi
| Prova | Carico | Durata | Passa se |
| --- | --- | --- | --- |
| Seduta, statica | 240 kg di sacchi al centro | 10 min | niente crepe, freccia residua < 2 mm |
| Seduta, sul bordo anteriore | 120 kg a 5 cm dal bordo | 10 min | niente ribaltamento, guide integre |
| Schienale | 1000 N orizzontali a 400 mm sopra la sua base | 1 min | IF-2 e dorsale senza deformazioni residue |
| Bracciolo | 1000 N verticali sul cuscinetto | 1 min | dadi a graffe saldi, nessun gioco |
| Poggiatesta | 200 N indietro | 1 min | il perno non scivola |
| Cicli (solo B) | 120 kg, 1000 cicli M1–M3 a mano o con leva | — | nessun gioco nuovo nei rulli e in H, molle senza perdite |

Si parte da metà carico e si sale a passi del 25%, controllando dopo ogni passo.

## T5 — Ribaltamento
| Prova | Come | Passa se |
| --- | --- | --- |
| Reclinazione massima | 120 kg in M3, sacchi sul tronco e sulle cosce come in ANL-001 | la sedia non si alza da nessuna ruota |
| In avanti | 60 kg sul bordo anteriore, spinta in avanti di 150 N in alto | non si ribalta |
| Di lato | 60 kg su un bracciolo | non si ribalta |

## T1–T3 — Uso
| Prova | Come | Obiettivo (SRS) |
| --- | --- | --- |
| T1 Adattamento | regolazioni di MON-001 §8, foto di profilo in M1, M2, M3 | angolo tronco-cosce 100°, 116°, circa 128° |
| T2 Pressioni | due ore di lavoro, poi mappa delle zone arrossate e scheda di comfort 0–10 per zona | nessun punto sotto pressione dietro il ginocchio, coccige scarico |
| T3 Microclima | due ore, umidità sotto la coscia con un igrometro da 10 € a confronto con una seduta imbottita | umidità più bassa (MIC-03) |
| Uso quotidiano | due settimane di C, diario breve di cosa stanca e cosa piace | lista di modifiche per la versione 2 |

## Dopo il collaudo
- Esiti e modifiche in un nuovo log di sessione; le correzioni di progetto diventano ADR.
- Per B: misurare F1 e F2 delle molle e rilanciare `molla_b.py --progressione`.
