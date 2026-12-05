---
tags:
  - studio
  - piano-di-studio
  - dds
esame: 2027-01-08
ritmo: 3-4 ore/giorno
---

# Piano di Studio — Dependable Distributed Systems

> [!info] Riepilogo
> - **Data esame:** 8 gennaio 2027
> - **Giorni utili di studio:** 30 giorni (dal 4 dicembre al 7 gennaio)
> - **Ritmo:** 3–4 ore al giorno (~90–120 ore totali)
> - **Giorni di pausa:** 24–26 dicembre, 31 dicembre – 1 gennaio
> - **Livello di partenza:** Da zero → strategia **teoria + esercizi in parallelo**, lasciando gli ultimi 6 giorni alle simulazioni d'esame.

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

## Fase 1 — Modulo 1: Sistemi Distribuiti (4 – 15 dicembre, 12 giorni)

- [x] **Gio 4 dic:** Introduzione, Dependability, Modello di sistema e astrazione della comunicazione (`Dependable distributed system.md` fino a *Abstracting communication*)
- [ ] Poco del time
- [ ] **Ven 5 dic:** Tempo fisico e logico, Logical Clocks (Lamport, Vector Clocks) e Mutual Exclusion (`Time in distributed systems`, `Logical Clocks...`) + inizia `Exercises 1.pdf` / [[Scheda 1]]
- [ ] **Sab 6 dic:** Coordinator, Token e Quorum Algorithms per Mutual Exclusion + completa `Exercises 1.pdf`
- [ ] **Dom 7 dic:** Failure Detection & Leader Election + inizia `Exercises 2.pdf`
- [ ] **Lun 8 dic:** Broadcast Communications (Best-effort, Reliable, Uniform) & Probabilistic Broadcast + completa `Exercises 2.pdf`
- [ ] **Mar 9 dic:** Consensus (Crash-stop) & Paxos — prima passata sui meccanismi e proprietà (Agreement, Validity, Termination)
- [ ] **Mer 10 dic:** Ordered Communication & Total Order Broadcast + `Exercises 3.pdf` (prima parte)
- [ ] **Gio 11 dic:** Software Replication (Passive/Active) & Distributed Registers (`(1,N)`, `(N,N)`, regular/atomic) + completa `Exercises 3.pdf`
- [ ] **Ven 12 dic:** Byzantine Processes & Registers in presence of Byzantine Processes
- [ ] **Sab 13 dic:** Consensus in presence of Byzantine Processes + inizia `Exercises 4.pdf`
- [ ] **Dom 14 dic:** Completa `Exercises 4.pdf` + rivedi tutti gli pseudocodici di Modulo 1
- [ ] **Lun 15 dic:** **Check Modulo 1:** Prova a svolgere 1 tema d'esame passato (`2016-06-17.pdf` o `2017-01-09.pdf`) solo sulla parte di Sistemi Distribuiti per capire il livello richiesto

---

## Fase 2 — Modulo 2: Blockchain, Consensus & Smart Contracts (16 – 23 dicembre, 8 giorni)

- [ ] **Mar 16 dic:** Intro DDS & Blockchain (`DDS Vitaletti.md` cap. 0) + Blockchain Tech Ingredients: Hash, Block structure, Malleability, SegWit (cap. 1.1–1.4)
- [ ] **Mer 17 dic:** Tech Ingredients: Digital Signatures, UTXO Model, Node Types, Merkle Trees & Proofs, CBDCs (cap. 1.5–1.9)
- [ ] **Gio 18 dic:** Consensus Foundations: Failure models, Sync Consensus, FLP Impossibility, BFT & limits (cap. 2.1–2.4)
- [ ] **Ven 19 dic:** Proof-of-Work (PoW / Nakamoto Consensus) & Proof-of-Stake (PoS) (cap. 2.5–2.6)
- [ ] **Sab 20 dic:** Algorand (Committee selection — vedi anche [[DDS part 2]]) & DAG-based DLTs / IOTA Tangle (cap. 2.7–2.8)
- [ ] **Dom 21 dic:** Safety and Liveness of Bitcoin: Dependability mapping & formal proof intuition (cap. 3 + slide `3.5`)
- [ ] **Lun 22 dic:** Smart Contracts & Ethereum: State machine, Accounts, Nonces, Transactions, World State & Merkle Patricia Trie (cap. 4.1–4.4)
- [ ] **Mar 23 dic:** EVM, Gas, Bytecode/ABI, Vulnerabilità (cap. 4.5–4.7) + **ripasso lampo Modulo 2** prima della pausa

> [!success] Pausa Natale: 24, 25, 26 dicembre
> Stacca completamente per ricaricare le energie!

---

## Fase 3 — Modulo 3: Performance & Distributed Storage (27 – 30 dicembre, 4 giorni)

- [ ] **Dom 27 dic:** Capacity Planning (SLAs, SLOs, SLIs, Elasticity & Scalability) + Modeling the Workload (`DDS Vitaletti.md` cap. 5–6, slide `DEP2`, `DEP3`)
- [ ] **Lun 28 dic:** Operational Laws (Little's Law, Utilization Law, Forced Flow, Interactive Response Time, Bottleneck) (`DDS Vitaletti.md` cap. 7.1–7.2, slide `DEP4`)
- [ ] **Mar 29 dic:** Queueing Theory: M/M/1, Kendall's Notation, M/M/k, Open Jackson & Closed Networks (cap. 7.3–7.5) + esercizi numerici sulle formule
- [ ] **Mer 30 dic:** CAP Theorem, PACELC, Replication & Linearizability, Partition Management & Recovery ([[Lezioni post vitaletti]], `DDS-Lecture29`)

> [!success] Pausa Capodanno: 31 dicembre – 1 gennaio
> Riposo prima dello sprint finale.

---

## Fase 4 — Simulazioni d'Esame & Ripasso Finale (2 – 7 gennaio, 6 giorni)

- [ ] **Sab 2 gen:** Simulazione cronometrata su `2017-07-20.pdf` e `2017-09-18.pdf` + correzione e lista lacune
- [ ] **Dom 3 gen:** Ripasso mirato sulle lacune emerse + simulazione su `2017-10-11.pdf`
- [ ] **Lun 4 gen:** Simulazione su `2018-02-09.pdf` e `2018-06-14.pdf` + ripasso algoritmi di consenso/registri/Paxos
- [ ] **Mar 5 gen:** Simulazione su `2018-07-06.pdf` + ripasso Blockchain/Bitcoin Safety & Liveness + Ethereum/Gas
- [ ] **Mer 6 gen:** Ripasso formule Performance (Operational Laws, M/M/1, M/M/k, Jackson) + CAP/PACELC + errori frequenti degli esami
- [ ] **Gio 7 gen:** **Ripasso leggero** (solo schemi, definizioni, formule su un foglio riassuntivo) e riposo la sera prima dell'esame!

---

## Obiettivo per oggi (3 dicembre)
- [ ] Dare una prima sfogliata a `2018-07-06.pdf` (15 minuti, senza provare a risolverlo) solo per vedere com'è strutturato l'esame e che tipo di domande fa.
