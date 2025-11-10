import pandas as pd
import streamlit as st

# Load dataset
df = pd.read_csv("nutrition_data.csv")

# App title
st.set_page_config(page_title="AI Nutrition Advisor", page_icon="🥗")
st.title("🥗 AI Nutrition Advisor (Offline Version)")
st.write("Type a food name below to check its nutrition and get quick health tips!")

# Input box
food_name = st.text_input("Enter food name:")

# When user clicks the button
if st.button("Analyze"):
    if not food_name:
        st.warning("Please enter a food name!")
    else:
        food_name = food_name.lower().strip()
        match = df[df['food'].str.contains(food_name, case=False, na=False)]

        if match.empty:
            st.error("❌ Food not found in database.")
        else:
            data = match.iloc[0]
            st.subheader(f"🍽️ Food: {data['food'].title()}")
            st.write(f"**Calories:** {data['calories']} kcal")
            st.write(f"**Protein:** {data['protein_g']} g")
            st.write(f"**Fat:** {data['fat_g']} g")
            st.write(f"**Carbs:** {data['carbs_g']} g")

            # Health suggestion
            st.subheader("💡 Health Suggestion")
            if data['fat_g'] > 10:
                st.info("⚠️ High fat — try grilled or boiled options.")
            elif data['carbs_g'] > 25:
                st.info("🍞 High carbs — balance with protein or veggies.")
            elif data['protein_g'] < 5:
                st.info("🥚 Low protein — add paneer, eggs, or lentils for balance.")
            else:
                st.success("✅ Balanced and healthy choice!")
