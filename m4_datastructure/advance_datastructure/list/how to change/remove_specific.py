'''Removing specific item from the list'''
#By value .remove()
letters = ['a', 'b', 'a']
letters.remove('a')         #This removes the first A as it searched and the first one is only removed.
letters.remove('a')         #This removes the second A as it searched and thefirst was removed so it went for the second.
print('By value .remove() = ', letters)

#By index/position .pop()
letterss = ['a', 'b', 'c']
letterss.pop()
removed = letterss.pop(0)
print('By index .pop() =', letterss)
print('Removed item:', removed)