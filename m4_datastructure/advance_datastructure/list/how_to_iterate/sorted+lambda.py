'''Tough with two logics'''
students = [
    ['Rahul', 85, 20],
    ['Ali', 92, 19],
    ['Riya', 85, 18],
    ['John', 92, 21],
    ['Aman', 75, 20]
]
result = sorted(students, key = lambda row: (-row[1], row[2]))
print(result)

'''Easy Question'''
marks = [
    ['Ali', 85],
    ['Ajay', 96],
    ['Jay', 40]
]
print(sorted(marks, key = lambda row: -row[1]))