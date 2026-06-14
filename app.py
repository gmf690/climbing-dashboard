import streamlit as st
import pandas as pd

# Fake climbing club data
data = {
    "name": ["Lars Hansen", "Maja Nielsen", "Søren Pedersen", "Emma Christensen", 
              "Jonas Møller", "Ida Larsen", "Mikkel Jensen", "Anna Andersen",
              "Rasmus Thomsen", "Freja Madsen"],
    "city": ["Kolding", "Vejle", "Kolding", "Odense", "Kolding", 
              "Vejle", "Fredericia", "Kolding", "Odense", "Vejle"],
    "join_year": [2019, 2020, 2018, 2021, 2022, 2020, 2019, 2023, 2021, 2022],
    "climbs_per_month": [8, 5, 12, 3, 7, 9, 4, 6, 11, 8]
}

df = pd.DataFrame(data)

st.title("🧗 Climbing Club Dashboard")

# --- FILTER BY CITY ---
st.subheader("Filter medlemmer")
cities = ["Alle"] + sorted(df["city"].unique().tolist())
selected_city = st.selectbox("Vælg by", cities)

if selected_city == "Alle":
    filtered_df = df
else:
    filtered_df = df[df["city"] == selected_city]

# Key metrics
col1, col2, col3 = st.columns(3)
col1.metric("Antal medlemmer", len(filtered_df))
col2.metric("Gns. klatringer/måned", round(filtered_df["climbs_per_month"].mean(), 1))
col3.metric("Byer repræsenteret", filtered_df["city"].nunique())

# Member table
st.subheader("Medlemsliste")
st.dataframe(filtered_df)

# Members by city
st.subheader("Medlemmer per by")
st.bar_chart(filtered_df["city"].value_counts())

# --- MEMBERSHIP GROWTH ---
st.subheader("Medlemsvækst over år")
growth = df.groupby("join_year").size().reset_index(name="nye_medlemmer")
growth["total_medlemmer"] = growth["nye_medlemmer"].cumsum()
st.line_chart(growth.set_index("join_year")["total_medlemmer"])