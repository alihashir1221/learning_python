'''
Enumerate returns the value and the position at which it is located.
The default is 0 but we can use it by adding sart = any number

enumerate(iterable, start = 1)

It is used when we find a bad data in a big list then to find the exact position/index we use it, to it clean it. 
'''



letters = ['a', 'b', 'c']
print(list(enumerate(letters)))

#We also use it in for loop to iterate through values
letterss = ['a', 'b', 'c']
for index, value in enumerate(letterss):
    print(index, value)