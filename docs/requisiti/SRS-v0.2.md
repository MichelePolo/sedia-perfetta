---
id: SRS
titolo: Sedia Perfetta — Specifiche dei requisiti
versione: 0.2.0
data: 2026-11-30
stato: in revisione
fonte: istantanea del documento vivo https://claude.ai/artifact/9oMA5YiLxMzPzgdkALf359 (revisione 36)
autore: Michele Polo
---

# Sedia Perfetta — Specifiche dei requisiti v0.2

## Visione e principi

Una sola sedia per tre posture (lavoro, lettura, relax), adatta a persone da 160 a 200 cm e da 70 a 120 kg, riparabile pezzo per pezzo e con un valore all'altezza del prezzo.

**Obiettivi**

- Sostenere 8–10 ore al giorno di lavoro senza fastidi a schiena, collo e gambe.
- Passare da lavoro a lettura a relax senza alzarsi e senza attrezzi.
- Durare almeno 10 anni, sostituendo solo i pezzi consumati.

**Principi guida**

1. **La postura migliore è la prossima.** La sedia invita a cambiare posizione, non blocca il corpo in quella "giusta".
2. **Separare chi regge il corpo da chi regge il peso.** Lezione della LC4: la culla tocca la persona, la base tocca il pavimento.
3. **Regolare ciò che cambia tra persone, adattare da sé ciò che cambia nel tempo.** Altezze e profondità si regolano una volta; la resistenza alla reclinazione segue il corpo.
4. **Parti standard dove esistono.** Pistone, ruote e viteria si comprano ovunque; si progettano solo i pezzi che fanno la differenza.
5. **Ogni regolazione deve pagarsi.** Ognuna aggiunge costo, peso e punti di rottura: entra solo se serve davvero.
6. **L'ergonomia fissa le quote, la sezione aurea governa ciò che resta libero.**

**Convenzioni del documento**

- Ogni requisito ha un ID `AREA-nn` (es. `SED-01`) da citare nelle fasi successive: ogni componente dichiarerà quali requisiti soddisfa.
- Priorità MoSCoW: **M** indispensabile, **S** importante, **C** desiderabile, **W** escluso per ora.
- Come in una specifica software, i requisiti dicono *cosa* deve fare la sedia; il *come* arriva con il design.

## Utenti, contesto e modalità d'uso

La sedia serve una persona alla volta in un home office con scrivania elettrica e offre tre modalità d'uso (M1–M3), raggiungibili senza alzarsi; M0 e M4 restano fuori dal primo prototipo.

**Utenti**

- Utente principale: 178 cm, 100 kg, sviluppatore, 8–10 ore al giorno alla scrivania.
- Utenti di progetto: da 160 a 200 cm di statura, da 70 a 120 kg di peso.

**Contesto**

- Home office, una persona per volta, uso quotidiano prolungato.
- Scrivania elettrica: la seduta si regola sulle gambe, la scrivania sui gomiti. La sedia non deve compensare un piano fisso, quindi niente poggiapiedi per lavorare.
- Si alterna lavoro seduto e in piedi: la sedia si sposta via e torna facilmente, e non rotola via quando ci si alza.

**Vincoli del primo prototipo**

- Prototipo per uso personale: il collaudo parte dal corpo dell'utente principale, ma le regolazioni per 160–200 cm restano nel progetto.
- Budget 500 €, aumentabile: i pezzi standard si comprano, le parti a contatto col corpo si costruiscono.
- Pavimenti in piastrelle e parquet: servono ruote morbide di tipo W.
- Mezzi di produzione: stampa 3D, falegnameria base, fablab o CNC su commissione. Niente saldatura: telai in multistrato o in metallo imbullonato.
- Superfici a contatto in rete traspirante e tessuto 3D o lana.
- Nessuna certificazione: le prove di carico si fanno su un banco proprio, con i carichi BIFMA X5.11 come riferimento.

