'''
Set Math Methods
.union()    #gives only the unique values after combining it 
.intersection()
.difference()
.symmetric_difference()
'''
a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}
print(a.union(b))
print(a | b)

print(a.intersection(b))
print( a & b)

print(a.difference(b))
print(a - b)
print(b - a)

print(a.symmetric_difference(b))