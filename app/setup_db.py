from db import load_csvs_to_db, init_db

if __name__ == "__main__":
    print("Initializing and loading CSVs into SQLite...")
    load_csvs_to_db()
    print("Done.")
