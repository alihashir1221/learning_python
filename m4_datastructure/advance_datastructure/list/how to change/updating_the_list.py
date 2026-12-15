'''Updating using index value and assignment operator letters [index] = new_value'''
letters = ['a', 'b', 'c']
letters[0] = 'x'
letters[1] = 'y'
print(letters)


'''Updating a matrix'''
matrix = [
    ['a', 'b', 'c'],    #Row0
    ['d', 'e', 'f'],
    ['g', 'h', 'i']
    ]
matrix[-1] = ['x', 'y', 'z']
matrix[0][0] = '-'
matrix[0][1] = '+'
matrix[-2][-2] = 'oo'
print(matrix)