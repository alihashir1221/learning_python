''' output = lambda (variable name, which will be the input): expression(can include finction,loop, condition)
'''
multiple = lambda x: x * 2
print(multiple(2))
#here variable(multiple) stores a lambda function which doubles on number

add = lambda y, z: y + z
print(add(2, 4))
#when two variables are there then to values must be passed otherwise it will throw an error

check = lambda i: i in "python"
print(check('i'))
print(check('y'))