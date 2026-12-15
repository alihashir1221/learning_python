#creation instead of giving empty values one by one we use fromkeys() to create and give same values at once
users = dict.fromkeys(['name', 'age', 'country'], None)
print(users)