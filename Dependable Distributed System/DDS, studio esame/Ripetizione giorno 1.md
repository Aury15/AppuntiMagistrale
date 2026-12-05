A distributed system is a piece of software that ensure that a collection of computers appears to the user like a only one single coherent system. 
A distributed system is characterized by:
- A single coherent system, where coherent means that it behaves to the user's expectations;
- A collection of autonomous computers. 
Then we have the dependability: the ability of a system to ensure the delivery of a service that can be justifiably trusted, so its the ability to avoid failure on the delivery. 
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
- External event: send/ receive messages