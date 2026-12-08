'''To create a new copy we use .copy() where we are assigning a new copy '''
letters = ['a', 'b', 'c']
copylst = letters.copy()
copylst.pop()
copylst.append('z')
print('Original List:', letters)
print('Copy List:', copylst)