import copy 
matrix = [
    ['a', 'b'],
    ['c', 'd']
]
deep_matrix = copy.deepcopy(matrix)
matrix.pop()
deep_matrix[0].append('z')
print('Orignal Matrix: ', matrix)
print('Copy Matrix: ', deep_matrix)