'''Keep only students name that starts with "M" '''
students = [
    ['Maria', 95],
    ['Kunal', 85],
    ['Modi', 74],
    ['Amit', 70]
]
#Checking the logic 
#print(students[1][0].startswith('M'))
print(list(filter(lambda row : row[0].startswith('M'), students)))