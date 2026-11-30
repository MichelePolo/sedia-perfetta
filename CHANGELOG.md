# Changelog

Formato [Keep a Changelog](https://keepachangelog.com/it/1.1.0/), versioni semantiche.

## [0.5.0] — 2026-11-30

### Aggiunto
- DES-002: scomposizione in componenti (codici PZ), interfacce IF-1…IF-5 risolte, soluzioni per modulo su design, manutenzione, sostituzione, durata, resistenza, mobilità, contatto, tatto, aspetto, ambiente; C completa, B rev. A.
- `cad/`: quote in `parametri.py`, generatore `genera.py` 1.0.0, 23 DXF, 7 STL, tavole, nesting, verifica d'ingombro di B.
- ANL-003 e `modelli/strutture/verifiche.py` 1.0.0: statica di B lungo la corsa, altezze della seduta, 16 verifiche tutte con coefficiente ≥ 2.
- ACQ-001 e `distinta/distinta.csv`: prima sedia (comuni + C) circa 490 € con il percorso economico, circa 800 € nuova; B circa 570 € in più.
- COS-001 costruzione, MON-001 montaggio di C, MON-002 montaggio di B, COL-001 collaudo.
- ADR-0009 (prima C, due percorsi di spesa) e ADR-0010 (B rev. A), proposte.
- CONTRIBUTING: prefissi ACQ, COS, MON, COL e codici dei pezzi.

### Modificato
- ANL-002 1.1.0 e `molla_b.py` 1.1.0: vincoli d'ingombro reali; molle da 705 N, attacco C a (−10,8; −17,9) cm, l'arco copre 88–120 kg.
- ADR-0008 rivista con i nuovi valori; RES-002 0.2.1 con la forza di 705 N.
- README, registro ADR, sessione S02.

### Corretto
- ANL-002 1.0 supponeva il fondo della seduta a −14 cm e A libero di stare dentro il cerchio del pattino: la copertura 70–120 kg non era realizzabile.

## [0.4.0] — 2026-11-30

### Aggiunto
- ANL-002: dimensionamento delle molle di B (`modelli/molla_b/molla_b.py` 1.0.0), con risultati JSON e due figure.
- ADR-0008: due molle a gas da 730 N, una bloccabile, attacco sulla sella su un arco a scatti per 70–120 kg (proposta).
- DES-001 v0.3: istantanea `docs/design/DES-001-v0.3.md`.

### Modificato
- RES-002 v0.2.0: molle bloccabili, attrito, sblocco a cavo, distinta con prezzi; restano due preventivi.
- DES-001 v0.3 (documento vivo, revisione 20): sezione B con le molle, blocco nella molla invece del freno sui rulli, confronto e piano aggiornati.
- ADR-0007: nota di rimando ad ADR-0008.
- README, registro ADR, registro artefatti, sessione S02.

## [0.3.1] — 2026-11-30

### Modificato
- CONTRIBUTING: la fonte di verità è il repository sul computer, con remoto GitHub; il progetto claude.ai ne è la copia speculare.
- README: versione 0.3.1.
- Sessione S02: aggiunto il collegamento della cartella sul computer.

## [0.3.0] — 2026-11-30

### Aggiunto
- ANL-001: modello cinematico e statico della culla B (`modelli/culla_b/culla_b.py`), con risultati JSON e figure.
- ADR-0006: geometria corretta di B (centro del binario in O davanti all'anca, schienale incernierato in H).
- ADR-0007: regolazione della molla di B spostando il braccio di leva (proposta).
- RES-002: ricerca sulle molle per B (bozza, interrotta e da completare).
- Workspace versionato: README, CONTRIBUTING, CHANGELOG, registro ADR, registro artefatti, log di sessione.

### Modificato
- DES-001 v0.2: sezione B riscritta con la geometria del modello; disegno di B v2; confronto e piano aggiornati.
- SRS v0.2: titolo del documento vivo aggiornato alla versione.

### Corretto
- Concetto iniziale di B (centro del binario nel punto H): con un tirante a terra lo schienale restava bloccato e l'angolo tronco-cosce si chiudeva da 100° a 85°.

## [0.2.0] — 2026-11-29

### Aggiunto
- Decisioni sul prototipo: uso personale, budget 500 € aumentabile, pavimenti in piastrelle e parquet, mezzi di produzione, materiali al tatto (ADR-0002).
- Esclusione di seduta alta M0 e coricato M4 (ADR-0003).
- RES-001: prezzi indicativi dei ricambi standard.
- DES-001 v0.1: design concettuale di B e C, moduli e interfacce comuni (ADR-0004), serie aurea su a = 44 cm (ADR-0005), tre disegni.

### Modificato
- SRS v0.2: vincoli del prototipo e tabella di budget; M0, M4 e REC-06 a priorità W; STR-02 a C; ruote di tipo W; conflitti risolti; domande aperte aggiornate.

## [0.1.0] — 2026-11-29

### Aggiunto
- SRS v0.1: visione, utenti e modalità d'uso, antropometria, requisiti per sottosistema, salute, microclima, struttura, mobilità, manutenzione, materiali, estetica, conflitti, collaudo, domande aperte.
- Proposta "smontabile invece di pieghevole" (ADR-0001).

---

Nota: il repository è nato con la v0.3.0. La storia delle versioni 0.1.0 e 0.2.0 è ricostruita da questo changelog e dai log in `sessioni/`.
