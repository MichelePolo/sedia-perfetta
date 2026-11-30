# ADR-0004 — Sviluppare B e C in parallelo su moduli e interfacce comuni

- Stato: Accettata (scelta delle architetture); Proposta (strategia delle interfacce comuni)
- Data: 2026-11-29
- Documento: DES-001

## Contesto
Tra tre architetture proposte (A sedia donatrice migliorata, B culla a dondolo, C ibrida), Michele ha scelto: "C e B. Procediamo in parallelo."

## Decisione
- B e C condividono tutto ciò che tocca il corpo: sei moduli (seduta, schienale, lombare, poggiatesta, braccioli, pouf) e cinque interfacce (IF-1 piastra di seduta, IF-2 attacco schienale, IF-3 binario lombare, IF-4 stelo poggiatesta, IF-5 attacco braccioli).
- Cambia solo il blocco sotto la seduta: in C un meccanismo sincronizzato comprato, in B un binario ad arco con rulli, molla e tirante.
- Come un'interfaccia software con due implementazioni.

## Conseguenze
- Il lavoro più grande (moduli) si fa una volta sola.
- C arriva prima a una sedia usabile; B matura in parallelo.
- Le interfacce IF-1 e IF-2 vanno disegnate in modo che accettino entrambe le implementazioni.
