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

---

## Ordered Communication

A reliable broadcast ensures that every correct process delivers the same set of messages, but it does not impose any property on the order of delivery. Without order guarantees, serious application inconsistencies can arise. **Ordered communication** adds one or more ordering properties to reliable broadcast. We have three categories:
1. **FIFO order**;
2. **Causal order**;
3. **Total Order / Atomic broadcast**.

### FIFO Broadcast

**FIFO broadcast** ensures that messages sent from the same sender are delivered to all processes in the same order in which they were issued.

The properties of FIFO Reliable Broadcast are:
- **FRB1–FRB4:** satisfies all the basic properties of Reliable Broadcast (validity, no duplication, no creation, agreement);
- **FRB5, FIFO Delivery:** if a process $p$ emits message $m_1$ before $m_2$, then no correct process delivers $m_2$ unless it has previously delivered $m_1$.

$$
\begin{aligned}
&\textbf{Algorithm 3.12: Broadcast with Sequence Number}\\[4pt]
&\textbf{Implements: } \text{FIFOReliableBroadcast, instance } frb.\\
&\textbf{Uses: } \text{ReliableBroadcast, instance } rb.\\[10pt]

&\textbf{upon event } \langle frb, Init \rangle \textbf{ do} \quad {\color{gray}\text{// Initialization handler}}\\
&\qquad lsn := 0; \quad {\color{gray}\text{// Local sequence number for outgoing messages}}\\
&\qquad pending := \emptyset; \quad {\color{gray}\text{// Buffer for messages received out of order}}\\
&\qquad next := [1]^N; \quad {\color{gray}\text{// Next expected sequence number for each sender (starts at 1)}}\\[10pt]

&\textbf{upon event } \langle frb, Broadcast \mid m \rangle \textbf{ do} \quad {\color{gray}\text{// Application requests FIFO broadcast of } m}\\
&\qquad lsn := lsn + 1; \quad {\color{gray}\text{// Increment own sequence number}}\\
&\qquad \textbf{trigger } \langle rb, Broadcast \mid [DATA, self, m, lsn] \rangle; \quad {\color{gray}\text{// Reliably broadcast } m \text{ tagged with sender ID and } lsn}\\[10pt]

&\textbf{upon event } \langle rb, Deliver \mid p, [DATA, s, m, sn] \rangle \textbf{ do} \quad {\color{gray}\text{// Reliable broadcast delivers message } m \text{ from sender } s}\\
&\qquad pending := pending \cup \{(s,m,sn)\}; \quad {\color{gray}\text{// Store message in the pending buffer}}\\
&\qquad \textbf{while there exists } (s,m,sn) \in pending \\
&\qquad\quad \textbf{such that } sn = next[s] \textbf{ do} \quad {\color{gray}\text{// Check if the next in-order message from } s \text{ is ready}}\\
&\qquad\qquad next[s] := next[s] + 1; \quad {\color{gray}\text{// Advance expected sequence number for sender } s}\\
&\qquad\qquad pending := pending \setminus \{(s,m,sn)\}; \quad {\color{gray}\text{// Remove message from pending buffer}}\\
&\qquad\qquad \textbf{trigger } \langle frb, Deliver \mid s,m \rangle. \quad {\color{gray}\text{// Deliver } m \text{ to the application in FIFO order}}
\end{aligned}
$$

![[Ripetizioni-1797607456887.webp]]

### Causal Order Broadcast

**Causal order** extends the concept of ordering by capturing cause-effect dependencies—that is, the happened-before relationships—between messages. A message $m_1$ has potentially caused a message $m_2$ if at least one of the following conditions is true:

![[Ripetizioni-1797607931513.webp]]

This algorithm has the following properties:
- **CRB1–CRB4:** same properties as RB1–RB4 in Reliable Broadcast;
- **CRB5, Causal Delivery:** for any message $m_1$ that potentially caused a message $m_2$ ($m_1 \rightarrow m_2$), no process delivers $m_2$ unless it has already delivered $m_1$.

> [!note] Observations
> - $\text{Causal broadcast} = \text{Reliable broadcast} + \text{Causal order}$
> - $\text{Causal order} \implies \text{FIFO order}$
> - $\text{FIFO order} \not\implies \text{Causal order}$
> - $\text{Causal order} = \text{FIFO order} + \text{Local order}$

**Local order:** if a process delivers a message $m_a$ before sending a message $m_b$, then no correct process delivers $m_b$ if it has not already delivered $m_a$.

![[Ripetizioni-1797608190937.webp]]

![[Ripetizioni-1797608196932.webp]]

![[Ripetizioni-1797608205768.webp]]

#### Waiting Causal Broadcast

$$
\begin{aligned}
&\textbf{Algorithm 3.15:} \text{ Waiting Causal Broadcast} \\[4pt]
&\textbf{Implements:} \ \text{CausalOrderReliableBroadcast, instance } crb. \\
&\textbf{Uses:} \ \text{ReliableBroadcast, instance } rb. \\[10pt]

&\mathbf{upon \ event} \ \langle crb, Init \rangle \ \mathbf{do} \quad {\color{gray}\text{// Initialization handler}} \\
&\quad V := [0]^N; \quad {\color{gray}\text{// Vector clock: count of messages delivered from each process}} \\
&\quad lsn := 0; \quad {\color{gray}\text{// Local sequence number: count of own messages broadcast so far}} \\
&\quad pending := \emptyset; \quad {\color{gray}\text{// Buffer for messages waiting on causal dependencies}} \\[10pt]

&\mathbf{upon \ event} \ \langle crb, Broadcast \mid m \rangle \ \mathbf{do} \quad {\color{gray}\text{// Application requests causal broadcast of } m} \\
&\quad W := V; \quad {\color{gray}\text{// Copy current vector clock (messages delivered before sending } m\text{)}} \\
&\quad W[rank(self)] := lsn; \quad {\color{gray}\text{// Set own entry to number of prior messages sent by self}} \\
&\quad lsn := lsn + 1; \quad {\color{gray}\text{// Increment own broadcast counter for the next message}} \\
&\quad \mathbf{trigger} \ \langle rb, Broadcast \mid [DATA, W, m] \rangle; \quad {\color{gray}\text{// Reliably broadcast } m \text{ tagged with causal vector } W} \\[10pt]

&\mathbf{upon \ event} \ \langle rb, Deliver \mid p, [DATA, W, m] \rangle \ \mathbf{do} \quad {\color{gray}\text{// Reliable broadcast delivers } m \text{ from } p \text{ with vector } W} \\
&\quad pending := pending \cup \{(p, W, m)\}; \quad {\color{gray}\text{// Store message in the pending buffer}} \\
&\quad \mathbf{while} \ \text{exists } (p', W', m') \in pending \\
&\qquad \text{such that } W' \le V \ \mathbf{do} \quad {\color{gray}\text{// Ready if all causal dependencies in } W' \text{ are already delivered in } V} \\
&\quad\quad pending := pending \setminus \{(p', W', m')\}; \quad {\color{gray}\text{// Remove ready message from pending buffer}} \\
&\quad\quad V[rank(p')] := V[rank(p')] + 1; \quad {\color{gray}\text{// Record delivery of a message from } p' \text{ in vector } V} \\
&\quad\quad \mathbf{trigger} \ \langle crb, Deliver \mid p', m' \rangle; \quad {\color{gray}\text{// Deliver } m' \text{ to the application in causal order}}
\end{aligned}
$$

> [!summary] Resume
> Initially, we initialize a vector clock $V$ (with all entries set to $0$ for every process), a counter `lsn` set to $0$, and an empty `pending` list.
> When a process wishes to perform a causal broadcast of a message $m$, it copies its current vector clock $V$ into a vector $W$, sets the entry corresponding to itself (`W[rank(self)]`) to the current value of `lsn`, increments `lsn` by $1$, and initiates a Reliable Broadcast of the message, accompanied by the vector $W$.
> Conversely, when the Reliable Broadcast mechanism delivers a message—consisting of a sender $p$, a vector clock $W$, and the content $m$—the process adds it to the `pending` list. Then, as long as there exists a message in the `pending` list whose vector clock $W'$ is less than or equal to the process's current vector clock $V$ ($W' \le V$), the process removes it from the `pending` list, increments the entry for the sender $p'$ in its own vector clock $V$ (to record that it has delivered a message from that sender), and finally delivers the message to the application.

| Property | Type | Definition | How Waiting Causal Broadcast Ensures It |
| :--- | :---: | :--- | :--- |
| **Causal Delivery** | **Safety** | If $\text{broadcast}(m) \to \text{broadcast}(m')$, no process delivers $m'$ before $m$. *(Implies FIFO delivery.)* | Each message $m$ carries its causal dependencies $W$ (with $W[i] = k - 1$ for $p_i$'s $k$-th message); a recipient holds $m$ in `pending` until $W \le V$. |
| **No Duplication** | **Safety** | No message is delivered more than once by any process. | Inherited from the underlying **Reliable Broadcast (`rb`)** and removing delivered messages from `pending`. |
| **No Creation** | **Safety** | If a process delivers $m$ with sender $s$, then $m$ was previously broadcast by $s$. | Inherited from the underlying **Reliable Broadcast (`rb`)**. |
| **Validity** | **Liveness** | If a **correct** process broadcasts $m$, it eventually delivers $m$ (never stuck forever in `pending`). | Every causal dependency in $W$ was already broadcast via `rb`; by `rb`'s Validity & Agreement, all dependencies eventually arrive, advancing $V$ until $W \le V$. |
| **Agreement** *(or Uniform Agreement)* | **Liveness** | If a message $m$ is delivered by any **correct** process *(or any process, in the Uniform variant)*, then every correct process eventually delivers $m$. | Inherited from `rb` *(or `urb`)*: all correct processes eventually receive $m$ and all of its causal dependencies, so $W \le V$ eventually holds for all of them. |

#### No-Waiting Causal Broadcast

$$
\begin{aligned}
&\textbf{Algorithm 3.13:} \text{ No-Waiting Causal Broadcast} \\[0.5em]
&\textbf{Implements:} \quad \text{CausalOrderReliableBroadcast, instance } crb. \\
&\textbf{Uses:} \quad \text{ReliableBroadcast, instance } rb. \\[0.8em]
&\mathbf{upon \ event} \ \langle crb, Init \rangle \ \mathbf{do} \\
&\quad delivered := \emptyset; \\
&\quad past := []; \\[0.8em]
&\mathbf{upon \ event} \ \langle crb, Broadcast \mid m \rangle \ \mathbf{do} \\
&\quad \mathbf{trigger} \ \langle rb, Broadcast \mid [DATA, past, m] \rangle; \\
&\quad append(past, (self, m)); \\[0.8em]
&\mathbf{upon \ event} \ \langle rb, Deliver \mid p, [DATA, mpast, m] \rangle \ \mathbf{do} \\
&\quad \mathbf{if} \ m \notin delivered \ \mathbf{do} \\
&\quad\quad \mathbf{forall} \ (s, n) \in mpast \ \mathbf{do} \\
&\quad\quad\quad \mathbf{if} \ n \notin delivered \ \mathbf{do} \\
&\quad\quad\quad\quad \mathbf{trigger} \ \langle crb, Deliver \mid s, n \rangle; \\
&\quad\quad\quad\quad delivered := delivered \cup \{n\}; \\
&\quad\quad\quad\quad \mathbf{if} \ (s, n) \notin past \ \mathbf{do} \\
&\quad\quad\quad\quad\quad append(past, (s, n)); \\
&\quad\quad \mathbf{trigger} \ \langle crb, Deliver \mid p, m \rangle; \\
&\quad\quad delivered := delivered \cup \{m\}; \\
&\quad\quad \mathbf{if} \ (p, m) \notin past \ \mathbf{do} \\
&\quad\quad\quad append(past, (p, m));
\end{aligned}
$$

![[Ripetizioni-1797611117005.webp]]

> [!summary] Resume
> With this algorithm we do not have a `pending` list; we have a `delivered` set and a `past` list. In the `past` list, pairs `(sender, message)` are saved. When a process wants to broadcast a message, it calls Reliable Broadcast. When a message is delivered from a process to another process, if the message is not in the `delivered` set, for all pairs `(sender, message)` in `mpast` (where `mpast` is the `past` list received from the sender), it checks whether the message is not yet delivered and delivers it. Also, if this pair is not in the `past` list of the receiving process, it appends the pair to its `past` list.

FIFO orders only messages from the same sender; Causal order orders only messages connected by the happened-before relationship. Since they are not always enough, we study **Total Order Broadcast** (also called **Atomic Broadcast**).

### Total Order Broadcast (Atomic Broadcast)

A **Total Order Broadcast** orders all messages, even those from different senders and those that are not causally related.

![[Ripetizioni-1797674289713.webp]]

![[Ripetizioni-1797674334302.webp]]

This algorithm has the following properties:
- All processes agree on the same set of delivered messages.
- All processes agree on the same delivery sequence.
- The delivery action behaves like an atomic event: the message is delivered to everyone or to no one, and any other messages are strictly ordered before or after it.

#### Specifications and Variants

Before defining the properties, we fix the assumptions:
- **Process set:** static set $\Pi = \{p_1, p_2, \dots, p_n\}$.
- **Channels:** perfect (messages between correct processes are delivered without loss or corruption).
- **Time model:** asynchronous (no bound on message delay or processing speed).
- **Fault model:** crash-stop (processes may halt, never send corrupted/malicious messages).

Total Order Broadcast is specified by four properties, written $\text{TO}(V, I, A, O)$:
1. **Validity ($V$):** every message broadcast by a correct process is eventually delivered.
2. **Integrity ($I$):** no spurious, duplicate, or invented messages; every delivered message was previously broadcast.
3. **Agreement ($A$):** constrains the *set* of messages delivered across processes.
4. **Order ($O$):** constrains the *sequence* in which messages are delivered.

Each of these can be **Uniform** (applies to *all* processes, including those that later crash) or **Non-Uniform** (applies *only* to correct processes).

![[Ripetizioni-1797674955430.webp]]

There are two choices for the order property: **strong** or **weak**.

| Property | Exact Statement | Type of Processes |
| :--- | :--- | :--- |
| **$\text{SUTO}$** | If any process delivers $m$ before $m'$, then no process (correct or faulty) delivers $m'$ unless it has first delivered $m$. | All processes |
| **$\text{WUTO}$** | If any two processes $p, q$ (correct or faulty) both deliver $m$ and $m'$, then $p$ delivers $m$ before $m'$ iff $q$ delivers $m$ before $m'$. | Correct processes |
| **$\text{SNUTO}$** | If a **correct** process delivers $m$ before $m'$, then no **correct** process delivers $m'$ unless it has first delivered $m$. | All processes |
| **$\text{WNUTO}$** | If two **correct** processes $p, q$ both deliver $m$ and $m'$, then $p$ delivers $m$ before $m'$ iff $q$ delivers $m$ before $m'$. | Correct processes |

![[Ripetizioni-1797676131903.webp]]

Think of the global delivery order as a fixed sequence, say: $\langle m_1, m_2, m_3 \rangle$.
- **Strong (SUTO):** every process's delivered sequence must be a **prefix** of the global sequence. If a process delivers $m_3$, it must have already delivered $m_1$ and $m_2$ before it.
- **Weak (WUTO):** skipping is allowed (so $\langle m_1, m_3 \rangle$ is OK), as long as no two messages are delivered in the opposite order ($\langle m_2, m_1 \rangle$ is still forbidden).

Combining the 2 Agreement choices (`UA`, `NUA`) with the 4 Order choices (`SUTO`, `WUTO`, `SNUTO`, `WNUTO`) gives **8 specifications**:

![[Ripetizioni-1797676573372.webp]]

![[Ripetizioni-1797677122621.webp]]

- **UA:** if any process delivers $m$, then all correct processes deliver $m$.
- **NUA:** if a correct process delivers $m$, then all correct processes deliver $m$.
- **SUTO:** every process (correct or faulty) delivers a **prefix** of the global order.
- **WUTO:** every process (correct or faulty) delivers a **subsequence** of the global order (skips allowed, no swaps).
- **SNUTO:** every **correct** process delivers a **prefix** of the global order.
- **WNUTO:** every **correct** process delivers a **subsequence** of the global order (in the same order).

#### Consensus-Based Total-Order Broadcast

To deliver all messages to all processes in the exact same order (Total Order Broadcast), for broadcasting we use Reliable Broadcast, which guarantees that every message reliably reaches every correct process's `unordered` buffer. To handle ordering, we use Consensus, which agrees round by round on the exact same batch `decided`, so every process can locally compute `sort(decided)` and deliver via Total Order Broadcast.

$$
\begin{aligned}
&\textbf{Algorithm 6.1:} \text{ Consensus-Based Total-Order Broadcast} \\[0.5em]
&\textbf{Implements:} \quad \text{TotalOrderBroadcast, instance } tob. \\
&\textbf{Uses:} \quad \text{ReliableBroadcast, instance } rb; \ \text{Consensus (multiple instances)}. \\[0.8em]
&\mathbf{upon \ event} \ \langle tob, Init \rangle \ \mathbf{do} \\
&\quad unordered := \emptyset; \\
&\quad delivered := \emptyset; \\
&\quad round := 1; \\
&\quad wait := FALSE; \\[0.8em]
&\mathbf{upon \ event} \ \langle tob, Broadcast \mid m \rangle \ \mathbf{do} \\
&\quad \mathbf{trigger} \ \langle rb, Broadcast \mid m \rangle; \\[0.8em]
&\mathbf{upon \ event} \ \langle rb, Deliver \mid p, m \rangle \ \mathbf{do} \\
&\quad \mathbf{if} \ m \notin delivered \ \mathbf{do} \\
&\quad\quad unordered := unordered \cup \{(p, m)\}; \\[0.8em]
&\mathbf{upon} \ unordered \neq \emptyset \ \land \ \neg wait \ \mathbf{do} \\
&\quad wait := TRUE; \\
&\quad \text{Initialize a new instance } c.round \text{ of consensus}; \\
&\quad \mathbf{trigger} \ \langle c.round, Propose \mid unordered \rangle; \\[0.8em]
&\mathbf{upon \ event} \ \langle c.r, Decide \mid decided \rangle \ \mathbf{do} \\
&\quad \mathbf{forall} \ (s, m) \in sort(decided) \ \mathbf{do} \\
&\quad\quad \mathbf{trigger} \ \langle tob, Deliver \mid s, m \rangle; \\
&\quad delivered := delivered \cup decided; \\
&\quad unordered := unordered \setminus decided; \\
&\quad round := round + 1; \\
&\quad wait := FALSE;
\end{aligned}
$$

![[Ripetizioni-1797677732793.webp]]

| Reliable Broadcast (`rb`) | Consensus (`c.round`) | TOB Specification | Why |
| :--- | :--- | :--- | :--- |
| **Uniform (`URB`)** | **Uniform (`UC`)** | **$\text{TO}(\text{UA}, \text{SUTO})$** | **Strongest.** `URB` enforces Uniform Agreement on the set of messages (`UA`); `UC` forces *all* processes (even crashing ones) to decide the exact same batch in every round, so `sort(decided)` produces the same prefix everywhere (`SUTO`). |
| **Uniform (`URB`)** | **Non-Uniform (`NUC`)** | **$\text{TO}(\text{UA}, \text{WNUTO})$** | `URB` still preserves **`UA`** on the set of messages (every message proposed in any round came from `URB.Deliver`, so if any process delivers it, all correct processes eventually receive and order it). However, **`NUC`** lets a crashing process decide a *different* batch before halting—so uniform order is lost, leaving only correct processes guaranteed to agree (`WNUTO`). |
| **Non-Uniform (`NURB`)** | **Non-Uniform (`NUC`)** | **$\text{TO}(\text{NUA}, \text{WNUTO})$** | **Weakest.** With both modules non-uniform, crashing processes may receive messages correct processes never see (losing `UA` $\to$ `NUA`) *and* may decide different batches before halting (losing uniform order $\to$ `WNUTO`). Only correct processes agree on the set and the sequence. |

---

## Software Replication

The goal of **software replication** is **high availability**: keeping a local service (object) running despite node crashes by maintaining multiple copies, called **replicas**, $x_1, x_2, x_3, \dots, x_n$ on separate sites.

If a single node fails with probability $p$, its availability is $1 - p$. With $n$ replicas whose failures are independent, all $n$ fail simultaneously with probability $p^n$, so the availability is $1 - p^n$.

### Replication System Model

The system model for this problem is:
- **Perfect point-to-point links**;
- **Crash-stop failure model:** a process $p_j$ crashes precisely when its replica $x_j$ fails;
- Operations by process $p_i$ on an object $x$:
  - $\text{Invocation}[x \quad op(arg) \quad p_i]$: a client $p_i$ sends a request to call operation $op$ with argument $arg$ on object $x$. Example: $[x \quad \text{write}(5) \quad p_1]$, $p_1$ asks $x$ to store `5`.
  - $\text{Response}[x \quad ok(res) \quad p_i]$: object $x$ finishes executing the request and returns result $res$ to client $p_i$. Example: $[x \quad ok(ack) \quad p_1]$, $x$ confirms the write succeeded (often written `ok()` if there is no return value).
  - $\text{Complete pair}[x \quad op(arg)/ok(res) \quad p_i]$: compact shorthand combining both events into one completed operation. Example: $[x \quad \text{write}(5)/ok(ack) \quad p_1]$.

![[Ripetizioni-1797954569288.webp]]

- **Blocking clients:** after issuing an invocation, a client waits until it receives the matching response;
- **Transparency:** clients interact with the replicated object as if it were a single copy.

### Consistency Criteria and Linearizability

The **consistency criterion** defines the rules for what behavior is correct:
- **Strong consistency:** linearizability, sequential consistency.
- **Weak consistency:** causal consistency.

**Linearizability** is the strongest criterion. Given two operations $O_1, O_2$ in an execution $E$:
- **Precedence ($O_1 < O_2$):** the response of $O_1$ occurs strictly before the invocation of $O_2$.
- **Concurrency ($O_1 \parallel O_2$):** the time intervals of $O_1$ and $O_2$ overlap.

An execution $E$ is **linearizable** if there exists a global sequential order $S$ containing all operations of $E$ such that:
- **Precedence** is preserved;
- **Legality:** the sequence $S$ must adhere to the object's sequential specification (e.g., the logical behavior of a variable or a FIFO queue).

Two sufficient conditions guarantee linearizability across replicas:
- **Atomicity:** if a replica of $x$ executes an invocation, every correct replica of $x$ executes that same invocation.
- **Ordering:** if two replicas both execute two invocations, they execute them in the exact **same order**.

![[Ripetizioni-1797956946259.webp]]

![[Ripetizioni-1797956961006.webp]]

![[Ripetizioni-1797956980691.webp]]

### Replication Techniques

#### Primary-Backup (Passive Replication)

In **primary-backup** replication, the roles are asymmetric:
- **Primary:** a single designated replica that receives invocations from clients, processes requests, updates its own state, and coordinates the backups.
- **Backups:** passive replicas that receive update messages from the primary and replicate its state to ensure fault tolerance in the event of a primary crash.

When the **Primary crashes**, a new leader is elected among the Backups. Which case occurs depends on *when* the crash happens:

![[Ripetizioni-1797957501202.webp]]

- **Scenario 1:** all surviving backups already have the update. If the response was lost and the client retries, the new primary returns the stored result without re-executing.
- **Scenario 2:** no backup saw the operation. The client times out and retries with the new primary as a fresh request.
- **Scenario 3:** some backups applied

#### Active Replication

In **active replication**, we do not have a central coordinator or a primary node: all replicas have the same role and execute the same code in parallel. Each replica must be **deterministic** to function correctly—given the same input, they will always produce the same output. The client sends its request to all replicas simultaneously and receives responses from each of them. Maintaining atomicity and ordering without a primary requires the rigorous use of **Total Order Broadcast**. We do not need complex state recovery, as the remaining replicas continue to process requests without interruption.

---

## Distributed Registers

In multiprocessor systems with hardware-shared memory, processes communicate by reading from and writing to physical memory registers connected to a common bus. In message-passing distributed systems, there is no shared physical memory.

### Register Model and Operations

A **register** is a shared variable accessed by processes through read and write operations:
- `read()`: returns the current value $v$ of the register without modifying its content;
- `write(v)`: writes the value $v$ in the register and returns `true` (`ack`) at the end of the operation.

The register stores positive integers and is initialized to $0$. A process cannot invoke a new operation before the previously invoked one has returned a response.

$(X, Y)$ denotes a register to which $X$ processes can write and from which $Y$ processes can read (e.g., $(1, 1)$ or $(1, N)$):
> - **$(1, 1)$** denotes a register where only one process can write and only one process can read. It is known *a priori* which process can write and which can read.
> - **$(1, N)$** denotes a register where a single process, known *a priori*, can write, and $N$ processes can read.

Each operation is delimited by two instantaneous, indivisible events: the **invocation** and the **return (response)**:
- **Failed operation:** an operation invoked by a process $p_i$ that crashes before receiving the return;
- **Temporal precedence ($<$):** given two operations $o_1$ and $o_2$, we say that $o_1$ precedes $o_2$ ($o_1 < o_2$) if the return time of $o_1$ occurs before the invocation time of $o_2$.

![[Ripetizioni-1798107318667.webp]]

- **Concurrency ($\parallel$):** if the time intervals of two operations overlap, either partially or entirely, and no precedence relationship can be defined, the operations are said to be concurrent.

### System Models for Registers

We consider four different system models:
1. **Serial system (no failures, no concurrency):**
   - *Assumption:* a process does not invoke an operation if another process has initiated one that has not yet completed. No crashes.
   - *Liveness:* every operation always terminates.
   - *Safety:* every read operation returns the most recently written value in chronological order.

   ![[Ripetizioni-1798108681748.webp]]

2. **System with concurrency:**
   - *Assumption:* several processes can access the register concurrently; no failures.

   ![[Ripetizioni-1798108724345.webp]]

3. **System with failures:**
   - *Assumption:* several processes can access the register serially; processes can fail by crashing, i.e., after some point in time they stop running their algorithm forever.

   ![[Ripetizioni-1798108908248.webp|589]]

4. **System with failures and concurrency:**
   - A process can invoke a write operation and then crash before the corresponding response event is generated. The write operation could have taken place or not.

   ![[Ripetizioni-1798108965308.webp]]

> [!important]
> A read may return either:
> - The value written by the last write operation that completes;
> - The value given as input to the last write operation, even though this operation will fail.

### Register Specifications

We have two types of $(1, N)$ registers:
1. **Regular register $(1, N)$:** allows the retrieval of either the last completed value or one of the values written concurrently. A regular register has two rules:
   - **Termination:** if a correct process invokes an operation, then the operation eventually receives the corresponding confirmation.
   - **Validity:**
     - A read operation that is not concurrent with any write returns the last written value;
     - A read operation that is concurrent with one or more writes may return the last written value or one of the values written concurrently.

   ![[Ripetizioni-1798109790824.webp|737x226]]

2. **Atomic register $(1, N)$:** imposes a rigid, sequential global order, eliminating any ambiguity and ensuring that everyone sees the same timeline. An atomic register has three rules:
   - **Termination (ORR1):** if a correct process invokes an operation, then the operation eventually receives the corresponding confirmation;
   - **Validity (ONRR2):** a read operation returns the last value written or the value concurrently being written;
   - **Ordering (ONRR3):** if a read operation returns a value $v_1$ and a subsequent read operation (in terms of time) returns $v_2$, then the write operation that introduced $v_2$ cannot have occurred before the write operation that introduced $v_1$.

   ![[Ripetizioni-1798109800801.webp|637]]

![[Ripetizioni-1798109847248.webp|673]]

### Read-One Write-All (ROWA)

This algorithm is the simplest algorithm to implement a regular register in a fail-stop model, using a Perfect Failure Detector ($\mathcal{P}$), which respects strong completeness and strong accuracy.

**Idea of the algorithm:** Each process has a local copy of the register (called `val`). When a process wants to read the register value, it does not send any messages over the network—it simply reads the value stored in its local copy of the register. When the writer process wants to update the register with a new value:
- It sends the new value to all processes that the detector considers alive;
- The write is not considered complete until the writer receives a write acknowledgment (`ACK`) from each of the alive processes.

$$
\begin{aligned}
&\textbf{Algorithm 4.1:} \text{ Read-One Write-All} \\
&\textbf{Implements:} \\
&\quad (1, N)\text{-RegularRegister, \textbf{instance } } onrr. \\
&\textbf{Uses:} \\
&\quad \text{BestEffortBroadcast, \textbf{instance } } beb; \\
&\quad \text{PerfectPointToPointLinks, \textbf{instance } } pl; \\
&\quad \text{PerfectFailureDetector, \textbf{instance } } \mathcal{P}. \\
& \\
&\textbf{upon event } \langle onrr, Init \rangle \textbf{ do} \\
&\quad val := \bot; \\
&\quad correct := \Pi; \\
&\quad writeset := \emptyset; \\
& \\
&\textbf{upon event } \langle \mathcal{P}, Crash \mid p \rangle \textbf{ do} \\
&\quad correct := correct \setminus \{p\}; \\
& \\
&\textbf{upon event } \langle onrr, Read \rangle \textbf{ do} \\
&\quad \textbf{trigger } \langle onrr, ReadReturn \mid val \rangle; \\
& \\
&\textbf{upon event } \langle onrr, Write \mid v \rangle \textbf{ do} \\
&\quad \textbf{trigger } \langle beb, Broadcast \mid [Write, v] \rangle; \\
& \\
&\textbf{upon event } \langle beb, Deliver \mid q, [Write, v] \rangle \textbf{ do} \\
&\quad val := v; \\
&\quad \textbf{trigger } \langle pl, Send \mid q, \text{ACK} \rangle; \\
& \\
&\textbf{upon event } \langle pl, Deliver \mid p, \text{ACK} \rangle \textbf{ do} \\
&\quad writeset := writeset \cup \{p\}; \\
& \\
&\textbf{upon event } \text{correct} \subseteq \text{writeset} \textbf{ do} \\
&\quad writeset := \emptyset; \\
&\quad \textbf{trigger } \langle onrr, WriteReturn \rangle;
\end{aligned}
$$

![[Ripetizioni-1798111826169.webp|633x347]]

![[Ripetizioni-1798111837083.webp|649x293]]

![[Ripetizioni-1798111867612.webp|672x301]]

> [!warning] Problem of the Algorithm
> The algorithm does not ensure validity if the failure detector is not perfect. The following scenario could happen:
>
> ![[Dependable distributed system 1-1794322193528.webp]]
>
> $p_1$ invokes `write(6)` and then falsely suspects $p_2$. Thus, $p_1$ completes the write operation without waiting for the `ACK` of $p_2$, i.e., without being sure that the value `6` has been written in the local copy of the register at $p_2$.

### Majority Voting Regular Register

In real life, systems are asynchronous, so this algorithm relies on two assumptions to ensure consistency:
- **Structure:** $1$ writer, $N$ readers;
- **Majority assumption:** it is assumed that a majority of processes ($> \frac{N}{2}$) will not crash and will remain correct throughout execution.

**Idea of the algorithm:** Each process initializes its local copy `(ts, val)` to `(0, ⊥)`, along with `wts` (write timestamp), `acks`, and `rid` (read ID) to `0`, and `readlist` to empty. When the writer wants to **write** a value `v`, it increments `wts`, resets `acks` to `0`, and broadcasts `[WRITE, wts, v]` using `beb`. When a process delivers `[WRITE, ts', v']`, if `ts' > ts` (meaning the incoming value is more recent), it updates its local copy `(ts, val) := (ts', v')`; **in all cases**, it sends `[ACK, ts']` back to the writer `p`. When the writer receives an `ACK` with `ts' = wts` (matching its current write), it increments `acks`; once `acks > N/2` (a majority has confirmed), it resets `acks` and completes the operation with `WriteReturn`. When a process wants to **read**, it increments `rid`, clears `readlist`, and broadcasts `[READ, rid]`. Every process that delivers `[READ, r]` replies directly to the reader with `[VALUE, r, ts, val]`, containing its own local copy and timestamp. The reader collects only replies with `r = rid` into `readlist`; as soon as it receives more than `N/2` replies (a majority), it selects the value with the **highest timestamp** (`highestval(readlist)`), clears `readlist`, and returns it with `ReadReturn`.

$$
\begin{aligned}
&\textbf{Algorithm 4.2:} \text{ Majority Voting Regular Register} \\[4pt]
&\textbf{Implements: } (1, N)\text{-RegularRegister, \textbf{instance} } onrr. \\
&\textbf{Uses: } \text{BestEffortBroadcast, \textbf{instance} } beb; \ \text{PerfectPointToPointLinks, \textbf{instance} } pl. \\[10pt]

&\textbf{upon event } \langle onrr, Init \rangle \textbf{ do} \\
&\quad (ts, val) := (0, \bot); \\
&\quad wts := 0; \\
&\quad acks := 0; \\
&\quad rid := 0; \\
&\quad readlist := [\bot]^N; \\[10pt]

&\textbf{--- Write() Operation ---} \\[4pt]
&\textbf{upon event } \langle onrr, Write \mid v \rangle \textbf{ do} \\
&\quad wts := wts + 1; \\
&\quad acks := 0; \\
&\quad \textbf{trigger } \langle beb, Broadcast \mid [\text{WRITE}, wts, v] \rangle; \\[8pt]

&\textbf{upon event } \langle beb, Deliver \mid p, [\text{WRITE}, ts', v'] \rangle \textbf{ do} \\
&\quad \textbf{if } ts' > ts \textbf{ then} \\
&\quad\quad (ts, val) := (ts', v'); \\
&\quad \textbf{trigger } \langle pl, Send \mid p, [\text{ACK}, ts'] \rangle; \\[8pt]

&\textbf{upon event } \langle pl, Deliver \mid q, [\text{ACK}, ts'] \rangle \textbf{ such that } ts' = wts \textbf{ do} \\
&\quad acks := acks + 1; \\
&\quad \textbf{if } acks > N/2 \textbf{ then} \\
&\quad\quad acks := 0; \\
&\quad\quad \textbf{trigger } \langle onrr, WriteReturn \rangle; \\[10pt]

&\textbf{--- Read() Operation ---} \\[4pt]
&\textbf{upon event } \langle onrr, Read \rangle \textbf{ do} \\
&\quad rid := rid + 1; \\
&\quad readlist := [\bot]^N; \\
&\quad \textbf{trigger } \langle beb, Broadcast \mid [\text{READ}, rid] \rangle; \\[8pt]

&\textbf{upon event } \langle beb, Deliver \mid p, [\text{READ}, r] \rangle \textbf{ do} \\
&\quad \textbf{trigger } \langle pl, Send \mid p, [\text{VALUE}, r, ts, val] \rangle; \\[8pt]

&\textbf{upon event } \langle pl, Deliver \mid q, [\text{VALUE}, r, ts', v'] \rangle \textbf{ such that } r = rid \textbf{ do} \\
&\quad readlist[q] := (ts', v'); \\
&\quad \textbf{if } \#(readlist) > N/2 \textbf{ then} \\
&\quad\quad v := \text{highestval}(readlist); \\
&\quad\quad readlist := [\bot]^N; \\
&\quad\quad \textbf{trigger } \langle onrr, ReadReturn \mid v \rangle;
\end{aligned}
$$

![[Ripetizioni-1798115424223.webp]]

### From (1,N)-Regular to (1,1)-Atomic Registers

To build a $(1, N)$-Atomic register (the maximum level of consistency, i.e., linearizability), we need two phases: first, starting from a $(1, N)$-Regular register to build a $(1, 1)$-Atomic register; second, using a set of $(1, 1)$-Atomic registers to build the complete $(1, N)$-Atomic register.

**Idea:** We have a writer $w_1$ and a reader $r_2$, and we want to implement a $(1, 1)$-Atomic register between them. Remembering that the regular register has a temporal consistency flaw (when we have a concurrent read and write, the read is allowed to return either the old value or the new value), we do the following: every time $w_1$ wants to write, it increments its `wts` and saves, using the regular register algorithm, the value along with its timestamp. Meanwhile, $r_2$ keeps a local copy `(ts, val)` containing the most recent value read with its own timestamp. When $r_2$ wants to read, it uses the regular register algorithm, which returns `(ts', v')`. If a read returns a value with an older timestamp, the reader discards it; thus we respect atomicity and obtain a $(1, 1)$-Atomic register.

$$
\begin{aligned}
&\textbf{Algorithm 4.3:} \text{ From } (1, N)\text{-Regular to } (1, 1)\text{-Atomic Registers} \\
&\textbf{Implements:} \\
&\quad (1, 1)\text{-AtomicRegister, \textbf{instance } } ooar. \\
&\textbf{Uses:} \\
&\quad (1, N)\text{-RegularRegister, \textbf{instance } } onrr. \\
& \\
&\textbf{upon event } \langle ooar, Init \rangle \textbf{ do} \\
&\quad (ts, val) := (0, \bot); \\
&\quad wts := 0; \\
& \\
&\textbf{upon event } \langle ooar, Write \mid v \rangle \textbf{ do} \\
&\quad wts := wts + 1; \\
&\quad \textbf{trigger } \langle onrr, Write \mid (wts, v) \rangle; \\
& \\
&\textbf{upon event } \langle onrr, WriteReturn \rangle \textbf{ do} \\
&\quad \textbf{trigger } \langle ooar, WriteReturn \rangle; \\
& \\
&\textbf{upon event } \langle ooar, Read \rangle \textbf{ do} \\
&\quad \textbf{trigger } \langle onrr, Read \rangle; \\
& \\
&\textbf{upon event } \langle onrr, ReadReturn \mid (ts', v') \rangle \textbf{ do} \\
&\quad \textbf{if } ts' > ts \textbf{ then} \\
&\quad\quad (ts, val) := (ts', v'); \\
&\quad \textbf{trigger } \langle ooar, ReadReturn \mid val \rangle;
\end{aligned}
$$

![[DDS_Alg4_3_example.png]]

### From (1,1)-Atomic to (1,N)-Atomic Registers

Once the first phase is complete, we study how to go from $(1, 1)$-Atomic registers to a $(1, N)$-Atomic register.

Each process starts by setting its local variables to their initial values (empty or zero). Then, for every pair of processes, we initialize a $(1, 1)$-Atomic register using Algorithm 4.3 ($ooar_{q,r}$); we need $N^2$ pairs because every reader will also have to write back the value it reads to every other process. When the writer wants to write, it increments its local `ts` and sets the `writing` flag to `TRUE`. Then, for every reader process, it writes the pair `(ts, v)` using Algorithm 4.3. Every time a register replies with `WriteReturn`, it increments `acks := acks + 1`. Once all $N$ acknowledgments arrive, it resets `acks` and sets the `writing` flag to `FALSE`.

When a reader wants to read, it first queries every $(1, 1)$-Atomic register where it is the reader (because in a $(1, 1)$-Atomic register, only a specific process can read it). As each `ReadReturn | (ts', v')` arrives from $ooar_{\text{self}, r}$, the reader stores `(ts', v')` in `readlist[r]`. Once all $N$ values have been collected (`#(readlist) = N`), the reader selects the pair with the highest timestamp, `(maxts, readval) := highest(readlist)`, and clears `readlist`. Before returning the new value to the application, the reader makes sure that every other reader will also see at least `(maxts, readval)` if they read afterwards. Therefore, the reader writes `(maxts, readval)` into each process's $(1, 1)$-Atomic register ($ooar_{q, \text{self}}$ for all $q \in \Pi$) and waits until all $N$ writes finish (`acks = N`). Once `acks = N` (with `writing = FALSE`), it resets `acks := 0` and finally returns `ReadReturn | readval` to the application.

$$
\begin{aligned}
&\textbf{Algorithm 4.4:} \text{ From } (1, 1)\text{-Atomic to } (1, N)\text{-Atomic Registers} \\
&\textbf{Implements:} \\
&\quad (1, N)\text{-AtomicRegister, \textbf{instance } } onar. \\
&\textbf{Uses:} \\
&\quad (1, 1)\text{-AtomicRegister } (\text{multiple instances}). \\
& \\
&\textbf{upon event } \langle onar, Init \rangle \textbf{ do} \\
&\quad ts := 0; \\
&\quad acks := 0; \\
&\quad writing := \text{FALSE}; \\
&\quad readval := \bot; \\
&\quad readlist := [\bot]^N; \\
&\quad \textbf{forall } q \in \Pi, r \in \Pi \textbf{ do} \\
&\quad\quad \text{Initialize a new instance } \text{ooar}_{q,r} \text{ of } (1, 1)\text{-AtomicRegister} \\
&\quad\quad \text{with writer } r \text{ and reader } q; \\
& \\
&\textbf{upon event } \langle onar, Write \mid v \rangle \textbf{ do} \\
&\quad ts := ts + 1; \\
&\quad writing := \text{TRUE}; \\
&\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad \text{trigger } \langle \text{ooar}_{q,\text{self}}, Write \mid (ts, v) \rangle; \\
& \\
&\textbf{upon event } \langle \text{ooar}_{q,\text{self}}, WriteReturn \rangle \textbf{ do} \\
&\quad acks := acks + 1; \\
&\quad \textbf{if } acks = N \textbf{ then} \\
&\quad\quad acks := 0; \\
&\quad\quad \textbf{if } writing = \text{TRUE} \textbf{ then} \\
&\quad\quad\quad \text{trigger } \langle onar, WriteReturn \rangle; \\
&\quad\quad\quad writing := \text{FALSE}; \\
&\quad\quad \textbf{else} \\
&\quad\quad\quad \text{trigger } \langle onar, ReadReturn \mid readval \rangle; \\
& \\
&\textbf{upon event } \langle onar, Read \rangle \textbf{ do} \\
&\quad \textbf{forall } r \in \Pi \textbf{ do} \\
&\quad\quad \text{trigger } \langle \text{ooar}_{\text{self},r}, Read \rangle; \\
& \\
&\textbf{upon event } \langle \text{ooar}_{\text{self},r}, ReadReturn \mid (ts', v') \rangle \textbf{ do} \\
&\quad \text{readlist}[r] := (ts', v'); \\
&\quad \textbf{if } \#(\text{readlist}) = N \textbf{ then} \\
&\quad\quad (\text{maxts}, readval) := \text{highest}(\text{readlist}); \\
&\quad\quad \text{readlist} := [\bot]^N; \\
&\quad\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad\quad \text{trigger } \langle \text{ooar}_{q,\text{self}}, Write \mid (\text{maxts}, readval) \rangle;
\end{aligned}
$$

![[DDS_Alg4_4_example.png]]

### Read-Impose Write-All (RIWA)

Algorithms 4.3 and 4.4 have a high message/communication overhead ($N^2$ underlying registers and $O(N^2)$ messages), so we study a direct implementation (**RIWA — Read-Impose Write-All**) that reduces message complexity to at most $2N$ messages per operation. This algorithm works in the **Fail-Stop** model and uses Best-Effort Broadcast (`beb`), Perfect Point-to-Point Links (`pl`), and a Perfect Failure Detector ($\mathcal{P}$).

Recall that in **ROWA** (Regular), `Write` writes to all correct nodes while `Read` only reads the local copy `val`. Why was ROWA not atomic? Because during a concurrent `Write(1, new)`, node $p_1$ may have already received the new value (so a `Read` on $p_1$ returns `new`), while node $p_2$ has not received it yet—so a subsequent `Read` on $p_2$ returns `old`, violating atomicity.

**RIWA** solves this with the rule *"The read operation writes"*: when `Read` is invoked, the process saves its local `(ts, val)` in `readval`, sets `reading := TRUE`, and—before returning—broadcasts `[WRITE, ts, val]` to impose it on every correct process. When any node receives `[WRITE, ts', v']`, it updates its local `(ts, val)` only if `ts' > ts`, and always replies with `[ACK]`. Once ACKs arrive from all correct processes (`correct ⊆ writeset`), the reader resets `reading := FALSE` and returns `readval` (while a `Write` broadcasts `[WRITE, ts + 1, v]` and returns `WriteReturn`). Both `Write` and `Read` cost at most $2N$ messages.

$$
\begin{aligned}
&\textbf{Algorithm 4.5:} \text{ Read-Impose Write-All Atomic Register} \\
&\textbf{Implements:} \\
&\quad (1, N)\text{-AtomicRegister, \textbf{instance } } onar. \\
&\textbf{Uses:} \\
&\quad \text{BestEffortBroadcast, \textbf{instance } } beb; \\
&\quad \text{PerfectPointToPointLinks, \textbf{instance } } pl; \\
&\quad \text{PerfectFailureDetector, \textbf{instance } } \mathcal{P}. \\
& \\
&\textbf{upon event } \langle onar, Init \rangle \textbf{ do} \\
&\quad (ts, val) := (0, \bot); \\
&\quad correct := \Pi; \\
&\quad writeset := \emptyset; \\
&\quad readval := \bot; \\
&\quad reading := \text{FALSE}; \\
& \\
&\textbf{upon event } \langle \mathcal{P}, Crash \mid p \rangle \textbf{ do} \\
&\quad correct := correct \setminus \{p\}; \\
& \\
&\textbf{upon event } \langle onar, Read \rangle \textbf{ do} \\
&\quad reading := \text{TRUE}; \\
&\quad readval := val; \\
&\quad \textbf{trigger } \langle beb, Broadcast \mid [Write, ts, val] \rangle; \\
& \\
&\textbf{upon event } \langle onar, Write \mid v \rangle \textbf{ do} \\
&\quad \textbf{trigger } \langle beb, Broadcast \mid [Write, ts + 1, v] \rangle; \\
& \\
&\textbf{upon event } \langle beb, Deliver \mid p, [Write, ts', v'] \rangle \textbf{ do} \\
&\quad \textbf{if } ts' > ts \textbf{ then} \\
&\quad\quad (ts, val) := (ts', v'); \\
&\quad \textbf{trigger } \langle pl, Send \mid p, [Ack] \rangle; \\
& \\
&\textbf{upon event } \langle pl, Deliver \mid p, [Ack] \rangle \textbf{ do} \\
&\quad writeset := writeset \cup \{p\}; \\
& \\
&\textbf{upon event } correct \subseteq writeset \textbf{ do} \\
&\quad writeset := \emptyset; \\
&\quad \textbf{if } reading = \text{TRUE} \textbf{ then} \\
&\quad\quad reading := \text{FALSE}; \\
&\quad\quad \textbf{trigger } \langle onar, ReadReturn \mid readval \rangle; \\
&\quad \textbf{else} \\
&\quad\quad \textbf{trigger } \langle onar, WriteReturn \rangle;
\end{aligned}
$$

![[DDS_Alg4_5_RIWA_example.png]]

> [!example] Example ($N = 3$)
> `p1` broadcasts `WRITE(1, new)` to all nodes, but due to network asynchrony it reaches `p2` first while `p3` still holds `(0, old)`. When `p2` calls `Read()`, before returning `new` it **imposes** `(1, new)` via broadcast to all correct nodes—so `p3` updates its local copy to `(1, new)` and replies `ACK`. Once `p2` collects ACKs from all correct processes and returns `new`, any subsequent `Read()` on `p3` already finds `(1, new)` locally, preserving atomicity.

### Read-Impose Write-Majority (RIWM)

In the real world, we have a **fail-silent** model: we cannot know for sure whether a node is dead or just slow. Consequently:
- We cannot demand responses from all nodes;
- We rely on a **majority**.

In this algorithm, each process initializes its variables to zero or empty. When the writer wants to write a new value $v$, it increments both `rid` and `wts` and broadcasts them along with $v$ to all nodes using `beb`. Whenever a node receives the broadcast, it updates its local copy only if `ts' > ts` and replies with `ACK`. The writer counts the ACKs; when `acks > N/2`, it returns `WriteReturn`.

Because a write only updates a majority of nodes, a reader's local copy might be outdated, so the **read runs in two phases**:
1. **Read phase:** the reader increments `rid`, resets `acks` and `readlist`, sets `reading := TRUE`, and broadcasts `[READ, rid]` to all nodes. Each node replies directly (without broadcast) with its own value. The reader collects matching replies (`r = rid`) in `readlist`; when `#(readlist) > N/2`, it picks the pair with the highest timestamp, `(maxts, readval) := highest(readlist)`, and clears `readlist`.
2. **Write-back (impose) phase:** *before* returning `readval`, the reader broadcasts `[WRITE, rid, maxts, readval]` to impose this value on a majority of nodes. Nodes update `(ts, val)` if `ts' > ts` and reply `[ACK, r]`. Once `acks > N/2`, the reader resets `acks := 0`, sets `reading := FALSE`, and returns `ReadReturn | readval` to the application.

$$
\begin{aligned}
&\textbf{Algorithm 4.6:} \text{ Read-Impose Write-Majority Atomic Register} \\
&\textbf{Implements:} \\
&\quad (1, N)\text{-AtomicRegister, \textbf{instance } } onar. \\
&\textbf{Uses:} \\
&\quad \text{BestEffortBroadcast, \textbf{instance } } beb; \\
&\quad \text{PerfectPointToPointLinks, \textbf{instance } } pl. \\
& \\
&\textbf{upon event } \langle onar, Init \rangle \textbf{ do} \\
&\quad (ts, val) := (0, \bot); \\
&\quad wts := 0; \\
&\quad acks := 0; \\
&\quad rid := 0; \\
&\quad readlist := [\bot]^N; \\
&\quad readval := \bot; \\
&\quad reading := \text{FALSE}; \\
& \\
&\textbf{upon event } \langle onar, Read \rangle \textbf{ do} \\
&\quad rid := rid + 1; \\
&\quad acks := 0; \\
&\quad readlist := [\bot]^N; \\
&\quad reading := \text{TRUE}; \\
&\quad \textbf{trigger } \langle beb, Broadcast \mid [\text{READ}, rid] \rangle; \\
& \\
&\textbf{upon event } \langle beb, Deliver \mid p, [\text{READ}, r] \rangle \textbf{ do} \\
&\quad \textbf{trigger } \langle pl, Send \mid p, [\text{VALUE}, r, ts, val] \rangle; \\
& \\
&\textbf{upon event } \langle pl, Deliver \mid q, [\text{VALUE}, r, ts', v'] \rangle \textbf{ such that } r = rid \textbf{ do} \\
&\quad \text{readlist}[q] := (ts', v'); \\
&\quad \textbf{if } \#(\text{readlist}) > N/2 \textbf{ then} \\
&\quad\quad (\text{maxts}, readval) := \text{highest}(\text{readlist}); \\
&\quad\quad \text{readlist} := [\bot]^N; \\
&\quad\quad \textbf{trigger } \langle beb, Broadcast \mid [\text{WRITE}, rid, \text{maxts}, readval] \rangle; \\
& \\
&\textbf{upon event } \langle onar, Write \mid v \rangle \textbf{ do} \\
&\quad rid := rid + 1; \\
&\quad wts := wts + 1; \\
&\quad acks := 0; \\
&\quad \textbf{trigger } \langle beb, Broadcast \mid [\text{WRITE}, rid, wts, v] \rangle; \\
& \\
&\textbf{upon event } \langle beb, Deliver \mid p, [\text{WRITE}, r, ts', v'] \rangle \textbf{ do} \\
&\quad \textbf{if } ts' > ts \textbf{ then} \\
&\quad\quad (ts, val) := (ts', v'); \\
&\quad \textbf{trigger } \langle pl, Send \mid p, [\text{ACK}, r] \rangle; \\
& \\
&\textbf{upon event } \langle pl, Deliver \mid q, [\text{ACK}, r] \rangle \textbf{ such that } r = rid \textbf{ do} \\
&\quad acks := acks + 1; \\
&\quad \textbf{if } acks > N/2 \textbf{ then} \\
&\quad\quad acks := 0; \\
&\quad\quad \textbf{if } reading = \text{TRUE} \textbf{ then} \\
&\quad\quad\quad reading := \text{FALSE}; \\
&\quad\quad\quad \textbf{trigger } \langle onar, ReadReturn \mid readval \rangle; \\
&\quad\quad \textbf{else} \\
&\quad\quad\quad \textbf{trigger } \langle onar, WriteReturn \rangle;
\end{aligned}
$$

![[DDS_Alg4_6_RIWM_example.png]]

### Summary Table — Distributed Register Algorithms

| Algorithm | Register & Model | Correctness (Termination, Validity, Ordering) | Performance (Write / Read) |
| :--- | :--- | :--- | :--- |
| **ROWA** *(Read-One Write-All)* | `(1,N)`-Regular · Fail-Stop (`beb`, `pl`, $\mathcal{P}$) | **Termination:** guaranteed by `beb`, `pl`, and $\mathcal{P}$ (crashed nodes removed from `correct`). **Validity:** every completed `Write` updates all correct nodes, so non-concurrent `Read` sees the latest value. **Ordering:** *Not atomic* (concurrent `Write` can cause reads on different nodes to go backwards). | **Write:** max $2N$ messages ($N$ `WRITE` + $N$ `ACK`). **Read:** $0$ messages (local read only). |
| **Majority Voting** | `(1,N)`-Regular · Fail-Silent (`beb`, `pl`, $> N/2$ correct) | **Termination:** guaranteed by `beb`, `pl`, and a majority of correct processes ($> N/2$). **Validity:** **quorum intersection** guarantees any `Read` majority intersects the last completed `Write` majority; `highestval` returns a valid value. **Ordering:** *Not atomic* (two reads during a partial concurrent `Write` can still invert). | **Write:** max $2N$ messages ($N$ `WRITE` + $N$ `ACK`). **Read:** max $2N$ messages ($N$ `READ` + $N$ `VALUE`). |
| **Algorithm 4.3** *(Regular $\to$ `(1,1)`-Atomic)* | `(1,1)`-Atomic · uses `(1,N)`-Regular (`onrr`) | **Termination & Validity:** inherited directly from the underlying `onrr`. **Ordering (Atomicity):** writer attaches monotonic `wts`; the single reader tracks local `ts` and discards any `ts' <= ts`, preventing time from going backwards for that reader. | **Write:** 1 `onrr.Write`. **Read:** 1 `onrr.Read`. **0 extra network messages** (filtering is purely local). |
| **Algorithm 4.4** *(`(1,1)` $\to$ `(1,N)`-Atomic)* | `(1,N)`-Atomic · uses $N^2$ `(1,1)`-Atomic (`ooar_{q,r}`) | **Termination & Validity:** inherited from the underlying `(1,1)`-Atomic registers. **Ordering (Atomicity):** before returning `(maxts, readval)`, every reader writes it back to `ooar_{q,self}` for all $q \in \Pi$; any subsequent reader $r_2$ reads `ooar_{r_2,r_1}` and is guaranteed a timestamp $\ge \text{maxts}$. | **Write:** $N$ writes on `(1,1)`-Atomic registers. **Read:** $N$ reads + $N$ writes (write-back). High overhead ($N^2$ registers, $O(N^2)$ messages overall). |
| **Algorithm 4.5 — RIWA** *(Read-Impose Write-All)* | `(1,N)`-Atomic · Fail-Stop (`beb`, `pl`, $\mathcal{P}$) | **Termination & Validity:** same as ROWA (`beb`, `pl`, $\mathcal{P}$). **Ordering (Atomicity):** before returning `readval`, the reader imposes `(ts, val)` on **all correct processes** (`correct ⊆ writeset`), so every subsequent `Read` on any node sees a timestamp $\ge ts$. | **Write:** max $2N$ messages ($N$ `WRITE` + $N$ `ACK`). **Read:** max $2N$ messages ($N$ `WRITE` impose + $N$ `ACK`). |
| **Algorithm 4.6 — Read-Impose Write-Majority** | `(1,N)`-Atomic · Fail-Silent (`beb`, `pl`, $> N/2$ correct) | **Termination & Validity:** same as Majority Voting (`beb`, `pl`, $> N/2$ correct). **Ordering (Atomicity):** every `Read`/`Write` imposes its value on a majority $M_1$ before returning, and every subsequent `Read` polls a majority $M_2$; by **quorum intersection** ($M_1 \cap M_2 \neq \emptyset$), time never goes backwards. | **Write:** max $2N$ messages (1 majority round). **Read:** max **$4N$ messages** (2 majority rounds: $2N$ polling + $2N$ read-impose). |

---

## Byzantine Fault Tolerance

### Byzantine Processes

In the **Byzantine model**, faulty processes—called **Byzantine**—can behave in a completely hostile, unpredictable, or malicious manner. A Byzantine process can:
- Arbitrarily deviate from the algorithm's instructions:
  - Create forged (false) messages;
  - Lose or discard messages;
  - Deliberately delay deliveries;
  - Alter the content of messages in transit.
- Actively act to sabotage the system, preventing the achievement of the algorithm's objectives.

> [!warning]
> A Byzantine process may act arbitrarily, and no mechanism can guarantee anything related to its actions.

The first fundamental tool for defending against Byzantine behavior is the use of cryptography to implement **Authenticated Perfect Links**, but cryptography alone is not enough.

### Authenticated Perfect Links

Messages sent over Authenticated Perfect Links (`al`) cannot be spoofed or altered in transit between two legitimate nodes. They add a property to Perfect Links, giving three properties in total:
1. **AL1, Reliable Delivery:** if a correct process sends message $m$ to a correct process $q$, then $q$ delivers $m$;
2. **AL2, No Duplication:** no message is delivered by a correct process more than once;
3. **AL3, Authenticity:** if a correct process $q$ delivers message $m$ with sender $p$ (and $p$ is correct), then $m$ was previously sent to $q$ by $p$.

### Byzantine Consistent Broadcast (BCB)

The goal of **BCB** is to ensure that all correct nodes agree on the same message in the presence of Byzantine failures, without the strong guarantee of universal termination if the sender fails.

This algorithm has four properties:
1. **BCB1, Validity:** if a correct process $p$, acting as the sender, broadcasts a message $m$, then every correct process eventually delivers $m$.
2. **BCB2, No Duplication:** each correct process delivers at most one message;
3. **BCB3, Integrity:** if a correct process delivers a message $m$ with sender $p$, and $p$ is correct, then $m$ was previously broadcast by $p$.
4. **BCB4, Consistency:** if a correct process delivers a message $m$ and another correct process delivers a message $m'$, then $m = m'$ (since the goal is for every process to deliver the same message).

$$
\begin{aligned}
&\textbf{Algorithm 3.16:} \text{ Authenticated Echo Broadcast} \\
&\textbf{Implements:} \\
&\quad \text{ByzantineConsistentBroadcast, \textbf{instance } } bcb, \text{ with sender } s. \\
&\textbf{Uses:} \\
&\quad \text{AuthPerfectPointToPointLinks, \textbf{instance } } al. \\
& \\
&\textbf{upon event } \langle bcb, \text{Init} \rangle \textbf{ do} \\
&\quad sentecho := \text{FALSE}; \\
&\quad delivered := \text{FALSE}; \\
&\quad echos := [\bot]^N; \\
& \\
&\textbf{upon event } \langle bcb, \text{Broadcast} \mid m \rangle \textbf{ do} && \text{// only process } s \\
&\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad \text{trigger } \langle al, \text{Send} \mid q, [{Send}, m] \rangle; \\
& \\
&\textbf{upon event } \langle al, \text{Deliver} \mid p, [{Send}, m] \rangle \text{ such that } p = s \text{ and } sentecho = \text{FALSE} \textbf{ do} \\
&\quad sentecho := \text{TRUE}; \\
&\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad \text{trigger } \langle al, \text{Send} \mid q, [{Echo}, m] \rangle; \\
& \\
&\textbf{upon event } \langle al, \text{Deliver} \mid p, [{Echo}, m] \rangle \textbf{ do} \\
&\quad \textbf{if } echos[p] = \bot \textbf{ then} \\
&\quad\quad echos[p] := m; \\
& \\
&\textbf{upon exists } m \neq \bot \text{ such that } \#(\{p \in \Pi \mid echos[p] = m\}) > \frac{N + f}{2} \\
&\quad \text{and } delivered = \text{FALSE} \textbf{ do} \\
&\quad delivered := \text{TRUE}; \\
&\quad \text{trigger } \langle bcb, \text{Deliver} \mid s, m \rangle;
\end{aligned}
$$

![[Ripetizioni-1798398316969.webp]]

1. Each correct process sends at most one `ECHO` message (in response to the first message received from $s$).
2. Two distinct correct processes ($p_1$ and $p_3$) might send `ECHO` messages for different messages ($m_1$ and $m_2$)—specifically when the sender $s$ is Byzantine and provides different information to different nodes.
3. However, thanks to the threshold of $> (N + f)/2$, at most one of those messages ($m_1$ or $m_2$—never both!) will be able to collect enough `ECHO` messages to reach the `DELIVER` stage.

![[DDS_Alg3_16_BCB_example.png]]

Initially, every process sets `sentecho := FALSE`, `delivered := FALSE`, and initializes `echos := [⊥]^N`. When the designated sender `s` wants to broadcast a message `m`, it sends `[SEND, m]` to all processes using Authenticated Perfect Point-to-Point Links (`al`). When a process delivers `[SEND, m]` from `p` over `al`, it checks that `p = s` (so only the real sender can initiate the broadcast) and `sentecho = FALSE` (so each correct process echoes at most one message, preventing equivocation). If both hold, it sets `sentecho := TRUE` and sends `[ECHO, m]` to every process via `al`. A second `al, Deliver` handler collects the `[ECHO, m]` messages coming from all other processes: for each sender `p`, it records `echos[p] := m` only if `echos[p] = ⊥` (accepting at most one echo per process). Finally, as soon as there exists a message `m ≠ ⊥` with more than $\frac{N + f}{2}$ matching entries in `echos` (with $N > 3f$) and `delivered = FALSE`, the process sets `delivered := TRUE` and delivers `m` to the application (`<bcb, Deliver | s, m>`).

> [!warning]
> In the previous (crash/fail-silent) models, a quorum $> N/2$ is enough to guarantee quorum intersection (at least 1 common node), because there are no liars. In the Byzantine model, however, up to $f$ processes can lie, so any two quorums must intersect in at least **$f + 1$** nodes (guaranteeing at least 1 **correct** process in common)—which requires each quorum to be **$> (N + f)/2$** (with $N > 3f$ total processes so that the $N - f$ correct ones can always form a quorum).

### Byzantine Reliable Broadcast (BRB)

**Byzantine Reliable Broadcast** adds one property over Consistent Broadcast: **totality**. Thus, we have the four properties of BCB plus:
- **Totality:** if a message is delivered by any correct process, then every correct process eventually delivers a message.

$$
\begin{aligned}
&\textbf{Algorithm 3.18:} \text{ Authenticated Double-Echo Broadcast} \\
&\textbf{Implements:} \\
&\quad \text{ByzantineReliableBroadcast, instance } brb \text{ with sender } s. \\
&\textbf{Uses:} \\
&\quad \text{AuthPerfectPointToPointLinks, instance } al. \\
& \\
&\textbf{upon event } \langle brb, Init \rangle \textbf{ do} \\
&\quad sentecho := \text{FALSE}; \\
&\quad sentready := \text{FALSE}; \\
&\quad delivered := \text{FALSE}; \\
&\quad echos := [\bot]^N; \\
&\quad readys := [\bot]^N; \\
& \\
&\textbf{upon event } \langle brb, Broadcast \mid m \rangle \textbf{ do} \\
&\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [\text{SEND}, m] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [\text{SEND}, m] \rangle \text{ such that } p = s \text{ and } sentecho = \text{FALSE} \textbf{ do} \\
&\quad sentecho := \text{TRUE}; \\
&\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [\text{ECHO}, m] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [\text{ECHO}, m] \rangle \textbf{ do} \\
&\quad \textbf{if } echos[p] = \bot \textbf{ then} \\
&\quad\quad echos[p] := m; \\
& \\
&\textbf{upon exists } m \neq \bot \text{ such that } \#(\{p \in \Pi \mid echos[p] = m\}) > \frac{N + f}{2} \text{ and } sentready = \text{FALSE} \textbf{ do} \\
&\quad sentready := \text{TRUE}; \\
&\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [\text{READY}, m] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [\text{READY}, m] \rangle \textbf{ do} \\
&\quad \textbf{if } readys[p] = \bot \textbf{ then} \\
&\quad\quad readys[p] := m; \\
& \\
&\textbf{upon exists } m \neq \bot \text{ such that } \#(\{p \in \Pi \mid readys[p] = m\}) > f \text{ and } sentready = \text{FALSE} \textbf{ do} \\
&\quad sentready := \text{TRUE}; \\
&\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [\text{READY}, m] \rangle; \\
& \\
&\textbf{upon exists } m \neq \bot \text{ such that } \#(\{p \in \Pi \mid readys[p] = m\}) > 2f \text{ and } delivered = \text{FALSE} \textbf{ do} \\
&\quad delivered := \text{TRUE}; \\
&\quad \text{trigger } \langle brb, Deliver \mid s, m \rangle;
\end{aligned}
$$

![[DDS_Alg3_18_BRB_example.png]]

### Registers in the Presence of Byzantine Processes

We extend the study to Byzantine fault-tolerant registers. We have one writer and $n$ readers with $N$ servers (replicas).

> [!important]
> $N \neq n$

Up to $f$ servers can be Byzantine; clients (readers and writer) can crash, but cannot be Byzantine. They use Authenticated Perfect Links (`al`).

#### Byzantine Safe Register (Masking Quorum)

We introduce another type of register: the **safe register**. A safe register has two properties:
- **BONSR1, Termination:** if a valid process invokes an operation, it eventually completes;
- **BONSR2, Validity:** a read that is not concurrent with a write returns the last value written.

In Byzantine broadcast, a quorum of $\frac{N + f}{2}$ was sufficient (with $N > 3f$). However, for **safe registers** the semantics are stronger: we require that a write be visible to everyone once it finishes. To achieve this guarantee, the quorum changes; now we need:
$$\text{Quorum} > \frac{N + 2f}{2} \quad (\text{i.e., } 3f + 1), \quad \text{with } N > 4f$$

![[Ripetizioni-1798453631997.webp]]

$$
\begin{aligned}
&\textbf{Algorithm 4.14:} \text{ Byzantine Masking Quorum} \\
&\textbf{Implements:} \\
&\quad (1, N)\text{-ByzantineSafeRegister, \textbf{instance } } bonsr, \text{ with writer } w. \\
&\textbf{Uses:} \\
&\quad \text{AuthPerfectPointToPointLinks, \textbf{instance } } al. \\
& \\
&\textbf{upon event } \langle bonsr, Init \rangle \textbf{ do} \\
&\quad (ts, val) := (0, \bot); \\
&\quad wts := 0; \\
&\quad acklist := [\bot]^N; \\
&\quad rid := 0; \\
&\quad readlist := [\bot]^N; \\
& \\
&\textbf{upon event } \langle bonsr, Write \mid v \rangle \textbf{ do} \\
&\quad wts := wts + 1; \\
&\quad acklist := [\bot]^N; \\
&\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [{Write}, wts, v] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [{Write}, ts', v'] \rangle \text{ such that } p = w \textbf{ do} \\
&\quad \textbf{if } ts' > ts \textbf{ then} \\
&\quad\quad (ts, val) := (ts', v'); \\
&\quad \textbf{trigger } \langle al, Send \mid p, [{Ack}, ts'] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid q, [{Ack}, ts'] \rangle \text{ such that } ts' = wts \textbf{ do} \\
&\quad acklist[q] := \text{ACK}; \\
&\quad \textbf{if } \#(acklist) > \frac{N + 2f}{2} \textbf{ then} \\
&\quad\quad acklist := [\bot]^N; \\
&\quad\quad \text{trigger } \langle bonsr, WriteReturn \rangle; \\
& \\
&\textbf{upon event } \langle bonsr, Read \rangle \textbf{ do} \\
&\quad rid := rid + 1; \\
&\quad readlist := [\bot]^N; \\
&\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [{Read}, rid] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [{Read}, r] \rangle \textbf{ do} \\
&\quad \textbf{trigger } \langle al, Send \mid p, [{Value}, r, ts, val] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid q, [\text{Value}, r, ts', v'] \rangle \text{ such that } r = rid \textbf{ do} \\
&\quad readlist[q] := (ts', v'); \\
&\quad \textbf{if } \#(readlist) > \frac{N + 2f}{2} \textbf{ then} \\
&\quad\quad v := \text{byzhighestval}(readlist); \\
&\quad\quad readlist := [\bot]^N; \\
&\quad\quad \text{trigger } \langle bonsr, ReadReturn \mid v \rangle;
\end{aligned}
$$

Initially, every process sets its local variables to `0` or empty (`(ts, val) := (0, ⊥)`, `wts := 0`, `rid := 0`, `acklist := [⊥]^N`, `readlist := [⊥]^N`).

- **Write Operation (`Write(v)`):** When the writer wants to write a value `v`, it increments `wts := wts + 1`, clears `acklist`, and sends `[WRITE, wts, v]` to every server via `al`. When a server delivers `[WRITE, ts', v']` from `p`, it checks that `p = w` (the real writer); if `ts' > ts`, it updates its local `(ts, val) := (ts', v')`, and in any case replies `[ACK, ts']` via `al`. When the writer delivers `[ACK, ts']` from server `q` matching `ts' = wts`, it sets `acklist[q] := ACK`. Once `#(acklist) > (N + 2f)/2`, the writer clears `acklist` and returns `WriteReturn`.
- **Read Operation (`Read()`):** When a reader wants to read, it increments `rid := rid + 1`, clears `readlist`, and sends `[READ, rid]` to every server via `al`. Each server delivers `[READ, r]` from reader `p` and replies with `[VALUE, r, ts, val]`. When the reader delivers `[VALUE, r, ts', v']` from server `q` matching `r = rid`, it stores `(ts', v')` in `readlist[q]`. Once `#(readlist) > (N + 2f)/2`, it selects `v := byzhighestval(readlist)`—picking the value with the highest timestamp among those appearing **more than $f$ times** (so at least one honest server confirms it)—clears `readlist`, and returns `ReadReturn | v`.

![[Ripetizioni-1798454274577.webp]]

#### Byzantine Regular Register with Cryptographic Assumptions

Without cryptography, a Byzantine process has complete destructive power: it can invent data out of thin air and alter messages in transit. To prevent a reader from falling for a trick and accepting a false value, we use the masking quorum (the previous algorithm) and add **asymmetric cryptography**. The writer possesses a secret private key; when writing a value, it uses this key to create a digital signature:
$$\sigma = \text{sign}(\text{writer}, \dots, \text{WRITE}, \text{timestamp}, \text{value})$$

The server stores the value with the respective signature: $(ts, val, \sigma)$. When the reader receives response messages from servers, it verifies the digital signature using the writer's public key. If the signature is invalid (a Byzantine node attempted to modify it), the reader discards the message **immediately**. Thanks to cryptography, a Byzantine process cannot generate a valid signature for an invented value; the only thing a Byzantine node can do is a **replay attack** (replaying an old legitimate message, which has a past timestamp, so it is outdated and easy to manage).

$$
\begin{aligned}
&\textbf{Algorithm 4.15:} \text{ Authenticated-Data Byzantine Quorum} \\
&\textbf{Implements:} \\
&\quad (1, N)\text{-ByzantineRegularRegister, \textbf{instance } } bonrr, \text{ with writer } w. \\
&\textbf{Uses:} \\
&\quad \text{AuthPerfectPointToPointLinks, \textbf{instance } } al. \\
& \\
&\textbf{upon event } \langle bonrr, Init \rangle \textbf{ do} \\
&\quad (ts, val, \sigma) := (0, \bot, \bot); \\
&\quad wts := 0; \\
&\quad acklist := [\bot]^N; \\
&\quad rid := 0; \\
&\quad readlist := [\bot]^N; \\
& \\
&\textbf{upon event } \langle bonrr, Write \mid v \rangle \textbf{ do} \\
&\quad wts := wts + 1; \\
&\quad acklist := [\bot]^N; \\
&\quad \sigma := \text{sign}(self, bonrr \parallel self \parallel {Write} \parallel wts \parallel v); \\
&\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [{Write}, wts, v, \sigma] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [{Write}, ts', v', \sigma'] \rangle \text{ such that } p = w \textbf{ do} \\
&\quad \textbf{if } ts' > ts \textbf{ then} \\
&\quad\quad (ts, val, \sigma) := (ts', v', \sigma'); \\
&\quad \textbf{trigger } \langle al, Send \mid p, [{Ack}, ts'] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid q, [{Ack}, ts'] \rangle \text{ such that } ts' = wts \textbf{ do} \\
&\quad acklist[q] := \text{ACK}; \\
&\quad \textbf{if } \#(acklist) > \frac{N + f}{2} \textbf{ then} \\
&\quad\quad acklist := [\bot]^N; \\
&\quad\quad \text{trigger } \langle bonrr, WriteReturn \rangle; \\
& \\
&\textbf{upon event } \langle bonrr, Read \rangle \textbf{ do} \\
&\quad rid := rid + 1; \\
&\quad readlist := [\bot]^N; \\
&\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [{Read}, rid] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [{Read}, r] \rangle \textbf{ do} \\
&\quad \textbf{trigger } \langle al, Send \mid p, [{Value}, r, ts, val, \sigma] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid q, [{Value}, r, ts', v', \sigma'] \rangle \text{ such that } r = rid \textbf{ do} \\
&\quad \textbf{if } \text{verifysig}(q, bonrr \parallel w \parallel {Write} \parallel ts' \parallel v' \parallel \sigma') \textbf{ then} \\
&\quad\quad readlist[q] := (ts', v'); \\
&\quad \textbf{if } \#(readlist) > \frac{N + f}{2} \textbf{ then} \\
&\quad\quad v := \text{highestval}(readlist); \\
&\quad\quad readlist := [\bot]^N; \\
&\quad\quad \text{trigger } \langle bonrr, ReadReturn \mid v \rangle;
\end{aligned}
$$

Compared to the previous algorithm, we add several modifications to handle the digital signature: every server saves the triple $(ts, val, \sigma)$; the writer generates the digital signature with its own private key and sends `[WRITE, wts, v, σ]` to all servers; the quorum is smaller ($> (N + f)/2$); when the reader receives `[VALUE, r, ts', v', σ']`, it verifies the digital signature via **`if verifysig(...) then readlist[q] := (ts', v')`**; and at the end, the selection uses `highestval(readlist)` instead of `byzhighestval`.

**Sequential event:**

![[Ripetizioni-1798458219569.webp]]

**Concurrent event:**

![[Ripetizioni-1798458249001.webp]]

> [!warning]
> 👺 A Byzantine process is prevented from returning an arbitrary timestamp and value in the `VALUE` message, although it may include a signed value with an outdated timestamp.

#### Byzantine Regular Register without Cryptographic Assumptions (Double-Write)

![[Ripetizioni-1798470183167.webp]]

One phase is not enough without cryptography: if a reader queries the servers and receives `(0, ⊥)` from slow processes and `(1, x)` from only one node, it cannot decide—`(0, ⊥)` might be stale, while `(1, x)` is newer but could be forged by a single Byzantine server. Therefore, a **two-phase Double-Write** is needed:
- **Phase 1 — Pre-Write:** the writer sends a pre-warning and waits for $N - f$ confirmations to ensure a majority of processes are alerted to the intention to write.
- **Phase 2 — Write:** after Phase 1, it sends the actual write and waits for $N - f$ ACKs before returning `WriteReturn`.

Each server stores two pairs `(pre-write, write)`. In this way, readers can perform logical "triangulation": if they notice discrepancies, they can unmask which process is lying. It is effectively two rounds of the write event.

![[Ripetizioni-1798471135248.webp]]

$$
\begin{aligned}
&\textbf{Algorithm 4.16:} \text{ Double-Write Byzantine Quorum (part 1, write)} \\
&\textbf{Implements:} \\
&\quad (1, N)\text{-ByzantineRegularRegister, \textbf{instance } } bonrr, \text{ with writer } w. \\
&\textbf{Uses:} \\
&\quad \text{AuthPerfectPointToPointLinks, \textbf{instance } } al. \\
& \\
&\textbf{upon event } \langle bonrr, Init \rangle \textbf{ do} \\
&\quad (pts, pval) := (0, \bot); \\
&\quad (ts, val) := (0, \bot); \\
&\quad (wts, wval) := (0, \bot); \\
&\quad preacklist := [\bot]^N; \\
&\quad acklist := [\bot]^N; \\
&\quad rid := 0; \\
&\quad readlist := [\bot]^N; \\
& \\
&\textbf{upon event } \langle bonrr, Write \mid v \rangle \textbf{ do} \\
&\quad (wts, wval) := (wts + 1, v); \\
&\quad preacklist := [\bot]^N; \\
&\quad acklist := [\bot]^N; \\
&\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [{PreWrite}, wts, wval] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [{PreWrite}, pts', pval'] \rangle \text{ such that } p = w \land pts' = pts + 1 \textbf{ do} \\
&\quad (pts, pval) := (pts', pval'); \\
&\quad \text{trigger } \langle al, Send \mid p, [{PreAck}, pts] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid q, [{PreAck}, pts'] \rangle \text{ such that } pts' = wts \textbf{ do} \\
&\quad preacklist[q] := \text{PREACK}; \\
&\quad \textbf{if } \#(preacklist) > N - f \textbf{ then} \\
&\quad\quad preacklist := [\bot]^N; \\
&\quad\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad\quad \text{trigger } \langle al, Send \mid q, [{Write}, wts, wval] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [{Write}, ts', val'] \rangle \text{ such that } p = w \land ts' = pts \land ts' > ts \textbf{ do} \\
&\quad (ts, val) := (ts', val'); \\
&\quad \text{trigger } \langle al, Send \mid p, [{Ack}, ts] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid q, [{Ack}, ts'] \rangle \text{ such that } ts' = wts \textbf{ do} \\
&\quad acklist[q] := \text{ACK}; \\
&\quad \textbf{if } \#(acklist) > N - f \textbf{ then} \\
&\quad\quad acklist := [\bot]^N; \\
&\quad\quad \text{trigger } \langle bonrr, WriteReturn \rangle;
\end{aligned}
$$

$$
\begin{aligned}
&\textbf{Algorithm 4.17:} \text{ Double-Write Byzantine Quorum (part 2, read)} \\
&\textbf{upon event } \langle \text{bonrr}, \text{Read} \rangle \textbf{ do} \\
&\quad rid := rid + 1; \\
&\quad readlist := [\bot]^N; \\
&\quad \textbf{forall } q \in \Pi \textbf{ do} \\
&\quad\quad \text{trigger } \langle al, \text{Send} \mid q, [\text{READ}, rid] \rangle; \\
& \\
&\textbf{upon event } \langle al, \text{Deliver} \mid p, [\text{READ}, r] \rangle \textbf{ do} \\
&\quad \text{trigger } \langle al, \text{Send} \mid p, [\text{VALUE}, r, pts, pval, ts, val] \rangle; \\
& \\
&\textbf{upon event } \langle al, \text{Deliver} \mid q, [\text{VALUE}, r, pts', pval', ts', val'] \rangle \text{ such that } r = rid \textbf{ do} \\
&\quad \textbf{if } pts' = ts' + 1 \lor (pts', pval') = (ts', val') \textbf{ then} \\
&\quad\quad readlist[q] := (pts', pval', ts', val'); \\
&\quad \textbf{if } \exists (ts, v) \text{ in an entry of } readlist \text{ such that } authentic(ts, v, readlist) = \text{TRUE} \\
&\quad\quad \textbf{and } \exists Q \subseteq readlist \text{ such that } \#(Q) > \frac{N + f}{2} \land selectedmax(ts, v, Q) = \text{TRUE} \textbf{ then} \\
&\quad\quad readlist := [\bot]^N; \\
&\quad\quad \text{trigger } \langle \text{bonrr}, \text{ReadReturn} \mid v \rangle; \\
&\quad \textbf{else} \\
&\quad\quad \text{trigger } \langle al, \text{Send} \mid q, [\text{READ}, r] \rangle;
\end{aligned}
$$

In this case, the termination property is weak—we have **finite-write termination**, which states that if a read operation is concurrent with infinitely continuous writes, it may never terminate.

### Consensus in the Presence of Byzantine Processes

The goal is for every process to decide on the same value $v$. In the presence of Byzantine processes, we have the following properties:
- **Termination:** every correct process decides on a value;
- **Integrity:** no correct process decides twice;
- **Agreement:** two correct processes cannot decide on different values;
- **Validity:**
  - **Weak:** if *all* processes are correct and propose the same value $v$, then no correct process can decide on a value other than $v$; furthermore, if all are correct and one process decides on $v$, then $v$ was proposed by someone.
  - **Strong:** if all valid processes propose the same value $v$, no valid process can decide otherwise; otherwise, a valid process can only decide on a value proposed by a valid process or a special default value.

#### The Byzantine Generals Problem

The classic problem models abstract consensus through a military analogy: a **commander** wants to transmit an order (*attack* or *retreat*) to $N - 1$ **lieutenants**, knowing that up to $f$ of them (possibly including the commander) can be traitors (*Byzantine*).

There are two properties:
1. **IC1, Agreement:** all loyal lieutenants must obey the same order;
2. **IC2, Validity:** if the commander is loyal, every loyal lieutenant must follow the order sent by the commander exactly.

> [!warning] Impossibility Result
> If generals can only exchange plain-text messages, there is no solution that can tolerate traitors unless more than two-thirds of the generals are loyal (i.e., $N \ge 3f + 1$, where $f$ is the maximum number of traitors).

![[DDS_Byzantine_Generals_3_1.png]]

#### Byzantine Reliable Consensus and Oral Message Algorithm

Up to $f$ processes can be Byzantine, and the number of processes is $N \geq 3f + 1$, so we can solve this problem. We assume that:
- Every message that is sent is delivered correctly;
- The message source is known to the receiver;
- Message omissions can be detected;
- The default decision for lieutenants is *retreat*.

We use the recursive **Oral Message algorithm $\text{OM}(f)$**:
- **Base Case $\text{OM}(0)$:**
  1. The commander sends his value to each lieutenant.
  2. Each lieutenant uses the received value, or a default value (`RETREAT`, i.e., $\bot$) if nothing is received.

  ![[Ripetizioni-1798473515991.webp|547]]

- **Recursive Case $\text{OM}(f)$ with $f > 0$:**
  1. The commander sends his value to all lieutenants.
  2. Each lieutenant $i$ receives a value $v_i$ (or `RETREAT`), and in turn acts as commander by executing the algorithm $\text{OM}(f - 1)$ to forward that value to the other $N - 2$ lieutenants.
  3. For each $i$ and $j$ ($j \neq i$), let $v_j$ be the value Lieutenant $i$ received from Lieutenant $j$ in step (2) (or `RETREAT` if he received no value): Lieutenant $i$ uses the value $\text{majority}(v_1, \dots, v_{N-1})$.

$$
\begin{aligned}
&\textbf{Algorithm:} \text{ Oral Message Consensus OM(f)} \\
&\textbf{System Model:} \text{ Up to } f \text{ Byzantine processes, } N \ge 3f + 1. \\
& \\
&\textbf{Function } OM(0): \\
&\quad 1. \text{ Commander sends value } v \text{ to every lieutenant.} \\
&\quad 2. \text{ Each lieutenant uses the received value } v \text{ (or default } {Retreat}). \\
& \\
&\textbf{Function } OM(f) \text{ where } f > 0: \\
&\quad 1. \text{ Commander sends value } v \text{ to every lieutenant } i. \\
&\quad 2. \text{ Let } v_i \text{ be the value received by lieutenant } i \text{ (or } {Retreat}). \\
&\quad 3. \text{ Lieutenant } i \text{ acts as commander and runs } OM(f-1) \\
&\quad\quad \text{to broadcast } v_i \text{ to the other } N-2 \text{ lieutenants.} \\
&\quad 4. \text{ Each lieutenant collects all values and computes:} \\
&\quad\quad \text{Decision } := \text{majority}(v_1, v_2, \dots, v_{N-1}).
\end{aligned}
$$

![[Ripetizioni-1798473561557.webp]]

![[Ripetizioni-1798473565476.webp]]

![[Ripetizioni-1798473571012.webp]]

> [!note] Observations
> This algorithm is strongly inefficient because the recursion creates a large number of messages. The complexity lies in the fact that a Byzantine process can easily change the content of messages.
