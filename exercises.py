foods = ("pizza", "sushi", "pasta", "tacos", "burger", "ramen", "curry")
print("Full list", foods)
print("First three:", foods[:3])
print("Last three:", foods[-3:])
print("Middle three:", foods[2:5])
print("Looping over first three:")
for food in foods[:3]:
    print("-", food)
my_foods = foods[:]         # copy the whole list
friend_foods = foods[:]     # another copy
my_foods.append("ice cream")
friend_foods.append("steak")

print("My foods:", my_foods)
print("Friend's foods:", friend_foods)
