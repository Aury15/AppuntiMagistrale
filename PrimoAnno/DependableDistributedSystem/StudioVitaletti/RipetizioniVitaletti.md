A system is an entity that interacts with other entities. The dependability is the ability of the system to deliver a service that can justifiably trusted, so its the ability to avoid failures that are more frequent or more severe than accettable. The dependability has five primary attributes + 1 secondary:
1. Availability: readiness of correct service
2. Reliability: continuity of correct service over time
3. Safety: absence of catastrophic consequences
4. Integrity: absence of unauthorized alterations
5. Maintainability: the ability to modify and repair;
6. Robustness: keeping the system available even if the environment changes.

When we have a transition from correct service to incorrect service, we have a threat chain that describes the behave of the..... The threat chain is: fault causes error that generates failures. 

We have four method to attain dependability:
1. Fault prevention;
2. Fault tolerance;
3. Fault removal;
4. Fault forecasting: estimate the present number, future incidence and likely the consequences of fault- 

Fault prevention and fault tolerance aim to deliver a trustworthy service, while the other two aim to justify that the system meets its functional, dependability and security requirements. 

Building a dependable distributed system introduces seven challenges:
1. Heterogeneity: diverse hardware, OS and languages that are handled via middleware and virtual machines. The protocol is the only thing that cannot be heterogeneous. 
2. Openness ($\neq$ transparency): is a system's capability to be extended and re-implemented, enabled by:
	1. well-defined interfaces;
	2. complete specifications, describing behavior without dictating implementation details. 
	The openness also has six property:
		1. Interoperability;
		2. Portability; 
		3. Flexibility;
		4. Add-on features;
		5. Evolvability;
		6. Self-*
3. Scalability: a system is scalable if it maintains adequate performance even as the number of users or resources grows by order of magnitude. Centralization is fundamentally against scalability, the primary solution is replication (that introudces data consistency, service coordination)
....
Blockchain

A blockchain is a distributed ledger capable of recording transactions in an immutable, verifiable and permanent way.  
A blockchain system ys characterized by two important question:
1. Who decides what transactions are recordered and in which order (consensus)?
	1. Permissioned: only an authorized set of nodes participates in consensus.
	2. Permissionless: any node can join and partecipate in consensus
2. Who can read the transactions written on chain or submit new proposals?
	1. Private: the read/write access is restriced to authorized participant;
	2. Public: anyone can read the ledger and submit trnsactions.
The fundamental challenge in blockchains is moving  from trust to consensus. Without a central authority, nodes must agree on a single global order of transactions on their own. Because of network delays and lost messages, different nodes see different transactions in different orders, so consensus is needed to make everyone converge to the same ledger. 
To build a blockchain, six core technologies work together: 
3. asymmetric encryption
4. Hash functions
5. Merkle trees
6. Key-value databases
7. P2P communication protocols
8. Consenus

Hash functions & cryptographic hashes

