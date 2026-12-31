  # Ripetizione giorno 1
A distributed system is a piece of software that ensure that a collection of computers appears to the user like a only one single coherent system. 
A distributed system is characterized by:
- A single coherent system, where coherent means that it behaves to the user's expectations;
- A collection of autonomous computers. 
Then we have the dependability: the ability of a system to  i haveensure the delivery of a service that can be justifiably trusted, so its the ability to avoid failure on the delivery. 
The dependability has some properties: 
1. Availability: the system is always available; 
2. Safety: no catastrophic consequences; 
3. Integrity:
4. Reliability: 
5. Maintainability: the ability of modify and repair;
6. Robustness: keep the system available even if the environment change

Then we have the properties of a dependable distributed system: 
1. Openness: the ability of the system to be extended or re-implemented;
2. Heterogeneity.
3. Security: availability, integrity, confidentiality
4. Transparency.
5. Scalability: the system keep running well if the number of resources changes.
6. Fault tolerance.
7. Concurrency: multiple access to the shared resources.
8. 
I can model a distributed system using a **system model**, so I have to describe in an abstracted way the actors of the system, how they communicate, and what can go wrong. Then I have to create the **distributed abstraction**, so the protocol or algorithm that solves the current problem on the system model, and this type of algorithm has a specification, so what guarantee. And then we have the **implementation/deployment** of this algorithm, so the translation on real code like Java, C++. 

The algorithms are written in pseudo-code. The algorithm is a set of event. In these algorithms we have some components:
- **Upon event**: this is an event handler, it trigger the subsequent code block if the event is received. 
- **Component**: the instance responsible for handling the event.
- **Attributes**: carry event parameters.
- **Event name**: specifies the type of action. 
- **Upon condition**

$\Pi$ denotes the set of processes. Another set that goes from $1$ to $N$ gives each process a unique index. In the code the process named "self" is the one that execute the process. Processes can communicate by exchanging messages over links. Also the messages has a unique index. 
For every algorithm we have two type of property:
- **Safety property**: that ensure that the algorithm does not do anything wrong;
- **Liveness property**: that ensure that something good happens.
Then we have the failure model. We have different type of failure:
- **Crash stop:** the process crashes at time t and never recovers.
- **Crash recovery**: the process crashes but it recovers.
- **Eavesdropping:** the process leaks information obtained in to an outside entity.
- **Byzantine:** the process may deviate arbitrarily by its algorithm.

A process is called *faulty* if it crashes as some time t during the execution. 
A process is called *correct* if it never crashes.

We want to build algorithm that work despite the fault. So we want an algorithm that has fault tolerance. **Fault tolerance** means designing an algorithm that works despite faults, by assuming that at most $f$ of the $N$ processes are faulty. The relation between $f$ and $N$ is called resilience that means: an upper bound $f$ means that any number of processes up to $f$ may fail. 

Every pair of processes are connected by a bidirectional link. We have three type of links:
- Stubborn links: they guarantee continuous re-transmission of message until they are delivered, so the same message can be received multiple times. 
- Perfect links: They ensure that messages are delivered reliably, without duplication and without creating non-existent messages.
- Fair-loss links: Messages can get lost, but if a message is continuously re-transmitted, under certain conditions it is delivered.

# Ripetizione giorno 2
The time is important in distributed system, but why? Is important because many algorithm depends on time and we have many problem related to the time:
1. Authentication: for example if we have to authenticate our self with a token, we have a range of time. If the time isn't accurate then we have problem;
2. Data consistency: for example we save some data twice because we didn't update using a correct timing;
3. Double processing avoidance: two processes for an error time can process the same thing at the same time.
So ordering events is fundamental.

A distributed system is composed by $\Pi={p_1, ..., p_n}$ processes. Every process has a state $s_i$, there is no shared memory and every process runs on a single machine. The state $s_i$ includes all the value maintained by $p_i$.
Each process can generate event, we have two type of event:
- Internal event: this event change the internal state $s_i$ of the process;
- External event: send/ receive messages;
$e_i^k$ is the $k-th$ event generated by $p_i$ 
![[Ripetizione giorno 1-1796469228780.webp|646]]We denote with $\rightarrow_i$ the ordering relationship between two event on the same process $p_i$, $p_i$ : $e \rightarrow_i e'$ if $e$ is happened before $e'$ in $p_i$. 
We have some definitions:
- **Local history**: $history(p_1) = h_1 = <e_1^1, e_1^2, e_1^3, e_1^4, e_1^5, e_1^6>$ 
- **Partial local history**: $h_1^m = e_1^1, ... e_1^m$
- **Global history**: $H =  \bigcup_{i=1}^n h_i$ 

On a single machine every processes reads the exact same hardware clock, so the timestamps reflect the real execution order without delays. On a different machines you have two ways to try to give processes a common clock, but both fail:
1. One central master clock, think: a process asks the master server what time is it, but the request and the reply both need time, so when the process get the answer it's not the ex act time it asked.
2. Each machine can read its own quarts clock oscillator, but even if you set them to the exact same value at the startup, every clocks has its own clock drift (the gradual misalignment of once synchronized clocks caused by the slight inaccuracies of the time keeping-mechanism) or/and clock skew (difference between two clock at the same time). 
So, a single shared clock is impossible, so we can periodically run a clock synchronization algorithm, so each machine can adjusts its local physical clock. But we can never have zero error on the synchronization, but this type of algorithm can guarantee a bounded synchronization error $\epsilon$. So, the difference, between two clock at a time $t$ its at most $\epsilon$. 
We have two type of synchronization:
- **Internal synchronization**: Let D be the synchronization bound, all the processes synchronize their clock $C_i$ between them. Let $C_i, C_j$ be the clocks at processes $p_i, p_j$. Clocks are internally synchronized in a time interval $I$ if |$C_i(t) - C_j$| < D $\forall i, j = 1, ..., N$. 
- **External synchronization**: Let D be the synchronization bound and S the external source, like UTC. Clocks $C_i$  $\forall i = 1, ..., N$ are externally synchronized in a time interval $I$ with a time source S if |$S(t) - C_i(t)$| < D.

Internally synchronized clock are not necessary externally synchronized, viceversa  processes externally synchronized within D are internally synchronized within 2D (by the triangle inequality).

## Ripetizione giorno 3
A Hardware clock H Is correct if its drift rate is bounded by $\rho>0$ : $1 -\rho \leq \frac{dC}{dt} \leq 1 + \rho$ .
In presence of a Hardware correct clock we can quantity and limit the error in s time interval $[t, t']$: $(1 - \rho)(t' - t) \leq H(t') - H(t) \leq (1 + \rho)(t' - t)$. The lower bound represent  the slow Hardware clock, viceversa the upper bound represent the fast Hardware clock.
Now we study two algorithms for the synchronization:
The First One is the Christian's algorithm that study the external synchronization:
How It works: 
- A process $p$ send a time request to the source $S$ using a message $m_r$. 
- The source send the time stamp $t$ via $m_t$. 
- The process receive $t$ and set its own clock in this way: $t + \frac{RTT}{2}$ where $RTT$ (round trip time) Is the total time needed for the messages. 
- So, messages need time to travel over the network, the stime can NOT be exact. So the algorithm guarantees that the max error Is bounded at: $\pm\left(\frac{\text{RTT}}{2} - \min\right)$ 
The algorithm has some limitations:
- Single point of failure (SPOF): using a only time server its problematic because It can goes in crash. So we could use redundant server clusters and authentication mechanisms.
- There could exist periods in which the synchronization is not possible.
The second One its the berkeley's algorithm that study the internal synchronization and Is based on the master-slave architecture. How It works:
- The master process $p_m$ periodically polls the slaves sending its own timestamp $t_1$ and receiving the node's local time stamp $t_2$. 
- The master calculates the differences $\Delta$ ($\Delta = \frac{t_1 + t_3}{2} - t_2$ where $t_3$ is the local clock when the master receive the timestamps $t_2$ in return) between its own clock and that of each process. 
- Then the master calculate the AVG of the valid $\Delta p_i$ and send the correction to apply $Adj p_i = avg - \Delta p_i$.  ( A process Is valid if does not overcome the threshold )
Some slave can has some delay and some slave can be in advances. The slave that are in advances can NOT goes back in time so we apply the "slow down" management. (solution is to slow down the slave's clock speed until the rest of the system "*reach it*). 
If the master crash another master Will be elected, It Is tolerant to arbitrary behavior. The algorithm accuracy depend on the max round trip time.

The external synchronization used the protocol NTP (Network time protocol) that synchronize the clients with the UTC source. This protocol has several security mechanism. Its has a layer hierarchy:
1. First layer: the server are connected directly to the UTC source. 
2. Second layer: synchronized to the primary server. ( The server in the First layer )
3. Third layer and above : sync subnets
In presence of fault the NTP hierarchy Is re-configurable because if the primary server loses connection with the UTC they became secondary server. If the secondary server loses connection with the primary server they can connect with another primary server. 

Synchronizing physical clock in distributed system Is complex, the accuracy depends on the network delay. So we want to find a way to order events without using physical clock sync.

Happened before relationship according to Lamport

Two events $e$ and $e'$ are related by the happened before relationship $e \rightarrow e'$  if One of these conditions are verified:
- $\exists p | e \rightarrow_i e'$ : exists a process p that has two events e and e' and e precedes e' in time
- $\exists m | e = send(m) \text{ and } e' = deliver(m)$ : exists a message m that Is sent by e and delivered by e' by different processes
- $\exists e, e', e'' | (e \rightarrow e'') \land (e'' \rightarrow e') \Rightarrow  e \rightarrow e'$ 
Happened before relationship imposes some rules:
1. If two events $e_i, e_j$ are not linked by any cause-effect relationship they are called concurrent $e_i || e_j$ 
2. In a distributed system, for any pair of events only one of three conditions is always true:
	1. $e_i \rightarrow e_j$;
	2. $e_j \rightarrow e_i$;
	3. $e_i \parallel e_j$.

The logical clock Is introduced by lamport, Is a software that increase monotically. A logical clock $L_i$ can be used to timestamp events : $ts_e = L_i(e)$ (if $e \rightarrow e' \text{ then } ts_e < ts_{e'}$). We have some implementations rules:
- Each process initializes its own logocal clock to 0
- The process increases $L_i$ When there Is a local event:
- Sending: increases with One 
- Receiving: increases with $max(TS, L_i) + 1$

 We can save the logical clock using a Vector called Vector clock. This Vector has length $N$ 

## Ripetizione giorno 4 

We can save the logical clock using a vector called vector clock. This vector has length $N$. Each process $p_i$ maintains a vector clock $V_i$. Vector clock allows nodes to order events in happens-before just looking at their timestamps: $e \rightarrow e' \iff L(e) < L(e')$. So, the vector $V_i[i]$ tracks the number of events autonomously generated by $p_i$, $V_i[j]$ represent the updated knowledge that $p_i$ has about events generated by $p_j$. Generating an event $p_i$ increments its own vector clock:
- **Sending**: $V_i[i] = V_i[i] + 1$.
- **Receiving:** $V_i[j] = max(ts[j], V_i[j])$. 
![[Ripetizioni-1796641580879.webp|546]]We have some properties of vector clocks:
- **Equality:** $V = V' \iff V[j] = V'[j]$ 
- **Less than or equal**: $V \leq V' \iff V[j] \leq V'[j]$ 
- **Causal precedence:** the event associated with V happened before event associated with V' $\iff$ $V < V' \iff (V \leq V') \land (V \neq V')$ 
	-   Equivalently, expressed in components:
	  $\forall i = 1 \dots N, \quad V'[i] \ge V[i]$
	  $\exists i \in \{1 \dots N\} \mid V'[i] > V[i]$

![[Ripetizioni-1796641869664.webp|487x354]]

In distributed system the processes does not share memory, they only communicate by sending messages. If multiple processes want to use a shared resource or want to enter in the **critical section** (CS) we need a protocol. Processes needs to access resources exclusively. The mutual exclusion problem involves designing a coordination mechanism that allows processes to access it in a safe and orderly manner. The mutual exclusion has some property:
1. **Mutual exclusion (safety):** at most one process is in the CS at any time;
2. **No deadlock:** if any processes want to enter, someone eventually gets in;
3. **No-starvation (Fairness):** every process that asks to enter eventually gets its turn.

We have some algorithms and methods for the mutual exclusion, the first one is the Lamport's algorithm. This algorithm uses scalar logical timestamps, each process $p_i$ maintains two fundamental structures: 
- A local logical clock counter $ck$ 
- A local request queue $Q$, in which all requests for access to the CS are stored in chronological order. 
How it works:
- **Request():** When a process $p_i$ want to enter in the critical section, it sends a request to **all** other processes, so increase its own logical clock. The request contain its ID and its timestamp.
- Then $p_i$ insert its request into the queue $Q$. 
- **Receive request:** When a process $p_j$ receives the request message form $p_i$ insert the request into its local queue $Q$ and immediately replies with an $ACK$ (acknownedgment which carries $p_j$ updated logical clock). 
- **Enter in the CS** Then $p_i$ can enter in the Critical Section **only if** three conditions are simultaneously true: 
	- Its request is at the top of the queue, so it has the smallest timestamp of all the pending request;
	- $p_i$ already received an ACK from all other processes;
	- The timestamps of received ACKs are strictly greater than the timestamp of its own request.
- **Relase():** $p_i$ removes its request from $Q$ and sends $relase$ to everyone so they remove it from their $Q$. 
This algorithm has two property of **fairness**:
1. Absence of starvation: request are processed strictly in the chronological order established by the logical clock;
2. Mutual exclusion: two processes are guaranteed never to enter the CS at the same time. 

