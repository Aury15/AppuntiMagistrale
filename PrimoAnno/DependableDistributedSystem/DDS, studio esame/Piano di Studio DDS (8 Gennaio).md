---
tags:
  - studio
  - piano-di-studio
  - dds
esame: 2027-01-08
ritmo: 2-2.5 ore/giorno
---

# Piano di Studio — Dependable Distributed Systems

> [!info] Riepilogo (Aggiornato al 18 dicembre)
> - **Data esame:** 8 gennaio 2027
> - **Giorni utili rimanenti:** 17 giorni (dal 18 dicembre al 7 gennaio, escluse le pause)
> - **Ritmo sostenibile:** 2–2,5 ore al giorno (blocchi brevi e mirati, senza sovraccarico)
> - **Giorni di pausa:** 24–26 dicembre, 1 gennaio
> - **Strategia:** Priorità ai concetti chiave, pseudocodici principali ed esercizi essenziali, lasciando 3 giorni finali alle simulazioni d'esame.

---

## Mappa del Materiale

### Modulo 1 — Sistemi Distribuiti & Fault Tolerance (Bonomi)
- Appunti completi: [[Dependable distributed system]]
- Appunti per argomenti: [[Distributed system]], [[Modelling distributed system]], [[Abstracting communication]], [[Time in distributed system]], [[Logical Clocks and Distributed Mutual Exclusion]]
- Esercizi: `EserciziBonomi/Exercises 1.pdf` .. `Exercises 4.pdf`, [[Scheda 1]]

### Modulo 2 — Blockchain, Consensus & Smart Contracts (Vitaletti)
- Appunti: [[DDS Vitaletti]] (sezioni 0–4), [[DDS part 2]]
- PDF / Slide: `DDS Vitaletti.pdf`, `Slide/DEP1`, `2. Blockchain Tech ingredients.pdf`, `3. Consensus.pdf`, `3.5 Safety and Liveness of Bitcoin (1).pdf`, `4. Smart Contracts_ Beyond transactions.pdf`

### Modulo 3 — Performance, Capacity Planning & Distributed Storage
- Appunti: [[DDS Vitaletti]] (sezioni 5–7), [[Lezioni post vitaletti]]
- Slide: `Slide/DEP2` (Capacity Planning), `Slide/DEP3` (Workload), `Slide/DEP4` (Operational Laws & Queueing Theory), `Slide/DDS-Lecture29-2026-2027.pdf`

### Prove d'Esame (`EserciziBonomi/EsamiPassati/`)
- `2016-06-17.pdf`, `2017-01-09.pdf`, `2017-07-20.pdf`, `2017-09-18.pdf`, `2017-10-11.pdf`, `2018-02-09.pdf`, `2018-06-14.pdf`, `2018-07-06.pdf`

---

## Come strutturare la giornata (3–4 ore)

1. **Blocco 1 (1h 45m):** Studio attivo della teoria (leggi, evidenzia definizioni/ipotesi dei modelli, riscrivi a parole tue gli algoritmi o le formule chiave).
2. **Pausa (15m)**
3. **Blocco 2 (1h 30m):** Esercizi mirati sull'argomento del giorno (o rielaborazione/ripasso senza guardare gli appunti).

---

## Fase 1 — Completamento Modulo 1: Sistemi Distribuiti (18 – 23 dicembre, 6 giorni)

- [x] **4 – 17 dic:** Introduzione, Dependability, Modello di sistema, Time & Logical Clocks (Lamport, Vector), Mutual Exclusion, Failure Detection, Leader Election, Broadcast Communications, Consensus (Crash-stop)
- [x] **Ven 18 dic (Oggi):** Paxos — meccanismi base e proprietà (Agreement, Validity, Termination)
- [x] **Sab 19 dic:** Ordered Communication
- [x] & Total Order Broadcast 
+ selezione da `Exercises 3.pdf`
- [ ] **Dom 20 dic:** Software Replication (Passive/Active) & Distributed Registers (`(1,N)`, `(N,N)`, regular/atomic)
- [ ] **Lun 21 dic:** Byzantine Processes & Registers in presence of Byzantine Processes
- [ ] **Mar 22 dic:** Consensus in presence of Byzantine Processes + selezione da `Exercises 4.pdf`
- [ ] **Mer 23 dic:** Ripasso veloce pseudocodici Modulo 1 + 1 esercizio d'esame passato (`2016-06-17.pdf` o `2017-01-09.pdf`) solo su Sistemi Distribuiti

---

## Fase 2 — Modulo 2: Blockchain, Consensus & Smart Contracts (27 – 31 dicembre, 5 giorni)

> [!success] Pausa Natale: 24, 25, 26 dicembre
> Stacca completamente e ricarica le energie senza sensi di colpa!

- [ ] **Dom 27 dic:** Intro DDS & Blockchain (`DDS Vitaletti.md` cap. 0) + Tech Ingredients: Hash, Block, Malleability, SegWit, Signatures, UTXO, Merkle Trees (cap. 1)
- [ ] **Lun 28 dic:** Consensus Foundations (Failure models, FLP, BFT) + PoW & PoS (cap. 2.1–2.6)
- [ ] **Mar 29 dic:** Algorand & DAG/IOTA Tangle (cap. 2.7–2.8) + Safety & Liveness of Bitcoin (cap. 3 + slide `3.5`)
- [ ] **Mer 30 dic:** Smart Contracts & Ethereum: State machine, Accounts, Nonces, World State, Merkle Patricia Trie (cap. 4.1–4.4)
- [ ] **Gio 31 dic:** EVM, Gas, Bytecode/ABI, Vulnerabilità (cap. 4.5–4.7) *(sessione leggera, poi serata libera)*

---

## Fase 3 — Modulo 3: Performance & Distributed Storage (2 – 4 gennaio, 3 giorni)

> [!success] Pausa Capodanno: 1 gennaio
> Riposo totale prima dello sprint finale.

- [ ] **Sab 2 gen:** Capacity Planning & Workload (`DEP2`, `DEP3`, cap. 5–6) + Operational Laws (Little, Utilization, Forced Flow, Bottleneck, cap. 7.1–7.2)
- [ ] **Dom 3 gen:** Queueing Theory: M/M/1, Kendall's Notation, M/M/k, Jackson Networks (cap. 7.3–7.5) + esercizi numerici essenziali
- [ ] **Lun 4 gen:** CAP Theorem, PACELC, Replication & Linearizability, Partition Management ([[Lezioni post vitaletti]], `DDS-Lecture29`)

---

## Fase 4 — Simulazioni d'Esame & Ripasso Finale (5 – 7 gennaio, 3 giorni)

- [ ] **Mar 5 gen:** Simulazione su `2017-07-20.pdf` e `2018-06-14.pdf` + lista lacune
- [ ] **Mer 6 gen:** Simulazione su `2018-07-06.pdf` + ripasso formule Performance e algoritmi chiave Modulo 1/2
- [ ] **Gio 7 gen:** **Ripasso leggero** (solo schemi, definizioni, formule su un foglio riassuntivo) e riposo la sera prima dell'esame!

---

## Obiettivo per oggi (7 dicembre)
- [ ] Completare Mutual Exclusion (Coordinator, Token, Quorum) e svolgere `Exercises 1.pdf` / [[Scheda 1]].
