### This file will give an explanation to why a certain restaurant was recommended

from recommender import is_no_preference

def explain_recommendation(restaurant, user_preferences):
    
    reasons = []

    # Create conditions to print explanations then add to reasons list
    if not is_no_preference(user_preferences["food"]) and restaurant["food_type"] == user_preferences["food"]:
        reasons.append(f"it matches your craving for {user_preferences["food"]}")
    
    if not is_no_preference(user_preferences["budget"]) and restaurant["budget"] == user_preferences["budget"]:
        reasons.append("it fits your budget")

    if restaurant["distance"] <= user_preferences["distance"]:
        reasons.append("it is within your preferred distance")


    if restaurant["max_party_size"] >= user_preferences["count"]:
        reasons.append(f"it can comfortably accommodate your party of {user_preferences['count']}")



    if restaurant["rating"] >= 4.5:
        reasons.append(f"has a strong rating of {restaurant['rating']} stars")
    elif 4.0 <= restaurant["rating"] < 4.5:
        reasons.append(f"it has a solid rating of {restaurant['rating']} stars")


    if restaurant["vibe"] == user_preferences["dinner_type"]:
        reasons.append(f"and it matches the {user_preferences["dinner_type"]} vibe you wanted")
    
    return "Recommended because " + ", ".join(reasons) + "."
