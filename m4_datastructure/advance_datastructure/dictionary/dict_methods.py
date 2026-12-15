user = {'id': 1, "age": 30, 'city': 'berlin'}

#Access
print(user.get('name', 'lol'))  #we can add custom message if the key doesnot exist .get(key, custom message)

#checks
print('id' in user)

#view objects
print(user.keys())
print(user.items())
print(user.values())

#Add, Remove, Update
user['name'] = 'Anil'       #Add
user['age'] = 40            #update
user.update({'car': 'gtr', 'color': 'blue'})        #multiple update
discard = user.pop('age', 'item doesnot exist')     #removes and returns the value we also add custom message to not get error message
print('discarded item', discard)
user.popitem()      #discards the last updated item