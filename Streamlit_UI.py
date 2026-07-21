import streamlit as st
from places_api import get_restaurants
from recommender import recommend_restaurants
from restaurants import restaurants
from explanation import explain_recommendation
import pandas as pd
import matplotlib.pyplot as plt




def match_label(score):
    if score >= 80: return "Excellent Match 🏆"
    elif score >= 65: return "Great Match ⭐"
    elif score >= 50: return "Good Match 👍"
    else: return "Fair Match"

st.title("Find Your Perfect Restaurant")

# User data source toggle
data_source = st.radio(
    "Data source",
    ["Demo data", "Live data (Google)"],
    horizontal = True
)

# Location input widget
location = st.text_input("Where are you?", placeholder = "City, State - e.g. Nashville, TN")

# Create a drop down menu for user to select food type
st.text("What kind of food are you looking for?")
choice = st.selectbox("Food Type", options = ["Fast Food", "Mexican", "Italian", "Chinese", "Steakhouse", "Seafood", "American", "Any"])

# Create interface so user can select what budget instead of entering numbers
budget_choice = st.radio(
    "What is your budget?",
    ["Cheap", "Fair", "Expensive", "Any"])

budget_map = {"Cheap": 1, "Fair": 2, "Expensive": 3, "Any": "Any"}
budget = budget_map[budget_choice]

# Create interactive slider for user preferred distance
dist = st.slider(
    "How far are you willing to travel?",
    min_value = 1,
    max_value = 35,
    value = 10,
    format = "%d miles"
)

# Dine in / Take out interaction
in_out = st.radio(
"How will you be dining?",
["Dine In", "Take Out"],
horizontal = True)

# People count interaction
count = st.number_input(
    "How many people?",
    value = 1,
    placeholder = "Type a number...",
    format = "%d"
)

# Date night / Casual interaction
dinner_type = st.pills(
    "Whats the vibe?",
    options = ["Date Night", "Casual"]
)


# Restaurant recommendation
if st.button("Find Restaurants"):
    if dinner_type is None: 
        st.warning("Please select a vibe before searching.")
        st.stop()
    user_preferences = {
    "food": choice,
    "budget": budget,
    "distance": dist,
    "in_out": in_out.lower(),
    "count": int(count),
    "dinner_type": dinner_type.lower()
    }
    
    if not location.strip():
        location = "Huntsville, AL"
    
    if data_source == "Live data (Google)":
        search_food = choice if choice != "Any" else "popular"
        restaurant_data = get_restaurants(search_food, location)
    else:
        restaurant_data = restaurants

    with st.spinner("Finding restaurants for you."):
        top_restaurants = recommend_restaurants(user_preferences, restaurant_data)

    st.subheader("Top Recommendations")


    top_score = top_restaurants[0]["score"]
    for restaurant in top_restaurants:
        relative_score = round((restaurant["score"] / top_score) * 100, 1)
        st.write(f"**{restaurant['name']}** — {match_label(restaurant['score'])}")
        st.progress(restaurant['score'] / 100)
        st.caption(explain_recommendation(restaurant, user_preferences))

        address = restaurant.get("address")
        maps_url = restaurant.get("maps_url")
        if address:
            st.caption(f"📍 {address}")
        if maps_url:
            st.markdown(f"[Open in Google Maps]({maps_url})")
        st.divider()


    # Adding Chart Insights
    names = [r["name"] for r  in top_restaurants]
    scores = [r["score"] for r in top_restaurants]

    fig, ax = plt.subplots(figsize = (8,4))
    ax.barh(names, scores, color = ["gold", "silver", "peru"])
    ax.set_xlabel("Match Score /100")
    ax.set_title("Your top 3 Matches")
    ax.set_xlim(0, 100)
    plt.tight_layout()
    st.pyplot(fig)

    # Show all recommended restaurants
    with st.expander("See all matching restaurants"):
        all_restaurants = recommend_restaurants(user_preferences, restaurant_data, top_n = len(restaurants))
        df_results = pd.DataFrame(all_restaurants)
        st.dataframe(df_results)

