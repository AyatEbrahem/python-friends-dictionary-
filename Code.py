friend1 = {
    "name": "Ayat",
    "age": 19,
    "city": "Aswan"
}

friend2 = {
    "name": "Radwa",
    "age": 22,
    "city": "Qena"
}

friends = [friend1, friend2]
for friend in friends:
    print(friend["name"])
    print(friend["age"])
    print(friend["city"])
print(len(friends))
