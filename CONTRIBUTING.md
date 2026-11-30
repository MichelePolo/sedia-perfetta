# Regole del workspace

Il progetto si gestisce come un repository software: ogni documento ha un ID e una versione, ogni decisione è registrata, ogni analisi è riproducibile, ogni sessione lascia traccia.

## 1. Identificatori

| Prefisso | Tipo | Cartella |
| --- | --- | --- |
| SRS | specifiche dei requisiti | docs/requisiti/ |
| DES-nnn | documenti di design | docs/design/ |
| ADR-nnnn | decisioni di progetto | docs/adr/ |
| ANL-nnn | analisi e modelli | docs/analisi/ + modelli/ |
| RES-nnn | ricerche (prezzi, fornitori, fonti) | docs/ricerche/ |
| ACQ-nnn | piani di acquisto | docs/acquisti/ + distinta/ |
| COS-nnn | istruzioni di costruzione dei pezzi | docs/costruzione/ |
| MON-nnn | istruzioni di montaggio | docs/costruzione/ |
| COL-nnn | collaudo e prove | docs/costruzione/ |
| Snn | sessioni di lavoro | sessioni/ |

I requisiti hanno ID `AREA-nn` (es. `SED-01`) e non si rinumerano mai: un requisito eliminato resta con priorità W e una nota.

I pezzi hanno ID `PZ-<modulo>-nn` (es. `PZ-SED-01`), le righe della distinta `A-nn`. Le quote dei pezzi stanno solo in `cad/parametri.py`: disegni e verifiche si rigenerano da lì, mai ritoccati a mano.

## 2. Versioni

Versioni semantiche, per il progetto e per ogni documento:

- **MAJOR**: cambia l'architettura o un requisito con priorità M.
- **MINOR**: nuove sezioni, decisioni o analisi.
- **PATCH**: correzioni che non cambiano il significato.

Ogni versione del progetto ha un tag git (`v0.3.0`) e una voce in CHANGELOG.md.

## 3. Documenti vivi e istantanee

I documenti vivi sono artefatti Docs su claude.ai: lì si modifica e si commenta. A ogni versione rilasciata se ne salva un'istantanea markdown nel workspace (`SRS-v0.2.md`) e si aggiorna `docs/ARTIFACTS.md` con la revisione Docs corrispondente. Le istantanee vecchie non si cancellano.

## 4. Decisioni (ADR)

Ogni scelta che restringe il progetto è un ADR: contesto, decisione, conseguenze. Stati: **Proposta** (suggerita, non confermata), **Accettata** (confermata da Michele), **Superata** (con link all'ADR che la sostituisce). Gli ADR non si cancellano e non si riscrivono: si superano.

## 5. Analisi riproducibili

Il codice sta in `modelli/`. Risultati (JSON) e figure si rigenerano lanciando lo script, mai ritoccati a mano. Il rapporto ANL cita la versione dello script e i numeri del JSON.

## 6. Ricerche datate

Prezzi, disponibilità e fonti cambiano: ogni RES riporta la data di consultazione e i link. Un prezzo senza data non entra nei documenti.

## 7. Sessioni

Ogni sessione di lavoro lascia un log in `sessioni/AAAA-MM-GG_Snn.md`: richieste di Michele (testuali), decisioni, output prodotti, versioni toccate.

## 8. Commit e changelog

- Messaggi convenzionali: `docs:`, `feat:` (nuovo modulo o concetto), `analysis:`, `research:`, `fix:`, `chore:`.
- CHANGELOG nel formato Keep a Changelog: Aggiunto, Modificato, Corretto, Rimosso.

## 9. Persistenza

- Fonte di verità: il repository git in `~/Documenti/Workspaces/sedia-perfetta`, con remoto `github.com/MichelePolo/sedia-perfetta`.
- Claude lavora e fa commit direttamente nella cartella collegata; il push su GitHub lo fa Michele, finché la sessione non ha accesso al remoto.
- Copia speculare dei testi nel progetto claude.ai "Sedia Perfetta", cartella `sedia-perfetta/`, aggiornata a ogni versione: serve alle sessioni senza il computer, per esempio dal telefono.
- I documenti vivi restano su claude.ai (registro in `docs/ARTIFACTS.md`).