A hash function maps an arbitrary-length input $x$ to a fixed-size $k$-bit output $y = H(x) \in Y$, where $|Y| = 2^k$ . A good hash function satisfies two baseline properties:
- **P1, fast to compute**: compute $H(x)$ is computationally cheap;
- **P2, low probability of collision:** $H(x) = H(x') \text{ for } x \neq x'$  occurs with very low probability. To minimize collisions, $H$ must distribute outputs uniformly over $Y$ (approximating a **Random Oracle**). By the **Birthday Paradox**, the probability of at least one collision among $m$ hashes of size $k$ bits is approximately: $P(\text{collision}) \approx 1 - e^{(-m^2 \cdot 2^{-k})}$ 
A cryptographic hash function adds a third property: 
- **P3, pre image & collision resistance**: Given $y'$ is impossible to find any $x'$ such that $H(x') = y'$ (only with brute-force attack) + its impossible to find two disinct inputs $x \neq x'$ such that $H(x) = H(x')$. 
The main uses of cryptographic hashes in blockchains are: chain of blocks, commitments of a value, hash pointers, has puzzles (PoW), tamper-proof data structures (Merkle trees), digital signatures.

Block structure, chaining and time 
A bitcoin block consists of two block: 
- Block body, the list of the transaction;
- Block header, that contains the five metadata that seal the entire block:
	1. Previous block hash: hash of the header of the previous block, is the ring that create the chain, if someone alter a past block then the hash change and every subsequent block "detatch";
	2. Merkle root, an hash that resume every transaction present on the body. If someone modify a cent in a transaction on the body the merkle root change so change the header's hash and the chain is destroyed;
	3. Timestamp, creation of the body;
	4. Difficluty target: how much is difficult the PoW puzzle?
	5. Nonce: Without the nonce, the block header would be fixed and a miner could only compute a single hash; the nonce is the free variable miners iterate over to generate different hashes until they find one below the difficulty target (a treshold)
![[RipetizioniVitaletti-1798885082297.webp]]The block header alone is sufficent to chekc the integrity of the blockchain.![[RipetizioniVitaletti-1798841541335.webp|549]]Block ordering is guaranteed by the hash-linked structure, block timestamps record when the miner claims to have created the block. Timestamps serve three roles: adjusting mining difficulty, supporting time-locked transaction and increasing the search space. 
In the blockchain we have a trustless system and the only way to be 100% certain of the blockchain's integrity is to run a **full node** a peer that downloads the entire blockchain and independently validates every block and transaction against consensus rules, achieving a completely trustless verification, delegating verification to someone else that reintroduces trust. Once verified, u can query your local node using RPC interfaces.

Transaction IDs, malleability & SegWit

In Bitcoin each transaction in uniquely identified by its **TXID** computed ash the double SHA-256 of the serialazed raw transaction bytes with the resulting byte order reversed. 

```python
import hashlib
transaction_bytes = bytes.fromhex(transaction_hex)
tx_hash = hashlib.sha256(hashlib.sha256(transaction_bytes).digest()).digest()
txid = tx_hash[::-1].hex()
```

Transaction malleability & segwit
 **Before SegWit, Bitcoin suffered from transaction malleability:** an attacker could slightly modify a non-signed part of a transaction _before_ it was confirmed in a block, changing its **TXID** while keeping the transaction valid and moving the exact same coins to the intended recipient.
**How is this possible?** When someone signs a transaction, the digital signature covers the sender, recipient, and amounts, **but it cannot sign itself**. However, the TXID was calculated by hashing the entire transaction, **including the digital signature**. Therefore, an attacker could slightly alter the signature's **length encoding** (or add dummy bytes): the signature remains valid, **but the hash (TXID) changes completely**.
**Why is it dangerous?** If a transaction is valid (but still **unconfirmed** in a block) and someone accepts it to create a **dependent transaction** referencing its old TXID, that dependent transaction **breaks (becomes invalid)** if the mutated version with the new TXID is confirmed instead.

>[!solution] SegWit
> **SegWit** solved this by moving the signature (_witness_) outside the base transaction data used to compute the TXID. This achieves two goals:
>  1. **Eliminates transaction malleability**: modifying the signature no longer changes the TXID.
> 2. **Increases throughput**: since signatures (up to 65% of a transaction's size) are no longer counted against the **1 MB base block limit**, the effective block weight increases up to **~4 MB**, allowing significantly more transactions per block.


Digital signature, pseudonymity & privacy

A digital signature binds a transaction to its author using asymmetric cryptography: the singer signs the transaction hash with their privare key and any verifier checks the signature using the corrisponding publick key. 
![[RipetizioniVitaletti-1798887062532.webp]]In a decentralized blockchain we do not need a certification authority, the blockchain addresses are derived directly from public keys. Because generating a new key pair is free and requires no registration, a single user can create multiple identities effortlessly—a property known as pseudo-anonymity. Pseudo-anonymity is not full anonymity: all addresses are public on the ledger and the transaction history can be analyzed. 

Digital signatures provide the three pillars of transaction security: Identity, Immutability, and Verifiability.

Obtaining tokens (BTC) & UTXO model

Users can obtain BTC in four ways:
1. Receving transaction from others;
2. Mining;
3. Earning transaction fees (Commissioni di transazione);
4. Buying tokens

The Unspent Transaction output (UTXO) model

In this model we do not have the Account Model, that is like a bank account, but we have the UTXO model: do not exist any account balances saved on chain . 
How the UTXO Model Works (Step-by-Step)
 - **To determine your balance (Wallet):** There is no "balance" field on-chain. The **wallet** (via an _indexer_) scans past transactions and sums all unspent UTXOs associated with your addresses.
 - **To spend / make a payment:** Select one or more existing UTXOs as **inputs** and consume them **in their entirety** (like a physical banknote that cannot be torn). To prove ownership, attach an **unlocking script** (`scriptSig`)—a digital signature created with your private key (SKSKSK).
 - **To send funds to a recipient:** Create an **output** (a new UTXO) with the payment amount and a **locking script** (`scriptPubKey`) tied to the recipient's public key (PKBobPK_{\text{Bob}}PKBob​), so only they can spend it in the future.
- **To receive change:** If your input UTXO(s) exceed the payment amount, create a second output sending the remainder back to yourself (PKAlicePK_{\text{Alice}}PKAlice​, ideally to a fresh address for better privacy). _If you forget to create the change output, the entire remainder goes to the miner!_
 - **To pay the miner's fee:** There is no explicit `fee` field; it is **implicit**: $\text{Fee} = \sum \text{Inputs} - \sum \text{Outputs}$
 - **To verify a transaction (nodes):** Nodes check that:
    1. Referenced input UTXOs exist and have not already been spent;
     2. Unlocking signatures are valid (`Verify == True`);
     3. $\sum \text{Inputs} \ge \sum \text{Outputs}$.
![[RipetizioniVitaletti-1798887887125.webp]]> [!example] Quick Example
> 
> - **Input:** `2 BTC` (Alice's UTXO)
> - **Output 1:** `0.5 BTC` $\to Bob(PK_{\text{Bob}}​)$ 
> - **Output 2 (Change):** `1.49 BTC` $\to→ Alice(PK_{\text{Alice}}$​)
> - **Implicit Fee:** BTC$\to 2 - (0.5 + 1.49) = 0.01\text{ BTC} \to$ Miner![[RipetizioniVitaletti-1798887893304.webp]]

Verification relies on asymmetric cryptography: $\text{Signature} = \text{Sign}(\text{msg}, SK_{\text{User}}), \quad \text{Verify}(\text{msg}, \text{Signature}, PK_{\text{User}}) == \text{True}$
![[RipetizioniVitaletti-1798888121785.webp]]
The four benefits of the UTXO model
1. **Better Parallelization and Concurrency**: transactions spending disjoint UTXOs can be validated in parallel with no shared global state.
2. **Simpler Verification and Stateless Validation**: each transaction is self-contained; nodes only check whether the referenced UTXOs are unspent (no race conditions). *(Trade-off: complex stateful smart contracts are harder to build than in account-based systems like Ethereum.)*
3. **Improved Privacy**: encouraging fresh addresses for change outputs makes tracking slightly harder.
4. **Inherent Double-Spend Protection**: each UTXO can be consumed only once, preventing double-spending without complex locks or mutexes.
## Node Types & Transaction Validation Rules
- **Validators**: Every Bitcoin node acts as a validator, checking incoming transactions and blocks against consensus rules before storing or relaying them.
- **Miners**: Nodes that participate in **Proof-of-Work consensus** by assembling valid transactions into candidate blocks and competing to solve the hash puzzle. Because miners hear about transactions at different times, each miner builds a different candidate block; if another miner wins first, they discard their work and start on a new block.

Bitcoin's **transaction validation rules** enforce strict checks before accepting or relaying a transaction:
- Correct syntax and non-empty input/output lists; size $\ge 100$ bytes and $< \text{MAX\_BLOCK\_SIZE}$.
- Output values and their sum within $(0, 21\text{M}]$ BTC; sum of inputs $\ge$ sum of outputs; fee sufficient for inclusion.
- No coinbase-like dummy inputs (`hash=0, N=-1`); `nLockTime <= INT_MAX`; signature operations under limit; standard scripts (`isStandard`).
- Referenced outputs must exist (in main chain or mempool—otherwise the transaction is placed in the **orphan pool**), must not already be spent (in a block or another mempool tx), and if from a **coinbase** transaction, must have at least **100 confirmations** (`COINBASE_MATURITY`).
- Unlocking scripts (`scriptSig`) must validate against the corresponding locking scripts (`scriptPubKey`).

### Full, Light, and Client Nodes
- **Full Node**: Downloads and independently validates the **entire blockchain** (**No Trust**).
- **Light Node (SPV)**: Stores only **block headers** and connects to full nodes as intermediaries. When needed, it requests specific transactions along with **Merkle proofs**—requiring orders of magnitude less storage while avoiding blind trust.
- **Client Node**: Relies on third-party hosted APIs (e.g., Infura) and **trusts** their responses without cryptographic verification.
Merkle tree

How can a Light Node verify that a transaction `txI` is genuinely included in Block 21 without downloading all transactions in the block? Using a **Merkle Proof**!
A merkle tree is a bynary hash tree where: 
- Leaves are hashes of individual transaction $H(x_i)$
- Internal nodes are hashes of the concatenation of their two children: $H(H_L || h_R)$ (if the number of nodes at a level is odd, the last one is duplicated).
- The merkle root is the only hash in the header of the tree, stored in the block header.
![[RipetizioniVitaletti-1798889126012.webp]]How it works: Imagine that a Light Node has only the Block Header (meaning it knows the Merkle Root, but has not downloaded the transactions) and you want to verify that tx3 is indeed in that block:
1. Asks to a full node the merkle proof, the verification path. The Full Node sends it only the "sibling" hashes needed along the path from tx3 to the root;
2. The light node calculate $H(x_3)$ and combine it with the sibling hash going back up to the top and compare the result with the Merkle Root of its header.
3. If they match $\to tx3$ is 100% verified within the block and has not been altered!![[RipetizioniVitaletti-1798889306742.webp]]Its convenient because a merkle tree proof requires only $O(log_2 n)$ sibling hashes not $n$ like the full node that need to download all the list. 

## Traditional Payments, CBDCs & Cryptocurrencies
Traditional payment networks rely on centralized intermediaries (issuing banks, acquiring banks, card networks like Visa/Mastercard) that clear and settle transactions, whereas blockchain networks replace intermediaries with a shared P2P ledger and consensus.

![[DDS_2_52_payments_network.png]]

### Central Bank Digital Currencies (CBDCs) vs. Cryptocurrencies
| Dimension | CBDC | Cryptocurrency |
|:--- |:--- |:--- |
| **Control** | Centralized, managed by a central bank | Decentralized, no single authority |
| **Legal Tender** | Official state-backed legal tender | Generally not legal tender |
| **Stability** | Stable (pegged 1:1 to fiat currency) | High price volatility |
| **Privacy** | Selective privacy; KYC/identity required | Pseudonymous; public ledger |
| **Technology** | Centralized DBs or permissioned ledgers | Public, permissionless blockchains |

### Currency vs. Cryptocurrency: Creation, Correctness & Privacy
![[DDS_2_55_currency_vs_crypto.png]]

- **Creation & Authenticity**: Fiat currency relies on central-bank issuance, physical watermarking, and bank security systems. Cryptocurrencies mint money according to open protocol rules and prove authenticity via **digital signatures**.
- **Correctness & Auditing**: Traditional systems require trusting banks and payment gateways. Cryptocurrencies have open-source protocols, formal proofs, and public ledgers where **anyone can audit every transaction** (with accounts as public keys $PK_a$ and payments validated by consensus).
- **Privacy**: In traditional digital payments, the source bank, destination bank, and payment gateway (e.g., Visa) see the payment. In public cryptocurrencies, **everyone** sees the payment on-chain (though identities remain pseudonymous).
