---
id: ANL-001
titolo: Cinematica e statica della culla B
versione: 1.0.0
data: 2026-11-30
stato: completata
codice: modelli/culla_b/culla_b.py
risultati: modelli/culla_b/risultati/risultati_culla_b.json
---

# ANL-001 — Cinematica e statica della culla B

Il concetto iniziale di B era bloccato; la geometria corretta funziona, ma richiede una molla robusta e lascia salire un po' le ginocchia in M2.

## Domande
1. Il meccanismo di DES-001 v0.1 (binario centrato nell'anca, schienale incernierato nell'anca, tirante a terra) si muove?
2. Quale geometria dà M1 → M3 (seduta +15°, schienale +43°, tronco-cosce da 100° a 128°) con piedi a terra?
3. Quanta coppia deve dare la molla per 70–120 kg, e come si regola?
4. La sedia resta stabile in M3?

## Metodo
- Modello 2D in vista laterale, origine nel punto H (anca) in M1, x in avanti, y in alto, cm.
- Quadrilatero articolato O-H-Q-P: culla che ruota attorno a O (centro virtuale del binario), schienale incernierato in H, tirante P-Q dalla sella a una leva dello schienale.
- Ottimizzazione con evoluzione differenziale (scipy) su posizione di O, P, Q e dei rulli, con vincoli: rapporto 2–3, angolo di trasmissione 45°–135°, appoggio sui rulli inclinato al massimo di 35°, ginocchio ≤ 2 cm in M2 e ≤ 4,5 cm in M3, ingombri di sella e seduta.
- Statica con i lavori virtuali: masse e baricentri dei segmenti da Winter (2009), lunghezze proporzionali alla statura.
- Stabilità: baricentro in M3 contro la linea di ribaltamento della base (ruote a 33 cm dal centro, 26,7 cm nel caso peggiore).
- Tre semi dell'ottimizzatore convergono sulla stessa geometria.

## Risultati

**1. Concetto iniziale: bloccato.** Con O = H la cerniera dello schienale non si muove e il tirante ne fissa l'angolo: reclinando la seduta di 15° l'angolo tronco-cosce scende da 100° a 85°.

**2. Geometria corretta (variante "ginocchia ferme")**

| Grandezza | Valore |
| --- | --- |
| Centro del binario O | 22,6 cm davanti e 5,2 cm sotto l'anca |
| Raggio del binario | 25,4 cm; appoggio sui rulli inclinato di 35° |
| Rulli sulla sella | x = 8 cm, y = −26 cm |
| Tirante | 27,3 cm, da P (−4,7; −34) a Q (3,6; −8) in M1 |
| Leva dello schienale H-Q | 8,8 cm |
| Tronco-cosce M2 / M3 | 116,1° / 127,1° |
| Rapporto di sincronizzazione | da 3,92 a 2,33, medio 2,81 |
| Angolo di trasmissione | 87,4°–138,3° |
| Ginocchio M2 / M3 | +2,7 / +5,3 cm |
| Anca in M3 | −0,6 cm in x, −6,0 cm in y |

**3. Molla (coppia attorno a O)**

| Peso | M1 | M2 | M3 |
| --- | --- | --- | --- |
| 70 kg | 228 N·m | 345 N·m | 398 N·m |
| 100 kg | 321 N·m | 488 N·m | 564 N·m |
| 120 kg | 383 N·m | 584 N·m | 676 N·m |

- Per kg: circa 3,2 N·m in M1 e 5,6 in M3, quasi uguale per ogni peso.
- Regolazione con il solo precarico (rigidezza tarata a 100 kg): errore fino a 51 N·m a 70 kg e 69 N·m a 120 kg.
- Regolazione con braccio di leva (0,7–1,2): errore 3,2 N·m a 70 kg e 2,1 N·m a 120 kg (ADR-0007).
- A 20 cm da O, per 100 kg, la molla spinge circa 1600 N in M1 e 2800 N in M3.

**4. Stabilità in M3**: margine di ribaltamento da 11,8 cm (200 cm, 120 kg) a 16,3 cm (160 cm, 70 kg).

**Variante "autobilanciata" (seduta che sale reclinando)**: arriva solo a 116,9° e le ginocchia salgono di 9,4 cm in M3. Scartata.

## Limiti
- Modello piano: i tiranti reali sono ai fianchi della seduta, con snodi sferici.
- Corpo rigido a segmenti, tronco solidale allo schienale, gambe in M3 sul pouf (non sulla sedia).
- Masse della sedia stimate (8 kg sulla culla, 7 kg fissi).
- Il rapporto oltre 3 nei primi 4° e le ginocchia in M2 vanno verificati sul modello 1:1.

## Riproduzione
```
cd modelli/culla_b
python3 culla_b.py --seed 1            # entrambe le varianti, circa 5 minuti
python3 culla_b.py --variant ginocchia_ferme
```
