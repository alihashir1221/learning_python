'''
None removes all falsy value 0, "", False.4
bool also works the same as none

'''
letters = ['a', 0, "", False, 'c']
print(list(filter(None, letters)))

items = ['sql', '123', 'num', '42']
print(list(filter(str.isalpha, items)))

for i in filter(str.isalpha, items):
    print(i)