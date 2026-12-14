#Prices above or equal to 50
prices = [45, 78, 12, 34, 56, 89, 23]
print(list(filter(lambda p : p >=50, prices)))

#list of marks above 70 
marks = [['Ria',85 ],
         ['Ajay', 90],
         ['Jay', 35]]
print(list(filter(lambda row: row[1]>70, marks)))