Then we have the Ricart-Agrawala's algorithm that is an evolution and optimization of the Lamport's algorithm. So we need to study the difference: Lamport requires sending request, ack and relase message separately, ricart-agrawala merges the ACK and RELASE messages into a single message called **reply**. How it works:
- $p_i$ sends the **request** to all the processes (sending timestamp and its own ID). It waits until it gets the reply by every other processes.
- When $p_j$ **receives** the request if it is in the CS o it is requesting with an higher priority (smaller time stamp), puts $p_i$ in its local queue and does not reply yet.
	- Otherwise $p_j$ immediately sends reply;
- Then we have the **release** when $p_i$ exits the CS, it sends REPLY to everyone waiting in its queue Q.

## Ripetizione giorno 5 
We have three other method to ask to enter in the CS. We are in the same situations as before: async, one resource, pp-links.
The first one is the **token based** (or token ring). The core idea of this method is: instead of asking everyone for permission, there is a single special message called "token" circulating around a logical ring of processes (From $p_1$ to $p_n$ to $p_1$ again). Who holds the token can enter in the critical section. How it works:
1. Initialization: one process starts with the token;
2. Passing the token: when $p_i$ receives the token:
	1. If $p_{i}$ does not want to enter the critical section it forwards the token to its neighbor $p_{i+1 \text{ mod } n}$ .  Every $p_{i}$ has a local variable where is stored the name of its neighbor.
	2. If $p_{i}$ wants to enter in the critical section it holds the token, enters the CS, does its work and then forwards the token to its neighbor.
Generally, when a $p_{i}$ wants a token it enters in the waiting state and waits. When the token arrives the process notify with ok() and then release() the token and it passes to the next node.

$$
\begin{aligned}
&\textbf{Init:} \\
&\quad \text{state} := \text{idle}; \\
&\quad \text{next} := p_{(i+1) \bmod N}; \\
&\quad \textbf{if } \text{self} = p_0 \textbf{ then} \\
&\quad \quad \text{trigger } \text{pp2pSend}(\text{TOKEN}) \text{ to next};; \\
&\textbf{upon event } \text{request}() \textbf{ do} \\
&\quad \text{state} := \text{waiting}; \\
&\textbf{upon event } \text{pp2pDeliver}(\text{TOKEN}) \textbf{ do} \\
&\quad \textbf{if } \text{state} = \text{waiting} \textbf{ then} \\
&\quad \quad \text{state} := \text{CS}; \\
&\quad \quad \text{trigger } \text{ok}(); \\
&\quad \textbf{else} \\
&\quad \quad \text{trigger } \text{pp2pSend}(\text{TOKEN}) \text{ to next};; \\
&\textbf{upon event } \text{release}() \textbf{ do} \\
&\quad \text{state} := \text{idle}; \\
&\quad \text{trigger } \text{pp2pSend}(\text{TOKEN}) \text{ to next};;
\end{aligned}
$$
We have a disadvantage: The token continues to cycle incessantly, consuming network resources and bandwidth even when no process is interested in accessing the CS. **Mutual exclusion guaranteed** because we have only one token. **No starvation guaranteed** because the token visits every process in the ring in order. 

The second one is the **quorum-based**. The core idea is: each process $p_{i}$ asks permission only to a smaller subset of processes called its quorum (or voting set) $Q_{i}$. The *intersection* between any two sets is never empty: $V_i \cap V_j \neq \emptyset$ and every $p_{i}$ is part of its own voting set. All sets have the same size $|V_i| = K$, $K \approx \sqrt{N}$. 
How it works:
- When $p_{i}$ wants to enter the CS, sends a **request** only to the processes in its own quorum $V_{i}$ (can I call it also $Q_{i}$)
- Each process $p_{k}$ in $V_{i}$ acts like a mini-coordinator with 1 vote:
	- If $p_{k}$ hasn't given its **vote** to anyone else, it sends ok() to $p_{i}$ that is its vote. 
	- If already gave its **vote** to someone else, it puts $p_{i}$'s request in a local queue and waits.
