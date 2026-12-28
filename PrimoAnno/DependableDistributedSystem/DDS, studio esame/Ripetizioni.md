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
