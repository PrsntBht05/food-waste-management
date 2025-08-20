# This placeholder can be opened as a notebook via Jupyter/Colab if desired.
# Simple EDA sketch (pandas only).

import pandas as pd

providers = pd.read_csv("../data/providers_data.csv")
receivers = pd.read_csv("../data/receivers_data.csv")
listings = pd.read_csv("../data/food_listings_data.csv")
claims = pd.read_csv("../data/claims_data.csv")

print("Providers by City:")
print(providers.groupby("City").size().sort_values(ascending=False))

print("\nCommon Food Types:")
print(listings.groupby("Food_Type").size().sort_values(ascending=False))
