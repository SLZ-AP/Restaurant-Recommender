MAX_SCORE = 47  # 10 food + 8 vibe + 5 service + 5 budget + 5 distance + 5 party + 9 rating
NO_PREFERENCE = "any"
def is_no_preference(value):
    return isinstance(value, str) and value.lower() == NO_PREFERENCE
    

def recommend_restaurants(user_preferences, restaurants, top_n = 3):

    recommendations = []

    for restaurant in restaurants:

        score = 0

        

        # Food match matters most
        if is_no_preference(user_preferences["food"]) or restaurant["food_type"] == user_preferences["food"]:
            score += 10
        else: score -= 5

        # Vibe match
        if restaurant["vibe"] == user_preferences["dinner_type"]:
            score += 8
        else:
            score -= 2

        # Service match
        if restaurant["service"] == user_preferences["in_out"]:
            score += 5
        elif restaurant["service"] == "both":
            score += 5  
    

        # Budget match
        if is_no_preference(user_preferences["budget"]):
            score += 5
        elif restaurant["budget"] == user_preferences["budget"]:
            score += 5
        elif restaurant["budget"] < user_preferences["budget"]:
            score += 3
        else: 
            score -= 5


        # Distance match
        if restaurant["distance"] <= user_preferences["distance"]:
            score += 5
        else:
            score -= 10

        # Party size match
        if restaurant["max_party_size"] >= user_preferences["count"]:
            score += 5
        else:
            score -= 10

        # Rating bonus — scaled so range (3.2–4.8) contributes 1–9 points
        score += (restaurant["rating"] - 3.0) * 5

        normalized_score = round(min(100, max(0, score) / MAX_SCORE * 100), 1)

        recommendations.append({
            "food_type": restaurant["food_type"],
            "name": restaurant["name"],
            "vibe": restaurant["vibe"],
            "score": normalized_score,
            "rating": restaurant["rating"],
            "distance": restaurant["distance"],
            "budget": restaurant["budget"],
            "service": restaurant["service"],
            "max_party_size": restaurant["max_party_size"],
            "address": restaurant.get("address"),
            "maps_url": restaurant.get("maps_url")
        })

    recommendations.sort(
        key=lambda restaurant: restaurant["score"],
        reverse=True
    )

    return recommendations[:top_n]