# Dependable Distributed Systems

## Table of Contents

- [[#Introduction to Dependable Distributed Systems]]
  - [[#Dependability and System Properties]]
  - [[#System Modeling and Pseudocode Conventions]]
  - [[#Failure Models and Fault Tolerance]]
  - [[#Communication Links]]
- [[#Time, Clocks, and Event Ordering]]
  - [[#Why Time Matters in Distributed Systems]]
  - [[#Processes, Events, and Histories]]
  - [[#Physical Clocks and Synchronization]]
  - [[#Cristian's Algorithm]]
  - [[#Berkeley's Algorithm]]
  - [[#Network Time Protocol (NTP)]]
  - [[#Happened-Before Relationship and Logical Clocks]]
  - [[#Vector Clocks]]
- [[#Mutual Exclusion]]
  - [[#Mutual Exclusion Properties]]
  - [[#Lamport's Algorithm]]
  - [[#Ricart-Agrawala's Algorithm]]
  - [[#Token-Based Algorithm (Token Ring)]]
  - [[#Quorum-Based Algorithm]]
  - [[#Coordinator-Based Algorithm]]
- [[#Failure Detectors]]
  - [[#Classification of Failure Detectors]]
  - [[#Perfect Failure Detector]]
  - [[#Eventually Perfect Failure Detector]]
- [[#Leader Election]]
  - [[#Monarchical Leader Election]]
  - [[#Eventual Leader Election]]
- [[#Broadcast Communications]]
  - [[#Best-Effort Broadcast (BEB)]]
  - [[#Reliable Broadcast (RB)]]
  - [[#Uniform Reliable Broadcast (URB)]]
  - [[#ACK Implosion]]
  - [[#Probabilistic Broadcast]]
- [[#Consensus]]
  - [[#Consensus Properties and FLP Impossibility]]
  - [[#Flooding Consensus]]
  - [[#Flooding Uniform Consensus]]
  - [[#Paxos]]
- [[#Ordered Communication]]
  - [[#FIFO Broadcast]]
  - [[#Causal Order Broadcast]]
  - [[#Total Order Broadcast (Atomic Broadcast)]]
- [[#Software Replication]]
  - [[#Replication System Model]]
  - [[#Consistency Criteria and Linearizability]]
  - [[#Replication Techniques]]
- [[#Distributed Registers]]
  - [[#Register Model and Operations]]
  - [[#System Models for Registers]]
  - [[#Register Specifications]]
  - [[#Read-One Write-All (ROWA)]]
  - [[#Majority Voting Regular Register]]
  - [[#From (1,N)-Regular to (1,1)-Atomic Registers]]
  - [[#From (1,1)-Atomic to (1,N)-Atomic Registers]]
  - [[#Read-Impose Write-All (RIWA)]]
  - [[#Read-Impose Write-Majority (RIWM)]]
  - [[#Summary Table — Distributed Register Algorithms]]
- [[#Byzantine Fault Tolerance]]
  - [[#Byzantine Processes]]
  - [[#Authenticated Perfect Links]]
  - [[#Byzantine Consistent Broadcast (BCB)]]
  - [[#Byzantine Reliable Broadcast (BRB)]]
  - [[#Registers in the Presence of Byzantine Processes]]
  - [[#Consensus in the Presence of Byzantine Processes]]

---

## Introduction to Dependable Distributed Systems

A **distributed system** is a piece of software that ensures that a collection of computers appears to the user as a single coherent system.

A distributed system is characterized by:
- A **single coherent system**, where *coherent* means that it behaves according to the user's expectations;
- A **collection of autonomous computers**.

### Dependability and System Properties

**Dependability** is the ability of a system to ensure the delivery of a service that can be justifiably trusted, so it is the ability to avoid failures in delivery.

Dependability has some properties:
- **Availability:** the system is always available;
- **Safety:** no catastrophic consequences;
- **Integrity:**
- **Reliability:**
- **Maintainability:** the ability to modify and repair;
- **Robustness:** keeping the system available even if the environment changes.

Then we have the properties of a **dependable distributed system**:
- **Openness:** the ability of the system to be extended or re-implemented;
- **Heterogeneity**;
- **Security:** availability, integrity, confidentiality;
- **Transparency**;
- **Scalability:** the system keeps running well if the number of resources changes;
- **Fault tolerance**;
- **Concurrency:** multiple accesses to shared resources.

### System Modeling and Pseudocode Conventions

We can model a distributed system using a **system model**, describing in an abstract way the actors of the system, how they communicate, and what can go wrong. Then we create the **distributed abstraction**, i.e., the protocol or algorithm that solves the current problem on the system model, and this type of algorithm has a **specification** stating what it guarantees. Finally, we have the **implementation/deployment** of this algorithm, which is the translation into real code like Java or C++.

The algorithms are written in pseudocode. An algorithm is a set of events. In these algorithms, we have some components:
- **Upon event:** an event handler that triggers the subsequent code block when the event is received;
- **Component:** the instance responsible for handling the event;
- **Attributes:** carry event parameters;
- **Event name:** specifies the type of action;
- **Upon condition**.

$\Pi$ denotes the set of processes. Another set that goes from $1$ to $N$ gives each process a unique index. In the code, the process named `self` is the one that executes the process. Processes can communicate by exchanging messages over links. Messages also have a unique index.

For every algorithm, we have two types of properties:
- **Safety property:** ensures that the algorithm does not do anything wrong;
- **Liveness property:** ensures that something good eventually happens.

### Failure Models and Fault Tolerance

In the **failure model**, we have different types of failures:
- **Crash-stop:** the process crashes at time $t$ and never recovers.
- **Crash-recovery:** the process crashes, but it recovers.
- **Eavesdropping:** the process leaks information obtained to an outside entity.
- **Byzantine:** the process may deviate arbitrarily from its algorithm.

A process is called *faulty* if it crashes at some time $t$ during the execution.
A process is called *correct* if it never crashes.

We want to build algorithms that work despite faults, so we want an algorithm that has fault tolerance. **Fault tolerance** means designing an algorithm that works despite faults by assuming that at most $f$ of the $N$ processes are faulty. The relation between $f$ and $N$ is called **resilience**, which means that an upper bound $f$ implies any number of processes up to $f$ may fail.

### Communication Links

Every pair of processes is connected by a bidirectional link. We have three types of links:
- **Stubborn links:** they guarantee continuous re-transmission of messages until they are delivered, so the same message can be received multiple times.
- **Perfect links:** they ensure that messages are delivered reliably, without duplication and without creating non-existent messages.
- **Fair-loss links:** messages can get lost, but if a message is continuously re-transmitted, under certain conditions it is delivered.

---

## Time, Clocks, and Event Ordering

### Why Time Matters in Distributed Systems

Time is important in distributed systems, but why? It is important because many algorithms depend on time, and we have many problems related to time:
1. **Authentication:** for example, if we have to authenticate ourselves with a token, we have a valid time range. If the time isn't accurate, then we have a problem;
2. **Data consistency:** for example, we save some data twice because we didn't update it using correct timing;
3. **Double processing avoidance:** two processes, due to a time error, can process the same thing at the same time.

Therefore, ordering events is fundamental.

### Processes, Events, and Histories

A distributed system is composed of $\Pi = \{p_1, \dots, p_n\}$ processes. Every process has a state $s_i$; there is no shared memory, and every process runs on a single machine. The state $s_i$ includes all the values maintained by $p_i$.

Each process can generate events. We have two types of events:
- **Internal event:** this event changes the internal state $s_i$ of the process;
- **External event:** sending/receiving messages.

$e_i^k$ is the $k$-th event generated by $p_i$.

![[Ripetizione giorno 1-1796469228780.webp|646]]

We denote by $\rightarrow_i$ the ordering relationship between two events on the same process $p_i$: $e \rightarrow_i e'$ if $e$ happened before $e'$ in $p_i$.

We have some definitions:
- **Local history:** $\text{history}(p_1) = h_1 = \langle e_1^1, e_1^2, e_1^3, e_1^4, e_1^5, e_1^6 \rangle$
- **Partial local history:** $h_1^m = e_1^1, \dots, e_1^m$
- **Global history:** $H = \bigcup_{i=1}^n h_i$

### Physical Clocks and Synchronization

On a single machine, every process reads the exact same hardware clock, so the timestamps reflect the real execution order without delays. On different machines, there are two ways to try to give processes a common clock, but both fail:
1. **One central master clock:** a process asks the master server what time it is, but the request and the reply both need time, so when the process gets the answer, it's not the exact time it asked.
2. **Local quartz clock oscillators:** each machine can read its own quartz clock oscillator, but even if you set them to the exact same value at startup, every clock has its own **clock drift** (the gradual misalignment of once-synchronized clocks caused by slight inaccuracies in the time-keeping mechanism) and/or **clock skew** (the difference between two clocks at the same time).

Since a single shared clock is impossible, we can periodically run a **clock synchronization algorithm** so each machine can adjust its local physical clock. We can never have zero error in synchronization, but this type of algorithm can guarantee a bounded synchronization error $\epsilon$. Thus, the difference between two clocks at a time $t$ is at most $\epsilon$.

We have two types of synchronization:
- **Internal synchronization:** let $D$ be the synchronization bound; all processes synchronize their clocks $C_i$ with one another. Let $C_i, C_j$ be the clocks at processes $p_i, p_j$. Clocks are internally synchronized in a time interval $I$ if $|C_i(t) - C_j(t)| < D$ $\forall i, j = 1, \dots, N$.
- **External synchronization:** let $D$ be the synchronization bound and $S$ the external source, like UTC. Clocks $C_i$ ($\forall i = 1, \dots, N$) are externally synchronized in a time interval $I$ with a time source $S$ if $|S(t) - C_i(t)| < D$.

Internally synchronized clocks are not necessarily externally synchronized; conversely, processes externally synchronized within $D$ are internally synchronized within $2D$ (by the triangle inequality).

A hardware clock $H$ is **correct** if its drift rate is bounded by $\rho > 0$:
$$1 - \rho \leq \frac{dC}{dt} \leq 1 + \rho$$

In the presence of a correct hardware clock, we can quantify and limit the error in a time interval $[t, t']$:
$$(1 - \rho)(t' - t) \leq H(t') - H(t) \leq (1 + \rho)(t' - t)$$

The lower bound represents the slow hardware clock; conversely, the upper bound represents the fast hardware clock.

Now we study two algorithms for synchronization.

### Cristian's Algorithm

The first one is **Cristian's algorithm**, which addresses **external synchronization**.

**How it works:**
- A process $p$ sends a time request to the source $S$ using a message $m_r$.
- The source sends the timestamp $t$ via $m_t$.
- The process receives $t$ and sets its own clock to: $t + \frac{\text{RTT}}{2}$, where $\text{RTT}$ (round-trip time) is the total time needed for the messages.
- Since messages need time to travel over the network, the estimate **cannot** be exact. The algorithm guarantees that the maximum error is bounded by:
$$\pm\left(\frac{\text{RTT}}{2} - \min\right)$$

**Limitations:**
- **Single Point of Failure (SPOF):** using a single time server is problematic because it can crash. Therefore, we could use redundant server clusters and authentication mechanisms.
- There could exist periods in which synchronization is not possible.

### Berkeley's Algorithm

The second one is **Berkeley's algorithm**, which addresses **internal synchronization** and is based on a **master-slave architecture**.

**How it works:**
- The master process $p_m$ periodically polls the slaves, sending its own timestamp $t_1$ and receiving each node's local timestamp $t_2$.
- The master calculates the differences $\Delta$ between its own clock and that of each process:
$$\Delta = \frac{t_1 + t_3}{2} - t_2$$
  where $t_3$ is the local clock when the master receives the timestamp $t_2$ in return.
- Then the master calculates the average of the valid $\Delta p_i$ (a process is valid if it does not exceed the threshold) and sends the correction to apply: $\text{Adj } p_i = \text{avg} - \Delta p_i$.

Some slaves may be delayed and some slaves may be ahead. Slaves that are ahead **cannot** go back in time, so we apply "slow down" management (the solution is to slow down the slave's clock speed until the rest of the system *catches up to it*).

If the master crashes, another master will be elected; it is tolerant to arbitrary behavior. The algorithm's accuracy depends on the maximum round-trip time.

### Network Time Protocol (NTP)

External synchronization uses the **NTP (Network Time Protocol)**, which synchronizes clients with the UTC source. This protocol has several security mechanisms and uses a layered hierarchy:
1. **First layer:** servers connected directly to the UTC source (primary servers).
2. **Second layer:** synchronized to the primary servers (the servers in the first layer).
3. **Third layer and above:** synchronization subnets.

In the presence of faults, the NTP hierarchy is reconfigurable: if primary servers lose connection with UTC, they become secondary servers; if secondary servers lose connection with a primary server, they can connect to another primary server.

### Happened-Before Relationship and Logical Clocks

Synchronizing physical clocks in distributed systems is complex, and accuracy depends on network delay. Therefore, we want to find a way to order events without using physical clock synchronization.

#### Happened-Before Relationship (Lamport)

Two events $e$ and $e'$ are related by the **happened-before** relationship $e \rightarrow e'$ if one of these conditions is verified:
- $\exists p \mid e \rightarrow_i e'$: there exists a process $p$ that has two events $e$ and $e'$ where $e$ precedes $e'$ in time;
- $\exists m \mid e = \text{send}(m) \text{ and } e' = \text{deliver}(m)$: there exists a message $m$ that is sent in $e$ and delivered in $e'$ by different processes;
- $\exists e, e', e'' \mid (e \rightarrow e'') \land (e'' \rightarrow e') \Rightarrow e \rightarrow e'$ (transitivity).

The happened-before relationship implies some rules:
1. If two events $e_i, e_j$ are not linked by any cause-effect relationship, they are called **concurrent**: $e_i \parallel e_j$.
2. In a distributed system, for any pair of events, only one of three conditions is always true:
   - $e_i \rightarrow e_j$;
   - $e_j \rightarrow e_i$;
   - $e_i \parallel e_j$.

#### Lamport's Logical Clocks

The **logical clock** was introduced by Lamport and is a software counter that increases monotonically. A logical clock $L_i$ can be used to timestamp events: $ts_e = L_i(e)$ (if $e \rightarrow e'$, then $ts_e < ts_{e'}$).

We have some implementation rules:
- Each process initializes its own logical clock to $0$;
- The process increases $L_i$ when there is a local event;
- **Sending:** increases by $1$;
- **Receiving:** updates to $\max(\text{TS}, L_i) + 1$.

### Vector Clocks

We can store logical clocks using a vector called a **vector clock**. This vector has length $N$. Each process $p_i$ maintains a vector clock $V_i$. Vector clocks allow nodes to order events in the happened-before relation just by looking at their timestamps: $e \rightarrow e' \iff V(e) < V(e')$. Specifically, $V_i[i]$ tracks the number of events autonomously generated by $p_i$, while $V_i[j]$ represents the updated knowledge that $p_i$ has about events generated by $p_j$. When generating an event, $p_i$ increments its own vector clock:
- **Sending:** $V_i[i] = V_i[i] + 1$.
- **Receiving:** $V_i[j] = \max(ts[j], V_i[j])$.

![[Ripetizioni-1796641580879.webp|546]]

We have some properties of vector clocks:
- **Equality:** $V = V' \iff \forall j,\; V[j] = V'[j]$
- **Less than or equal:** $V \leq V' \iff \forall j,\; V[j] \leq V'[j]$
- **Causal precedence:** the event associated with $V$ happened before the event associated with $V'$ $\iff V < V' \iff (V \leq V') \land (V \neq V')$
  - Equivalently, expressed in components:
    $$\forall i = 1 \dots N, \quad V'[i] \ge V[i]$$
    $$\exists i \in \{1 \dots N\} \mid V'[i] > V[i]$$

![[Ripetizioni-1796641869664.webp|487x354]]

---

## Mutual Exclusion

In distributed systems, processes do not share memory; they only communicate by sending messages. If multiple processes want to use a shared resource or want to enter the **critical section (CS)**, we need a protocol. Processes need to access resources exclusively. The **mutual exclusion** problem involves designing a coordination mechanism that allows processes to access it in a safe and orderly manner.

### Mutual Exclusion Properties

Mutual exclusion has three properties:
1. **Mutual exclusion (safety):** at most one process is in the CS at any time;
2. **No deadlock:** if any processes want to enter, someone eventually gets in;
3. **No starvation (fairness):** every process that asks to enter eventually gets its turn.

### Lamport's Algorithm

The first algorithm for mutual exclusion is **Lamport's algorithm**. This algorithm uses scalar logical timestamps. Each process $p_i$ maintains two fundamental structures:
- A local logical clock counter $ck$;
- A local request queue $Q$, in which all requests for access to the CS are stored in chronological order.

**How it works:**
- **`Request()`:** When a process $p_i$ wants to enter the critical section, it increments its own logical clock and sends a request to **all** other processes. The request contains its ID and its timestamp. Then $p_i$ inserts its request into its queue $Q$.
- **Receive request:** When a process $p_j$ receives the request message from $p_i$, it inserts the request into its local queue $Q$ and immediately replies with an `ACK` (acknowledgment carrying $p_j$'s updated logical clock).
- **Enter the CS:** Process $p_i$ can enter the Critical Section **only if** three conditions are simultaneously true:
  - Its request is at the top of the queue, so it has the smallest timestamp of all pending requests;
  - $p_i$ has already received an `ACK` from all other processes;
  - The timestamps of received `ACK`s are strictly greater than the timestamp of its own request.
- **`Release()`:** $p_i$ removes its request from $Q$ and sends `RELEASE` to everyone so they remove it from their $Q$.

This algorithm guarantees two properties:
1. **Absence of starvation (fairness):** requests are processed strictly in the chronological order established by the logical clock;
2. **Mutual exclusion:** two processes are guaranteed never to enter the CS at the same time.

### Ricart-Agrawala's Algorithm

**Ricart-Agrawala's algorithm** is an evolution and optimization of Lamport's algorithm. The main difference is that while Lamport requires sending `REQUEST`, `ACK`, and `RELEASE` messages separately, Ricart-Agrawala merges the `ACK` and `RELEASE` messages into a single message called **`REPLY`**.

**How it works:**
- $p_i$ sends the **`REQUEST`** to all processes (sending its timestamp and its own ID). It waits until it gets a `REPLY` from every other process.
- When $p_j$ **receives** the request:
  - If it is in the CS or it is requesting with a higher priority (smaller timestamp), it puts $p_i$ in its local queue and does not reply yet.
  - Otherwise, $p_j$ immediately sends `REPLY`.
- **Release:** When $p_i$ exits the CS, it sends `REPLY` to everyone waiting in its queue $Q$.

### Token-Based Algorithm (Token Ring)

We have three other methods to request entry to the CS, in the same setting as before: asynchronous system, one resource, point-to-point links.

The first one is the **token-based** (or **token ring**) algorithm. The core idea of this method is: instead of asking everyone for permission, there is a single special message called a **token** circulating around a logical ring of processes (from $p_1$ to $p_n$ and back to $p_1$). Whoever holds the token can enter the critical section.

**How it works:**
1. **Initialization:** one process starts with the token.
2. **Passing the token:** when $p_i$ receives the token:
   - If $p_i$ does not want to enter the critical section, it forwards the token to its neighbor $p_{(i+1) \bmod n}$. Every $p_i$ has a local variable storing the name of its neighbor.
   - If $p_i$ wants to enter the critical section, it holds the token, enters the CS, does its work, and then forwards the token to its neighbor.

Generally, when $p_i$ wants the token, it enters the `waiting` state and waits. When the token arrives, the process notifies the application with `ok()` and then calls `release()`, passing the token to the next node.

$$
\begin{aligned}
&\textbf{Init:} \\
&\quad \text{state} := \text{idle}; \\
&\quad \text{next} := p_{(i+1) \bmod N}; \\
&\quad \textbf{if } \text{self} = p_0 \textbf{ then} \\
&\quad \quad \text{trigger } \text{pp2pSend}(\text{TOKEN}) \text{ to next}; \\
&\textbf{upon event } \text{request}() \textbf{ do} \\
&\quad \text{state} := \text{waiting}; \\
&\textbf{upon event } \text{pp2pDeliver}(\text{TOKEN}) \textbf{ do} \\
&\quad \textbf{if } \text{state} = \text{waiting} \textbf{ then} \\
&\quad \quad \text{state} := \text{CS}; \\
&\quad \quad \text{trigger } \text{ok}(); \\
&\quad \textbf{else} \\
&\quad \quad \text{trigger } \text{pp2pSend}(\text{TOKEN}) \text{ to next}; \\
&\textbf{upon event } \text{release}() \textbf{ do} \\
&\quad \text{state} := \text{idle}; \\
&\quad \text{trigger } \text{pp2pSend}(\text{TOKEN}) \text{ to next};
\end{aligned}
$$

**Disadvantage:** The token continues to cycle incessantly, consuming network resources and bandwidth even when no process is interested in accessing the CS. **Mutual exclusion is guaranteed** because there is only one token. **No starvation is guaranteed** because the token visits every process in the ring in order.

### Quorum-Based Algorithm

The second one is the **quorum-based** algorithm. The core idea is: each process $p_i$ asks permission only from a smaller subset of processes called its **quorum** (or **voting set**) $V_i$ (also denoted $Q_i$). The *intersection* between any two sets is never empty: $V_i \cap V_j \neq \emptyset$, and every $p_i$ is part of its own voting set. All sets have the same size $|V_i| = K$, with $K \approx \sqrt{N}$.

**How it works:**
- When $p_i$ wants to enter the CS, it sends a **request** only to the processes in its own quorum $V_i$.
- Each process $p_k$ in $V_i$ acts like a mini-coordinator with 1 vote:
  - If $p_k$ hasn't given its **vote** to anyone else, it sends `ok()` (its vote, `ACK`) to $p_i$.
  - If it has already given its **vote** to someone else, it puts $p_i$'s request in a local queue and waits.
- Once $p_i$ collects all the `ok()` responses, it **enters** the CS.
- When $p_i$ exits the CS, it sends **release** to all processes in its voting set $V_i$, freeing their votes for the next process in their queues.

**Mutual exclusion is guaranteed** because $p_k$ has only one vote, so it can grant `ok()` to either $p_i$ or $p_j$, never both.
**Deadlock is possible** if $p_i$ gets some votes, $p_j$ gets other votes, and they wait on each other (this requires extra rules, such as timestamp-ordered queues or `INQUIRE`/`YIELD` messages in Maekawa's algorithm, to prevent deadlock). In this case, `ACK` represents the vote.

$$
\begin{aligned}
&\textbf{Init:} \\
&\quad \text{state} := \text{released}; && \text{// Process is initially not in or requesting the critical section} \\
&\quad \text{voted} := \text{false}; && \text{// Process has not granted its vote to anyone yet} \\
&\quad V_i := \text{get\_voting\_set}(i); && \text{// Initialize the voting set (quorum) for process } p_i \\
&\quad \text{replies} := \emptyset; && \text{// Set of processes that have sent an ACK} \\
&\quad \text{pending} := \emptyset; && \text{// Set of processes waiting for this process's vote} \\
& \\
&\textbf{upon event } \text{request}() \textbf{ do} \\
&\quad \text{state} := \text{wanted}; && \text{// Mark that the process wants to enter the critical section} \\
&\quad \textbf{for each } p_j \in (V_i \setminus \{p_i\}) \textbf{ do} && \text{// Iterate over all other processes in the voting set} \\
&\quad \quad \text{trigger } \text{pp2pSend}(\text{REQ}, i) \text{ to } p_j; && \text{// Send a vote request to each voter} \\
& \\
&\textbf{upon event } \text{pp2pDeliver}(\text{REQ}, j) \textbf{ do} \\
&\quad \textbf{if } \text{state} = \text{held} \lor \text{voted} = \text{true} \textbf{ then} && \text{// If already in CS or already voted for someone else} \\
&\quad \quad \text{pending} := \text{pending} \cup \{p_j\}; && \text{// Defer the request by adding } p_j \text{ to the pending set} \\
&\quad \textbf{else} \\
&\quad \quad \text{trigger } \text{pp2pSend}(\text{ACK}, i) \text{ to } p_j; && \text{// Grant the vote to } p_j \\
&\quad \quad \text{voted} := \text{true}; && \text{// Mark that the vote has been used} \\
& \\
&\textbf{upon event } \text{pp2pDeliver}(\text{ACK}, j) \textbf{ do} \\
&\quad \text{replies} := \text{replies} \cup \{p_j\}; && \text{// Record the received vote from } p_j \\
& \\
&\textbf{when } |\text{replies}| = |V_i| - 1 \textbf{ do} && \text{// Wait until all other members of } V_i \text{ have voted} \\
&\quad \text{state} := \text{held}; && \text{// Enter the critical section} \\
& \\
&\textbf{upon event } \text{release}() \textbf{ do} \\
&\quad \text{state} := \text{released}; && \text{// Exit the critical section} \\
&\quad \text{replies} := \emptyset; && \text{// Reset collected votes for future requests} \\
&\quad \textbf{for each } p_j \in (V_i \setminus \{p_i\}) \textbf{ do} && \text{// Iterate over all other processes in the voting set} \\
&\quad \quad \text{trigger } \text{pp2pSend}(\text{REL}, i) \text{ to } p_j; && \text{// Notify voters that the critical section is released} \\
& \\
&\textbf{upon event } \text{pp2pDeliver}(\text{REL}, j) \textbf{ do} \\
&\quad \textbf{if } |\text{pending}| > 0 \textbf{ then} && \text{// If there are deferred requests waiting} \\
&\quad \quad \text{candidate} := \text{select\_next}(\text{pending}); && \text{// Pick the next process to grant the vote to} \\
&\quad \quad \text{pending} := \text{pending} \setminus \{\text{candidate}\}; && \text{// Remove the chosen candidate from pending} \\
&\quad \quad \text{trigger } \text{pp2pSend}(\text{ACK}, i) \text{ to candidate}; && \text{// Send the vote to the candidate} \\
&\quad \quad \text{voted} := \text{true}; && \text{// Keep voted as true since the vote is reassigned} \\
&\quad \textbf{else} \\
&\quad \quad \text{voted} := \text{false}; && \text{// No pending requests, so the vote is now free}
\end{aligned}
$$

### Coordinator-Based Algorithm

The third one is the **coordinator-based** algorithm. The core idea is: elect one process called the **coordinator**, and every single process asks the coordinator whether it can enter the critical section.

**How it works:**
- When $p_i$ wants to enter the critical section, it sends a **request** message to the coordinator:
  - If the CS is free, the coordinator marks it as "busy" and immediately sends `ok()` to $p_i$;
  - If the CS is busy, the coordinator does not reply and puts $p_i$ into a FIFO local queue $Q$.
- $p_i$ waits until it receives `ok()` from the coordinator, and then **enters** the CS.
- When $p_i$ finishes, it sends a **release** message to the coordinator. The coordinator removes the next process from $Q$ and sends it `ok()`.

**Mutual exclusion and no starvation are guaranteed** as long as the coordinator uses a FIFO queue.
**Single Point of Failure (SPOF):** If the coordinator crashes, the entire system stops working (nobody can get `ok()`).

#### Process Code

$$
\begin{aligned}
&\textbf{Init:} \\
&\quad \text{state} := \text{idle}; && \text{// The process is in an "idle" state because it does not need the resource} \\
&\quad \text{coordinator} := \text{getCoordinatorId()}; && \text{// The process locates and stores the identifier of the coordinator} \\
& \\
&\textbf{upon event } \text{request}() \textbf{ do} \\
&\quad \text{state} := \text{waiting}; && \text{// The process changes its state to "waiting"} \\
&\quad \text{trigger } \text{pp2pSend}(\text{REQ}, i) \text{ to coordinator}; && \text{// Sends a pp2p request to the coordinator, knowing its ID} \\
& \\
&\textbf{upon event } \text{pp2pDeliver}(\text{GRANT\_CS}) \textbf{ do} \\
&\quad \text{state} := \text{CS}; && \text{// The process enters the critical section state} \\
&\quad \text{trigger } \text{ok}(); && \text{// Notifies the local application that it can proceed} \\
& \\
&\textbf{upon event } \text{release}() \textbf{ do} \\
&\quad \text{state} := \text{idle}; && \text{// Returns to the idle state} \\
&\quad \text{trigger } \text{pp2pSend}(\text{REL}, i) \text{ to coordinator}; && \text{// Sends a release message to the coordinator to notify that it has freed the CS}
\end{aligned}
$$

#### Coordinator Code

$$
\begin{aligned}
&\textbf{Init:} \\
&\quad \text{pending} := \emptyset; && \text{// Initialize the queue to the empty set} \\
&\quad \text{current\_in\_CS} := \bot; && \text{// Keeps track of which process is currently in the CS, initially empty} \\
& \\
&\textbf{upon event } \text{pp2pDeliver}(\text{REQ}, j) \text{ from } p_j \textbf{ do} \\
&\quad \text{pending} := \text{pending} \cup \{p_j\}; && \text{// Takes the request of } p_j \text{ and adds it to the queue} \\
& \\
&\textbf{when } \text{pending} \neq \emptyset \land \text{current\_in\_CS} = \bot \textbf{ do} \\
&\quad \text{candidate} := \text{select\_process}(\text{pending}); && \text{// Select a process from the waiting list in FIFO order} \\
&\quad \text{pending} := \text{pending} \setminus \{\text{candidate}\}; && \text{// Remove the selected one from the waiting list} \\
&\quad \text{current\_in\_CS} := \text{candidate}; && \text{// Assign the resource to the candidate} \\
&\quad \text{trigger } \text{pp2pSend}(\text{GRANT\_CS}) \text{ to candidate}; && \text{// Send the authorization message directly to that process} \\
& \\
&\textbf{upon event } \text{pp2pDeliver}(\text{REL}, j) \text{ from } p_j \textbf{ do} \\
&\quad \textbf{if } \text{current\_in\_CS} = j \textbf{ then} && \text{// Verify that the process using the CS is actually releasing it} \\
&\quad \quad \text{current\_in\_CS} := \bot; && \text{// Free the resource by resetting it to empty}
\end{aligned}
$$

---

## Failure Detectors

A **failure detector** is an oracle providing information about the failure state of a process. Every failure detector is described by two properties:
- **Accuracy:** the ability to avoid mistakes in detection (a **safety** property).
- **Completeness:** the ability to detect all failures (a **liveness** property).

![[Ripetizioni-1796914431604.webp|565x366]]

### Classification of Failure Detectors

The classification of failure detectors is based on different levels of accuracy and completeness:
- **Completeness:**
  - **Strong:** sooner or later, every process that crashes is permanently suspected by *all* healthy processes.
  - **Weak:** sooner or later, every process that crashes is permanently suspected by *at least one* healthy process.
- **Accuracy:**
  - **Strong:** healthy processes are never suspected;
  - **Weak:** at least one healthy process is never suspected.

Combining the two properties we obtain four classes: **Perfect**, **Quasi-Perfect**, **Strong**, and **Weak**. Weak accuracy and strong accuracy require a healthy process that is never suspected, which is difficult to guarantee, so we can use eventual accuracy and eventual strong accuracy:
- **Eventual Accuracy ($\diamond$):** accuracy is not required immediately, but applies "after a certain time" (*eventually*).
- **Eventual Strong Accuracy ($\diamond S$):** there is a time after which no correct process is suspected by another correct process.

![[Ripetizioni-1796914952485.webp|581x411]]

### Perfect Failure Detector

The **Perfect Failure Detector ($\mathcal{P}$)** works in a synchronous system with crash-stop failures, using its own clock.

It has two properties:
- **PFD1, Strong Completeness:** every process that crashes is permanently detected by every correct process.
- **PFD2, Strong Accuracy:** if a process $p$ is detected by any process, then $p$ has crashed.

**How it works:** You must have a synchronous system with a known maximum time $\Delta$ for message delivery. Then:
- Every process $p_i$ periodically sends a heartbeat message to everyone else;
- Each process $p_j$ sets a timer based on $\Delta$;
- If $p_j$ does not receive a heartbeat from $p_i$ before the timer expires, $p_j$ triggers `Crash(p_i)`.

$$
\begin{aligned}
&\textbf{Algorithm 2.5: } \text{Exclude on Timeout} \\
&\textbf{Implements:} \text{ PerfectFailureDetector, instance } \mathcal{P}. \\
&\textbf{Uses:} \text{ PerfectPointToPointLinks, instance } pl. \\
& \\
&\textbf{upon event } \langle \mathcal{P}, \text{Init} \rangle \textbf{ do} \\
&\quad \text{alive} := \Pi; \quad \text{// Initially assume all processes are alive} \\
&\quad \text{detected} := \emptyset; \quad \text{// The set of detected processes is initially empty} \\
&\quad \text{starttimer}(\Delta); \quad \text{// Start the timer} \\
& \\
&\textbf{upon event } \langle \text{Timeout} \rangle \textbf{ do} \quad \text{// When the timer expires} \\
&\quad \textbf{forall } p \in \Pi \textbf{ do} \\
&\quad \quad \textbf{if } (p \notin \text{alive}) \land (p \notin \text{detected}) \textbf{ then} \quad \text{// If p did not reply in this round and was not marked as crashed} \\
&\quad \quad \quad \text{detected} := \text{detected} \cup \{p\}; \quad \text{// Mark p as permanently crashed} \\
&\quad \quad \quad \textbf{trigger } \langle \mathcal{P}, \text{Crash} \mid p \rangle; \quad \text{// Notify that p has crashed} \\
&\quad \quad \textbf{trigger } \langle pl, \text{Send} \mid p, [\text{HEARTBEATREQUEST}] \rangle; \quad \text{// Send a new heartbeat request to p for the next round} \\
&\quad \text{alive} := \emptyset; \quad \text{// Reset the alive set} \\
&\quad \text{starttimer}(\Delta); \quad \text{// Restart the timer} \\
& \\
&\textbf{upon event } \langle pl, \text{Deliver} \mid q, [\text{HEARTBEATREQUEST}] \rangle \textbf{ do} \\
&\quad \textbf{trigger } \langle pl, \text{Send} \mid q, [\text{HEARTBEATREPLY}] \rangle; \\
& \\
&\textbf{upon event } \langle pl, \text{Deliver} \mid p, [\text{HEARTBEATREPLY}] \rangle \textbf{ do} \\
&\quad \text{alive} := \text{alive} \cup \{p\};
\end{aligned}
$$

$$
\begin{aligned}
&\textbf{Algorithm: } \text{Perfect Failure Detector for System 2} \\
&\textbf{Implements: } \text{PerfectFailureDetector, instance } \mathcal{P}.\\
&\textbf{Uses: } \text{Channel A between } p_3 \text{ and other processes}.\\
&\\
&\textbf{At process } p_3 \textbf{ (MONITOR):}\\
&\\
&\textbf{upon event } \langle \mathcal{P}, \text{Init} \rangle \textbf{ do}\\
&\quad alive := \{p_1,p_2,p_4\};\\
&\quad detected := \emptyset;\\
&\quad \textbf{forall } p \in \{p_1,p_2,p_4\} \textbf{ do}\\
&\qquad \text{trigger } \langle pl_A, \text{Send} \mid p,
[\text{HEARTBEATREQUEST}] \rangle;\\
&\quad starttimer(2\delta);\\
&\\
&\textbf{upon event } \langle \text{Timeout} \rangle \textbf{ do}\\
&\quad \textbf{forall } p \in \{p_1,p_2,p_4\} \textbf{ do}\\
&\qquad \textbf{if } (p \notin alive) \land (p \notin detected)
\textbf{ then}\\
&\qquad\quad detected := detected \cup \{p\};\\
&\qquad\quad \textbf{trigger } \langle \mathcal{P}, \text{Crash} \mid p \rangle;\\
&\qquad\quad \textbf{forall } q \in \Pi \setminus \{p_3\}
\textbf{ do}\\
&\qquad\qquad \text{trigger } \langle pl_A, \text{Send} \mid q,
[\text{CRASH},p] \rangle;\\
&\quad alive := \emptyset;\\
&\quad \textbf{forall } p \in \{p_1,p_2,p_4\}\setminus detected
\textbf{ do}\\
&\qquad \text{trigger } \langle pl_A, \text{Send} \mid p,
[\text{HEARTBEATREQUEST}] \rangle;\\
&\quad starttimer(2\delta);\\
&\\
&\textbf{upon event } \langle pl_A, \text{Deliver} \mid q,
[\text{HEARTBEATREQUEST}] \rangle \textbf{ do}\\
&\quad \text{trigger } \langle pl_A, \text{Send} \mid p_3,
[\text{HEARTBEATREPLY}] \rangle;\\
&\\
&\textbf{upon event } \langle pl_A, \text{Deliver} \mid p,
[\text{HEARTBEATREPLY}] \rangle \textbf{ do}\\
&\quad alive := alive \cup \{p\};\\
&\\
&\textbf{At every other process } q:\\
&\\
&\textbf{upon event } \langle pl_A, \text{Deliver} \mid p_3,
[\text{CRASH},p] \rangle \textbf{ do}\\
&\quad \textbf{trigger } \langle \mathcal{P}, \text{Crash} \mid p \rangle;
\end{aligned}
$$

> [!warning]
> In an asynchronous system, this algorithm is impossible to implement.

### Eventually Perfect Failure Detector

For the **Eventually Perfect Failure Detector ($\diamond\mathcal{P}$)**, we need **partial synchrony**: before an unknown time $t$ (GST), the system behaves asynchronously (so the detector can make errors); after time $t$, it becomes synchronous.

This algorithm has two properties:
- **EPFD1, Strong Completeness:** every crashed process is permanently suspected.
- **EPFD2, Eventual Strong Accuracy:** after time $t$, no correct process is ever suspected again.

**What is the difference between this and the Perfect Failure Detector?** In $\mathcal{P}$ we permanently declare `Crash(p)`, whereas in $\diamond\mathcal{P}$ we cannot be sure whether $p$ crashed or the network is just slower than our current timeout delay. Therefore:
- **Suspected instead of detected:** if $p$ does not reply before `delay` expires, we put $p$ in `suspected`.
- **Restore if we were wrong:** if a heartbeat reply arrives later from a process in `suspected`, we realize it is alive, so we:
  - Remove $p$ from `suspected` and trigger `Restore(p)`;
  - Increase `delay` because our previous timeout was too short.

$$
\begin{aligned}
&\textbf{Algorithm 2.7: } \text{Increasing Timeout} \\
&\textbf{Implements:} \text{ EventuallyPerfectFailureDetector, instance } \diamond\mathcal{P}. \\
&\textbf{Uses:} \text{ PerfectPointToPointLinks, instance } pl. \\
& \\
&\textbf{upon event } \langle \diamond\mathcal{P}, \text{Init} \rangle \textbf{ do} \\
&\quad \text{alive} := \Pi; \\
&\quad \text{suspected} := \emptyset; \\
&\quad \text{delay} := \Delta; \\
&\quad \text{starttimer}(\text{delay}); \\
& \\
&\textbf{upon event } \langle \text{Timeout} \rangle \textbf{ do} \\
&\quad \textbf{if } \text{alive} \cap \text{suspected} \neq \emptyset \textbf{ then} \\
&\quad \quad \text{delay} := \text{delay} + \Delta; \\
&\quad \textbf{forall } p \in \Pi \textbf{ do} \\
&\quad \quad \textbf{if } (p \notin \text{alive}) \land (p \notin \text{suspected}) \textbf{ then} \\
&\quad \quad \quad \text{suspected} := \text{suspected} \cup \{p\}; \\
&\quad \quad \quad \textbf{trigger } \langle \diamond\mathcal{P}, \text{Suspect} \mid p \rangle; \\
&\quad \quad \textbf{else if } (p \in \text{alive}) \land (p \in \text{suspected}) \textbf{ then} \\
&\quad \quad \quad \text{suspected} := \text{suspected} \setminus \{p\}; \\
&\quad \quad \quad \textbf{trigger } \langle \diamond\mathcal{P}, \text{Restore} \mid p \rangle; \\
&\quad \quad \textbf{trigger } \langle pl, \text{Send} \mid p, [\text{HEARTBEATREQUEST}] \rangle; \\
&\quad \text{alive} := \emptyset; \\
&\quad \text{starttimer}(\text{delay}); \\
& \\
&\textbf{upon event } \langle pl, \text{Deliver} \mid q, [\text{HEARTBEATREQUEST}] \rangle \textbf{ do} \\
&\quad \textbf{trigger } \langle pl, \text{Send} \mid q, [\text{HEARTBEATREPLY}] \rangle; \\
& \\
&\textbf{upon event } \langle pl, \text{Deliver} \mid p, [\text{HEARTBEATREPLY}] \rangle \textbf{ do} \\
&\quad \text{alive} := \text{alive} \cup \{p\};
\end{aligned}
$$

To prove that $\diamond\mathcal{P}$ is **correct**, we have to prove that it satisfies both of its properties:
1. **Strong Completeness** (*Every crashed process is eventually permanently suspected by every correct process*):
   - Suppose process $p$ crashes. It stops sending `HEARTBEATREPLY` messages.
   - Once all replies sent by $p$ before crashing are delivered, $p$ is never added to `alive` again.
   - At the next `<Timeout>`, $q$ sees $p \notin \text{alive}$, adds $p$ to `suspected`, and triggers `Suspect(p)`.
   - Since $p$ will never reply again, `Restore(p)` is never triggered, so $p$ remains permanently suspected.
2. **Eventual Strong Accuracy** (*Eventually, no correct process is ever suspected by any correct process*):
   - Suppose $q$ falsely suspects a correct process $p$.
   - Because $p$ is alive and links are reliable, $p$'s `HEARTBEATREPLY` will eventually arrive at $q$.
   - When $q$ detects `alive ∩ suspected ≠ ∅`, it triggers `Restore(p)` and **increases `delay`** (`delay := delay + Δ`).
   - Since `delay` grows on every false suspicion, after $\text{GST}$ it will eventually exceed the real round-trip time ($2\Delta^*$).
   - From that point on, every `HEARTBEATREQUEST` and `HEARTBEATREPLY` between $q$ and $p$ completes before `<Timeout>`, so $p$ is always in `alive` and is never suspected again.

---

## Leader Election

In a distributed system, instead of monitoring the state of all nodes, we can elect one coordinator, the **leader**, so we know that at least one process is alive.

### Monarchical Leader Election

This algorithm has two properties:
- **$LE_1$, Eventual Detection:** either there are no valid processes, or a valid process is eventually elected as leader.
- **$LE_2$, Accuracy:** if a process is the leader, all previous leaders have certainly failed.

This implementation uses a Perfect Failure Detector ($\mathcal{P}$).

$$
\begin{aligned}
&\textbf{Algorithm 2.6: } \text{Monarchical Leader Election} \\
&\textbf{Implements:} \text{ LeaderElection, instance } le. \\
&\textbf{Uses:} \text{ PerfectFailureDetector, instance } \mathcal{P}. \\
& \\
&\textbf{upon event } \langle le, \text{Init} \rangle \textbf{ do} \\
&\quad \text{suspected} := \emptyset; \\
&\quad \text{leader} := \bot; \\
& \\
&\textbf{upon event } \langle \mathcal{P}, \text{Crash} \mid p \rangle \textbf{ do} \\
&\quad \text{suspected} := \text{suspected} \cup \{p\}; \\
& \\
&\textbf{upon } \text{leader} \neq \text{maxrank}(\Pi \setminus \text{suspected}) \textbf{ do} \\
&\quad \text{leader} := \text{maxrank}(\Pi \setminus \text{suspected}); \\
&\quad \textbf{trigger } \langle le, \text{Leader} \mid \text{leader} \rangle;
\end{aligned}
$$

With the perfect failure detector, we do not have false suspicions. This algorithm is based on the maximum rank of a process: if a process does not have the maximum rank among non-suspected processes, it cannot be the leader.

![[Ripetizioni-1797154324913.webp]]

### Eventual Leader Election

In real-world systems, **which are asynchronous or partially synchronous**, implementing a **perfect failure detector** is impossible because a network delay is **indistinguishable from a crash**. Therefore, we implement the oracle $\Omega$:
- We do not elect a permanent leader, but rather a **trusted** one for the moment;
- Processes can change their minds and elect another trusted process.

This algorithm has two properties:
- **ELD1, Eventual Accuracy:** there is a time after which all correct processes place their trust in the same correct process.
- **ELD2, Eventual Agreement:** there is a time after which no two correct processes choose different correct leaders.

> [!important]
> $\Omega$ does not guarantee immediate stability; leaders can temporarily change before converging on the final election (*stabilization*).

$$
\begin{aligned}
&\textbf{Algorithm 2.8: } \text{Monarchical Eventual Leader Detection} \\
&\textbf{Implements:} \text{ EventualLeaderDetector, instance } \Omega. \\
&\textbf{Uses:} \text{ EventuallyPerfectFailureDetector, instance } \diamond\mathcal{P}. \\
& \\
&\textbf{upon event } \langle \Omega, \text{Init} \rangle \textbf{ do} \\
&\quad \text{suspected} := \emptyset; \\
&\quad \text{leader} := \bot; \\
& \\
&\textbf{upon event } \langle \diamond\mathcal{P}, \text{Suspect} \mid p \rangle \textbf{ do} \\
&\quad \text{suspected} := \text{suspected} \cup \{p\}; \\
& \\
&\textbf{upon event } \langle \diamond\mathcal{P}, \text{Restore} \mid p \rangle \textbf{ do} \\
&\quad \text{suspected} := \text{suspected} \setminus \{p\}; \\
& \\
&\textbf{upon } \text{leader} \neq \text{maxrank}(\Pi \setminus \text{suspected}) \textbf{ do} \\
&\quad \text{leader} := \text{maxrank}(\Pi \setminus \text{suspected}); \\
&\quad \textbf{trigger } \langle \Omega, \text{Trust} \mid \text{leader} \rangle;
\end{aligned}
$$

$$
\begin{aligned}
&\textbf{Algorithm 2.9: } \text{Elect Lower Epoch} \\
&\textbf{Implements: } \text{EventualLeaderDetector, instance } \Omega \\
&\textbf{Uses: } \text{FairLossPointToPointLinks, instance } fll \\[6pt]
&\textbf{upon event } \langle \Omega, \text{Init} \rangle \textbf{ do} \\
&\quad \text{epoch} := 0; \\
&\quad \text{store}(\text{epoch}); \\
&\quad \text{candidates} := \emptyset; \\
&\quad \text{trigger } \langle \Omega, \text{Recovery} \rangle; \\[6pt]
&\textbf{upon event } \langle \Omega, \text{Recovery} \rangle \textbf{ do} \\
&\quad \text{leader} := \text{maxrank}(\Pi); \\
&\quad \text{trigger } \langle \Omega, \text{Trust} \mid \text{leader} \rangle; \\
&\quad \text{delay} := \Delta; \\
&\quad \text{retrieve}(\text{epoch}); \\
&\quad \text{epoch} := \text{epoch} + 1; \\
&\quad \text{store}(\text{epoch}); \\
&\quad \textbf{forall } p \in \Pi \textbf{ do} \\
&\qquad \text{trigger } \langle fll, \text{Send} \mid p, [\text{HEARTBEAT}, \text{epoch}] \rangle; \\
&\quad \text{candidates} := \emptyset; \\
&\quad \text{starttimer}(\text{delay}); \\[6pt]
&\textbf{upon event } \langle \text{Timeout} \rangle \textbf{ do} \\
&\quad \text{newleader} := \text{select}(\text{candidates}); \\
&\quad \textbf{if } \text{newleader} \neq \text{leader} \textbf{ then}\\
&\qquad \text{delay} := \text{delay} + \Delta; \\
&\qquad \text{leader} := \text{newleader};\\
&\qquad \text{trigger } \langle \Omega, \text{Trust} \mid \text{leader} \rangle;\\
&\quad \textbf{forall } p \in \Pi \textbf{ do} \\
&\qquad \text{trigger } \langle fll, \text{Send} \mid p, [\text{HEARTBEAT}, \text{epoch}] \rangle;\\
&\quad \text{candidates} := \emptyset; \\
&\quad \text{starttimer}(\text{delay}); \\[6pt]
&\textbf{upon event } \langle fll, \text{Deliver} \mid q, [\text{HEARTBEAT}, ep] \rangle \textbf{ do} \\
&\quad \textbf{if exists } (s, e) \in \text{candidates} \text{ such that } s = q \land e < ep \textbf{ then} \\
&\qquad \text{candidates} := \text{candidates} \setminus \{(q, e)\}; \\
&\quad \text{candidates} := \text{candidates} \cup \{(q, ep)\};
\end{aligned}
$$

| Feature | Algorithm 2.8: Monarchical $\Omega$ | Algorithm 2.9: Elect Lower Epoch |
| :--- | :--- | :--- |
| **Failure Model** | **Crash-stop** (crashed nodes never restart) | **Crash-recovery** (nodes can crash and restart) |
| **Underlying Abstraction** | Eventually Perfect Failure Detector ($\diamond\mathcal{P}$) | Fair-Loss Point-to-Point Links (`fll`) + local timers |
| **Stable Storage** | Not required (volatile memory only) | **Required** (`store`/`retrieve` for `epoch`) |
| **Selection Criterion** | Highest rank among non-suspected nodes (`maxrank`) | **Lowest `epoch`** (with `maxrank` as tie-breaker) |
| **Liveness Tracking** | Delegated to $\diamond\mathcal{P}$ (`Suspect` / `Restore`) | Built-in via periodic `HEARTBEAT` messages and adaptive `Timeout` (`delay := delay + Δ`) |
| **Node Tracking Logic** | **By exclusion** (tracks `suspected`, assumes everyone else is alive) | **By inclusion** (resets `candidates` every round, tracks only received heartbeats) |
| **Execution Style** | Reactive (updates leader immediately upon `Suspect`/`Restore`) | Round-based (re-evaluates leader only on `Timeout`) |
| **Handling Flapping Nodes** | Not applicable (no recovery) | Penalizes frequent restarts by incrementing `epoch` on each `Recovery` |

---

## Broadcast Communications

Until now, we studied how a process can communicate with another process; now we want to study how a process can communicate with an entire group of processes. This type of communication is called **broadcast communication**. We have several algorithms.

### Best-Effort Broadcast (BEB)

When a process wants to send a message, the system tries to deliver it to all processes. It guarantees reliability only if the sender does not crash.

This algorithm has three properties:
- **BEB1, Validity:** if a correct process broadcasts a message $m$, then every correct process eventually delivers $m$.
- **BEB2, No Duplication:** no message is delivered more than once.
- **BEB3, No Creation:** if a process delivers a message $m$ with sender $s$, then $m$ was previously broadcast by process $s$.

$$
\begin{aligned}
&\textbf{Algorithm 3.1: } \text{Basic Broadcast} \\
&\textbf{Implements:} \text{ BestEffortBroadcast, instance } beb. \\
&\textbf{Uses:} \text{ PerfectPointToPointLinks, instance } pl. \\[0.8em]
&\textbf{upon event } \langle beb, \text{Broadcast} \mid m \rangle \textbf{ do} \\
&\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad \quad \textbf{trigger } \langle pl, \text{Send} \mid q, m \rangle; \\[0.8em]
&\textbf{upon event } \langle pl, \text{Deliver} \mid p, m \rangle \textbf{ do} \\
&\quad \textbf{trigger } \langle beb, \text{Deliver} \mid p, m \rangle;
\end{aligned}
$$

> [!warning]
> If the sender crashes after sending $m$ to half of the nodes, the network does nothing for the remaining nodes: the system ends up in an inconsistent state.

![[Ripetizioni-1797161672403.webp]]

### Reliable Broadcast (RB)

**Reliable Broadcast** solves the sender-crash problem by adding one property:
- **RB4, Agreement:** if a correct process delivers a message $m$, then all correct processes eventually deliver $m$. It does not matter if the original sender subsequently fails.

![[Ripetizioni-1797161978010.webp]]

> [!warning]
> **BEB** ensures the reliability of communication when the sender is correct. **RB** also ensures agreement among correct processes on message delivery.

We have two types of implementations: **Lazy Reliable Broadcast** and **Eager Reliable Broadcast**.

#### Lazy Reliable Broadcast

**Lazy Reliable Broadcast** uses BEB and the Perfect Failure Detector ($\mathcal{P}$). Each process keeps track of messages received from each sender $s$. It does not rebroadcast anything as long as $s$ is alive. Only when the Perfect Failure Detector ($\mathcal{P}$) signals `Crash | s` do all nodes retransmit via `beb` the messages they received from $s$.

$$
\begin{aligned}
&\textbf{Algorithm 3.2: } \text{Lazy Reliable Broadcast} \\
&\textbf{Implements:} \text{ ReliableBroadcast, instance } rb. \\
&\textbf{Uses:} \\
&\quad \text{BestEffortBroadcast, instance } beb; \\
&\quad \text{PerfectFailureDetector, instance } \mathcal{P}. \\[0.8em]
&\textbf{upon event } \langle rb, \text{Init} \rangle \textbf{ do} \\
&\quad \text{correct} := \Pi; \quad \text{// Initially assume all processes are alive} \\
&\quad \text{from}[p] := [\emptyset]^N; \quad \text{// Store delivered messages per original sender } p \\[0.8em]
&\textbf{upon event } \langle rb, \text{Broadcast} \mid m \rangle \textbf{ do} \\
&\quad \textbf{trigger } \langle beb, \text{Broadcast} \mid [\text{Data}, \textit{self}, m] \rangle; \quad \text{// Tag } m \text{ with original sender and send via BEB} \\[0.8em]
&\textbf{upon event } \langle beb, \text{Deliver} \mid p, [\text{Data}, s, m] \rangle \textbf{ do} \\
&\quad \textbf{if } m \notin \text{from}[s] \textbf{ then} \quad \text{// Prevent duplicate delivery (RB2)} \\
&\quad \quad \textbf{trigger } \langle rb, \text{Deliver} \mid s, m \rangle; \quad \text{// Deliver } m \text{ to the application layer} \\
&\quad \quad \text{from}[s] := \text{from}[s] \cup \{m\}; \quad \text{// Record } m \text{ as received from original sender } s \\
&\quad \quad \textbf{if } s \notin \text{correct} \textbf{ then} \quad \text{// If original sender } s \text{ already crashed...} \\
&\quad \quad \quad \textbf{trigger } \langle beb, \text{Broadcast} \mid [\text{Data}, s, m] \rangle; \quad \text{// ...relay } m \text{ to ensure Agreement (RB4)} \\[0.8em]
&\textbf{upon event } \langle \mathcal{P}, \text{Crash} \mid p \rangle \textbf{ do} \\
&\quad \text{correct} := \text{correct} \setminus \{p\}; \quad \text{// Mark process } p \text{ as crashed} \\
&\quad \textbf{forall } m \in \text{from}[p] \textbf{ do} \quad \text{// For every message previously received from } p \\
&\quad \quad \textbf{trigger } \langle beb, \text{Broadcast} \mid [\text{Data}, p, m] \rangle; \quad \text{// Relay via BEB so all correct nodes receive it}
\end{aligned}
$$

#### Eager Reliable Broadcast

**Eager Reliable Broadcast (ERB)** uses only `beb`. ERB can also be used in asynchronous systems because we do not need a failure detector. The logic of this algorithm is very simple: every process that receives a message for the first time immediately re-sends it to all processes. Thus, we do not have to wait for a process to fail, nor do we need to know whether a process has failed.

$$
\begin{aligned}
&\textbf{Algorithm 3.3: } \text{Eager Reliable Broadcast} \\
&\textbf{Implements:} \text{ ReliableBroadcast, instance } rb. \\
&\textbf{Uses:} \text{ BestEffortBroadcast, instance } beb. \\[0.8em]
&\textbf{upon event } \langle rb, \text{Init} \rangle \textbf{ do} \\
&\quad \text{delivered} := \emptyset; \\[0.8em]
&\textbf{upon event } \langle rb, \text{Broadcast} \mid m \rangle \textbf{ do} \\
&\quad \textbf{trigger } \langle beb, \text{Broadcast} \mid [\text{DATA}, \text{self}, m] \rangle; \\[0.8em]
&\textbf{upon event } \langle beb, \text{Deliver} \mid p, [\text{DATA}, s, m] \rangle \textbf{ do} \\
&\quad \textbf{if } m \notin \text{delivered} \textbf{ then} \\
&\quad \quad \text{delivered} := \text{delivered} \cup \{m\}; \\
&\quad \quad \textbf{trigger } \langle rb, \text{Deliver} \mid s, m \rangle; \\
&\quad \quad \textbf{trigger } \langle beb, \text{Broadcast} \mid [\text{DATA}, s, m] \rangle;
\end{aligned}
$$

Each process maintains a `delivered` set. The first time it receives $m$ (i.e., $m \notin \text{delivered}$), it adds it to `delivered`, delivers it to the application (`rb, Deliver`), and immediately rebroadcasts it to everyone via `beb, Broadcast`.

![[Ripetizioni-1797175989403.webp]]

### Uniform Reliable Broadcast (URB)

This algorithm answers the question: *"What happens if a faulty process delivers a message and then crashes?"* In RB, a process can deliver a message and then crash before re-transmitting it. If no one else received $m$, healthy processes never deliver it. This is a problem if the crashed process already performed an action. Therefore, **URB** introduces a stronger property:
- **URB4, Uniform Agreement:** if a message $m$ is delivered by *any* process (correct or faulty), then all correct processes must eventually deliver $m$.

In this algorithm, when a process receives $m$ for the first time, it puts it into a `pending` set and re-transmits it using `beb` to everyone else. Every process tracks who has already received or re-transmitted $m$ using a set `ack[m]`. A process performs `urb, Deliver` only when the condition `canDeliver(m)` holds—that is, when it has mathematical certainty that at least one correct process already has $m$.

![[Ripetizioni-1797176909417.webp|673]]

![[Ripetizioni-1797176920342.webp|678]]

#### Synchronous System (All-Ack URB)

$$
\begin{aligned}
&\textbf{Algorithm 3.4: } \text{All-Ack Uniform Reliable Broadcast} \\
&\textbf{Implements:} \text{ UniformReliableBroadcast, instance } urb. \\
&\textbf{Uses:} \text{ BestEffortBroadcast, instance } beb; \\
&\quad \text{PerfectFailureDetector, instance } \mathcal{P}. \\[0.8em]
&\textbf{upon event } \langle urb, \text{Init} \rangle \textbf{ do} \\
&\quad \text{delivered} := \emptyset; \quad \text{// Set of messages already urb-delivered} \\
&\quad \text{pending} := \emptyset; \quad \text{// Set of } (s, m) \text{ pairs seen and currently being relayed} \\
&\quad \text{correct} := \Pi; \quad \text{// Initially assume all processes are alive} \\
&\quad \textbf{forall } m \textbf{ do } \text{ack}[m] := \emptyset; \quad \text{// Track processes that have acknowledged (relayed) } m \\[0.8em]
&\textbf{upon event } \langle urb, \text{Broadcast} \mid m \rangle \textbf{ do} \\
&\quad \text{pending} := \text{pending} \cup \{(\text{self}, m)\}; \quad \text{// Mark } m \text{ as pending to avoid re-sending on self-delivery} \\
&\quad \textbf{trigger } \langle beb, \text{Broadcast} \mid [\text{DATA}, \text{self}, m] \rangle; \quad \text{// Send } m \text{ tagged with original sender via BEB} \\[0.8em]
&\textbf{upon event } \langle beb, \text{Deliver} \mid p, [\text{DATA}, s, m] \rangle \textbf{ do} \\
&\quad \text{ack}[m] := \text{ack}[m] \cup \{p\}; \quad \text{// Record that process } p \text{ has received and relayed } m \\
&\quad \textbf{if } (s, m) \notin \text{pending} \textbf{ then} \quad \text{// If this is the first time seeing } m \\
&\quad \quad \text{pending} := \text{pending} \cup \{(s, m)\}; \quad \text{// Add } (s, m) \text{ to pending} \\
&\quad \quad \textbf{trigger } \langle beb, \text{Broadcast} \mid [\text{DATA}, s, m] \rangle; \quad \text{// Relay } m \text{ to everyone (acts as implicit ack)} \\[0.8em]
&\textbf{upon event } \langle \mathcal{P}, \text{Crash} \mid p \rangle \textbf{ do} \\
&\quad \text{correct} := \text{correct} \setminus \{p\}; \quad \text{// Remove crashed process } p \text{ from the set of alive processes} \\[0.8em]
&\textbf{function } \text{candeliver}(m) \textbf{ returns } \text{Boolean} \textbf{ is} \\
&\quad \textbf{return } (\text{correct} \subseteq \text{ack}[m]); \quad \text{// True once every currently alive process has acked } m \\[0.8em]
&\textbf{upon exists } (s, m) \in \text{pending} \textbf{ such that } \text{candeliver}(m) \land m \notin \text{delivered} \textbf{ do} \\
&\quad \text{delivered} := \text{delivered} \cup \{m\}; \quad \text{// Mark } m \text{ as delivered to prevent duplicates (URB2)} \\
&\quad \textbf{trigger } \langle urb, \text{Deliver} \mid s, m \rangle; \quad \text{// Safely deliver } m \text{ to the application (ensures URB4)}
\end{aligned}
$$

#### Asynchronous System

> [!warning]
> We need to assume a majority of correct processes. Suppose the system contains $n$ processes.

A majority of processes is correct when:
$$\boxed{\#\text{Correct} > \frac{n}{2}}$$

![[Ripetizioni-1797177345093.webp]]

### ACK Implosion

When a sender broadcasts a message to $N$ processes and requests an acknowledgment (`ACK`) from all of them (to know when to clear the buffer or guarantee delivery), all $N$ recipients respond simultaneously to the same sender. The sender is inundated with a flood of $O(N)$ incoming packets at the same time: the sender's bandwidth and CPU saturate, network buffers overflow, and the resulting ACKs are lost. This triggers unnecessary retransmissions that further worsen congestion, degrading system performance as $N$ grows.

To prevent everyone from communicating directly with the sender, processes are organized into a **tree topology** with a branching factor of $k$, with the sender as the root.

**How it works (bottom-up aggregation):**
1. **Leaves:** when they receive the message, they send their ACK only to their parent node.
2. **Internal nodes:** wait to receive ACKs from all their $k$ children, aggregate them into a single cumulative ACK, and forward it to their parent.
3. **Root (sender):** receives only $k$ ACKs (one from each immediate child) instead of $N - 1$. When they all arrive, it is confident that the entire tree has received the message.

### Probabilistic Broadcast

When we need a more scalable algorithm, we can sacrifice deterministic guarantees. **Probabilistic Broadcast** follows a different philosophy: it does not guarantee delivery of every message to every process, but it attempts to guarantee a very high probability of delivery.

This algorithm has three properties:
- **PB1, Probabilistic Validity:** there is a positive value $\epsilon$ such that when a correct process broadcasts a message $m$, the probability that every correct process eventually delivers $m$ is at least $1 - \epsilon$.
- **PB2, No Duplication:** no message is delivered more than once.
- **PB3, No Creation:** if a process delivers a message $m$ with sender $s$, then $m$ was previously broadcast by $s$.

Probabilistic broadcast relies on a technique called **gossip dissemination**. The main idea is that each process forwards a received message to a limited number of randomly selected processes. Instead of sending a message to every process in the system, each process selects only $k$ targets.

**How gossip dissemination works:**
If a process wants to broadcast a message:
- The original process sends the message to $k$ randomly selected processes;
- Each process that receives the message forwards it to another $k$ randomly selected processes;
- This process continues for a limited number of rounds $r$.

Random selection is used to make dissemination more scalable in large and dynamic distributed systems.

#### Eager Probabilistic Gossip

The classic implementation uses Fair-Loss Links (`fll`) and is based on two fundamental parameters:
- **Fanout ($k$):** the number of randomly chosen processes to forward the message to.
- **Rounds ($R$):** the maximum number of "hops" (TTL) the message can make before stopping.

**Protocol:**
1. **Broadcast:** the sender delivers $m$ to itself, adds it to `delivered`, and sends `[GOSSIP, self, m, R - 1]` to $k$ randomly chosen processes.
2. **Receive (`fll, Deliver`):** when a node receives `[GOSSIP, s, m, r]`:
   - If $m \notin \text{delivered}$: adds it to `delivered` and triggers `pb, Deliver`.
   - If $r > 0$: chooses $k$ other nodes at random and forwards `[GOSSIP, s, m, r - 1]`.

The spread grows exponentially like an epidemic. With a fanout $k$ proportional to $\log N$ (and $R \approx \log_k N$), the probability of the message reaching the entire network approaches $1$, using only $O(N \log N)$ messages instead of $O(N^2)$.

---

## Consensus

### Consensus Properties and FLP Impossibility

**Consensus** is the fundamental problem in a dependable distributed system. A group of $N$ processes, communicating through messages and subject to crashes, each proposes an initial value and must reach an agreement on a single final value.

In the crash-stop model, an algorithm solves consensus if it guarantees these properties:
- **C1, Termination:** every correct process eventually decides on a value;
- **C2, Validity:** if a process decides on a value $v$, then $v$ was proposed by some process;
- **C3, Integrity:** no process makes a decision more than once;
- **C4, Agreement:** no pair of correct processes decides on different values.

> [!important] FLP Impossibility Result
> No deterministic algorithm can guarantee reaching consensus in an asynchronous system, even if only one process may fail by crashing.

### Flooding Consensus

Each process maintains a `proposal_set` containing all the proposed values it has become aware of (initially, only its own). The algorithm proceeds in rounds: at every round, every process floods the network by sending its own `proposal_set` to everyone and adds the received `proposal_set`s to its own set. When all processes arrive at having exactly the same `proposal_set`, they apply the same deterministic function (usually `min(proposal_set)`) and decide on the same value. This algorithm uses `beb` and a Perfect Failure Detector ($\mathcal{P}$).

$$
\begin{aligned}
&\textbf{Algorithm 5.1: } \text{Flooding Consensus} \\
&\textbf{Implements: } \text{Consensus, instance } c \\
&\textbf{Uses: } \text{BestEffort Broadcast, instance } beb; \ \text{PerfectFD, instance } P \\[10pt]

&\textbf{upon event } (c, \text{Init}) \text{ do} \quad {\color{gray}\text{// Initialization handler}} \\
&\quad \text{correct} := \Pi; \quad {\color{gray}\text{// Assume all processes are alive}} \\
&\quad \text{round} := 1; \quad {\color{gray}\text{// Start at round 1}} \\
&\quad \text{decision} := \bot; \quad {\color{gray}\text{// No decision made yet}} \\
&\quad \text{receivedfrom} := [\emptyset]^N; \quad {\color{gray}\text{// Senders received from in each round}} \\
&\quad \text{proposals} := [\emptyset]^N; \quad {\color{gray}\text{// Known proposals in each round}} \\
&\quad \text{receivedfrom}[0] := \Pi; \quad {\color{gray}\text{// Round 0 baseline: all processes alive}} \\[10pt]

&\textbf{upon event } (P, \text{Crash} \mid p) \text{ do} \quad {\color{gray}\text{// PerfectFD reports crash of } p} \\
&\quad \text{correct} := \text{correct} \setminus \{p\}; \quad {\color{gray}\text{// Remove } p \text{ from alive processes}} \\[10pt]

&\textbf{upon event } (c, \text{Propose} \mid v) \text{ do} \quad {\color{gray}\text{// Application proposes value } v} \\
&\quad \text{proposals}[1] := \text{proposals}[1] \cup \{v\}; \quad {\color{gray}\text{// Add own proposal to round 1}} \\
&\quad \text{trigger } (beb, \text{Broadcast} \mid [\text{PROPOSAL}, 1, \text{proposals}[1]]); \quad {\color{gray}\text{// Broadcast round 1 proposals}} \\[10pt]

&\textbf{upon event } (beb, \text{Deliver} \mid p, [\text{PROPOSAL}, r, ps]) \text{ do} \quad {\color{gray}\text{// Receive round } r \text{ proposals from } p} \\
&\quad \text{receivedfrom}[r] := \text{receivedfrom}[r] \cup \{p\}; \quad {\color{gray}\text{// Record sender } p \text{ for round } r} \\
&\quad \text{proposals}[r] := \text{proposals}[r] \cup ps; \quad {\color{gray}\text{// Merge received proposals}} \\[10pt]

&\textbf{upon } \text{correct} \subseteq \text{receivedfrom}[\text{round}] \land \text{decision} = \bot \text{ do} \quad {\color{gray}\text{// Received from all alive processes in this round}} \\
&\quad \text{if } \text{receivedfrom}[\text{round}] = \text{receivedfrom}[\text{round} - 1] \text{ then} \quad {\color{gray}\text{// No new crashes in this round}} \\
&\qquad \text{decision} := \min(\text{proposals}[\text{round}]); \quad {\color{gray}\text{// Pick minimum value deterministically}} \\
&\qquad \text{trigger } (beb, \text{Broadcast} \mid [\text{DECIDED}, \text{decision}]); \quad {\color{gray}\text{// Broadcast decision for early termination}} \\
&\qquad \text{trigger } (c, \text{Decide} \mid \text{decision}); \quad {\color{gray}\text{// Output final decision locally}} \\
&\quad \text{else} \quad {\color{gray}\text{// At least one crash occurred in this round}} \\
&\qquad \text{trigger } (beb, \text{Broadcast} \mid [\text{PROPOSAL}, \text{round} + 1, \text{proposals}[\text{round}]]); \quad {\color{gray}\text{// Forward proposals to next round}} \\
&\qquad \text{round} := \text{round} + 1; \quad {\color{gray}\text{// Advance to next round}} \\[10pt]

&\textbf{upon event } (beb, \text{Deliver} \mid p, [\text{DECIDED}, v]) \\
&\quad \text{such that } p \in \text{correct} \land \text{decision} = \bot \text{ do} \quad {\color{gray}\text{// Early decision from a live process}} \\
&\quad \text{decision} := v; \quad {\color{gray}\text{// Adopt received decision}} \\
&\quad \text{trigger } (beb, \text{Broadcast} \mid [\text{DECIDED}, \text{decision}]); \quad {\color{gray}\text{// Relay decision to all processes}} \\
&\quad \text{trigger } (c, \text{Decide} \mid \text{decision}). \quad {\color{gray}\text{// Output final decision locally}}
\end{aligned}
$$

- **Validity** and **Integrity** follow from the properties of the communication channels.
- **Termination:** after at most $N$ rounds the processes decide (there are at most $N - 1$ crashes, so at least one round has no new crash).
- **Agreement:** correct processes apply the same deterministic function to the same set of values.

### Flooding Uniform Consensus

**Flooding Uniform Consensus** is the version of Flooding Consensus that guarantees **Uniform Agreement**, which states: no process, correct or crashed, can decide a different value from another.

$$
\begin{aligned}
&\textbf{Algorithm 5.3: } \text{Flooding Uniform Consensus} \\
&\textbf{Implements: } \text{UniformConsensus, instance } uc \\
&\textbf{Uses: } \text{BestEffort Broadcast, instance } beb; \ \text{PerfectFD, instance } P \\[10pt]

&\textbf{upon event } (uc, \text{Init}) \text{ do} \quad {\color{gray}\text{// Initialization handler}} \\
&\quad \text{correct} := \Pi; \quad {\color{gray}\text{// Assume all processes are alive}} \\
&\quad \text{round} := 1; \quad {\color{gray}\text{// Start at round 1}} \\
&\quad \text{decision} := \bot; \quad {\color{gray}\text{// No decision made yet}} \\
&\quad \text{proposalset} := \emptyset; \quad {\color{gray}\text{// Set of all known proposals}} \\
&\quad \text{receivedfrom} := \emptyset; \quad {\color{gray}\text{// Senders received from in current round}} \\[10pt]

&\textbf{upon event } (P, \text{Crash} \mid p) \text{ do} \quad {\color{gray}\text{// PerfectFD reports crash of } p} \\
&\quad \text{correct} := \text{correct} \setminus \{p\}; \quad {\color{gray}\text{// Remove } p \text{ from alive processes}} \\[10pt]

&\textbf{upon event } (uc, \text{Propose} \mid v) \text{ do} \quad {\color{gray}\text{// Application proposes value } v} \\
&\quad \text{proposalset} := \text{proposalset} \cup \{v\}; \quad {\color{gray}\text{// Add own proposal to known set}} \\
&\quad \text{trigger } (beb, \text{Broadcast} \mid [\text{PROPOSAL}, 1, \text{proposalset}]); \quad {\color{gray}\text{// Broadcast round 1 proposals}} \\[10pt]

&\textbf{upon event } (beb, \text{Deliver} \mid p, [\text{PROPOSAL}, r, ps]) \\
&\quad \text{such that } r = \text{round} \text{ do} \quad {\color{gray}\text{// Process messages of the current round}} \\
&\quad \text{receivedfrom} := \text{receivedfrom} \cup \{p\}; \quad {\color{gray}\text{// Record sender } p \text{ for current round}} \\
&\quad \text{proposalset} := \text{proposalset} \cup ps; \quad {\color{gray}\text{// Merge received proposals}} \\[10pt]

&\textbf{upon } \text{correct} \subseteq \text{receivedfrom} \land \text{decision} = \bot \text{ do} \quad {\color{gray}\text{// Received from all alive processes in this round}} \\
&\quad \text{if } \text{round} = N \text{ then} \quad {\color{gray}\text{// All } N \text{ rounds done (at least one crash-free round)}} \\
&\qquad \text{decision} := \min(\text{proposalset}); \quad {\color{gray}\text{// Pick minimum value deterministically}} \\
&\qquad \text{trigger } (uc, \text{Decide} \mid \text{decision}); \quad {\color{gray}\text{// Output final decision locally}} \\
&\quad \text{else} \quad {\color{gray}\text{// More rounds left; no early decision (Uniform Agreement)}} \\
&\qquad \text{round} := \text{round} + 1; \quad {\color{gray}\text{// Advance to next round}} \\
&\qquad \text{receivedfrom} := \emptyset; \quad {\color{gray}\text{// Reset senders for the new round}} \\
&\qquad \text{trigger } (beb, \text{Broadcast} \mid [\text{PROPOSAL}, \text{round}, \text{proposalset}]). \quad {\color{gray}\text{// Forward proposals to next round}}
\end{aligned}
$$

### Paxos

#### Roles and Core Ideas

In Flooding Consensus, we use a perfect failure detector and therefore a synchronous system. In the real world, we have an asynchronous system. **Paxos** solves consensus in a much more realistic model: we have a partially synchronous model, and we can have crash-stop or crash-recovery failures. Messages can take an arbitrarily long time to be delivered, and they can be duplicated or lost. Processes can have arbitrary execution speeds, can crash, and can restart after a crash.

Paxos divides processes into three roles:
1. **Proposer:** processes that can propose a value;
2. **Acceptor:** processes that participate in value selection and can accept proposals;
3. **Learner:** processes that obtain the final decided value.

A single acceptor is not enough (if it crashes, everything comes to a halt)—so we use multiple acceptors and make decisions based on a **majority (quorum)**, because any two majorities always intersect in at least one node. Acceptors must be able to accept multiple proposals (otherwise, if proposals arrive in different orders, the system will reach a deadlock)—therefore, each proposal is assigned a unique, ever-increasing number $n$ (a "ballot").

To prevent acceptors from choosing different values, strict rules are introduced. The initial rule is: an acceptor can accept at most one value, and a value is chosen when a majority of acceptors accept it. A majority is required to ensure that only one value is accepted.

- **Trial P1:** an acceptor must accept the first proposal it receives. However, there is a problem (deadlock) if multiple values are proposed concurrently by different proposers. Therefore, an acceptor must be able to accept multiple proposals. The solution is to keep track of the different proposals by assigning each one a unique proposal number. <mark style="background:rgba(173, 239, 239, 0.55)">We may allow multiple proposals to be accepted, but all accepted proposals must be of equal value.</mark>
- **Trial P2:** if a proposal with value $v$ is chosen, every higher-numbered proposal that is chosen has value $v$.

#### Evolution of Rules (Safety Invariants)

> [!info] Initial Rule
> An acceptor can accept at most one value, and a value is **chosen** when a **majority** of acceptors accept it. A majority is required because any two majorities intersect in at least one acceptor, guaranteeing that at most one value can be **chosen**.

- **P1:** An acceptor must accept the first proposal it receives.
  - **Problem (Deadlock):** If multiple proposers concurrently propose different values, none might reach a majority (e.g., $A_1$ accepts $v_1$, $A_2$ accepts $v_2$, $A_3$ accepts $v_3$). To avoid deadlock, an acceptor must be allowed to accept **multiple proposals**.
  - **Solution:** Assign each proposal a unique, totally ordered **proposal number** $n$, forming a pair $(n, v)$. A value is **chosen** when a single proposal with that value is accepted by a majority of acceptors. Multiple proposals may be chosen, **but all chosen proposals must have the same value**.
- **P2 (Safety Goal):** If a proposal with value $v$ is **chosen**, then every higher-numbered proposal that is **chosen** must also have value $v$.

To guarantee **P2**, we refine it step by step:
- **P2a:** If a proposal with value $v$ is **chosen**, then every higher-numbered proposal **accepted by any acceptor** must have value $v$.
  - *Problem (conflict with P1):* Suppose $(n, v)$ is chosen by a majority, while an isolated acceptor $c$ never saw it. If a new proposer wakes up and sends $(n', v')$ with $n' > n$ and $v' \neq v$ to $c$, then $c$ is forced by **P1** to accept it—violating **P2a**.
- **P2b:** If a proposal with value $v$ is **chosen**, then every higher-numbered proposal **issued by any proposer** must have value $v$.
  - *(Moving the constraint to proposers ensures P2a and P1 never conflict.)*
- **P2c (How to enforce P2b):** For any $v$ and $n$, if a proposal $(n, v)$ is issued, then there exists a **majority set $S$** of acceptors such that either:
  1. No acceptor in $S$ has accepted any proposal numbered less than $n$, **or**
  2. $v$ is the value of the **highest-numbered** proposal among all proposals numbered less than $n$ accepted by acceptors in $S$.

To maintain **P2c**, a proposer wanting to issue proposal $n$ must first query a majority of acceptors about previously accepted proposals and prevent them from accepting older ones in the meantime.

> [!summary] Resume
> Under P1, an acceptor must accept the first proposal it receives; however, concurrent proposals can lead to a deadlock, so an acceptor must be able to accept multiple proposals. To manage this, we assign a unique number $n$ to each proposal, forming pairs $(n, v)$.
> Under P2, we require that if a proposal with value $v$ has been chosen, then any subsequently chosen proposal with a higher number $n$ must also have the value $v$. To ensure P2, we first refine it into P2a (any proposal with a higher number $n$ that is accepted by any acceptor must have the value $v$); however, since P2a can conflict with P1, we shift the constraint to the proposers via P2b (any proposal with a higher number $n$ issued by any proposer must have the value $v$).
> Finally, P2c specifies how to guarantee P2b: if a proposal $(n, v)$ is issued, there must exist a majority $S$ of acceptors such that either no acceptor in $S$ has accepted any proposal with a number less than $n$, or $v$ is the value of the proposal with the highest number among those less than $n$ that have been accepted by the acceptors in $S$.

The protocol is divided into two main phases (each consisting of a request and a response), followed by the learning phase:

#### Prepare / Promise Phase

- **Phase 1a — Prepare Request:** A proposer chooses a new, unique proposal number $n$ and sends $(\text{PREPARE}, n)$ to a majority of acceptors, asking:
  - *(a)* Can you promise not to accept any proposal numbered less than $n$?
  - *(b)* What is the highest-numbered proposal (if any) you have already accepted?
- **Phase 1b — Promise (Acceptor Response):** Upon receiving $(\text{PREPARE}, n)$:
  - If $n$ is **greater** than any prepare number it has already responded to, the acceptor **promises** never to accept any proposal numbered $< n$ and replies with:
    - $(\text{ACK}, n, n', v')$ if it previously accepted a proposal, where $(n', v')$ is the highest-numbered one;
    - $(\text{ACK}, n, \perp, \perp)$ if it has not accepted any proposal yet.
  - Otherwise (if it already responded to a prepare with $n' \ge n$), it rejects the request with $(\text{NACK}, n')$ (or ignores it).

#### Accept / Accepted Phase

- **Phase 2a — Accept Request:** If the proposer receives $\text{ACK}$ responses from a **majority** of acceptors, it sends $(\text{ACCEPT}, n, v)$ to those acceptors, where:
  - $n$ is the proposal number from Phase 1;
  - $v$ is the value of the **highest-numbered** proposal returned in the $\text{ACK}$s, or the proposer's own value if all acceptors returned $\perp$.
- **Phase 2b — Acceptance:** Upon receiving $(\text{ACCEPT}, n, v)$, an acceptor accepts the proposal **unless** it has already responded to a $\text{PREPARE}$ request with a number **greater** than $n$.

#### Learning Phase

- Whenever an acceptor accepts a proposal $(n, v)$, it sends $(\text{ACCEPTED}, n, v)$ to all **learners**.
- Once a learner receives $(\text{ACCEPTED}, n, v)$ from a **majority** of acceptors, it knows $v$ is chosen, executes $\text{Decide}(v)$, and can broadcast $(\text{DECIDE}, v)$ to inform the other learners.

#### Liveness Issues and Practical Solution

- **Competing Proposers (Livelock):** If two proposers continuously send $\text{PREPARE}$ requests with increasing numbers ($n_1 < n_2 < n_3 < \dots$), each invalidates the other's Phase 1 promise before Phase 2 can complete. **Safety** is always preserved, but the protocol fails to terminate (**Liveness** is lost, consistent with FLP).
- **Practical Solution:** Use an external **Leader Election** mechanism (e.g., an Eventual Leader Detector $\Omega$) so that, during stable periods, only a single distinguished proposer (the **leader**) issues proposals. Without contention, Paxos completes cleanly in 2 phases (and elects a new leader if the current one crashes).

| Proprietà | Categoria | Significato in Paxos | Quando è garantita? |
| :--- | :--- | :--- | :--- |
| **Validity** | **Safety** | Si può scegliere solo un valore proposto | **Sempre** |
| **Agreement** *(Uniform)* | **Safety** | Al massimo un unico valore viene scelto/appreso | **Sempre** |
| **Integrity** | **Safety** | Si decide solo ciò che è scelto da una maggioranza, max 1 volta | **Sempre** |
| **Termination** | **Liveness** | Alla fine un valore viene scelto e tutti i learner corretti decidono | **Solo** con maggioranza viva + sincronia parziale + **leader unico** |
