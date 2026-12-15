domains = [
    'www.google.com',
    'www.yahoo.com',
    'localhost' ,
    'WWW.ALIHASHIR.COM'
]
cleaned = [
    d.lower().replace('www.', '')
    for d in domains
    if '.' in d
]
print(cleaned)