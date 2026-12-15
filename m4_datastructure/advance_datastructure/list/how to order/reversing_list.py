'''Reversing a list without caring about the order.
REVERSED() creates an iterator object not a list so we convert it to list by using list(reversed())
We cannot used reversed just like sorted use first to convert and then
'''
numbers = [1, 2, 4, 7]
numbers.reverse()
print(numbers)

#Reversing list using by creating new list
numberss = [5, 4, 6, 77]
new_reversed_list = list(reversed(numberss))
print(new_reversed_list)