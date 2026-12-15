'''Unordered collection of unique values used by curly braces'''
my_set = {10, 20, 50, 40, 40}       #Unordered
# my_set[2] = 200                   #It uses hash values instead of indexing so it is not mutable through
my_set.remove(20) 
print(type(my_set))