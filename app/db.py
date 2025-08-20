import sqlite3
import pandas as pd
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "food_wastage.db"
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
SCHEMA_PATH = Path(__file__).resolve().parent.parent / "sql" / "schema.sql"

def get_connection():
    conn = sqlite3.connect(DB_PATH.as_posix(), check_same_thread=False)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def init_db():
    conn = get_connection()
    with open(SCHEMA_PATH, "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()

def load_csvs_to_db():
    conn = get_connection()

    # Disable foreign key checks temporarily
    conn.execute("PRAGMA foreign_keys = OFF;")

    # Load CSVs
    providers = pd.read_csv(DATA_DIR / "providers_data.csv")
    receivers = pd.read_csv(DATA_DIR / "receivers_data.csv")
    listings = pd.read_csv(DATA_DIR / "food_listings_data.csv")
    claims = pd.read_csv(DATA_DIR / "claims_data.csv")

    # Insert tables in dependency order
    providers.to_sql("Providers", conn, if_exists="replace", index=False)
    receivers.to_sql("Receivers", conn, if_exists="replace", index=False)
    listings.to_sql("Food_Listings", conn, if_exists="replace", index=False)
    claims.to_sql("Claims", conn, if_exists="replace", index=False)

    conn.commit()

    # Re-enable foreign key checks
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.close()

def run_query(sql: str, params=None):
    conn = get_connection()
    df = pd.read_sql_query(sql, conn, params=params or [])
    conn.close()
    return df

def execute(sql: str, params=None):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(sql, params or [])
    conn.commit()
    conn.close()

