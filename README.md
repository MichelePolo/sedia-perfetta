# Sedia Perfetta

Workspace di progetto per una sedia da ufficio e lettura per persone da 160 a 200 cm e da 70 a 120 kg: comoda per 8–10 ore, riparabile pezzo per pezzo, con un primo prototipo da 500 € (aumentabile).

**Versione corrente: v0.4.0 — 2026-11-30**

Repository: `~/Documenti/Workspaces/sedia-perfetta`, remoto [github.com/MichelePolo/sedia-perfetta](https://github.com/MichelePolo/sedia-perfetta).

## Stato

| Fase | Contenuto | Stato |
| --- | --- | --- |
| 1. Specifiche | SRS v0.2, requisiti con ID e priorità MoSCoW | in revisione |
| 2. Design concettuale | DES-001 v0.3: architetture B (culla a dondolo) e C (ibrida) in parallelo; molle di B dimensionate | in corso |
| 3. Scomposizione in componenti | — | da iniziare |
| 4. Soluzioni per componente | — | da iniziare |

Prossimo passo: chiedere i due preventivi delle molle (RES-002), verificarne gli ingombri in CAD, poi il modello 1:1 di B.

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
│   └── ricerche/             ricerche datate: prezzi, fornitori, fonti (RES)
├── modelli/
│   ├── culla_b/              modello cinematico e statico di B (Python)
│   └── molla_b/              dimensionamento delle molle di B (Python)
└── sessioni/                 log delle sessioni di lavoro
```

## Documenti principali

| ID | Documento | Versione | File |
| --- | --- | --- | --- |
| SRS | Specifiche dei requisiti | 0.2.0 | [docs/requisiti/SRS-v0.2.md](docs/requisiti/SRS-v0.2.md) |
| DES-001 | Design concettuale B e C | 0.3.0 | [docs/design/DES-001-v0.3.md](docs/design/DES-001-v0.3.md) |
| ANL-001 | Cinematica e statica della culla B | 1.0.0 | [docs/analisi/ANL-001-cinematica-culla-B.md](docs/analisi/ANL-001-cinematica-culla-B.md) |
| ANL-002 | Molle della culla B | 1.0.0 | [docs/analisi/ANL-002-molle-culla-B.md](docs/analisi/ANL-002-molle-culla-B.md) |
| RES-001 | Prezzi dei ricambi standard | 1.0.0 | [docs/ricerche/RES-001-prezzi-ricambi.md](docs/ricerche/RES-001-prezzi-ricambi.md) |
| RES-002 | Molle per la culla B | 0.2.0 | [docs/ricerche/RES-002-molle.md](docs/ricerche/RES-002-molle.md) |
| ADR | Registro delle decisioni | 8 voci | [docs/adr/README.md](docs/adr/README.md) |

I documenti vivi (modificabili e commentabili) sono su claude.ai: link in [docs/ARTIFACTS.md](docs/ARTIFACTS.md).

## Regole

Versioni, nomi dei file, ADR, log di sessione e changelog seguono [CONTRIBUTING.md](CONTRIBUTING.md).
