import duckdb
import pandas as pd

# Samme data som i dashboardet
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

# --- DIN FØRSTE SQL FORESPØRGSEL ---
result = duckdb.query("""
SELECT city, ROUND(AVG(climbs_per_month), 1) AS gns_klatringer
FROM df
GROUP BY city
ORDER BY gns_klatringer DESC
""").df()

print(result)