| Voce | Strategia | Stima indicativa |
| --- | --- | --- |
| Base a 5 razze in metallo | ricambio standard | 35–45 € |
| Pistone a gas classe 4 | ricambio standard | 16–25 € |
| 5 ruote morbide frenate a vuoto (EN 12529) | ricambio standard, perno 11 × 22 mm | 15–65 € |
| Meccanismo sincronizzato | sedia donatrice usata o ricambio originale | da valutare, fino a circa 170 € |
| Seduta, schienale, lombare, poggiatesta, braccioli, poggiagambe | autocostruzione | il resto, 200–400 € |

I pezzi standard costano 70–135 € in tutto, quindi il budget regge. Il punto critico è il meccanismo sincronizzato: come ricambio sciolto si trova quasi solo in versione originale per sedie di marca. Prezzi indicativi da annunci online del 29 novembre 2026.

**Modalità d'uso**

| Modalità | Attività | Angolo tronco-cosce | Supporti attivi | Priorità |
| --- | --- | --- | --- | --- |
| M0 Seduta alta | appoggio semi-in-piedi alla scrivania alzata | 120–135° | seduta alta inclinata in avanti, piedi a terra | W |
| M1 Lavoro attivo | tastiera, mouse, monitor | 95–110° | lombare, braccioli a filo scrivania | M |
| M2 Lettura e call | carta, tablet, telefonate, riflessione | 110–125° | schienale alto, poggiatesta, braccioli | M |
| M3 Relax neutro | pausa, ascolto, pensiero | circa 128° | poggiatesta, poggiagambe | S |
| M4 Riposo coricato | pisolino breve | 150–170° | poggiatesta, poggiagambe, base stabile | W |

