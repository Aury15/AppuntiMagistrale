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