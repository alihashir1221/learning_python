''' Challenge:
1. create new dictionary
2. store only those who has string values
3. convert values to upper case
'''
user = {"id": 1, 'name': "John", "age": 30, 'city': 'berlin'}
new_user = {
    key : values.upper()                    #expression
    for key, values in user.items()         #loop
        #condition
    if isinstance(values, str)              #filter     
}
print(new_user) 