M3 riprende la postura neutra osservata dalla NASA in microgravità, con un angolo tronco-cosce di circa 128° ([NASA Spinoff](https://spinoff.nasa.gov/node/10006)). Missioni successive hanno mostrato che è un intervallo, non un valore unico: M3 va quindi regolata intorno a 128°.

## Dati antropometrici di progetto

La statura fissa le lunghezze della sedia, il peso fissa larghezze e carichi. Coprire 160–200 cm richiede le regolazioni della classe più estesa della norma europea, la Ax della EN 1335-1:2020.

| Misura del corpo, seduto (cm) | 160 cm | 178 cm | 200 cm | Determina |
| --- | --- | --- | --- | --- |
| Altezza poplitea (≈ 0,25 H) | 40 | 44,5 | 50 | altezza seduta |
| Lunghezza natica-poplitea (≈ 0,28 H) | 45 | 50 | 56 | profondità seduta |
| Altezza lombare, apice L3–L4 sopra la seduta | 18 | 20,5 | 23 | supporto lombare |
| Altezza gomito sopra la seduta (≈ 0,135 H) | 21,5 | 24 | 27 | braccioli |
| Altezza spalla sopra la seduta (≈ 0,34 H) | 54 | 60,5 | 68 | altezza schienale |
| Altezza occipite sopra la seduta | 71 | 80 | 92 | poggiatesta |
| Altezza testa sopra la seduta (≈ 0,52 H) | 83 | 92,5 | 104 | ingombro in reclinazione |
| Altezza ginocchio (≈ 0,285 H) | 45,5 | 50,5 | 57 | poggiagambe, spazio sotto il piano |
| Lunghezza piede (≈ 0,15 H) | 24 | 26,5 | 30 | poggiagambe |

Le misure sono stime proporzionali alla statura, con incertezza di 2–3 cm. In fase di design vanno validate su tabelle reali (ISO 7250, DINED).

**Effetti del peso, 70–120 kg**

- La larghezza dei fianchi da seduti dipende dal peso più che dalla statura: a 120 kg si arriva intorno a 50 cm. La EN 1335-1 chiede almeno 48 cm di spazio libero per i fianchi.
- La resistenza alla reclinazione deve coprire un rapporto di peso di 1 a 1,7 senza che i leggeri restino bloccati o i pesanti cadano all'indietro.
- L'imbottitura si comprime in modo diverso: le altezze si misurano sotto carico, non a sedia vuota.
- Il riferimento americano BIFMA X5.1 è tarato su un utente di 253 lb (114,8 kg), sotto il nostro massimo di 120 kg. Serve quindi la X5.11 per utenti grandi, tarata su 400 lb (181 kg) ([Micom](https://www.micomlab.com/micom-testing/bifma-x5-11/)).

## Requisiti funzionali per sottosistema

Otto sottosistemi, ognuno con requisiti misurabili. Le quote vengono dalla sezione precedente e dalla classe Ax della EN 1335-1:2020.

### Seduta (SED)

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| SED-01 | Altezza regolabile in continuo, misurata sotto carico | 39–55 cm (EN Ax: 40–54) | M |
| SED-02 | Profondità utile regolabile | 38–50 cm, corsa ≥ 10 cm | M |
| SED-03 | Larghezza utile, bordi laterali senza pressione sulle cosce | ≥ 50 cm | M |
| SED-04 | Bordo anteriore arrotondato e cedevole, nessuna pressione dietro il ginocchio | a cascata | M |
| SED-05 | Inclinazione regolabile | da −5° a +3° | S |
| SED-06 | Sagoma che carica le tuberosità ischiatiche e scarica coccige e sacro | zona coccigea in scarico | S |
| SED-07 | Micro-movimento laterale della seduta per stimolare il movimento | da definire | C |

### Schienale (SCH)

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| SCH-01 | Copertura verticale della schiena | da 10 a ≥ 62 cm sopra la seduta | M |
| SCH-02 | Profilo che segue lordosi lombare e cifosi toracica | — | M |
| SCH-03 | Flessibilità torsionale: il busto ruota senza staccarsi | — | S |
| SCH-04 | Larghezza toracica con spalle libere | 44–50 cm, parte alta rastremata o flessibile | S |

### Supporto lombare (LOM)

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| LOM-01 | Altezza dell'apice regolabile | 17–26 cm sopra la seduta, corsa ≥ 7 cm (EN Ax: 17–30) | M |
| LOM-02 | Sporgenza regolabile | 0–4 cm | S |
| LOM-03 | Resta a contatto con la schiena durante la reclinazione | — | M |
| LOM-04 | Rimovibile o neutralizzabile | — | C |

### Poggiatesta (TES)

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| TES-01 | Rimovibile senza attrezzi | — | M |
| TES-02 | Altezza del centro regolabile | 70–92 cm sopra la seduta | M |
| TES-03 | Inclinazione e profondità regolabili, collo neutro in M2–M4 | ±20° | S |
| TES-04 | In M1 non spinge la testa in avanti | — | M |

### Braccioli (BRA)

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| BRA-01 | Rimovibili senza attrezzi | — | M |
| BRA-02 | Altezza regolabile, abbassabili sotto il piano della scrivania | 18–30 cm sopra la seduta (EN Ax: 20–29) | M |
| BRA-03 | Distanza interna regolabile | 42–54 cm (EN Ax: 41–51) | S |
| BRA-04 | Profondità e rotazione regolabili | ±5 cm, ±20° | S |
| BRA-05 | Appoggio morbido e largo, nessuna pressione sul gomito | larghezza ≥ 8 cm (EN: ≥ 5) | S |
| BRA-06 | Utili anche in M2–M3 come appoggio per avambracci | — | S |
| BRA-07 | Supporto agganciabile per libro o tablet | — | C |

### Reclinazione (REC)

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| REC-01 | Meccanismo sincronizzato: la seduta segue lo schienale senza sollevare i piedi | rapporto schienale:seduta da 2:1 a 3:1 | M |
| REC-02 | Escursione in seduta dinamica | tronco-cosce 95–135° | M |
| REC-03 | Resistenza adatta al peso | 70–120 kg, automatica o regolabile da seduti in ≤ 5 s | M |
| REC-04 | Blocco in posizione e oscillazione libera | ≥ 4 posizioni | M |
| REC-05 | Asse di rotazione vicino all'anca: niente scivolamento né maglietta tirata | — | M |
| REC-06 | Estensione lounge per M4 | tronco-cosce fino a 150–170° | W |
| REC-07 | Cambio modalità senza alzarsi, ritorno senza scatti | — | S |

### Poggiagambe (GAM)

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| GAM-01 | Poggiagambe per M3–M4, retrattile o separato (pouf) | — | S |
| GAM-02 | Sostiene i polpacci, talloni senza pressione | ginocchio circa 130° in M3 | S |
| GAM-03 | Lunghezza adattabile a tutte le stature | gamba da 160 a 200 cm, piede 24–30 cm | S |
| GAM-04 | In M1 non ostacola le gambe, spazio libero sotto la seduta | — | M |

### Base e mobilità (BAS)

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| BAS-01 | Base stabile a razze | ≥ 5 punti d'appoggio | M |
| BAS-02 | Rotazione completa | 360° | M |
| BAS-03 | Ruote adatte al pavimento | tipo W (morbide), per piastrelle e parquet sigillato | M |
| BAS-04 | Frenatura dipendente dal carico: la sedia rotola solo con qualcuno seduto | EN 12529 | S |
| BAS-05 | Ruote bloccabili in relax (M3) | — | S |
| BAS-06 | Diametro ruote, scorrevolezza e silenzio | ≥ 60 mm | S |

## Salute ed ergonomia

La sedia deve far cambiare postura spesso e mantenere la curva lombare. Seduta statica prolungata e perdita della lordosi lombare sono i due fattori di rischio di mal di schiena più citati per chi lavora seduto ([Makhsous et al., BMC 2009](https://pmc.ncbi.nlm.nih.gov/articles/PMC2654542)).

Uno schienale con supporto lombare riduce attività muscolare e pressione nei dischi lombari; inclinarlo all'indietro la riduce ancora ([Normand et al., 2005, che riprende Nordin e Frankel](https://pmc.ncbi.nlm.nih.gov/articles/PMC1840018)). Per questo REC-02 parte da 95° e non obbliga mai ai 90° "da manuale".

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| SAL-01 | Passaggio tra M1 e M2 spostando solo il peso, senza mani | — | M |
| SAL-02 | Angolo tronco-cosce aperto disponibile anche lavorando | ≥ 100° in M1 | M |
| SAL-03 | Lordosi lombare mantenuta in M1–M3 | tramite LOM-01 e LOM-03 | M |
| SAL-04 | Nessuna pressione dietro il ginocchio né sulla parte finale delle cosce | — | M |
| SAL-05 | Piedi a terra in M1 per tutte le stature | tramite SED-01 e scrivania elettrica | M |
| SAL-06 | Pressioni distribuite: picco sotto gli ischi, nessun punto isolato | mappa migliore della sedia di riferimento | S |
| SAL-07 | Spalle rilassate: i braccioli non le sollevano | — | S |
| SAL-08 | Collo neutro in ogni modalità, testa sostenuta da M2 in poi | — | M |
| SAL-09 | Alzarsi facilmente: seduta che non affonda, braccioli come leva | — | S |
| SAL-10 | Promemoria di movimento con sensori ed elettronica | — | W |

## Comfort, microclima e contatto

Dopo ore di seduta il contatto deve restare asciutto, tiepido e senza segni sulla pelle. La traspirabilità si misura sui materiali, la sensazione si verifica sul prototipo.

Una nota di fisica utile per i materiali: a parità di temperatura, una superficie sembra fredda o calda in base alla sua effusività termica, cioè alla rapidità con cui sottrae calore alla pelle. Per questo l'alluminio sembra freddo e il legno, il sughero o la lana sembrano caldi.

```latex
e = \sqrt{k \rho c}
```

Con k conducibilità termica, ρ densità, c calore specifico: più e è basso, più la superficie risulta tiepida al tatto.

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| MIC-01 | Seduta e schienale a struttura aperta, che lasciano passare aria e vapore | rete elastomerica o tessuto 3D distanziale | M |
| MIC-02 | Resistenza al vapore dei tessuti a contatto | Ret ≤ 6 m²·Pa/W (ISO 11092), soglia indicativa | S |
| MIC-03 | Microclima dopo 2 ore di seduta | umidità all'interfaccia più bassa di una seduta imbottita di riferimento | S |
| MIC-04 | Nessun bordo di telaio percepibile, nessun segno sulla pelle | — | M |
| MIC-05 | Superfici toccate da mani e avambracci tiepide al tatto | bassa effusività: legno, sughero, tessuto, elastomero | S |
| MIC-06 | Rivestimenti sfoderabili e lavabili | lavaggio a 40 °C | S |
| MIC-07 | Silenzio: nessun cigolio o scatto udibile durante l'uso | — | M |
| MIC-08 | Comfort invernale sulle superfici a rete | cover o cuscino opzionale | C |

## Struttura, carichi e sicurezza

La sedia regge 120 kg in ogni modalità con margine e non si ribalta mai. Si progetta sui carichi BIFMA X5.11, più severi della X5.1 che copre utenti fino a 114,8 kg.

| Prova (BIFMA) | X5.1 | X5.11 |
| --- | --- | --- |
| Caduta sulla seduta | 225 / 300 lb (102 / 136 kg) | 250 / 350 lb (113 / 159 kg) |
| Durata schienale, carico sulla seduta | 225 lb (102 kg) | 350 lb (159 kg) |
| Stabilità frontale, carico | 135 lb (61 kg) | 175 lb (79 kg) |

Fonte: [Micom, confronto X5.11 e X5.1](https://www.micomlab.com/micom-testing/bifma-x5-11/).

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| STR-01 | Carico di progetto in tutte le modalità | utente 120 kg, prove sui carichi BIFMA X5.11 | M |
| STR-02 | Conformità alle norme europee su dimensioni e sicurezza | EN 1335-1 classe Ax, EN 1335-2 | C |
| STR-03 | Nessun ribaltamento: seduti sul bordo, appoggiati a un bracciolo, in reclinazione massima | utente 200 cm, 120 kg | M |
| STR-04 | Vita utile | ≥ 10 anni a 8–10 ore al giorno | M |
| STR-05 | Nessun punto di schiacciamento o cesoiamento per le dita | in regolazione e in reclinazione | M |
| STR-06 | Pistone a gas certificato e sostituibile | classe 4 (DIN 4550) | M |
| STR-07 | Le regolazioni non si sbloccano da sole sotto carico | — | M |
| STR-08 | Massa contenuta per spostarla e sollevarla | sedia ≤ 20 kg, modulo più pesante ≤ 10 kg | S |

La BIFMA X5.1 assume 10 anni di vita a turno singolo ([IISE](https://www.iise.org/uploadedFiles/Webcasts/Public/Office_Institutional_Seating_Standards.pdf)): STR-04 chiede lo stesso, ma con giornate più lunghe.

## Mobilità, pieghevolezza e trasporto

Propongo "smontabile" invece di "pieghevole". Una sedia che si piega sotto 120 kg mette cerniere proprio dove servirebbe rigidità; una che si smonta in moduli resta rigida e si trasporta lo stesso.

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| MOB-01 | Smontabile senza attrezzi in moduli: base, colonna, meccanismo, seduta, schienale, braccioli, poggiatesta, poggiagambe | ≤ 5 minuti | S |
| MOB-02 | Rimontaggio a prova di errore: ogni interfaccia accetta solo il pezzo giusto | — | S |
| MOB-03 | Moduli trasportabili nel bagagliaio di un'auto | collo più grande circa 70 × 60 × 30 cm (proposta) | S |
| MOB-04 | Pieghevole per riporla | ingombro ridotto almeno della metà (proposta) | C |
| MOB-05 | Facile da spostare quando si passa al lavoro in piedi | spinta con una mano, presa integrata | S |
| MOB-06 | Ingombro in M3 compatibile con uno studio domestico | lunghezza massima da definire | S |

## Manutenzione, riparabilità e durata

Le interfacce tra i pezzi sono il contratto, i pezzi sono implementazioni sostituibili. Come un'API stabile, un'interfaccia standard (cono del pistone, perno della ruota) permette di cambiare un componente senza toccare il resto.

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| MAN-01 | Interfacce standard di mercato per i pezzi di consumo | pistone a cono standard, ruote con perno da 11 mm, viteria metrica | M |
| MAN-02 | Ogni parte a contatto con il corpo sostituibile | ≤ 10 minuti, al massimo 2 attrezzi comuni | M |
| MAN-03 | Nessuna colla tra materiali diversi | viti, clip, incastri | M |
| MAN-04 | Vita attesa per classe di componente | struttura ≥ 15 anni, meccanismi ≥ 10, rivestimenti ≥ 5 | S |
| MAN-05 | Manutenzione ordinaria minima | al massimo una lubrificazione all'anno | S |
| MAN-06 | Ricambi documentati, con disegni e specifiche pubblici | — | S |
| MAN-07 | Usura visibile prima del guasto: il pezzo segnala quando va cambiato | — | C |

## Materiali e impatto ambientale

L'impatto più grande si evita facendola durare: una sedia riparabile per 15 anni vale più di tre sedie "verdi" da cinque anni. Poi contano materiali separabili e aria di casa pulita.

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| AMB-01 | Materiali separabili e riconoscibili a fine vita | plastiche marcate secondo ISO 11469 | M |
| AMB-02 | Materiali riciclati, riciclabili o rinnovabili | alluminio e acciaio riciclati, legno FSC, poliammide riciclata, sughero, lana | S |
| AMB-03 | Basse emissioni nell'aria di casa | COV e formaldeide minimi, certificati | M |
| AMB-04 | Sostanze escluse | niente PVC, ritardanti di fiamma alogenati, PFAS nei tessuti | S |
| AMB-05 | Impronta di carbonio stimata per componente | LCA semplificata durante la scelta dei materiali | C |
| AMB-06 | Filiera europea o locale | — | C |
| AMB-07 | Fine vita previsto per ogni modulo: ritiro, riuso o riciclo | — | C |

## Estetica e proporzioni

L'ergonomia fissa le quote funzionali; la sezione aurea governa i gradi di libertà che restano: curve, divisioni, rapporti tra pieni e vuoti.

```latex
\varphi = \frac{1+\sqrt{5}}{2} \approx 1{,}618
```

**Due lezioni dalla LC4** (Le Corbusier, Pierre Jeanneret, Charlotte Perriand, 1928)

- Culla e piedistallo sono due oggetti distinti. L'inclinazione non è un meccanismo ma una posizione: la culla resta ferma a ogni angolo grazie all'attrito sui traversi rivestiti di gomma ([Cassina](https://matisse.co.nz/media/fbmpmow1/004-lc4-noire_product-sheet.pdf)).
- La curva della culla segue il profilo del corpo sdraiato, e le misure vengono dal Modulor.

**Il Modulor e il nostro range**

- Il Modulor è un uomo di 183 cm con due serie auree: la rossa parte dall'ombelico (113 cm), la blu dal braccio alzato (226 cm) ([Segalerba, 2024](https://series.francoangeli.it/index.php/oa/catalog/download/1180/1251/6774?inline=1)). Le Corbusier lo mise a punto tra il 1942 e il 1955 ([Zentrum Paul Klee](https://guide.zpk.org/it/artwork/6397)).
- 183 / 113 ≈ 1,62: l'ombelico divide la statura secondo φ.
- Il nostro range 160–200 cm ha il centro a 180 cm: l'uomo del Modulor sta quasi al centro, l'utente principale (178 cm) gli è vicino.

Nota di onestà scientifica: i corpi reali si avvicinano a φ solo in media e con molta variabilità. Per questo φ guida la forma, non le quote del capitolo antropometrico.

| ID | Requisito | Target | Pri |
| --- | --- | --- | --- |
| EST-01 | Profilo laterale leggibile come un'unica linea continua in M3 | — | S |
| EST-02 | Proporzioni libere in rapporto φ, con elenco di quali quote sono ergonomiche e quali auree | — | S |
| EST-03 | Separazione visibile tra culla e base | — | S |
| EST-04 | Meccanismi onesti: nascosti con cura o mostrati come parte del disegno, mai finti | — | S |
| EST-05 | Materiali che invecchiano con una patina invece di degradarsi | legno, alluminio anodizzato, lana, cuoio | S |
| EST-06 | Varianti di colore e finitura | — | C |

## Conflitti tra requisiti e trade-off

Nove coppie di requisiti si contraddicono; il design dovrà scegliere una strada per ciascuno. Due sono già risolti dalle decisioni del 29 novembre; il più pesante resta coprire 160–200 cm con 500 €.

| Conflitto | Requisiti in tensione | Strade possibili |
| --- | --- | --- |
| Coricarsi contro base compatta | REC-06 ↔ STR-03, MOB-06 | risolto: M4 esclusa; resta da verificare la stabilità di M3 con le gambe sollevate |
| Seduta alta M0 contro range normale | M0 ↔ SED-01 | risolto: M0 esclusa |
| Pieghevole contro rigida a 120 kg | MOB-04 ↔ STR-01, STR-03 | smontabile in moduli (MOB-01); piegare solo schienale e poggiatesta |
| Ruote libere contro sedia ferma | BAS-03 ↔ BAS-04, BAS-05 | ruote frenate a vuoto; blocco manuale per M4 |
| Rete traspirante contro comfort lungo e inverno | MIC-01 ↔ MIC-04, MIC-08 | rete elastomerica con bordo flottante; tessuto 3D; cover stagionale |
| Molte taglie di corpo contro costo e semplicità | tutte le regolazioni ↔ principio 5 | regolazione continua solo dove varia la persona; taglie S/L per seduta e schienale |
| Parti rimovibili contro rigidità e silenzio | BRA-01, TES-01 ↔ STR-07, MIC-07 | innesti conici con bloccaggio, senza giochi |
| Poggiagambe contro spazio per le gambe in M1 | GAM-01 ↔ GAM-04 | poggiagambe retrattile sotto la seduta, oppure pouf separato |
| Sezione aurea contro ergonomia | EST-02 ↔ SED, SCH, LOM | vince l'ergonomia; φ solo sulle quote libere |

Le taglie S/L sono l'equivalente di due build per piattaforme diverse invece di un flag a runtime: meno meccanica, meno costo, nessuna regolazione da sbagliare.

## Verifica e collaudo

Ogni requisito M ha almeno un test. I risultati vanno in una matrice requisito → componente → test, come una suite che deve restare verde a ogni nuova versione del prototipo.

| Test | Cosa verifica | Strumento | Requisiti |
| --- | --- | --- | --- |
| T1 Adattamento | tre corporature (160 cm/70 kg, 178/100, 200/120) in tutte le modalità | volontari o manichino 2D/3D | SED, LOM, TES, BRA, GAM |
| T2 Mappa di pressione | distribuzione su seduta e schienale dopo 30 minuti | tappetino di pressione, confronto con una sedia di riferimento | SAL-04, SAL-06 |
| T3 Microclima | temperatura e umidità all'interfaccia dopo 2 ore | sensori T/UR sotto le cosce e sulla schiena | MIC-01, MIC-03 |
| T4 Carichi e fatica | prove statiche, cadute, cicli di reclinazione | carichi BIFMA X5.11, banco di prova o laboratorio | STR-01, STR-04 |
| T5 Ribaltamento | stabilità in ogni modalità e posizione limite | carichi BIFMA X5.11 ed EN 1335 | STR-03, REC-06 |
| T6 Smontaggio | smontare e rimontare senza attrezzi, cronometrato | persona non addestrata | MOB-01, MOB-02, MAN-02 |
| T7 Comfort percepito | disagio per zona del corpo dopo 4 ore di lavoro | questionario Body Part Discomfort | SAL, MIC |
| T8 Rumore | nessun cigolio o scatto durante l'uso | stanza silenziosa, fonometro | MIC-07 |

## Domande aperte e prossimi passi

Le scelte che cambiano l'architettura sono fatte; restano tre verifiche minori, nessuna blocca il design.

**Decisioni del 29 novembre 2026**

- Primo prototipo per uso personale.
- Budget 500 €, aumentabile.
- Pavimenti in piastrelle e parquet.
- Mezzi: stampa 3D, falegnameria base, fablab o CNC su commissione; niente saldatura.
- M0 seduta alta esclusa: in piedi si lavora in piedi.
- M4 coricato escluso: basta il relax M3.
- Materiali al tatto: rete traspirante e tessuto 3D o lana.

- [ ] Spazio libero dietro la scrivania per reclinare, in cm.
- [ ] Parquet verniciato (sigillato) o oliato? Le ruote morbide possono macchiare il legno non sigillato.
- [ ] Verificare la revisione in vigore della BIFMA X5.1: una revisione annunciata portava la base a 275 lb (125 kg), che coprirebbe i 120 kg.

**Prossimi passi**

1. Rivedere le priorità e congelare la v0.1.
2. Design concettuale: confrontare tre architetture.
    1. Sedia da lavoro con culla separata, alla maniera della LC4.
    2. Sedia reclinabile integrata con poggiagambe retrattile.
    3. Sistema modulare: sedia da lavoro più pouf e poggiatesta agganciabili.
3. Scomposizione in componenti, ognuno legato ai requisiti che soddisfa.
4. Per ogni componente: forma, manutenzione, sostituzione, durata, resistenza, mobilità, contatto, tatto, aspetto, impatto ambientale.

## Fonti

- [EN 1335-1:2020, tabella delle dimensioni (NEN)](https://www.bureaustoel.nl/wp-content/uploads/2022/01/NEN-EN-1335-1-april-2020.pdf)
- [Micom: BIFMA X5.11 a confronto con X5.1](https://www.micomlab.com/micom-testing/bifma-x5-11/)
- [IISE: standard per sedute da ufficio e istituzionali](https://www.iise.org/uploadedFiles/Webcasts/Public/Office_Institutional_Seating_Standards.pdf)
- [NASA Spinoff: sedie ergonomiche e postura neutra](https://spinoff.nasa.gov/node/10006)
- [Makhsous et al., BMC Musculoskeletal Disorders, 2009](https://doi.org/10.1186/1471-2474-10-17)
- [Normand et al., J Can Chiropr Assoc, 2005](https://pmc.ncbi.nlm.nih.gov/articles/PMC1840018)
- [Cassina: scheda LC4](https://matisse.co.nz/media/fbmpmow1/004-lc4-noire_product-sheet.pdf)
- [Segalerba, Misura / Dismisura, FrancoAngeli 2024](https://series.francoangeli.it/index.php/oa/catalog/download/1180/1251/6774?inline=1)
- [Zentrum Paul Klee: Le Modulor](https://guide.zpk.org/it/artwork/6397)
