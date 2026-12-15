'''Task: To convert the values from string to a float '''
prices = ['$100.00', '$2.99', '$65.23']
#First Check with one by creating and then make the lambda function
#p = '$123.00'
#print(p.replace('$', ''))
print(list(map(lambda p : float(p.replace("$", "")), prices)))