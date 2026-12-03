---
cssclasses:
  - dds-notes
tags:
  - DDS
  - CAP
  - PACELC
  - Replication
  - Linearizability
  - Consistency
---

# CAP Theorem & Distributed Storage (Lecture 29)

## Table of Contents
1. [[#1. From Centralized to Distributed Storage]]
2. [[#2. Replication & Linearizability]]
3. [[#3. The CAP Theorem & PACELC]]
4. [[#4. Partition Management & Recovery]]

---

# 1. From Centralized to Distributed Storage

Over the decades, computing architectures evolved from **mainframe-based information systems**, through early military internet systems, **client-server** architectures, **web-services**, **peer-to-peer** networks, **wireless/mobile ad-hoc networks**, and finally **cloud computing platforms**.

Historically, **Relational Database Management Systems (RDBMS)** served as the mainstay of enterprise applications. However, the rise of web-based applications—especially public-facing e-commerce sites—introduced massive traffic spikes. Initially, developers placed caching layers (like `memcached`) in front of RDBMSs, but when datasets grew too large for a single machine (**scaling up** hit physical limits), **scaling out (horizontal scaling)** became necessary—even though RDBMSs were not originally designed to be distributed.

## Way to Scale RDBMS
1. **Master/Slave Replication**:
   - All writes go to the **master**; all reads are served by replicated **slave** databases.
   - *Drawbacks*: critical reads may return stale/incorrect data if writes have not yet propagated to slaves, and very large datasets still strain the master, which must duplicate everything to slaves.
2. **Sharding (Partitioning)**:
   - Splits data across multiple independent shards, scaling well for both reads and writes.
   - *Drawbacks*: **not transparent**—the application must be partition-aware; you lose cross-shard joins and **referential integrity** across partitions.
3. **Multi-Master Replication & NoSQL-style Trade-offs**:
   - **Multi-master replication** allows writes on multiple nodes.
   - Other scaling techniques include **INSERT-only** workloads (avoiding `UPDATE`/`DELETE`), **denormalizing** data to eliminate `JOIN`s and reduce query time, and **in-memory databases**.

---

# 2. Replication & Linearizability

## 2.1 Replication Model & Requirements

In a replicated shared-data system, $N$ clients $c_1, c_2, \dots, c_n$ access a set $X$ of objects (tables, tuples, etc.), where each object $x \in X$ has an internal state and a set of operations defining its semantics. To scale and tolerate failures, each object $x$ is implemented by a set of physical copies $\{x_1, x_2, \dots, x_m\}$ called **replicas**, located on different physical machines.

![[DDS_L29_12_replication_model.png]]

Replication must satisfy two core requirements:
- **Transparency**: clients must have the illusion of interacting with a single logical object, without changing object interfaces.
- **Consistency**: operations must produce results as if they were executed on a single object.

## 2.2 Consistency Criteria: Linearizability

In a **sequential system**, only one process interacts with an object at any time, and operations are specified by preconditions and postconditions. In a **concurrent system**, multiple clients access the object simultaneously, requiring coordination of concurrent updates.

> [!definition] Linearizability
> **Linearizability** specifies how a concurrent object must behave with respect to its sequential specification:
> - Clients have the illusion of interacting with a **unique physical object** even under concurrency.
> - Each operation appears to take effect atomically at a single point in time, producing the same effect as if executed in isolation.
> - The real-time order between non-overlapping sequential operations is **preserved**.

## 2.3 Basic Replication Techniques: Passive vs. Active

Two classical protocols implement replication:
1. **Passive Replication (Primary–Backup)**:
   - Clients send requests only to the **Primary** replica.
   - The Primary executes the operation, propagates the state `update` to all **Backup** replicas, waits for their `Ack`s, and then returns the response `ok (res)` to the client.
2. **Active Replication**:
   - Clients broadcast the invocation to **all replicas** simultaneously; every replica executes the operation independently and returns the result.

![[DDS_L29_17_passive_replication.png]]
![[DDS_L29_18_active_replication.png]]

---

# 3. The CAP Theorem & PACELC

## 3.1 Fundamental Properties & Theorem Statement

In a **networked shared-data system**, three properties are fundamental:
- **Consistency (C)**: informally, *"every request receives the right response"* (e.g., reading your Amazon shopping list returns all previously added items). Formally, this corresponds to **linearizability** (single-copy consistency).
- **Availability (A)**: informally, *"each request eventually receives a non-error response"* from every non-failing node.
- **Tolerance to Network Partitions (P)**: *"servers can be partitioned into multiple groups that cannot communicate with one another"* (arbitrary message loss between groups).

> [!important] The CAP Theorem (Brewer 2000; Gilbert & Lynch 2002)
> Of the three properties of shared-data systems—**Consistency (C)**, **Availability (A)**, and **tolerance to network Partitions (P)**—at most **two** can be simultaneously guaranteed at any given moment in time.

**Proof Intuition:** Suppose a client writes `Write(v1, A)` to a replica on one side of a network partition, and another client issues `Read(A)` on the other side. Because no messages can cross the partition, the second side must either:
- **Return a response immediately** (preserving **Availability**, but risking stale data $\to$ sacrificing **Consistency**), or
- **Block / refuse the request** until the partition heals (preserving **Consistency**, but sacrificing **Availability**).

![[DDS_L29_22_cap_proof.png]]

## 3.2 The CAP Triangle: CA, AP, and CP Systems

Every distributed system is often categorized along one side of the **CAP triangle** (with the corollary that at a **consistency boundary**, a system must choose between **A** and **P**):

![[DDS_L29_23_cap_triangle.png]]

1. **CA — Forfeit Partitions**:
   - *Examples*: single-site databases, cluster databases, LDAP, fiefdoms.
   - *Traits*: two-phase commit (2PC), cache validation protocols.
   - *Note*: Only possible inside a tightly coupled boundary where partitions are assumed not to happen. Because scaling out requires distributing resources over a network, **P is not really optional—it is a necessity**, leaving the real choice between **C** and **A** (and in practice, many web systems favor **A** over **C**).
2. **CP — Forfeit Availability**:
   - *Examples*: distributed databases, distributed locking, majority/quorum protocols.
   - *Traits*: pessimistic locking, making **minority partitions unavailable** so consistency is never violated.
3. **AP — Forfeit Consistency**:
   - *Examples*: Coda, Web caching, DNS, emissaries.
   - *Traits*: optimistic execution, expirations/leases, conflict resolution.

**Consistency Boundary Summary:** Within a single cluster (no partitions), you can have both C and A. Operating systems and networking favor A over C; traditional databases favor C over A; wide-area databases and disconnected clients cannot have both.

## 3.3 CAP, ACID, and BASE

Modern large-scale AP systems often follow the **BASE** philosophy instead of strict **ACID**:
- **BASE** (*Basically Available, Soft State, Eventually Consistent*):
  - **Basically Available**: the system remains available most of the time, even if some subsystems are temporarily unavailable.
  - **Soft State**: data may be volatile/transient, with persistence or refresh partially managed by the user/client.
  - **Eventually Consistent**: if no new updates arrive, all replicas **eventually converge** to a consistent state.

The mapping between **ACID** and **CAP** is nuanced:
- **Atomicity** (all-or-nothing) is always ensured locally.
- **Consistency** in ACID refers to preserving data-model invariants/constraints, whereas **C** in CAP refers to **single-copy (linearizable) consistency**.
- **Isolation (Integrity)** in ACID (non-interfering transactions) is deeply tied to CAP: strict isolation can be ensured in **at most one partition**.
- **Durability** (committed updates survive failures) is largely independent of CAP.

## 3.4 Why "2 out of 3" Is Misleading & PACELC

Viewing CAP as a rigid static choice of "pick 2 out of 3 forever" is misleading for three reasons:
1. **Partitions are rare events**: during **normal periods** (no partition), a system **can achieve both C and A**! CAP only forces a choice between C and A *while a partition is active*; once the partition heals, corrective actions restore normal operation.
2. **Systems evolve over time**: depending on the specific service, data item, or partition, the choice of which property to sacrifice can vary dynamically.
3. **C, A, and P are continuums**: there are many intermediate levels of consistency (ACID vs. BASE), availability, and partition severity.

![[DDS_L29_34_cap_normal_vs_partition.png]]

### Consistency/Latency Trade-Off & PACELC
If CAP only applies during rare partitions, why do so many systems weaken Consistency even during normal operation? Because **CAP omits Latency**, yet latency is the driving force in practice:
1. Modern systems require **High Availability** $\to$ data must be **Replicated**.
2. Replication requires **Consistency** maintenance $\to$ stronger consistency requires synchronous communication $\to$ **higher Latency**.

![[DDS_L29_38_consistency_latency.png]]

> [!important] The PACELC Theorem (Abadi)
> **PACELC** (*"pass-elk"*): **If there is a Partition (P)**, how does the system trade off **Availability (A)** and **Consistency (C)**; **Else (E)**, when running normally without partitions, how does the system trade off **Latency (L)** and **Consistency (C)**?

---

# 4. Partition Management & Recovery

Handling a network partition requires three phases: **Partition Detection**, **Activating Partition Mode**, and **Partition Recovery**.

![[DDS_L29_41_partition_mgmt.png]]

## 4.1 Partition Detection & Partition Mode

Because nodes cannot instantaneously distinguish a slow link from a broken one, systems rely on **timeouts** to keep live. When a timeout expires, the system must decide whether a partition is occurring:
- Concluding **"YES, partition"** and proceeding risks **Consistency loss** (if it was just a slow message).
- Concluding **"NO, keep waiting"** risks **Availability loss**.

![[DDS_L29_42_partition_detection.png]]

Crucially, **partition detection is not global**: one part of the system may detect a partition while another does not, leaving different processes in different modes (*partition mode* vs. *normal mode*).

Upon entering **Partition Mode**, the system may either block risky operations or allow a safe subset of operations to proceed. Choosing which operations can proceed is hard and depends on the **severity of invariant violations**:
- *Easy to compensate*: e.g., unique key violations in a DB (can be resolved by merging or updating keys).
- *Hard to compensate*: e.g., double-booking an airplane seat (requires human compensation; every operation must be logged for future reprocessing).

## 4.2 Partition Recovery: Version Vectors, CRDTs & Compensation

Once the partition heals, logs from different partitions are reconciled using two main strategies:

### Strategy 1: Rollback & Replay with Version Vectors
A **Version Vector** maintains one logical timestamp entry per node updating the state, tagging each logged operation with `<nodeId, timeStamp>`. Given two version vectors $A$ and $B$:
- $A$ is **causally newer** than $B$ ($B \to A$) if $\forall i,\; ts_i(B) \le ts_i(A)$ and $\exists j:\; ts_j(B) < ts_j(A)$.
- Otherwise, $A$ and $B$ are **concurrent** ($A \parallel B$), meaning they are **potentially inconsistent** and raise a conflict that must be re-ordered or resolved manually.

![[DDS_L29_47_version_vectors.png]]

Version vectors allow systems focused on low latency to always distinguish causal order from true concurrency—and recent results prove this is the strongest consistency achievable without sacrificing latency.

### Strategy 2: Conflict-Free / Commutative Replicated Data Types (CRDTs)
**CRDTs** are data structures (such as sets or counters) that **provably converge** after a partition heals without manual conflict resolution, because either:
1. All operations allowed during a partition are **commutative** (e.g., `add(a)` and `add(b)`), or
2. Values form a **lattice** where all operations are **monotonically increasing** with respect to the lattice order.

*(Example: Amazon's shopping cart uses this approach so users can always add items—choosing **A**—while guaranteeing convergence after recovery.)*

### Mistake Compensation
When choosing **A** and forfeiting **C**, invariant violations ("mistakes") can still occur. Systems fix them via:
- Deterministic rules (e.g., **Last-Write-Wins**),
- **Operation merging**,
- **Human escalation**, or
- **Compensating transactions** (specific operations defined to undo/manage the error, such as refunding a credit card).

