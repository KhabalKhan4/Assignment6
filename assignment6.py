# Task 1  scores manager

# scores = []

# scores.append(45)
# scores.append(88)
# scores.append(92)
# scores.append(60)
# scores.append(75)

# print(scores)

# scores.remove(45)

# print(scores)

# average = sum(scores) / len(scores)
# min_score = min(scores)
# max_score = max(scores)

# print(f"average score is: {average}")
# print((f"Minimum score is: {min_score}"))
# print((f"Maximum score is: {max_score}"))

# scores.sort()
# print(scores)

# passed_scores = []

# for score in scores:
#     if score >= 60:
#         passed_scores.append(score)
# print(passed_scores)

######## Task 2 inventory

# inventory = ["apple", "bannana", "orange", "apple" , "kiwi", "apple"]

# new_item = ["mango", "grape"]

# print(inventory.count("apple"))
# print(inventory.index("orange"))

# inventory.extend(new_item)
# print(inventory[::-1])

###Task 3 Travel itinerary

locations = [
    ("Tbilisi", 41.71, 44.82),
    ("Batumi", 41.64, 41.63),
    ("Kutaisi", 42.26, 42.71),
]

city, latitude, longitude = locations

for city, latitude, longitude in locations:
    print(f"City: {city}")
    print(f"latitude: {latitude}")
    print(f"longitude: {longitude}")


city_names = []

for city in locations:
    city_names.append(city[0])
print(city_names)