- Once $p_{i}$ collects all the "ok()" it **enters** the CS.
- When $p_{i}$ exits the CS, it sends **release** to all processes in the $V_{i}$ voting set, freeing their votes for the next process in their queue. 
The **mutual exclusion is guaranteed** because $p_{k}$ has only one vote, it can say ok() to either some $p_{i}$ or $p_{j}$. 
**Deadlock is possible** if $p_i$ gets some votes, $p_j$ gets other votes, and they wait on each other (requires extra rules, like timestamp-ordered queues or `INQUIRE`/`YIELD` messages in Maekawa's algorithm, to prevent deadlock). In this case ack is the vote. 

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


The third one is the **Coordinator-based**. The core idea is: elect one process called coordinator, every single process ask to the coordinator if it can enters in the critical section. How it works:
- When a $p_i$ want to enters in the critical section it sends a **request** message to the coordinator;
	- If the CS is free, the coordinator marks it with "busy" and immediately sends "ok()" to $p_i$;
	- If the CS is busy, the coordinator does not reply and puts $p_i$ into a FIFO local queue $Q$.
- $p_i$ waits until receives the ok() by the coordinator then **enter** in CS
- When $p_i$ finishes sends a **release** message to the coordinator. The coordinator removes the next process from $Q$ and sends it $ok$. 

The **mutual exclusion and no-starvation are guaranteed** as long as the coordinator uses a FIFO queue. 
Single Point of Failure (SPOF): If the coordinator crashes, the entire system stops working (nobody can get OK).
###### Process code
$$
\begin{aligned}
&\textbf{Init:} \\
&\quad \text{state} := \text{idle}; && \text{// the process is in an "idle state" because does not need the resource } \\
&\quad \text{coordinator} := \text{getCoordinatorId()}; && \text{//  the process locates and stores the identifier of coordinator} \\
& \\
&\textbf{upon event } \text{request}() \textbf{ do} \\
&\quad \text{state} := \text{waiting}; && \text{//  the process changes its state to "waiting" } \\
&\quad \text{trigger } \text{pp2pSend}(\text{REQ}, i) \text{ to coordinator}; && \text{//  sends a pp2p request to the coordinator, knowing its ID} \\
& \\
&\textbf{upon event } \text{pp2pDeliver}(\text{GRANT\_CS}) \textbf{ do} \\
&\quad \text{state} := \text{CS}; && \text{// the process enter in the critical section state} \\
&\quad \text{trigger } \text{ok}();  && \text{// notifies the local application that can proceed } \\
& \\
&\textbf{upon event } \text{release}() \textbf{ do} \\
&\quad \text{state} := \text{idle}; && \text{//  returns to the idle state} \\
&\quad \text{trigger } \text{pp2pSend}(\text{REL}, i) \text{ to coordinator}; && \text{// sends a release mess to the coordinator to notify that it has free the cs } \\
\end{aligned}
$$

###### Coordinator code
$$
\begin{aligned}
&\textbf{Init:} \\
&\quad \text{pending} := \emptyset; && \text{// initialize the queue to empty set} \\
&\quad \text{current\_in\_CS} := \bot; && \text{// a variable that keeps track of which process is currently in the CS, initially empty} \\
& \\
&\textbf{upon event } \text{pp2pDeliver}(\text{REQ}, j) \text{ from } p_j \textbf{ do} \\
&\quad \text{pending} := \text{pending} \cup \{p_j\}; && \text{//  takes the req of pj and adds it to the queue} \\
& \\
&\textbf{when } \text{pending} \neq \emptyset \land \text{current\_in\_CS} = \bot \text{ do} \\
&\quad \text{candidate} := \text{select\_process}(\text{pending}); && \text{// select a process from the waiting list, in FIFO order} \\
&\quad \text{pending} := \text{pending} \setminus \{\text{candidate}\}; && \text{// Removes the selected one from the waiting list} \\
&\quad \text{current\_in\_CS} := \text{candidate}; && \text{// assigns the resource to the candidate} \\
&\quad \text{trigger } \text{pp2pSend}(\text{GRANT\_CS}) \text{ to candidate}; && \text{// sends the authorization message directly to that process} \\
& \\
&\textbf{upon event } \text{pp2pDeliver}(\text{REL}, j) \text{ from } p_j \textbf{ do} \\
&\quad \textbf{if } \text{current\_in\_CS} = j \textbf{ then} && \text{//  verifies that the process that was using the CS is actually releasing it} \\
&\quad \quad \text{current\_in\_CS} := \bot; && \text{// frees the resource by setting it to the empty set} \\
\end{aligned}
$$


## Ripetizione giorno 6

A failure detector is an oracle providing information about the failure state of a process. Every failure detector is described by two property:
- **Accuracy**: the ability to avoid mistakes in the detection, that is a **safety** property.
- **Completeness**: the ability to detect all the failures, that is a **liveness** property.

![[Ripetizioni-1796914431604.webp|565x366]] 
The classification of failure detectors is based on the different levels of accuracy and completeness:
- **Completeness**:
	- **Strong**: sooner or later, every process that crashes is permanently suspected by *all* healthy processes.
	- **Weak**: sooner or later, every process that crashes is permanently suspected by *at least one* healthy process.
- **Accuracy:**
	- **Strong**: healthy processes are never suspected;
	- **Weak**: at least one healthy process is never suspected. 
Combining the two properties we obtain four class: Perfect, Quasi-Perfect, Strong, Weak. The weak accuracy and completeness needs a healthy process that is never suspected, but is difficult to guarantee, so we can use the eventual accuracy and the eventual strong accuracy:
- **Eventual Accuracy ($\diamond$)**: Accuracy is not required immediately, but applies "after a certain time" (_eventually_):
- **Eventual Strong Accuracy** ($\diamond S$): There is a time after which no correct process is suspected by another correct process.
![[Ripetizioni-1796914952485.webp|581x411]]
**Perfect failure detector $\mathbb{P}$** 
This algorithm work in a syncrhonous system with crash stop failures, using its own clock.
It has two property:
- **PFD1, strong completeness**: every process that crashes is permanently detected by every correct process.
- **PFD2, strong accuracy**: if one process $p$ is detected by any process, then $p$ has crashed.
How it works? you must have a sync system, with a known maximum time $\Delta$ for message delivery. Then:
- Every process $p_{i}$ periodically sends a heartbeat message to everyone else;
- Each process $p_{j}$ sets a timer based on $\Delta$;
- If $p_{j}$ does not receive a heartbeat from $p_{i}$ before the timer expires, $p_{j}$ triggers crash($p_{i}$).

$$
\begin{aligned}
&\textbf{Algorithm 2.5: } \text{ Exclude on Timeout} \\
&\textbf{Implements:} \text{ PerfectFailureDetector, instance } \mathcal{P}. \\
&\textbf{Uses:} \text{ PerfectPointToPointLinks, instance } pl. \\
& \\
&\textbf{upon event } \langle \mathcal{P}, \text{Init} \rangle \textbf{ do} \\
&\quad \text{alive} := \Pi; \text{// Initially assumes all process are alive} \\
&\quad \text{detected} := \emptyset; \text{ // The set of the detected processes is empty, initially} \\
&\quad \text{starttimer}(\Delta); \text{// Start the timer} \\
& \\
&\textbf{upon event } \langle \text{Timeout} \rangle \textbf{ do} \text{ // When the timer expires} \\
&\quad \textbf{forall } p \in \Pi \textbf{ do} \\
&\quad \quad \textbf{if } (p \notin \text{alive}) \land (p \notin \text{detected}) \textbf{ then} \text{ // If p does not reply in this round and was not markes as crashed} \\
&\quad \quad \quad \text{detected} := \text{detected} \cup \{p\}; \text{ //  Mark p as permanetely crashed} \\
&\quad \quad \quad \textbf{trigger } \langle \mathcal{P}, \text{Crash} \mid p \rangle; \text{ //  Notify that p has crashed} \\
&\quad \quad \textbf{trigger } \langle pl, \text{Send} \mid p, [\text{HEARTBEATREQUEST}] \rangle; \text{ // Sends a new heartbeat request to p for the next round } \\
&\quad \text{alive} := \emptyset; \text{ // Reset the alive } \\
&\quad \text{starttimer}(\Delta); \text{ // Restart the timer} \\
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
>[!Warning]
>In an asynchronous system this algorithm is impossible to implement.


**Eventually perfect failure detector** $\diamond$
In this case we need partial synchrony. Before an unknown time $t$ the systems behaves asynchronously (so the detector can makes error), after time $t$ becomes synchronous. This algorithm has two property:
- **EPFD1, strong completeness**: every crashed process is permanently suspected.
- **EPFD2 eventual strong accuracy**: after time $t$ no correct process is ever suspected again. 
What's the difference between this and the perfect failure detector? In $\mathbb{P}$ we permanently declare crash($p$), in $\diamond \mathbb{P}$ we can not be sure if $p$ crashed or if the network just slower than our current timeout delay. So:
- **Suspected instead of detected**: if $p$ does not reply before delay expires, we put $p$ in $suspected$.
- **Restore if we were wrong**: if a heartbeat reply arrives later from a process in suspected, we realize it's alive so we:
	- Remove $p$ from suspected and trigger restore(p)
	- Increase delay because our previous timeout was too short.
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
&\quad \textbf{if } \text{alive} \cap \text{suspected} \neq \emptyset \text{ then} \\
&\quad \quad \text{delay} := \text{delay} + \Delta; \\
&\quad \textbf{forall } p \in \Pi \text{ do} \\
&\quad \quad \textbf{if } (p \notin \text{alive}) \land (p \notin \text{suspected}) \text{ then} \\
&\quad \quad \quad \text{suspected} := \text{suspected} \cup \{p\}; \\
&\quad \quad \quad \textbf{trigger } \langle \diamond\mathcal{P}, \text{Suspect} \mid p \rangle; \\
&\quad \quad \textbf{else if } (p \in \text{alive}) \land (p \in \text{suspected}) \text{ then} \\
&\quad \quad \quad \text{suspected} := \text{suspected} \setminus \{p\}; \\
&\quad \quad \quad \textbf{trigger } \langle \diamond\mathcal{P}, \text{Restore} \mid p \rangle; \\
&\quad \quad \textbf{trigger } \langle pl, \text{Send} \mid p, [\text{HEARTBEATREQUEST}] \rangle; \\
&\quad \text{alive} := \emptyset; \\
&\quad \text{starttimer}(\text{delay}); \\
& \\
&\textbf{upon event } \langle pl, \text{Deliver} \mid q, [\text{HEARTBEATREQUEST}] \rangle \text{ do} \\
&\quad \textbf{trigger } \langle pl, \text{Send} \mid q, [\text{HEARTBEATREPLY}] \rangle; \\
& \\
&\textbf{upon event } \langle pl, \text{Deliver} \mid p, [\text{HEARTBEATREPLY}] \rangle \textbf{ do} \\
&\quad \text{alive} := \text{alive} \cup \{p\};
\end{aligned}
$$To prove that $\diamond\mathcal{P}$ is **correct**, we have to prove that it satisfies both of its properties:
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

## Ripetizione giorno 7

Leader election

In distributed system, instead of monitoring the state of all nodes we can elect one coordinator, the leader. So we known that at least one process is alive. 
This algorithm has two property:
- **$LE_{1}$, Eventual detection**: there are no valid processes or a valid process is eventually elected as a leader.
- $LE_{2}$**, accuracy**: if a process is the leader, all prev. leaders have certainly failed. 
This implementation uses a prefect failure detector.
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
So with the perfect failure detector we do not have false suspect. This algorithm is based on the max rank of a process. If the leader does not has the max rank it can not be the leader. 

![[Ripetizioni-1797154324913.webp]]

Eventual leader election

In real-world systems, **which are asynchronous or partially synchronous**, implementing a **perfect failure detector** is impossible because a network delay is **indistinguishable from a crash**. So we implement the oracle $\Omega$ :
- We do not elect a leader but we elect a trusted one for the moment
- Processes can changes idea and elect another trusted one
This algorithm has two property:
- **ELD1, Eventual accuracy:** there is a time after which all correct processes place their trust in the same correct process
- **ELD2, eventual agreement:** there is a time after which no two correct processes choose different correct leaders. 
>[!Important]
>$\Omega$ does not guarantee immediate stability; leaders can temporarily change before converging on the final election (_stabilization_). 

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
&\textbf{upon event } \langle \Omega, \text{Init} \rangle \text{ do} \\
&\quad \text{epoch} := 0; \\
&\quad \text{store}(\text{epoch}); \\
&\quad \text{candidates} := \emptyset; \\
&\quad \text{trigger } \langle \Omega, \text{Recovery} \rangle; \\[6pt]
&\textbf{upon event } \langle \Omega, \text{Recovery} \rangle \text{ do} \\
&\quad \text{leader} := \text{maxrank}(\Pi); \\
&\quad \text{trigger } \langle \Omega, \text{Trust} \mid \text{leader} \rangle; \\
&\quad \text{delay} := \Delta; \\
&\quad \text{retrieve}(\text{epoch}); \\
&\quad \text{epoch} := \text{epoch} + 1; \\
&\quad \text{store}(\text{epoch}); \\
&\quad \textbf{forall } p \in \Pi \text{ do} \\
&\qquad \text{trigger } \langle fll, \text{Send} \mid p, [\text{HEARTBEAT}, \text{epoch}] \rangle; \\
&\quad \text{candidates} := \emptyset; \\
&\quad \text{starttimer}(\text{delay}); \\
&\textbf{upon event } \langle \text{Timeout} \rangle \text{ do} \\
&\quad \text{newleader} := \text{select}(\text{candidates}); \\
&\quad \textbf{if } \text{newleader} \neq \text{leader} \textbf{ then}\\
&\qquad \text{delay} := \text{delay} + \Delta; \\
&\qquad \text{leader} := \text{newleader};\\
&\qquad \text{trigger } \langle \Omega, \text{Trust} \mid \text{leader} \rangle;\\
&\quad \textbf{forall } p \in \Pi \text{ do} \\
&\qquad \text{trigger } \langle fll, \text{Send} \mid p, [\text{HEARTBEAT}, \text{epoch}] \rangle;\\
&\quad \text{candidates} := \emptyset; \\
&\quad \text{starttimer}(\text{delay}); \\[6pt]
&\textbf{upon event } \langle fll, \text{Deliver} \mid q, [\text{HEARTBEAT}, ep] \rangle \text{ do} \\
&\quad \textbf{if exists } (s, e) \in \text{candidates} \text{ such that } s = q \land e < ep \textbf{ then} \\
&\qquad \text{candidates} := \text{candidates} \setminus \{(q, e)\}; \\
&\quad \text{candidates} := \text{candidates} \cup (q, ep);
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

Broadcast communications

Until now we studied how a process can communicate with another process, but now we want to study how a process can communicate with an entire group of processes. This type of communication is called broadcast communications.  We have many algorithm

Best effort broadcast (BEB)
 
When a process wants to send a message, the system tries to deliver it to all processes. It guarantees the reliability only if the sender does not crashes. This algorithm has three properties: 
- **BEB1, validity**: if a correct process broadcast a message m, then every correct process eventually delivers m
- **BEB2, no duplication**: no message is delivered more than once. 
- **BEB3, no creation**: if a process delivers a message m with sender s, then m was previously broadcast by process s.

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
>[!Warning]
>If the sender crashes after sending $m$ to half of the nodes, the network does nothing for the remaining nodes: the system ends up in an inconsistent state.


![[Ripetizioni-1797161672403.webp]]

Reliable broadcast
The reliable broadcast solve the sender-crash problem, adding a property:
- **RB4, agreement** : if a correct process delivers a message $m$, then all correct processes eventually deliver $m$. It doesn't matter if the original sender subsequently fails. 
![[Ripetizioni-1797161978010.webp]]
>[!warning]
>**BEB** ensures the reliability of communication when the sender is correct. **RB** also ensures agreement between the correct processes on message delivery.

We have two type of implementations: lazy reliable broadcast and eager reliable broadcast.
The lazy reliable broadcast uses BEB and the perfect failure detector. Each process keeps track of messages received from each sender $s$. It does not rebroadcast anything as long as $s$ is alive. Only when the Perfect Failure Detector ($\mathcal{P}$) signals Crash | s, all nodes retransmit via b and b the messages they received from $s$.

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

The eager reliable broadcast uses only beb. ERB can be used also in asynchronous system, we do not need failure detector. The logic of this algorithm is very easy: every process that receive a message for the first time re-send this message (immediately) to all the processes. So we don't have to wait that a process fail and we don't have to know if a process is failed or either.
Ever process manteni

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
Each process maintains a delivered set. The first time it receives $m$ (i.e., $m \notin \text{delivered}$), it adds it to delivered, delivers it to the application (rb, Deliver), and immediately rebroadcasts it to everyone via beb, Broadcast.

![[Ripetizioni-1797175989403.webp]]

Uniform reliable broadcast
This algorithm answer to the question "What happen if a faulty process delivers a message and then fails/crashes?". In the algorithm RB a process can deliver a message and then crashes before the ri-transmission. If anyone received $m$, the healthy processes never delivers it. This is a problem if the crashed process already did an action. So URB introduces a stronger property:
- **URB4, Uniform Agreement:**  if a message $m$ is delivered by any process, correct or faulty, then all correct processes must eventually deliver $m$. 

So in this algorithm when a process receive $m$ for the first time puts it into a pending set and re-transmit it using beb to everyone else.  Every process know who has already received $m$ or re-transmitted it using a set ack[m]. A process do urb, delivery only when the condition "canDeliver(m)" when it has mathematical certainty that at least one correct process has already $m$. 

![[Ripetizioni-1797176909417.webp|673]]
![[Ripetizioni-1797176920342.webp|678]]
In a synchronous system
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

Asynchronous system
>[!Warning]
>We need to assume a majority of correct processes. Suppose the system contains \(n\) processes.

The majority of processes is correct when: $\boxed{ \#Correct>\frac{n}{2} }$
![[Ripetizioni-1797177345093.webp]]


Ack implosion
When a sender broadcasts a message to $N$ processes and requests an acknowledgement (ACK) from all of them (to know when to clear the buffer or guarantee delivery), all $N$ recipients respond simultaneously to the same sender. The sender is inundated with a flood of $O(N)$ incoming packets at the same time. - The sender's bandwidth and CPU saturation, network buffers overflow, and the resulting ACKs are lost. This triggers unnecessary retransmissions that further worsen congestion, degrading system performance as $N$ grows.
To prevent everyone from communicating directly with the sender, processes are organized into a tree topology with a branching factor of $k$, with the sender as the root.
How it works (bottom-up aggregation):
1. Leaves: When they receive the message, they send their ACK only to their parent node.
2. **Internal nodes:** Wait to receive ACKs from all their $k$ children, aggregate them into a single cumulative ACK, and forward it to their parent.
3. **Root (sender):** Receives only $k$ ACKs (one from each immediate child) instead of $N - 1$. When they all arrive, it is confident the entire tree has received the message.

Probabilistic broadcast 
We need an algorithm that is less scalable, so we sacrifice the deterministic guarantee. 
Probabilistic Broadcast follows a different philosophy: It does not guarantee delivery of every message to every process, but it does attempt to guarantee a very high probability of delivery. This algorithm has three property:
- **PB1, probabilistic validity**: there is a positive value $\epsilon$ such that when a correct process broadcasts a message $m$ the probability that every correct process eventually delivers $m$ is at leas $1 - \epsilon$ 
- **PB2, no duplication**: no message is delivered more than once
- **PB3, no creation**: if a process delivers a message $m$ with a sender $s$ then $m$ was previously broadcast by $s$.
Probabilistic broadcast relies on a technique called **gossip dissemination**. The main idea is that each process forwards a received message to a limited number of randomly selected processes. Instead of sending a message to every process in the systems, each process selects only $k$ targets. 
How works the gossip dissemination? 
If a process wants to broadcast a message:
- The original process sends the message to k randomly selected processes.
- Each process that receives the message forwards it to another k randomly selected processes. 
- This process continues for a limited number of rounds r.
Its used random selection to makes dissemination more scalable in large and dynamic ds.


Eager probabilistic gossip 

The classic implementation uses Fair-Loss Links (`fll`) and is based on two fundamental parameters:
- Fanout ($k$): The number of randomly chosen processes to forward the message to.
- Rounds ($R$): The maximum number of "hops" (TTL) the message can make before stopping.
1. Broadcast: The sender delivers $m$ to itself, adds it to `delivered`, and sends `[GOSSIP, self, m, R - 1]` to $k$ randomly chosen processes.
2. Receive (`fll, Deliver`): When a node receives `[GOSSIP, s, m, r]`:
- If $m \notin \text{delivered}$: adds it to `delivered` and does `pb, Deliver`.
- If $r > 0$: chooses other $k$ nodes at random and forwards `[GOSSIP, s, m, r - 1]`.
The spread grows exponentially like an epidemic. With a fanout $k$ proportional to $\log N$ (and $R \approx \log_k N$), the probability of the message reaching the entire network approaches $1$, using only $O(N \log N)$ messages instead of $O(N^2)$.

## Ripetizione giorno 8
The consensus is the fundamental problema in a dependable distributed system. A group of $N$ processes, that communicate through messages and can crash, each proposes an initial value and must reach an agreement on a single final value. In the crash-stop model the algorithm solves the consensus if guarantees these property:
- **C1, termination**: every correct process later or sooner decides a value;
- **C2, validity**: if a process decides a value v, then v is proposed by a process;
- **C3, integrity**: no process makes a decision more than once;
- **C4, agreement**: no pair of correct processes decides on different values.

>[!Important] FLP impossibility result
>No (deterministic) algorithm can guarantee to reach consensus in an asynchronous system, even if only one process may fail by crashing. 

Flooding consensus
Each process maintains a `proposal_set` containing all the proposed values ​​it has become aware of (initially, only its own). The algorithm proceeds to round: at every round every process floods the network sending its own proposal_set to everyone and add the proposal_set received to its own set. When all processes arrive at having exactly the same proposal_set, they apply the same deterministic function (usually min(proposal_set)) and decide on the same value. This algorithm uses beb and a perfect failure detector. 
$$\begin{aligned}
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
\end{aligned}$$


<u>Validity</u> and <u>integrity</u> follow from the properties of the communication channels. <u>Termination</u>: at most after N rounds the processes decide (there are at most N −1 crashes, so some round has no new crash). <u>Agreement</u>: correct processes apply the same deterministic function to the same set of values.

Flooding uniform consensus

The flooding uniform consensus is the version of flooding consensus that guarantees the **uniform agreement** that say: no process, correct or crashed, can decide a different value than another. 

$$\begin{aligned}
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
\end{aligned}$$

## Ripetizione giorno 9
Paxos 

In the flooding consensus we use a prefect failure detector so, a synchronous system. In the real world we have a asynchronous system. **Paxos** solves consensus in a much more realistic model: 
we had a partial synchronous model, we can have crash-stop or crash-recovery. So the message can take an arbitrarily long time to be delivered, the can be duplicated and lost. The pcoresses can have arbitrary execution speeds, can crash, can restart after a crash. 
Paxos divide process in three roles:
1. Proposer: processes that can propose a value;
2. Acceptor: processes that participate in value selection. They can accept proposals.
3. Learner: obtain the final decided value.

A single acceptor is not enough (if it crashes, everything comes to a halt) — so we use multiple acceptors and make decisions based on a majority (quorum), because any two majorities will always intersect at at least one node. Acceptors must be able to accept multiple proposals (otherwise, if proposals arrive in a different order, the system will reach a deadlock) — therefore, each proposal is assigned a unique, ever-increasing number $n$ (a "ballot").

To prevent acceptors from choosing different values, strict rules are introduced. The initial rule is: an acceptor can accept at most one value, and a value is chosen when a majority of acceptors accept it. The majority is required to ensure that only one value is accepter. 

Trial p1: an acceptor must accept the first proposal it receives. But there is a problem (deadlock) if multiple values are proposed concurrently by different proposers.So an acceptor must be able to accept multiple proposals. The solution is to keep track of the different proposals by assigning each one a unique proposal number. <mark style="background:rgba(173, 239, 239, 0.55)">We may allow multiple proposals to be accepted, but all accepted proposals must be of equal value.</mark> 

Trial p2: if a proposal with value v is chosen, every higher-numbered proposal that is chosen has value v. To ensure P2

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
>[!Resume]
>Under P1, an acceptor must accept the first proposal it receives; however, concurrent proposals can lead to a deadlock, so an acceptor must be able to accept multiple proposals. To manage this, we assign a unique number $n$ to each proposal, forming pairs $(n, v)$.
Under P2, we require that if a proposal with value $v$ has been chosen, then any subsequently chosen proposal with a higher number $n$ must also have the value $v$. To ensure P2, we first refine it into P2a (any proposal with a higher number $n$ that is accepted by any acceptor must have the value $v$); however, since P2a can conflict with P1, we shift the constraint to the proposers via P2b (any proposal with a higher number $n$ issued by any proposer must have the value $v$).
Finally, P2c specifies how to guarantee P2b: if a proposal $(n, v)$ is issued, there must exist a majority $S$ of acceptors such that either no acceptor in $S$ has accepted any proposal with a number less than $n$, or $v$ is the value of the proposal with the highest number among those less than $n$ that have been accepted by the acceptors in $S$.

The protocol is divided into two main phases (each consisting of a request and a response):
##### 1. Phase 1: Prepare / Promise
- **Phase 1a — Prepare Request:** A proposer chooses a new, unique proposal number $n$ and sends $(\text{PREPARE}, n)$ to a majority of acceptors, asking:
  - *(a)* Can you promise not to accept any proposal numbered less than $n$?
  - *(b)* What is the highest-numbered proposal (if any) you have already accepted?
- **Phase 1b — Promise (Acceptor Response):** Upon receiving $(\text{PREPARE}, n)$:
  - If $n$ is **greater** than any prepare number it has already responded to, the acceptor **promises** never to accept any proposal numbered $< n$ and replies with:
    - $(\text{ACK}, n, n', v')$ if it previously accepted a proposal, where $(n', v')$ is the highest-numbered one;
    - $(\text{ACK}, n, \perp, \perp)$ if it has not accepted any proposal yet.
  - Otherwise (if it already responded to a prepare with $n' \ge n$), it rejects the request with $(\text{NACK}, n')$ (or ignores it).

##### 2. Phase 2: Accept / Accepted
- **Phase 2a — Accept Request:** If the proposer receives $\text{ACK}$ responses from a **majority** of acceptors, it sends $(\text{ACCEPT}, n, v)$ to those acceptors, where:
  - $n$ is the proposal number from Phase 1;
  - $v$ is the value of the **highest-numbered** proposal returned in the $\text{ACK}$s, or the proposer's own value if all acceptors returned $\perp$.
- **Phase 2b — Acceptance:** Upon receiving $(\text{ACCEPT}, n, v)$, an acceptor accepts the proposal **unless** it has already responded to a $\text{PREPARE}$ request with a number **greater** than $n$.

##### 3. Learning Phase
- Whenever an acceptor accepts a proposal $(n, v)$, it sends $(\text{ACCEPTED}, n, v)$ to all **learners**.
- Once a learner receives $(\text{ACCEPTED}, n, v)$ from a **majority** of acceptors, it knows $v$ is chosen, executes $\text{Decide}(v)$, and can broadcast $(\text{DECIDE}, v)$ to inform the other learners.


#### Liveness Issues and Practical Solution
- **Competing Proposers (Livelock):** If two proposers continuously send $\text{PREPARE}$ requests with increasing numbers ($n_1 < n_2 < n_3 < \dots$), each invalidates the other's Phase 1 promise before Phase 2 can complete. **Safety** is always preserved, but the protocol fails to terminate (**Liveness** is lost, consistent with FLP).
- **Practical Solution:** Use an external **Leader Election** mechanism (e.g., an Eventual Leader Detector $\Omega$) so that, during stable periods, only a single distinguished proposer (the **leader**) issues proposals. Without contention, Paxos completes cleanly in 2 phases (and elects a new leader if the current one crashes).


|Proprietà|Categoria|Significato in Paxos|Quando è garantita?|
|---|---|---|---|
|**Validity**|**Safety**|Si può scegliere solo un valore proposto|**Sempre**|
|**Agreement** _(Uniform)_|**Safety**|Al massimo un unico valore viene scelto/appreso|**Sempre**|
|**Integrity**|**Safety**|Si decide solo ciò che è scelto da una maggioranza, max 1 volta|**Sempre**|
|**Termination**|**Liveness**|Alla fine un valore viene scelto e tutti i learner corretti decidono|**Solo** con maggioranza viva + sincronia parziale + **leader unico**|

Ordered communication

A reliable broadcast ensures that every correct processes delivers the same set of messages but does not impose any property on the order of delivery. Without order guarantees, serious application inconsistencies can arise. Orderd communications add one or more ordering properties to reliable broadcast, we have three categories:
1. FIFO order;
2. Causal order;
3. Total Order / Atomic broadcast.

Fifo broadcast

FIFO broadcast ensures that messages sent from the same sender are delivered to all processes in the same order in which they were issued. The properties of the FIFO reliable broadcast are:
- **FRB1 - FRB4**: satisfy all the basic properties of reliable broadcast (validity, agreement...)
- **FRB5, fifo delivery**: if a process p emits message $m_1$ before $m_2$, then no correct process will deliver $m_2$ if it has not previously delivered $m_1$. 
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

Causal order broadcast
Causal order extends the concept of ordering by capturing the cause-effect dependency, so the happened-before relationships, between messages. A message $m_1$ has potentially caused a message $m_2$ if at least one of the following conditions is true:
![[Ripetizioni-1797607931513.webp]]

This algorithm has some properties:
- **CRB1 - CRB4:** same properties as RB1 - RB3 in reliable broadcast;
- **CRB5:** causal delivery, for any message $m_1$ that potentially caused a message $m_2$, $m_1 \rightarrow m_2$, no process delivers $m_2$ unless it has already delivered $m_1$.

>[!Observations] 
>Casual broadcast = reliable broadcast + casual order;
>Casual order $\implies$ FIFO order
>Fifo order $\not\implies$ Casual order
>Casual order = FIFO order + local order.
**Local order**: if a process delivers a message $m_a$ before sending a message $m_b$, then no correct process deliver $m_b$ if it has not already delivered $m_a$.

![[Ripetizioni-1797608190937.webp]]![[Ripetizioni-1797608196932.webp]]![[Ripetizioni-1797608205768.webp]]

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
>[!resume]
>Initially, we initialize a vector clock V (with all entries set to 0 for every process), a counter lsn set to 0, and an empty pending list.
When a process wishes to perform a causal broadcast of a message m, it copies its current vector clock V into a vector W, sets the entry corresponding to itself (W[rank(self)]) to the current value of lsn, increments lsn by 1, and initiates a Reliable Broadcast of the message, accompanied by the vector W.
Conversely, when the Reliable Broadcast mechanism delivers a message—consisting of a sender p, a vector clock W, and the content m—the process adds it to the pending list. Then, as long as there exists a message in the pending list whose vector clock W' is less than or equal to the process's current vector clock V (W' ≤ V), the process removes it from the pending list, increments the entry for the sender p' in its own vector clock V (to record that it has delivered a message from that sender), and finally delivers the message to the application.

| Property                               |     Type     | Definition                                                                                                                                               | How Waiting Causal Broadcast Ensures It                                                                                                                           |
| :------------------------------------- | :----------: | :------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Causal Delivery**                    |  **Safety**  | If $\text{broadcast}(m) \to \text{broadcast}(m')$, no process delivers $m'$ before $m$. *(Implies FIFO delivery.)*                                       | Each message $m$ carries its causal dependencies $W$ (with $W[i] = k - 1$ for $p_i$'s $k$-th message); a recipient holds $m$ in `pending` until $W \le V$.        |
| **No Duplication**                     |  **Safety**  | No message is delivered more than once by any process.                                                                                                   | Inherited from the underlying **Reliable Broadcast (`rb`)** and removing delivered messages from `pending`.                                                       |
| **No Creation**                        |  **Safety**  | If a process delivers $m$ with sender $s$, then $m$ was previously broadcast by $s$.                                                                     | Inherited from the underlying **Reliable Broadcast (`rb`)**.                                                                                                      |
| **Validity**                           | **Liveness** | If a **correct** process broadcasts $m$, it eventually delivers $m$ (never stuck forever in `pending`).                                                  | Every causal dependency in $W$ was already broadcast via `rb`; by `rb`'s Validity & Agreement, all dependencies eventually arrive, advancing $V$ until $W \le V$. |
| **Agreement** *(or Uniform Agreement)* | **Liveness** | If a message $m$ is delivered by any **correct** process *(or any process, in the Uniform variant)*, then every correct process eventually delivers $m$. | Inherited from `rb` *(or `urb`)*: all correct processes eventually receive $m$ and all of its causal dependencies, so $W \le V$ eventually holds for all of them. |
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
>[!Resume]
>So with this algorithm we did not have a pending list. We have delivered set and past list. In the past list are saved the pair (sender, message). When I want to broadcast a message, I recall the reliable broadcast. When a message is delivered  from a process to another process, if the message is not in the "delivered" set, for all mpast pair (sender, message), where mpast is the past list received from the sender, I check that the message (of the list mpast) is not delivered, so I deliver  them. And also if this couple is not in the past list of the process that receive the message I put the couple on its "past" list.

FIFO order only message from the same sender, Causal order only message connected with the happened-before relationship. So they are not enough, so we study the total order broadcast (also called atomic broadcast).

## Ripetizione giorno 10

Total order broadcast

A total order broadcast order all messages, even those from different senders and those that are not causally related. 
![[Ripetizioni-1797674289713.webp]]

![[Ripetizioni-1797674334302.webp]]

This algorithm has some properties: 
- All process agree on the same set of delivered messages. 
- All process agree on the same delivery sequence.
- The delivery action behaves like an atomic event: the message is delivered to everyone or no one, and any other messages are strictly ordered before or after it.

Before defining the properties, fix the assumptions:

- **Process set:** static set Π={p1​,p2​,…,pn​}.
- **Channels:** perfect (messages between correct processes are delivered without loss or corruption).
- **Time model:** asynchronous (no bound on message delay or processing speed).
- **Fault model:** crash-stop (processes may halt, never send corrupted/malicious messages).

Total Order Broadcast is specified by four properties, written TO(V,I,A,O):

1. **Validity (V):** every message broadcast by a correct process is eventually delivered.
2. **Integrity (I):** no spurious, duplicate, or invented messages, every delivered message was previously broadcast.
3. **Agreement (A):** constrains the _set_ of messages delivered across processes.
4. **Order (O):** constrains the _sequence_ in which messages are delivered.

Each of these can be **Uniform** (applies to _all_ processes, including those that later crash) or **Non-Uniform** (applies _only_ to correct processes).

![[Ripetizioni-1797674955430.webp]]

There are two choice for the order property: strong or weak.

| Property           | Exact statement                                                                                                                                | Type of processes |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------- | ----------------- |
| **$\text{SUTO}$**  | If any process delivers $m$ before $m'$, then no process (correct or faulty) delivers $m'$ unless it has first delivered $m$.                  | All processes     |
| **$\text{WUTO}$**  | If any two processes $p, q$ (correct or faulty) both deliver $m$ and $m'$, then $p$ delivers $m$ before $m'$ iff $q$ delivers $m$ before $m'$. | Correct processes |
| **$\text{SNUTO}$** | If a **correct** process delivers $m$ before $m'$, then no **correct** process delivers $m'$ unless it has first delivered $m$.                | All processes     |
| **$\text{WNUTO}$** | If two **correct** processes $p, q$ both deliver $m$ and $m'$, then $p$ delivers $m$ before $m'$ iff $q$ delivers $m$ before $m'$.             | Correct processes |

![[Ripetizioni-1797676131903.webp]]
Think of the global delivery order as a fixed sequence, say: $⟨m_1​,m_2​,m_3​⟩$
- **Strong (SUTO):** every process's delivered sequence must be a **prefix** of the global sequence. If a process delivers m3​, it must have already delivered m1​ and m2​ before it.
- **Weak (WUTO):** skipping is allowed (so ⟨m1​,m3​⟩ is OK), as long as no two messages are delivered in the opposite order (⟨m2​,m1​⟩ is still forbidden).

Combining the 2 Agreement choices (`UA`, `NUA`) with the 4 Order choices (`SUTO`, `WUTO`, `SNUTO`, `WNUTO`) gives **8 specifications**:

![[Ripetizioni-1797676573372.webp]]


![[Ripetizioni-1797677122621.webp]]

- **UA:** if any process delivers m, then all correct processes deliver m.
- **NUA:** if a correct process delivers m, then all correct processes deliver m.
- **SUTO:** every process (correct or faulty) delivers a **prefix** of the global order.
- **WUTO:** every process (correct or faulty) delivers a **subsequence** of the global order (skips allowed, no swaps).
- **SNUTO:** every **correct** process delivers a **prefix** of the global order. 
- **WNUTO:** every **correct** process delivers a **subsequence** of the global order. (in the same order)



So we want to deliver all messages to all processes in the exact same order (total order broadcast), so for broadcast we use the reliable broadcast that guarantees every message reliably reaches all correct process unordered buffer. So to handle the ordering, we use the consensus that agrees round by round on the exact same batch decided, so every process can locally sort(decided) and deliver with total order broadcast. 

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

| Reliable Broadcast (`rb`) | Consensus (`c.round`)   | TOB Specification                         | Why                                                                                                                                                                                                                                                                                                                                                                                       |
| ------------------------- | ----------------------- | ----------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Uniform (`URB`)**       | **Uniform (`UC`)**      | **$\text{TO}(\text{UA}, \text{SUTO})$**   | **Strongest.** `URB` enforces Uniform Agreement on the set of messages (`UA`); `UC` forces *all* processes (even crashing ones) to decide the exact same batch in every round, so `sort(decided)` produces the same prefix everywhere (`SUTO`).                                                                                                                                           |
| **Uniform (`URB`)**       | **Non-Uniform (`NUC`)** | **$\text{TO}(\text{UA}, \text{WNUTO})$**  | `URB` still preserves **`UA`** on the set of messages (every message proposed in any round came from `URB.Deliver`, so if any process delivers it, all correct processes eventually receive and order it). However, **`NUC`** lets a crashing process decide a *different* batch before halting — so uniform order is lost, leaving only correct processes guaranteed to agree (`WNUTO`). |
| **Non-Uniform (`NURB`)**  | **Non-Uniform (`NUC`)** | **$\text{TO}(\text{NUA}, \text{WNUTO})$** | **Weakest.** With both modules non-uniform, crashing processes may receive messages correct processes never see (losing `UA` $\to$ `NUA`) *and* may decide different batches before halting (losing uniform order $\to$ `WNUTO`). Only correct processes agree on the set and the sequence.                                                                                               |

## Ripetizioni giorno 11

The goal of software replication is high availability: keeping a local service (object) running despite node crashes by maintaining multiple copies, called **replicas**, $x_{1}, x_{2}, x_{3}, \dots, x_{n}$ on separate sites.
If a single node fails with probability $p$, its availability its $1 - p$. So, with $n$ replicas whose failures are independent, all $n$ fail simultaneously with probability $p^n$, so the availability is = $1 - p^n$

The system model of this problem is:
- Perfect point to point links
- The failure model is crash stop, a process $p_j$ crashes precisely when its replica $x^i$ fails. 
- We have many operations by the process $p_i$ on an object $x$: 
	- $Invocation [x \quad op(arg) \quad p_i]$ : a client $p_i$ sends a request to call operation $op$ with argument $arg$ and object $x$. Example: $[x \quad write(5) \quad p_1​]$, p1​ asks x to store `5`
	- $\mathrm{Re}sponse[x \quad ok(res) \quad p_{i}]$: object $x$ finishes executing the request and returns result $res$ to client $p_i$. Example: $[x ok(ack) p1​]$, x confirms the write succeeded (often written `ok()` if there is no return value).
	- $Complete$ $pair[x \quad op(arg) / ok(res) \quad p_{i}]$: compact shorthand combining both events into one completed operation. Example : $[x write(5)/ok(ack) p1​]$
![[Ripetizioni-1797954569288.webp]]

- Blocking clients: after issuing an invocation, a client waits until it receives the matching response;
- Transparency: clients interact with the replicated object as if it were a single copy.

Consistency criteria
The consistency criterion defines the rules for what behavios is correct:
- Strong consistency: linearizability, sequential consistency.
- Weak consistency: causal consistency. 

The linearizability is the strongest criterion: given two operations $O_1$, $O_2$ in an execution $E$: 
- **Precedence:** $O_{1} < O_{2}$ the response of $O_1$ occurs stricly before the invocation of $O_2$.
- **Concurrency**: $O_{1} || O_{2}$ the time intervals of $O_1$ and $O_2$ overlap. 
An execution $E$ is linearizable if there exists a global sequential order $S$  containing all operations of $E$ such that: 
- Precedence is preserved;
- Legality:  The sequence 𝑆 must adhere to the object's sequential specification (e.g., the logical behavior of a variable or a FIFO queue).
Two sufficient conditions guarantee linearizability across replicas: 
- **Atomicity:** if a replica of $x$ executes an invocation, every correct replica of $x$ executes that same invocation.
- **Ordering:** if two replicas both execute two invocations, they execute them in the exact **same order.**

![[Ripetizioni-1797956946259.webp]]

![[Ripetizioni-1797956961006.webp]]

![[Ripetizioni-1797956980691.webp]]


Replication tecnhinques

1 Primary backup (passive replication)

In the primary backup, the replication's roles are asymmetric:
- **Primary:** there is a single designated replica that receives invocations from clients, process requests, updates its own state, and coordinates the backups. 
- **Backups:** passive replicas that receive update messages from the primary and replicate its state to ensure fault tolerance in the event of a primary crash

When the **Primary crashes**, a new leader is elected among the Backups. Which case occurs depends on _when_ the crash happens:
![[Ripetizioni-1797957501202.webp]]

- Scenario 1: all surviving backups already have the update. If the response was lost and the client retries the new primary returns the stored result without re-executing
- Scenario 2: no backup saw the operation. The clients times out and retries with the new primary as a fresh request
- Scenario 3: some backups applied 

Active replication

in active replication we do not have a central coordinator or a primary node: all replicas have the same role and execute the same code in parallel. Each replica must be **deterministic**, to function correctly. Given the same input they will always produce the same output. The client sends its request to all replicas simultaneously and will receive responses from each of them. To maintain atomicity and ordering without a primary, requires the rigorous use of total order broadcast. We do not need a complex state-recovery, as the remaining replicas continue to process requests without interruption.

Distributed registers

in multiprocessor systems, with hardware-shared memory, processes communicate by reading from and writing to physical memory registers connected to a common bus. In message-passing distributed system, there is no shared physical memory. 

A register is a shared variable accessed by processes through read and write operations.
- read(): return the current value v of the register without modify the content of the register;
- write(): write the value v in the register and return true (ack) at the end of the operations.
The register stores positive integers and is initialized to 0.
A process cannot invoke a new operation before the previously invoked one  has returned a response. 
$(X,Y)$: Denotes a register to which $X$ processes can write and from which $Y$ processes can read (e.g., $(1,1)$ or $(1,N)$).
>- **(1,1)** denotes a register where only a process can write and only a process can read. It is a priori known which process can write and which can read;
>- **(1,N)** denotes a register where a single process, a priori known, can write, and N processes can read.

Each operations is delimited by two instantaneous, indivisible events: the invocation and the return (response).
- **Failed operation**: an operation invoked by a process $p_i$ that crashes before receiving the return;
- **Temporal precedence <**: given two operations $o_1$ and $o_2$, we say that $o_1$ precedes $o_2$ ($o_1$ < $o_2$ ) if the return time of $o_1$ occurs before the invocation time of $o_2$. 
![[Ripetizioni-1798107318667.webp]]

- **Concurrency (||)**: if the time intervals of two operations overlap, either partially or entirely, and no precedence relationship can be defined, the operations are said to be concurrent. 

Now we look at four different system models

1. Serial system: no failures, no concurrency
	Assumption: a process does not invoke an operation if another process has initiated one that has not yet completed. No crashes.
    Liveness: every operation always terminates.
    Safety: every read operation returns the most recently written value in chronological order.
    ![[Ripetizioni-1798108681748.webp]]
2. System with concurrency
	 Assumption: several processes can access the register, concurrent access, no failures. 
	![[Ripetizioni-1798108724345.webp]]
3. System with failures
	 Assumption: several processes can access the register, serial access, processes can fail by crashing, i.e. after some point in time they stop to run they algorithm forever.
	 ![[Ripetizioni-1798108908248.webp|589]]
4. System with failures and concurrency
	 A process can invokes a write operation and then crash before the corresponding response event is generated. The write operation could have taken place or not. 
	 ![[Ripetizioni-1798108965308.webp]]

>[!Important]
>A read may return both: 
>- The value written by the last write operation which completes 
>- The value given as input to the last write operation, even though this operation will fail

Register specifications

So, remember we have (1, N) register and (1, 1) register. We have two type of (1, N) registers:
1. **Regular register (1, N)**: this type of registers allow for the retrieval of either the last completed value or one of the values written concurrently. Regular register has two rules:
	1. **Termination:** if a correct process invokes an operation, then the operation eventually receives the corresponding confirmation.
	2. **Validiy:**
		1. A read operation that is not concurrent with any write returns the last written value;
		2. A read operation that is concurrent with one or more writes may return the last written value or one of the values written concurrently.  
	![[Ripetizioni-1798109790824.webp|737x226]]
	
2. **Atomic register (1, N)**: this type of registers, impose a rigid, sequential global order, eliminating any ambiguity and ensuring that everyone sees the same timeline. Atomic register has three rules:
	1. **Termination (ORR1)**: if a correct process invokes an operation, then the operation eventually receives the corresponding confirmation;
	2. **Validity (ONRR2)**: a read operation returns the last value written or the value concurrently being written;
	3. **Ordering (ONRR3)**: if a read operation returns a value $v_1$ and a subsequent read operation (in terms of time) returns $v_2$, then the write operation that introduced $v_2$ can not have occurred before the write operation that introduced $v_1$.  
	 ![[Ripetizioni-1798109800801.webp|637]]
![[Ripetizioni-1798109847248.webp|673]]
Read-one Write-all algorithm (ROWA)
This algorithm is the most simple algorithm for implementa regular register in a fail-stop model, using a prefect failure detector. This algorithm respect strong completeness and strong accuracy.
Idea of the algorithm: each process has a local copy of the register (called VAL). When a process wants to read the register value, does not send any messages over the network. It simply reads the value stored in its local copy of the register. When the writer process wants to update the register with a new value:
- Sends the new value to all processes that the detector considers alive;
- The write is not considered complete untile the writer receives a write acknowledgement (**ACK**) from each of the alive processes. 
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
& \\
&\quad \textbf{trigger } \langle onrr, WriteReturn \rangle;
\end{aligned}
$$

![[Ripetizioni-1798111826169.webp|633x347]]![[Ripetizioni-1798111837083.webp|649x293]]![[Ripetizioni-1798111867612.webp|672x301]]
> [!Warning] Problem of the algorithm
> The algorithm does not ensure validity if the failure detector is not perfect. The following scenario could happen: ![[Dependable distributed system 1-1794322193528.webp]]
> $P_1$ invokes write(6) and then falsely suspects $p_2$ . Thus, $p_1$ completes the write operation without waiting for the ack of $p_2$, i.e. without being sure that the value 6 has been written in the local copy of the register at $p_2$. 

Majority voting regular register 

So, in the real life, the systems are asynchronous so the algorithm relies on two assumptions to ensure consistency:
- Structure: 1 writer, N reader;
- **Majority assumption**: it is assumed that the majority of processes ( $> \frac{N}{2}$) will not crash and will remain correct throughout execution. 
The idea of the algorithm: Each process initializes its local copy `(ts, val)` to `(0, ⊥)`, along with `wts` (write timestamp), `acks`, and `rid` (read ID) to `0`, and `readlist` to empty.When the writer wants to **write** a value `v`, it increments `wts`, resets `acks` to `0`, and broadcasts `[WRITE, wts, v]` using `beb`. When a process delivers `[WRITE, ts', v']`, if `ts' > ts` (meaning the incoming value is more recent), it updates its local copy `(ts, val) := (ts', v')`; **in all cases**, it sends `[ACK, ts']` back to the writer `p`. When the writer receives an `ACK` with `ts' = wts` (matching its current write), it increments `acks`; once `acks > N/2` (a majority has confirmed), it resets `acks` and completes the operation with `WriteReturn`. When a process wants to **read**, it increments `rid`, clears `readlist`, and broadcasts `[READ, rid]`. Every process that delivers `[READ, r]` replies directly to the reader with `[VALUE, r, ts, val]`, containing its own local copy and timestamp. The reader collects only replies with `r = rid` into `readlist`; as soon as it receives more than `N/2` replies (a majority), it selects the value with the **highest timestamp** (`highestval(readlist)`), clears `readlist`, and returns it with `ReadReturn`.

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


## Ripetizione giorno 12 

From (1,N) regular to (1,1) atomic registers

To build an atomic register (1,N), the max level of consistency or linearizability, we need two phases: starting from a regular register (1, N) to build an atomic register (1,1), then using a set of atomic register (1,1) to build the complete atomic register (1, N).
The idea: we have a writer $w_1$ and a reader $r_2$, we want to implement an atomic register (1,1) between them. Remembering the regular register has a temporal consistency flaw ( when, with regular register, we have a concurrent read and write the read is allowed to return either the old value or new value), we can do this: Every time $w_1$ wants to write increase its wts and saves, using the regular register algorithm, the value with its timestamp. When $r_2$ wants to read: it has a copy (ts, val) that contain the more recent value read with its own time stamp. When it wants to read uses regular register algorithm that send (ts', v').  If a read returns a value with a older timestamp, the reader discard it, so we respect the atomicity, we obtained the atomic register (1,1). 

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

The first phase is ended, now we have to study how we can go from (1,1) atomic register to (1,N).  Each process starts by setting its local variables to their initial values ( to empty or zero).  Then for every pair of process we initialize a (1,1) atomic register using the 4.3 algorithm ($ooar_{r,w}$), we need $N^2$ pairs because every reader will also have to write back the value it reads to every other process. When the writer wants to write, it increments its local ts and set the flag to true. Then for every process that is reader it writes the pair (ts, v) using the 4.3 algorithm. Every time one register replies with writereturn, ack = ack +1. Once all the $N$ acknowledgements arrive, it resets acks and set the writing flag to false. When a reader wants to read, , it first queries every `(1,1)`-Atomic register where it is the reader (because in atomic register (1,1) only a specific process can read it). As each `ReadReturn | (ts', v')` arrives from `ooar_{self, r}`, the reader stores `(ts', v')` in `readlist[r]`. Once all N values have been collected (`#(readlist) = N`), the reader selects the pair with the highest timestamp, `(maxts, readval) := highest(readlist)`, and clears `readlist`. Before returning the new value to the application, the reader makes sure that every other reader will also see at least `(maxts, readval)` if they read afterwards. So the reader writes `(maxts, readval)` into each process's `(1,1)`-Atomic register ($ooar_{q, self}$ for all $q \in \Pi$) and waits until all $N$ writes finish (`acks = N`). Once `acks = N` (with `writing = FALSE`), it resets `acks := 0` and finally returns `ReadReturn | readval` to the application.

$$
\begin{aligned}
&\textbf{Algorithm 4.4:} \text{ From } (1, 1)\text{-Atomic to } (1, N)\text{-Atomic Registers} \\
&\textbf{Implements:} \\
&\quad (1, N)\text{-AtomicRegister, \textbf{instance } } onar. \\
&\textbf{Uses:} \\
&\quad (1, 1)\text{-AtomicRegister } (\text{multiple instances}). \\
& \\
&\textbf{upon event } \langle onar, Init \rangle \text{ do} \\
&\quad ts := 0; \\
&\quad acks := 0; \\
&\quad writing := \text{FALSE}; \\
&\quad readval := \bot; \\
&\quad readlist := [\bot]^N; \\
&\quad \textbf{forall } q \in \Pi, r \in \Pi \text{ do} \\
&\quad\quad \text{Initialize a new instance } \text{ooar}_{q,r} \text{ of } (1, 1)\text{-AtomicRegister} \\
&\quad\quad \text{with writer } r \text{ and reader } q; \\
& \\
&\textbf{upon event } \langle onar, Write \mid v \rangle \text{ do} \\
&\quad ts := ts + 1; \\
&\quad writing := \text{TRUE}; \\
&\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad \text{trigger } \langle \text{ooar}_{q,\text{self}}, Write \mid (ts, v) \rangle; \\
& \\
&\textbf{upon event } \langle \text{ooar}_{q,\text{self}}, WriteReturn \rangle \text{ do} \\
&\quad acks := acks + 1; \\
&\quad \textbf{if } acks = N \text{ then} \\
&\quad\quad acks := 0; \\
&\quad\quad \textbf{if } writing = \text{TRUE} \text{ then} \\
&\quad\quad\quad \text{trigger } \langle onar, WriteReturn \rangle; \\
&\quad\quad\quad writing := \text{FALSE}; \\
&\quad\quad \textbf{else} \\
&\quad\quad\quad \text{trigger } \langle onar, ReadReturn \mid readval \rangle; \\
& \\
&\textbf{upon event } \langle onar, Read \rangle \text{ do} \\
&\quad \textbf{forall } r \in \Pi \text{ do} \\
&\quad\quad \text{trigger } \langle \text{ooar}_{\text{self},r}, Read \rangle; \\
& \\
&\textbf{upon event } \langle \text{ooar}_{\text{self},r}, ReadReturn \mid (ts', v') \rangle \text{ do} \\
&\quad \text{readlist}[r] := (ts', v'); \\
&\quad \textbf{if } \#(\text{readlist}) = N \text{ then} \\
&\quad\quad (\text{maxts}, readval) := \text{highest}(\text{readlist}); \\
&\quad\quad \text{readlist} := [\bot]^N; \\
&\quad\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad\quad \text{trigger } \langle \text{ooar}_{q,\text{self}}, Write \mid (\text{maxts}, readval) \rangle;
\end{aligned}
$$

![[DDS_Alg4_4_example.png]]


 RIWA: Read-Impose Write-All algorithm for atomic register 
Algorithms 4.3 and 4.4 have a high message/communication overhead ($N^2$ underlying registers and $O(N^2)$ messages), so we study a direct implementation (**RIWA — Read-Impose Write-All**) that reduces message complexity to at most $2N$ messages per operation. This algorithm works in the **Fail-Stop** model and uses Best-Effort Broadcast (`beb`), Perfect Point-to-Point Links (`pl`), and a Perfect Failure Detector ($\mathcal{P}$). Recall that in **ROWA** (Regular), `Write` writes to all correct nodes while `Read` only reads the local copy `val`. Why was ROWA not atomic? Because during a concurrent `Write(1, new)`, node $p_1$ may have already received the new value (so a `Read` on $p_1$​ returns `new`), while node p2p_2p2​ has not received it yet — so a subsequent `Read` on $p_2$ returns `old`, violating atomicity.
**RIWA** solves this with the rule _"The read operation writes"_: when `Read` is invoked, the process saves its local `(ts, val)` in `readval`, sets `reading := TRUE`, and—before returning—broadcasts `[WRITE, ts, val]` to impose it on every correct process. When any node receives `[WRITE, ts', v']`, it updates its local `(ts, val)` only if `ts' > ts`, and always replies with `[ACK]`. Once ACKs arrive from all correct processes (`correct ⊆ writeset`), the reader resets `reading := FALSE` and returns `readval` (while a `Write` broadcasts `[WRITE, ts + 1, v]` and returns `WriteReturn`). Both `Write` and `Read` cost at most $2N$ messages.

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
> **Example (N=3N = 3N=3):** `p1` broadcasts `WRITE(1, new)` to all nodes, but due to network asynchrony it reaches `p2` first while `p3` still holds `(0, old)`. When `p2` calls `Read()`, before returning `new` it **imposes** `(1, new)` via broadcast to all correct nodes — so `p3` updates its local copy to `(1, new)` and replies `ACK`. Once `p2` collects ACKs from all correct processes and returns `new`, any subsequent `Read()` on `p3` already finds `(1, new)` locally, preserving atomicity.

Read-Impose Write-Majority Atomic register fail-silent

In the real world, we have a fail silent model, we can't know for sure whether a node is dead or just slow. Consequently:
- We can't demand response from all nodes;
- We rely on the **majority**. 
So in this algorithm each process initializes its variable to zero, empty. When the writer wants to write a new vale v, it increments both rid and wts and broadcast rid and wts to all nodes, using beb. Whenever a node receive the broadcast it updates its local copy only if ts' > ts, and replies with ack. The writer counts the ACKS, when it has acks > $N/2$ and returns writeReturn. Because a write only updates a majority of nodes, a reader's local copy can might be old, so the read runs in two phases:
1. The reader increments rid, reset acks and readlist, and reading set to true, then broadcast read, rid to all nodes. Each nodes replies, without broadcast, with their own value. The reader collects the matching replies r = rid in readlist, and when the `(readlist) > N/2`, it picks the pair with the highest timestamp, `(maxts, readval) := highest(readlist)`, and clears `readlist`.
2. _Before_ returning `readval`, the reader broadcasts `[WRITE, rid, maxts, readval]` to impose this value on a majority of nodes. Nodes update `(ts, val)` if `ts' > ts` and reply `[ACK, r]`. Once `acks > N/2`, the reader resets `acks := 0`, sets `reading := FALSE`, and returns `ReadReturn | readval` to the application.


$$
\begin{aligned}
&\textbf{Algorithm 4.6:} \text{ Read-Impose Write-Majority Atomic Register (Read)} \\
&\textbf{Implements:} \\
&\quad (1, N)\text{-AtomicRegister, \textbf{instance } } onar. \\
&\textbf{Uses:} \\
&\quad \text{BestEffortBroadcast, \textbf{instance } } beb; \\
&\quad \text{PerfectPointToPointLinks, \textbf{instance } } pl. \\
& \\
&\textbf{upon event } \langle onar, Init \rangle \text{ do} \\
&\quad (ts, val) := (0, \bot); \\
&\quad wts := 0; \\
&\quad acks := 0; \\
&\quad rid := 0; \\
&\quad readlist := [\bot]^N; \\
&\quad readval := \bot; \\
&\quad reading := \text{FALSE}; \\
& \\
&\textbf{upon event } \langle onar, Read \rangle \text{ do} \\
&\quad rid := rid + 1; \\
&\quad acks := 0; \\
&\quad readlist := [\bot]^N; \\
&\quad reading := \text{TRUE}; \\
&\quad \textbf{trigger } \langle beb, Broadcast \mid [\text{READ}, rid] \rangle; \\
& \\
&\textbf{upon event } \langle beb, Deliver \mid p, [\text{READ}, r] \rangle \text{ do} \\
&\quad \textbf{trigger } \langle pl, Send \mid p, [\text{VALUE}, r, ts, val] \rangle; \\
& \\
&\textbf{upon event } \langle pl, Deliver \mid q, [\text{VALUE}, r, ts', v'] \rangle \text{ such that } r = rid \text{ do} \\
&\quad \text{readlist}[q] := (ts', v'); \\
&\quad \textbf{if } \#(\text{readlist}) > N/2 \text{ then} \\
&\quad\quad (\text{maxts}, readval) := \text{highest}(\text{readlist}); \\
&\quad\quad \text{readlist} := [\bot]^N; \\
&\quad\quad \textbf{trigger } \langle beb, Broadcast \mid [\text{WRITE}, rid, \text{maxts}, readval] \rangle;
&\textbf{upon event } \langle onar, Write \mid v \rangle \text{ do} \\ &\quad rid := rid + 1; \\ &\quad wts := wts + 1; \\ &\quad acks := 0; \\ &\quad \textbf{trigger } \langle beb, Broadcast \mid [\text{WRITE}, rid, wts, v] \rangle; \\ & \\ &\textbf{upon event } \langle beb, Deliver \mid p, [\text{WRITE}, r, ts', v'] \rangle \text{ do} \\ &\quad \textbf{if } ts' > ts \text{ then} \\ &\quad\quad (ts, val) := (ts', v'); \\ &\quad \textbf{trigger } \langle pl, Send \mid p, [\text{ACK}, r] \rangle; \\ & \\ &\textbf{upon event } \langle pl, Deliver \mid q, [\text{ACK}, r] \rangle \text{ such that } r = rid \text{ do} \\ &\quad acks := acks + 1; \\ &\quad \textbf{if } acks > N/2 \text{ then} \\ &\quad\quad acks := 0; \\ &\quad\quad \textbf{if } reading = \text{TRUE} \text{ then} \\ &\quad\quad\quad reading := \text{FALSE}; \\ &\quad\quad\quad \textbf{trigger } \langle onar, ReadReturn \mid readval \rangle; \\ &\quad\quad \textbf{else} \\ &\quad\quad\quad \textbf{trigger } \langle onar, WriteReturn \rangle; \end{aligned}$$

![[DDS_Alg4_6_RIWM_example.png]]

### Summary Table — Distributed Register Algorithms (Correctness & Performance)

| Algorithm | Register & Model | Correctness (Termination, Validity, Ordering) | Performance (Write / Read) |
| :--- | :--- | :--- | :--- |
| **ROWA** *(Read-One Write-All)* | `(1,N)`-Regular · Fail-Stop (`beb`, `pl`, $\mathcal{P}$) | **Termination:** guaranteed by `beb`, `pl`, and $\mathcal{P}$ (crashed nodes removed from `correct`). **Validity:** every completed `Write` updates all correct nodes, so non-concurrent `Read` sees the latest value. **Ordering:** *Not atomic* (concurrent `Write` can cause reads on different nodes to go backwards). | **Write:** max $2N$ messages ($N$ `WRITE` + $N$ `ACK`). **Read:** $0$ messages (local read only). |
| **Majority Voting** | `(1,N)`-Regular · Fail-Silent (`beb`, `pl`, $> N/2$ correct) | **Termination:** guaranteed by `beb`, `pl`, and a majority of correct processes ($> N/2$). **Validity:** **quorum intersection** guarantees any `Read` majority intersects the last completed `Write` majority; `highestval` returns a valid value. **Ordering:** *Not atomic* (two reads during a partial concurrent `Write` can still invert). | **Write:** max $2N$ messages ($N$ `WRITE` + $N$ `ACK`). **Read:** max $2N$ messages ($N$ `READ` + $N$ `VALUE`). |
| **Algorithm 4.3** *(Regular $\to$ `(1,1)`-Atomic)* | `(1,1)`-Atomic · uses `(1,N)`-Regular (`onrr`) | **Termination & Validity:** inherited directly from the underlying `onrr`. **Ordering (Atomicity):** writer attaches monotonic `wts`; the single reader tracks local `ts` and discards any `ts' <= ts`, preventing time from going backwards for that reader. | **Write:** 1 `onrr.Write`. **Read:** 1 `onrr.Read`. **0 extra network messages** (filtering is purely local). |
| **Algorithm 4.4** *(`(1,1)` $\to$ `(1,N)`-Atomic)* | `(1,N)`-Atomic · uses $N^2$ `(1,1)`-Atomic (`ooar_{q,r}`) | **Termination & Validity:** inherited from the underlying `(1,1)`-Atomic registers. **Ordering (Atomicity):** before returning `(maxts, readval)`, every reader writes it back to `ooar_{q,self}` for all $q \in \Pi$; any subsequent reader $r_2$ reads `ooar_{r_2,r_1}` and is guaranteed a timestamp $\ge \text{maxts}$. | **Write:** $N$ writes on `(1,1)`-Atomic registers. **Read:** $N$ reads + $N$ writes (write-back). High overhead ($N^2$ registers, $O(N^2)$ messages overall). |
| **Algorithm 4.5 — RIWA** *(Read-Impose Write-All)* | `(1,N)`-Atomic · Fail-Stop (`beb`, `pl`, $\mathcal{P}$) | **Termination & Validity:** same as ROWA (`beb`, `pl`, $\mathcal{P}$). **Ordering (Atomicity):** before returning `readval`, the reader imposes `(ts, val)` on **all correct processes** (`correct ⊆ writeset`), so every subsequent `Read` on any node sees a timestamp $\ge ts$. | **Write:** max $2N$ messages ($N$ `WRITE` + $N$ `ACK`). **Read:** max $2N$ messages ($N$ `WRITE` impose + $N$ `ACK`). |
| **Algorithm 4.6 — Read-Impose Write-Majority** | `(1,N)`-Atomic · Fail-Silent (`beb`, `pl`, $> N/2$ correct) | **Termination & Validity:** same as Majority Voting (`beb`, `pl`, $> N/2$ correct). **Ordering (Atomicity):** every `Read`/`Write` imposes its value on a majority $M_1$ before returning, and every subsequent `Read` polls a majority $M_2$; by **quorum intersection** ($M_1 \cap M_2 \neq \emptyset$), time never goes backwards. | **Write:** max $2N$ messages (1 majority round). **Read:** max **$4N$ messages** (2 majority rounds: $2N$ polling + $2N$ read-impose). |


Byzantine processes 

In byzantine model faulty processes, called byzantine, can behave in a completely hostile. unpredictable, or malicious manner.  A byzantine process can:
- Arbitrarily deviate from the algorithm's instructions:
	- Create forged (false) messages;
	- Lose or discard messages;
	- Deliberately delay deliveries;
	- Alter the content of messages in transit.
- Actively act to sabotage the system, preventing the achievement of the algorithm's objectives. 
>[!Warning]
>A Byzantine process may act arbitrarily, and no mechanism can guarantee anything related to its actions.

The first fundamental tool for defending against byzantine behavior is the use of cryptography to implement authenticated perfect links, but cryptography alone is not enough.

Authenticated perfect link
The message sent by $apl$ can not be spoofed or altered in transit between two legitimate nodes. They add a property to the perfect link, so in total are three properties:
1. **AL1, reliable delivery**: if a correct process sends message $m$ to a correct process $q$, then $q$ delivers $m$;
2. **AL2, no duplication**: no message is delivered by a correct process more than once;
3. **AL3, authenticity**: if a correct process $q$ delivers message $m$ with sender $p$ (and $p$ is correct) then $m$ was previously sent to $q$ by $p$.

Byzantine consistent broadcast BCB

The goal of the BCB is to ensures that all correct nodes agree on the same message, in the presence of byzantine failures, but without the strong guarantee of universal termination if the sender fails. This algorithm has four properties:
1. **BCB1, validity**: if a correct process $p$, acting as the sender, broadcasts a message $m$, then every correct process eventually delivers m.
2. **BCB2, no duplication**: each correct process delivers at most one message;
3. **BCB3, integrity**: if a correct process delivers a message $m$ with sender $p$, that is correct, then $m$ was previously broadcast by $p$.
4. **BCB4, consistency**: if a correct process delivers a message $m$ and another correct process delivers a message $m'$, then $m = m'$. (because the goal is that every process send the same message)

$$
\begin{aligned}
&\textbf{Algorithm 3.16:} \text{ Authenticated Echo Broadcast} \\
&\textbf{Implements:} \\
&\quad \text{ByzantineConsistentBroadcast, \textbf{instance } } bcb, \text{ with sender } s. \\
&\textbf{Uses:} \\
&\quad \text{AuthPerfectPointToPointLinks, \textbf{instance } } al. \\
& \\
&\textbf{upon event } \langle bcb, \text{Init} \rangle \text{ do} \\
&\quad sentecho := \text{FALSE}; \\
&\quad delivered := \text{FALSE}; \\
&\quad echos := [\bot]^N; \\
& \\
&\textbf{upon event } \langle bcb, \text{Broadcast} \mid m \rangle \text{ do} && \text{// only process } s \\
&\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad \text{trigger } \langle al, \text{Send} \mid q, [{Send}, m] \rangle; \\
& \\
&\textbf{upon event } \langle al, \text{Deliver} \mid p, [{Send}, m] \rangle \text{ such that } p = s \text{ and } sentecho = \text{FALSE} \text{ do} \\
&\quad sentecho := \text{TRUE}; \\
&\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad \text{trigger } \langle al, \text{Send} \mid q, [{Echo}, m] \rangle; \\
& \\
&\textbf{upon event } \langle al, \text{Deliver} \mid p, [{Echo}, m] \rangle \text{ do} \\
&\quad \textbf{if } echos[p] = \bot \text{ then} \\
&\quad\quad echos[p] := m; \\
& \\
&\textbf{upon exists } m \neq \bot \text{ such that } \#(\{p \in \Pi \mid echos[p] = m\}) > \frac{N + f}{2} \\
&\quad \text{and } delivered = \text{FALSE} \text{ do} \\
&\quad delivered := \text{TRUE}; \\
&\quad \text{trigger } \langle bcb, \text{Deliver} \mid s, m \rangle;
\end{aligned}
$$
![[Ripetizioni-1798398316969.webp]]
1. Each correct process sends at most one ECHO message (in response to the first message received from $s$).
2. Two distinct correct processes ($p_1$ and $p_3$) might send ECHO messages for different messages ($m_1$ and $m_2$)—specifically when the sender $s$ is Byzantine and provides different information to different nodes.
3. However, thanks to the threshold of $>(N + f)/2$, at most one of those messages ($m_1$ or $m_2$—never both!) will be able to collect enough ECHO messages to reach the DELIVER stage!.
![[DDS_Alg3_16_BCB_example.png]]

Initially, every process sets `sentecho := FALSE`, `delivered := FALSE`, and initializes `echos := [⊥]^N`. When the designated sender `s` wants to broadcast a message `m`, it sends `[SEND, m]` to all processes using Authenticated Perfect Point-to-Point Links (`al`). When a process delivers `[SEND, m]` from `p` over `al`, it checks that `p = s` (so only the real sender can initiate the broadcast) and `sentecho = FALSE` (so each correct process echoes at most one message, preventing equivocation). If both hold, it sets `sentecho := TRUE` and sends `[ECHO, m]` to every process via `al`. A second `al, Deliver` handler collects the `[ECHO, m]` messages coming from all other processes: for each sender `p`, it records `echos[p] := m` only if `echos[p] = ⊥` (accepting at most one echo per process). Finally, as soon as there exists a message `m ≠ ⊥` with more than $\frac{N + f}{2}$​ matching entries in `echos` (with $N > 3f$ and `delivered = FALSE`, the process sets `delivered := TRUE` and delivers `m` to the application (`<bcb, Deliver | s, m>`).

>[!Warning]
>In the previous (crash/fail-silent) models, a quorum $> N/2$ is enough to guarantee quorum intersection (at least 1 common node), because there are no liars. In the Byzantine model, however, up to $f$ processes can lie, so any two quorums must intersect in at least **f + 1** (guaranteeing at least 1 **correct** process in common) — which requires each quorum to be **> (N + f)/2** (with $N > 3f$ total processes so that the $N - f$ correct ones can always form a quorum).

Byzantine reliable broadcast (BRB)

Reliable broadcast adds a property over consisten broadcast: the totality. So we have the four property of bcb plus:
- **Totality**: if a message is delivered by any correct process, then every correct process eventually delivers a message. 

$$
\begin{aligned}
&\textbf{Algorithm 3.18:} \text{ Authenticated Double-Echo Broadcast} \\
&\textbf{Implements:} \\
&\quad \text{ByzantineReliableBroadcast, instance } brb \text{ with sender } s. \\
&\textbf{Uses:} \\
&\quad \text{AuthPerfectPointToPointLinks, instance } al. \\
& \\
&\textbf{upon event } \langle brb, Init \rangle \text{ do} \\
&\quad sentecho := \text{FALSE}; \\
&\quad sentready := \text{FALSE}; \\
&\quad delivered := \text{FALSE}; \\
&\quad echos := [\bot]^N; \\
&\quad readys := [\bot]^N; \\
& \\
&\textbf{upon event } \langle brb, Broadcast \mid m \rangle \text{ do} \\
&\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [\text{SEND}, m] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [\text{SEND}, m] \rangle \text{ such that } p = s \text{ and } sentecho = \text{FALSE} \text{ do} \\
&\quad sentecho := \text{TRUE}; \\
&\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [\text{ECHO}, m] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [\text{ECHO}, m] \rangle \text{ do} \\
&\quad \textbf{if } echos[p] = \bot \text{ then} \\
&\quad\quad echos[p] := m; \\
& \\
&\textbf{upon exists } m \neq \bot \text{ such that } \#(\{p \in \Pi \mid echos[p] = m\}) > \frac{N + f}{2} \text{ and } sentready = \text{FALSE} \text{ do} \\
&\quad sentready := \text{TRUE}; \\
&\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [\text{READY}, m] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [\text{READY}, m] \rangle \text{ do} \\
&\quad \textbf{if } readys[p] = \bot \text{ then} \\
&\quad\quad readys[p] := m; \\
& \\
&\textbf{upon exists } m \neq \bot \text{ such that } \#(\{p \in \Pi \mid readys[p] = m\}) > f \text{ and } sentready = \text{FALSE} \text{ do} \\
&\quad sentready := \text{TRUE}; \\
&\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [\text{READY}, m] \rangle; \\
& \\
&\textbf{upon exists } m \neq \bot \text{ such that } \#(\{p \in \Pi \mid readys[p] = m\}) > 2f \text{ and } delivered = \text{FALSE} \text{ do} \\
&\quad delivered := \text{TRUE}; \\
&\quad \text{trigger } \langle brb, Deliver \mid s, m \rangle;
\end{aligned}
$$

![[DDS_Alg3_18_BRB_example.png]]

## Ripetizione giorno 13

Registers in presence of byzantine processes

We extend the study of byzantine fault-tolerant registers. We have one writer and $n$ readers with $N$ servers (replicas). 
>[!important] 
>$N \neq n$

Up to $f$ servers can be byzantine, clients (readers and writer) can crash but can not be byzantine. They use $apl$ links. 
We introduce another type of register: safe register. Safe register has two properties:
- **BONSR1, termination**: if a valid process invokes an operation, it eventually completes;
- **BONSR2, validity**: a read that is not concurrent with a write returns the last value written. 

In Byzantine broadcast, a quorum of $\frac{N+f}{2}$ was sufficient (with $N > 3f$). However, for **safe registers** the semantics are stronger: we require that a write be visible to everyone once it finishes. So, to achieve this guarantee, the quorum change, now we need: $\text{Quorum} = \frac{N + 2f}{2} \quad (\text{ i.e. } 3f + 1), \quad \text{with} \quad N > 4f$

![[Ripetizioni-1798453631997.webp]]$$
\begin{aligned}
&\textbf{Algorithm 4.14:} \text{ Byzantine Masking Quorum} \\
&\textbf{Implements:} \\
&\quad (1, N)\text{-ByzantineSafeRegister, \textbf{instance } } bonsr, \text{ with writer } w. \\
&\textbf{Uses:} \\
&\quad \text{AuthPerfectPointToPointLinks, \textbf{instance } } al. \\
& \\
&\textbf{upon event } \langle bonsr, Init \rangle \text{ do} \\
&\quad (ts, val) := (0, \bot); \\
&\quad wts := 0; \\
&\quad acklist := [\bot]^N; \\
&\quad rid := 0; \\
&\quad readlist := [\bot]^N; \\
& \\
&\textbf{upon event } \langle bonsr, Write \mid v \rangle \text{ do} \\
&\quad wts := wts + 1; \\
&\quad acklist := [\bot]^N; \\
&\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [{Write}, wts, v] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [{Write}, ts', v'] \rangle \text{ such that } p = w \text{ do} \\
&\quad \textbf{if } ts' > ts \text{ then} \\
&\quad\quad (ts, val) := (ts', v'); \\
&\quad \textbf{trigger } \langle al, Send \mid p, [{Ack}, ts'] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid q, [{Ack}, ts'] \rangle \text{ such that } ts' = wts \text{ do} \\
&\quad acklist[q] := \text{ACK}; \\
&\quad \textbf{if } \#(acklist) > \frac{N + 2f}{2} \text{ then} \\
&\quad\quad acklist := [\bot]^N; \\
&\quad\quad \text{trigger } \langle bonsr, WriteReturn \rangle; \\
& \\
&\textbf{upon event } \langle bonsr, Read \rangle \text{ do} \\
&\quad rid := rid + 1; \\
&\quad readlist := [\bot]^N; \\
&\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [{Read}, rid] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [{Read}, r] \rangle \text{ do} \\
&\quad \textbf{trigger } \langle al, Send \mid p, [{Value}, r, ts, val] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid q, [\text{Value}, r, ts', v'] \rangle \text{ such that } r = rid \text{ do} \\
&\quad readlist[q] := (ts', v'); \\
&\quad \textbf{if } \#(readlist) > \frac{N + 2f}{2} \text{ do} \\
&\quad\quad v := \text{byzhighestval}(readlist); \\
&\quad\quad readlist := [\bot]^N; \\
&\quad\quad \text{trigger } \langle bonsr, ReadReturn \mid v \rangle;
\end{aligned}
$$
 Initially, every process sets its local variables to `0` or empty (`(ts, val) := (0, ⊥)`, `wts := 0`, `rid := 0`, `acklist := [⊥]^N`, `readlist := [⊥]^N`). **Write Operation (`Write(v)`):** When the writer wants to write a value `v`, it increments `wts := wts + 1`, clears `acklist`, and sends `[WRITE, wts, v]` to every server via `al`. When a server delivers `[WRITE, ts', v']` from `p`, it checks that `p = w` (the real writer); if `ts' > ts`, it updates its local `(ts, val) := (ts', v')`, and in any case replies `[ACK, ts']` via `al`. When the writer delivers `[ACK, ts']` from server `q` matching `ts' = wts`, it sets `acklist[q] := ACK`. Once `#(acklist) > (N + 2f)/2`, the writer clears `acklist` and returns `WriteReturn`. **Read Operation (`Read()`):** When a reader wants to read, it increments `rid := rid + 1`, clears `readlist`, and sends `[READ, rid]` to every server via `al`. Each server delivers `[READ, r]` from reader `p` and replies with `[VALUE, r, ts, val]`. When the reader delivers `[VALUE, r, ts', v']` from server `q` matching `r = rid`, it stores `(ts', v')` in `readlist[q]`. Once `#(readlist) > (N + 2f)/2`, it selects `v := byzhighestval(readlist)`—picking the value with the highest timestamp among those appearing **more than fff times** (so at least one honest server confirms it)—clears `readlist`, and returns `ReadReturn | v`.
![[Ripetizioni-1798454274577.webp]]

Regular register with cryptographic assumption

Without the cryptography a byzantine process has complete destructive power: it can invent data out of thin air, alter messages in transit. To prevent a reader from falling for a trick and accepting a false value we use the masking quorum (the previous algorithm) but, now, we add the asymmetric cyptograpy. The writer possesses a secret private key, when writing the value uses this key to create a digital signature:
$$\sigma = \text{sign}(\text{writer}, \dots, \text{WRITE}, \text{timestamp}, \text{value})$$
The server stores the value with the respective $\sigma$ signature $(ts, val, σ)$. When the reader receives response messages from server, it verifies the digital signature using the writer's public key. If the signature is invalid (a byzantine node attempted to modify the it), the reader discard the message **immediately**. So, thanks to the cryptography, the byzantine process cannot generate valid signature for an invented value and the only thing a byzantine node can do is a replay attack (replay an old legitimate message but it has a past time stamp, so its old dated and easy to manage). 

$$
\begin{aligned}
&\textbf{Algorithm 4.15:} \text{ Authenticated-Data Byzantine Quorum} \\
&\textbf{Implements:} \\
&\quad (1, N)\text{-ByzantineRegularRegister, \textbf{instance } } bonrr, \text{ with writer } w. \\
&\textbf{Uses:} \\
&\quad \text{AuthPerfectPointToPointLinks, \textbf{instance } } al. \\
& \\
&\textbf{upon event } \langle bonrr, Init \rangle \text{ do} \\
&\quad (ts, val, \sigma) := (0, \bot, \bot); \\
&\quad wts := 0; \\
&\quad acklist := [\bot]^N; \\
&\quad rid := 0; \\
&\quad readlist := [\bot]^N; \\
& \\
&\textbf{upon event } \langle bonrr, Write \mid v \rangle \text{ do} \\
&\quad wts := wts + 1; \\
&\quad acklist := [\bot]^N; \\
&\quad \sigma := \text{sign}(self, bonrr \parallel self \parallel {Write} \parallel wts \parallel v); \\
&\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [{Write}, wts, v, \sigma] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [{Write}, ts', v', \sigma'] \rangle \text{ such that } p = w \text{ do} \\
&\quad \textbf{if } ts' > ts \text{ then} \\
&\quad\quad (ts, val, \sigma) := (ts', v', \sigma'); \\
&\quad \textbf{trigger } \langle al, Send \mid p, [{Ack}, ts'] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid q, [{Ack}, ts'] \rangle \text{ such that } ts' = wts \text{ do} \\
&\quad acklist[q] := \text{ACK}; \\
&\quad \textbf{if } \#(acklist) > \frac{N + f}{2} \text{ then} \\
&\quad\quad acklist := [\bot]^N; \\
&\quad\quad \text{trigger } \langle bonrr, WriteReturn \rangle; \\
& \\
&\textbf{upon event } \langle bonrr, Read \rangle \text{ do} \\
&\quad rid := rid + 1; \\
&\quad readlist := [\bot]^N; \\
&\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [{Read}, rid] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [{Read}, r] \rangle \text{ do} \\
&\quad \textbf{trigger } \langle al, Send \mid p, [{Value}, r, ts, val, \sigma] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid q, [{Value}, r, ts', v', \sigma'] \rangle \text{ such that } r = rid \text{ do} \\
&\quad \textbf{if } \text{verifysig}(q, bonrr \parallel w \parallel {Write} \parallel ts' \parallel v' \parallel \sigma') \text{ then} \\
&\quad\quad readlist[q] := (ts', v'); \\
&\quad \textbf{if } \#(readlist) > \frac{N + f}{2} \text{ then} \\
&\quad\quad v := \text{highestval}(readlist); \\
&\quad\quad readlist := [\bot]^N; \\
&\quad\quad \text{trigger } \langle bonrr, ReadReturn \mid v \rangle;
\end{aligned}
$$

So, respect to the previous algorithm, we add some modifies to control the digital signature: every server saves the triple $(ts, val, \sigma)$, the writer generates the digital signature with its own private key and then send `[WRITE, wts, v, σ]` to all the server, the quorum is smaller, the read verifies the digital signature of the value, when the reader receives `[VALUE, r, ts', v', σ']` it does **`if verifysig(...) then readlist[q] := (ts', v')`**, at the hand the choice is highestval(readlist) and the algorithm does not use the byzhighestval function. 

**sequential event**
![[Ripetizioni-1798458219569.webp]]

**concurrent event**
![[Ripetizioni-1798458249001.webp]]

>[!warning]
>👺 A Byzantine process is prevented from returning an arbitrary timestamp and value in the VALUE message, although it may include a signed value with an outdated timestamp.

Regular register write implementation without cryptographic assumptions

![[Ripetizioni-1798470183167.webp]]

One phase is not enough without cryptography: if a reader queries the servers and receives `(0, ⊥)` from slow processes and `(1, x)` from only one node, it cannot decide, `(0, ⊥)` might be stale, while `(1, x)` is newer but could be forged by a single Byzantine server. Therefore, a **two-phase Double-Write** is needed:
- **Phase 1, pre-write:** the writer sends a pre-warning and waits for $N - f$ confirmations to ensure a majority of processes are alerted to the intention to write.
- **Phase 2, write:** after the phase 1, it sends the actual write and waits for $N - f$ ACKs before returning WriteReturn. 
Each server stores two pairs (pre-write, write), in this ways the reader can perform logical "triangulation": if they notice discrepancies, they can unmask which process is lying. So its like we do two round of the write event.
![[Ripetizioni-1798471135248.webp]]

$$
\begin{aligned}
&\textbf{Algorithm 4.16:} \text{ Double-Write Byzantine Quorum (part 1, write)} \\
&\textbf{Implements:} \\
&\quad (1, N)\text{-ByzantineRegularRegister, \textbf{instance } } bonrr, \text{ with writer } w. \\
&\textbf{Uses:} \\
&\quad \text{AuthPerfectPointToPointLinks, \textbf{instance } } al. \\
& \\
&\textbf{upon event } \langle bonrr, Init \rangle \text{ do} \\
&\quad (pts, pval) := (0, \bot); \\
&\quad (ts, val) := (0, \bot); \\
&\quad (wts, wval) := (0, \bot); \\
&\quad preacklist := [\bot]^N; \\
&\quad acklist := [\bot]^N; \\
&\quad rid := 0; \\
&\quad readlist := [\bot]^N; \\
& \\
&\textbf{upon event } \langle bonrr, Write \mid v \rangle \text{ do} \\
&\quad (wts, wval) := (wts + 1, v); \\
&\quad preacklist := [\bot]^N; \\
&\quad acklist := [\bot]^N; \\
&\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad \text{trigger } \langle al, Send \mid q, [{PreWrite}, wts, wval] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [{PreWrite}, pts', pval'] \rangle \text{ such that } p = w \land pts' = pts + 1 \text{ do} \\
&\quad (pts, pval) := (pts', pval'); \\
&\quad \text{trigger } \langle al, Send \mid p, [{PreAck}, pts] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid q, [{PreAck}, pts'] \rangle \text{ such that } pts' = wts \text{ do} \\
&\quad preacklist[q] := \text{PREACK}; \\
&\quad \text{if } \#(preacklist) > N - f \text{ then} \\
&\quad\quad preacklist := [\bot]^N; \\
&\quad\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad\quad \text{trigger } \langle al, Send \mid q, [{Write}, wts, wval] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid p, [{Write}, ts', val'] \rangle \text{ such that } p = w \land ts' = pts \land ts' > ts \text{ do} \\
&\quad (ts, val) := (ts', val'); \\
&\quad \text{trigger } \langle al, Send \mid p, [{Ack}, ts] \rangle; \\
& \\
&\textbf{upon event } \langle al, Deliver \mid q, [{Ack}, ts'] \rangle \text{ such that } ts' = wts \text{ do} \\
&\quad acklist[q] := \text{ACK}; \\
&\quad \text{if } \#(acklist) > N - f \text{ then} \\
&\quad\quad acklist := [\bot]^N; \\
&\quad\quad \text{trigger } \langle bonrr, WriteReturn \rangle;
\end{aligned}
$$
$$
\begin{aligned}
&\textbf{Algorithm 4.17:} \text{ Double-Write Byzantine Quorum (part 2, read)} \\
&\textbf{upon event } \langle \text{bonrr}, \text{Read} \rangle \text{ do} \\
&\quad rid := rid + 1; \\
&\quad readlist := [\bot]^N; \\
&\quad \textbf{forall } q \in \Pi \text{ do} \\
&\quad\quad \text{trigger } \langle al, \text{Send} \mid q, [\text{READ}, rid] \rangle; \\
& \\
&\textbf{upon event } \langle al, \text{Deliver} \mid p, [\text{READ}, r] \rangle \text{ do} \\
&\quad \text{trigger } \langle al, \text{Send} \mid p, [\text{VALUE}, r, pts, pval, ts, val] \rangle; \\
& \\
&\textbf{upon event } \langle al, \text{Deliver} \mid q, [\text{VALUE}, r, pts', pval', ts', val'] \rangle \text{ such that } r = rid \text{ do} \\
&\quad \textbf{if } pts' = ts' + 1 \lor (pts', pval') = (ts', val') \text{ then} \\
&\quad\quad readlist[q] := (pts', pval', ts', val'); \\
&\quad \textbf{if } \exists (ts, v) \text{ in an entry of } readlist \text{ such that } authentic(ts, v, readlist) = \text{TRUE} \\
&\quad\quad \textbf{and } \exists Q \subseteq readlist \text{ such that } \#(Q) > \frac{N + f}{2} \land selectedmax(ts, v, Q) = \text{TRUE} \text{ then} \\
&\quad\quad readlist := [\bot]^N; \\
&\quad\quad \text{trigger } \langle \text{bonrr}, \text{ReadReturn} \mid v \rangle; \\
&\quad \textbf{else} \\
&\quad\quad \text{trigger } \langle al, \text{Send} \mid q, [\text{READ}, r] \rangle;
\end{aligned}
$$
In this case the termination property is weak, we have the finite-write termination that say: if a read operation is concurrent with infinitely continuous writes, it may never terminate. 


Consensus in presence of byzantine processes

The goal is that every process decides the same value v. In presence of byzantine processes we have some properties:
- **Termination**: every correct process decides on a value;
- **Integrity**: no correct process decides twice;
- **Agreement**: two correct processes cannot decide on different values;
- **Validity**:
	- **Weak**: If _all_ processes are correct and propose the same value $v$, then no correct process can decide on a value other than $v$; furthermore, if all are correct and one process decides on $v$, then $v$ was proposed by someone.
	- **Strong**: If all valid processes propose the same value $v$, no valid process can decide otherwise; otherwise, a valid process can only decide on a value proposed by a valid process or a special default value.

The Byzantine generals problem
The classic problem models abstract consensus through a military analogy: a commander want to transmit his order (attack or retreat) to $N - 1$ lieutenants, knowing that up to $f$ of them (maybe also the commander) can be traitor ($byzantine$). There are only two properties:
1. **IC1, agreement**: All loyal lieutenants must obey the same order;
2. **IC2, validity**: if the commander is loyal, every loyal lieutenant must follow the order sent by the commander exactly. 
>[!Warning] Impossibility Result 
>If generals can only exchange plain text messages, there is no solution that can tolerate traitors unless more than two-thirds of the generals are loyal (i.e., $N \ge 3f + 1$, where $f$ is the maximum number of traitors).

![[DDS_Byzantine_Generals_3_1.png]]`

Byzantine reliable consensus
Up to $f$ process can be byzantine and the number of processes now is $N \geq 3f + 1$, so we can solve this. We assume that:
- Every message that is sent is delivered correctly;
- Message source is known to the receiver;
- Message omissions can be detected;
- The default decision for lieutenants is *retreat*.
We use the recursive algorithm **Oral Message OM(f)**. 

Oral message algorithm

- **Base Case OM(0):
1. The commander sends his value to each lieutenant.
2. Each lieutenant uses the received value or a default value (`RETREAT` i.e., ⏊) if nothing is received. 
![[Ripetizioni-1798473515991.webp|547]]
- **Recursive Case OM(f) with $f > 0$:**
1. The commander sends his value to all lieutenants.
2. Each lieutenant $i$ receives a value $v_i$ (or `RETREAT`), and in turn acts as commander by executing the algorithm **OM(f-1)** to forward that value to the other $N-2$ lieutenants.
3. For each i and j (j≠i), let vj be the value Lieutenant i received from Lieutenant j in step (2), or else RETREAT if he received no value: Lieutenant i uses the value **majority** $v_l, ..., v_{N-1})$.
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
![[Ripetizioni-1798473561557.webp]]![[Ripetizioni-1798473565476.webp]]![[Ripetizioni-1798473571012.webp]]
>[!Observations]
>This algorithm is strongly inefficent because the recursion creates a large number of messages. The complexity lies in the fact that a Byzantine process can easily change the content of messages.
>
