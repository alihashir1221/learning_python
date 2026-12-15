a = {10, 20, 30, 40}

#.add() instead of append
a.add(20)   #use add only if your value is new old vaalues wont make any change


#.uodate() add any value that is iterable like like list, string 
a.update('india')       #It accepts anything that is iterable
a |= {2, 6}             #we can also use |= (pipe) instead of update too 

#.remove() can be used to remove specific value but it throws if the value is missing in the list 
#.discard() is used to remove values if the value is missing it does nothing and doesnt throw error 
a.discard(100)

#.pop() works but it removes random 
print(a)