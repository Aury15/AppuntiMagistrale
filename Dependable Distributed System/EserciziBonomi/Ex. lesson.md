**INIT**
subscriptions = $\emptyset$                                 # is a list of pairs <s is, list of topics>
my_subs = {}        # subs list for subscriber $s_i$
brokers = get_connected_brokers()    # returns the list of the k brokers connected 
subscribers= get_connected_subscribers()  # returns the list of the k subscrib, $b_i$ 


Upon event publish (e, T)

Upon event subscribe (T)
	if T $\notin$ my_subs;
		my_$subs_j$ = my_$subs_j$ $\cup$ {T}
		for each $b_j \in$ brokers
			trigger pp2pSend(SUB, T, $s_j$) to $b_j$ 

Upon event pp2pDeliver (SUB, T, $s_j$)
	subscriptions = update_subscriptions (ADD, T, $s_j$) 
	for each $b_j \in$ brokers
		 trigger pp2pSend(SUB, T, $s_j$) to $b_j$

Upon event unsubscribe (T)
	if T $\notin$ my_subs;
		my_$subs_j$ = my_$subs_j$ \ {T}
		for each $b_j \in$ brokers
			trigger pp2pSend(UNSUB, T, $s_j$) to $b_j$ 
			
Upon event pp2pDeliver (UNSUB, T, $s_j$)
	subscriptions = update_subscriptions (REM, T, $s_j$) 
	for each $b_j \in$ brokers
		 trigger pp2pSend(UNSUB, T, $s_j$) to $b_j$


2. How many crash 


esercizio sui byzant: parlando della fifo delivery ogni processo corretto deve consegnare m1 prima di m2 (se sono stati broadcatstati) e un processo bizantino puo dire ok faccio broadcast prima m1 e poi m2 ma metto delle sequence number diverse a m1 metto m,3 e ad m2 metto m,1 così viene inviato prima m2 e tutti i processi sono sbagliati. 



ex3:

Sequence operations:
- $ADD(1)p_{1}$
- $GET_{2}() \rightarrow {1}_{p_{3}}$
- $GET_{3}() \rightarrow {1}_{p_{3}}$ fino a qua diventa no legal
- $REMOVE(1)_{p_{1}}$ 
- $ADD(3)_{p_{1}}$
- $GET_{4}()_{p_{2}} \rightarrow {3}$


agreement: we deliver as soon as we can
in uniform agreement: I need to be sure that ...