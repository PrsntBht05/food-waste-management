# Local Food Wastage Management System

A Streamlit + SQLite project to connect surplus food providers with receivers, reduce waste, and analyze trends.

## Quickstart

```bash
# 1) Create venv and install deps
pip install -r requirements.txt

# 2) Init DB (from Streamlit sidebar) or CLI
python app/setup_db.py  # optional; Streamlit also has Init button

# 3) Run the app
streamlit run app/main.py
```

## Data
Sample CSVs live in `data/`. Replace with your real data using the same columns.

- providers_data.csv
- receivers_data.csv
- food_listings_data.csv
- claims_data.csv

## App Features

- CRUD for Providers, Receivers, Food Listings, and Claims
- 15+ SQL insights and interactive filters
- Contact details surfaced for coordination
- Visual summaries (matplotlib)

## Notes

- Uses SQLite (`food_wastage.db`) in project root.
- Re-run the **Initialize / Reload** button anytime after editing CSVs.
- All sample data is fictional for demo purposes.
