letters = ['a', 'b', 'c']
print(list(map(str.upper, letters)))

numbers = ['1', '2', '3']
print(list(map(int, numbers)))

letterss = [' John ', ' Maria', ' Joon']
print(list(map(str.strip, letterss)))
#or
for n in map(str.strip, letterss):
    print(n)