user = {'id': 1, "age": 30, 'city': 'berlin'}

#looping
for u in user:
    print(u, user[u])

for key, values in user.items():
    print(key, values)