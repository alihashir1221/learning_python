matrix = [
    ['a', 'b', 'c'],    #Row0
    ['d', 'e', 'f'],    #Row1
    ['g', 'h', 'i'],    #Row2
    ['j', 'k', 'l']     #Row3
]
matrix.remove(['j', 'k', 'l'])
removed = matrix.pop()
print('Removed =', removed)
matrix[1].remove('e')
last = matrix[-1].pop(0)
last = matrix[-1].pop()
print('This was removed from last row first index', last)
print(matrix)