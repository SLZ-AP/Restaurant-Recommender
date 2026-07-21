# imports
from restaurants import restaurants
from recommender import recommend_restaurants
from explanation import explain_recommendation



print("Welcome to the Resteraunt decision app!")

#======================================================
# Collect User info
#======================================================

print("\n What kind of food are you looking for? ")

print("1. Fast Food")
print("2. Mexican")
print("3. Italian")
print("4. Chinese")
print("5. Steakhouse")
print("6. Seafood")
print("7. American")

food_types = {
    "1": "Fast Food",
    "2": "Mexican",
    "3": "Italian",
    "4": "Chinese",
    "5": "Steakhouse",
    "6": "Seafood",
    "7": "American"
}


food_choice = input("Enter a number: ")
while food_choice not in food_types:
    print("Please enter a number from 1-7")
    food_choice = input("Enter a number: ")

food = food_types[food_choice]

print("Budget Level: \n")
print("1. Cheap")
print("2. Fair")        
print("3. Expensive")
budget = int(input("Enter a number: "))
while budget not in [1, 2, 3]:
    print("Please enter (1, 2, or 3)")
    budget = int(input("Enter a number: "))




print("How far are you willing to travel? ")
print("1. 0-9 miles \n" \
"2. 10-20 miles \n" \
"3. 35 miles\n")
distances = {
    "1": 9,
    "2": 20,
    "3": 35
}

distance_choice = input("Enter a number: ")

while distance_choice not in distances:
    print("Invalid response. Enter 1, 2, or 3.")
    distance_choice = input("Enter a number: ")

distance = distances[distance_choice]

print(f"Searching for Restaurants within {distance} miles")

in_out = input("Will this be dine in or take out? \n").lower()
while in_out not in ["dine in", "take out"]:
    print("Please enter 'dine in' or 'take out")
    in_out = input("Will this be dine in or take out? \n").lower()


count = int(input("How many people? \n"))
if count == 1:
    print("Just you? Time for a well-deserved meal!")
elif count == 2:
    print("A party of two. Hope it's a great meal!")
elif count <= 5:
    print("Small group, nice and easy")
elif count <= 11:
    print("Large party detected! Alot of mouths to feed.")
else:
    print("Thats a massive party! Are you feeding a small army?")

dinner_type = input("date night or casual? \n").lower()

while dinner_type not in ["date night", "casual"]:
    print("Please enter 'date night' or 'casual'")
    dinner_type = input("date night or casual? \n").lower()

if dinner_type == "date night":
    print("Romance is on the menu tonight.")
else:
    print("Keeping it casual tonight. Good food, good company.")

# ==============================
# Output user choices
# ======================
user_preferences = {
    "food": food,
    "budget": budget,
    "distance": distance,
    "in_out": in_out,
    "count": count,
    "dinner_type": dinner_type
}

# Output user preference
print("\n----- Your Preferences -----")
print("You selected: ", food)
print("Budget Level: ", budget)
print("Distance: ", distance)
print("Dine in/Take Out: ", in_out)
print("People: ", count)
print("Type: ", dinner_type)

for restaurant in recommend_restaurants(user_preferences, restaurants):
    print("\n" + restaurant["name"])
    print(explain_recommendation(restaurant, user_preferences))

top_restaurants = recommend_restaurants(
    user_preferences,
    restaurants
)

print("\n----- Top Recommendations -----")

for restaurant in top_restaurants:
    print(
        f"{restaurant['name']} | "
        f"Food Type: {restaurant['food_type']} | "
        f"Vibe: {restaurant['vibe']} | "
        f"Match: {restaurant['score']}/100 | "
        f"Rating: {restaurant['rating']} "
        f"Distance: Within {restaurant['distance']} miles | "
        f"Budget: {restaurant['budget']} | "
    )


## Add no preferecnce option for conditions!!!