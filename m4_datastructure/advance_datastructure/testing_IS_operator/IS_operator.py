import copy
matrix = [
    ['a', 'b', 'c'],
    ['d', 'e', 'f'],
]
#Assignment Operator
copy1 = matrix
print('Same object?', matrix is copy1)

#Copy
copy2 = matrix.copy()
print('Same object?', matrix is copy2)
#to check inner list
print('Shared List?', matrix[0] is copy2[0])

#DeepCopy
copy3 = copy.deepcopy(matrix)
print('Same object?', matrix is copy3)
#to check inner list
print('Shared List?', matrix[0] is copy3[0])
