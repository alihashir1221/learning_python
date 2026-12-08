'''Copying using assignment only creates a reference as it is pointing towards one same variable...if one change is made then then everyone will be affected'''
letters = ['a', 'b', 'c']
copylst = letters
letters.pop()
copylst.append('z')
print('Original list =', letters)
print('Copy list =', copylst)