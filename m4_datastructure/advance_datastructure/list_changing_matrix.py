matrix = [
    ['a', 'b', 'c'], #Row 0
    ['e', 'f', 'g'], #Row 1
    ['h', 'i', 'j']  #Row 2
]
matrix.append(['s', 't', 'u'])
matrix.insert(2,['l', 'm', 'n'])
print(matrix)

#To add value in specific row  matrix[index].append/insert()
exact_matrix = [
    ['a', 'b', 'c'], #Row 0
    ['e', 'f', 'g'], #Row 1
    ['h', 'i', 'j']  #Row 2
]

exact_matrix[0].insert(0,'x')
exact_matrix[2].append('lol')
print(exact_matrix)