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