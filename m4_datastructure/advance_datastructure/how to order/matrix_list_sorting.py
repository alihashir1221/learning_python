'''Matrix'''
matrix1 = [
    ['d', 'e', 'f'],
    ['g', 'h', 'i'],
    ['a', 'b', 'c']
]
matrix1.sort()
print(matrix1)
'''In matrix sort checks the first element of each inner list'''
matrix2 = [
    ['d', 'e', 'f'],
    ['a', 'h', 'i'],
    ['a', 'b', 'c']
]
matrix2.sort()
print(matrix2)
'''Sorting specific'''
matrix3 = [
    ['d', 'e', 'f'],    #0
    ['a', 'z', 'i'],    #1
    ['a', 'y', 'c']     #2
]
matrix3[-3].sort(reverse = True)
matrix3[-2].sort()
matrix3[-1].sort(reverse = True)
print(matrix3)