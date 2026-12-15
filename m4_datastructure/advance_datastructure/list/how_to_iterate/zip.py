'''If we use in for loop we can directly get the output without converting it into list.'''
letters = ['a', 'b', 'c', 'd']
numbers = [1, 2, 3, 4]
for l, n in zip(letters, numbers):
    print(l, n)