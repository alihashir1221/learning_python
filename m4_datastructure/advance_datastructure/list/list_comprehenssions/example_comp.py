domains = [
    'www.google.com',
    'www.yahoo.com',
    'localhost' ,
    'WWW.ALIHASHIR.COM'
]
cleaned = [
    d.lower().replace('www.', '') #Data Transformation
    for d in domains              #for loop
    if '.' in d                   #Data Filter
]
print(cleaned)