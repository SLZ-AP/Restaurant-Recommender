import os
import requests
from dotenv import load_dotenv
import pandas as pd

load_dotenv()
API_KEY = os.getenv("GOOGLE_PLACES_API_KEY")

URL = "https://places.googleapis.com/v1/places:searchText"

PRICE_MAP = {
    "PRICE_LEVEL_INEXPENSIVE": 1,
    "PRICE_LEVEL_MODERATE": 2,
    "PRICE_LEVEL_EXPENSIVE": 3,
    "PRICE_LEVEL_VERY_EXPENSIVE": 3
}

# Service helper function ### Google maps had dine in and take out as boolean variables, so i need them as string
def get_service_type(place):
    dine_in = place.get("dineIn", False)
    takeout = place.get("takeout", False)

    if dine_in and takeout:
        return "both"
    elif dine_in:
        return "dine in"
    elif takeout:
        return "take out"
    else:
        return "both"


# API Function
def get_restaurants(food_type, location = "Huntsville, AL"):
    headers = {
        "Content-Type": "application/json",
        "X-goog-Api-Key": API_KEY,
        "X-Goog-FieldMask": "places.displayName,places.rating,places.priceLevel,places.location,places.dineIn,places.takeout,places.formattedAddress,places.googleMapsUri"
    }

    body = {

        "textQuery": f"{food_type} restaurants in {location}",
        "maxResultCount": 15
    }
    response = requests.post(URL, headers = headers, json = body)
    print("Status code:", response.status_code)
    print("Raw response:", response.text[:500])
    data = response.json()

    restaurants_list = []
    for place in data.get("places", []):

        # figure out budget first
        budget = PRICE_MAP.get(place.get("priceLevel"), 2)

        # then decide vibe based on it
        if budget == 3:
            vibe = "date night"
        else:
            vibe = "casual"

        # now build the dict using those variables
        restaurants_list.append({
            "name": place.get("displayName", {}).get("text", "Unknown"),
            "food_type": food_type,
            "budget": budget,
            "distance": 5,
            "rating": place.get("rating", 3.5),
            "vibe": vibe,
            "service": get_service_type(place),
            "max_party_size": 12,
            "address": place.get("formattedAddress", "Address unavailable"),
            "maps_url": place.get("googleMapsUri", None)
        })
    return restaurants_list








if __name__ == "__main__":
    results = get_restaurants("Mexican")
    print("RESULTS BELOW:")
    print(results)
    print("RESULTS ABOVE")
