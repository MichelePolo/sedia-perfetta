# Sedia Perfetta

Workspace di progetto per una sedia da ufficio e lettura per persone da 160 a 200 cm e da 70 a 120 kg: comoda per 8–10 ore, riparabile pezzo per pezzo, con un primo prototipo da 500 € (aumentabile).

**Versione corrente: v0.5.0 — 2026-11-30**

Repository: `~/Documenti/Workspaces/sedia-perfetta`, remoto [github.com/MichelePolo/sedia-perfetta](https://github.com/MichelePolo/sedia-perfetta).

## Stato

| Fase | Contenuto | Stato |
| --- | --- | --- |
| 1. Specifiche | SRS v0.2, requisiti con ID e priorità MoSCoW | in revisione |
| 2. Design concettuale | DES-001 v0.3: architetture B (culla a dondolo) e C (ibrida) in parallelo; molle di B dimensionate | in corso |
| 3. Scomposizione in componenti | DES-002: 8 moduli comuni, C, B; 23 disegni DXF, 7 file di stampa | prima versione |
| 4. Soluzioni per componente | DES-002, ANL-003, ACQ-001, COS-001, MON-001/002, COL-001 | C pronta da costruire; B rev. A da provare sul modello 1:1 |

Prossimo passo: comprare il meccanismo di C (o la sedia donatrice), misurarne l'interasse, poi fresare e montare C (ACQ-001, MON-001).

## Struttura

```
sedia-perfetta/
├── README.md                 questo file: stato e indice
├── CHANGELOG.md              storia delle versioni
├── CONTRIBUTING.md           regole del workspace
├── docs/
│   ├── ARTIFACTS.md          registro dei documenti vivi su claude.ai
│   ├── requisiti/            istantanee delle specifiche (SRS)
│   ├── design/               istantanee del design + figure
│   ├── adr/                  decisioni di progetto (ADR)
│   ├── analisi/              rapporti di analisi (ANL)
│   ├── ricerche/             ricerche datate: prezzi, fornitori, fonti (RES)
│   ├── acquisti/             piani di acquisto (ACQ)
│   └── costruzione/          costruzione, montaggio, collaudo (COS, MON, COL)
├── cad/                      quote, generatore di disegni, DXF, STL, tavole
├── distinta/                 distinta base (CSV)
├── modelli/
│   ├── culla_b/              modello cinematico e statico di B (Python)
│   ├── molla_b/              dimensionamento delle molle di B (Python)
│   └── strutture/            verifiche strutturali (Python)
└── sessioni/                 log delle sessioni di lavoro
```

## Documenti principali

| ID | Documento | Versione | File |
| --- | --- | --- | --- |
| SRS | Specifiche dei requisiti | 0.2.0 | [docs/requisiti/SRS-v0.2.md](docs/requisiti/SRS-v0.2.md) |
| DES-001 | Design concettuale B e C | 0.3.0 | [docs/design/DES-001-v0.3.md](docs/design/DES-001-v0.3.md) |
| DES-002 | Componenti e soluzioni costruttive | 1.0.0 | [docs/design/DES-002-componenti.md](docs/design/DES-002-componenti.md) |
| ANL-001 | Cinematica e statica della culla B | 1.0.0 | [docs/analisi/ANL-001-cinematica-culla-B.md](docs/analisi/ANL-001-cinematica-culla-B.md) |
| ANL-002 | Molle della culla B | 1.1.0 | [docs/analisi/ANL-002-molle-culla-B.md](docs/analisi/ANL-002-molle-culla-B.md) |
| ANL-003 | Verifiche strutturali | 1.0.0 | [docs/analisi/ANL-003-verifiche-strutturali.md](docs/analisi/ANL-003-verifiche-strutturali.md) |
| RES-001 | Prezzi dei ricambi standard | 1.0.0 | [docs/ricerche/RES-001-prezzi-ricambi.md](docs/ricerche/RES-001-prezzi-ricambi.md) |
| RES-002 | Molle per la culla B | 0.2.1 | [docs/ricerche/RES-002-molle.md](docs/ricerche/RES-002-molle.md) |
| ACQ-001 | Piano di acquisto e distinta | 1.0.0 | [docs/acquisti/ACQ-001-piano-acquisti.md](docs/acquisti/ACQ-001-piano-acquisti.md), [distinta/distinta.csv](distinta/distinta.csv) |
| COS-001 | Costruzione dei pezzi | 1.0.0 | [docs/costruzione/COS-001-costruzione.md](docs/costruzione/COS-001-costruzione.md) |
| MON-001 | Montaggio di C | 1.0.0 | [docs/costruzione/MON-001-montaggio-C.md](docs/costruzione/MON-001-montaggio-C.md) |
| MON-002 | Montaggio di B (rev. A) | 1.0.0 | [docs/costruzione/MON-002-montaggio-B.md](docs/costruzione/MON-002-montaggio-B.md) |
| COL-001 | Collaudo e prove | 1.0.0 | [docs/costruzione/COL-001-collaudo.md](docs/costruzione/COL-001-collaudo.md) |
| ADR | Registro delle decisioni | 10 voci | [docs/adr/README.md](docs/adr/README.md) |

I documenti vivi (modificabili e commentabili) sono su claude.ai: link in [docs/ARTIFACTS.md](docs/ARTIFACTS.md).

## Regole

Versioni, nomi dei file, ADR, log di sessione e changelog seguono [CONTRIBUTING.md](CONTRIBUTING.md).
