'''When we want to create a new sorted list without changing the orignal list we use 
sorted(variable).'''
letters = ['s', 'e', 'z', 'j']
print('Original List: ', letters)
ascnew_list = sorted(letters)          #Ascending order
print('New list(Ascending Order): ', ascnew_list)
dscnew_list = sorted(letters, reverse = True)  #Descending Order
print('New list(Descending Order):', dscnew_list)