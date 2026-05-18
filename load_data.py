import pandas as pd
from sqlalchemy import create_engine, text

# CONFIG — change password to your MySQL root password
DB_USER = "root"
DB_PASS = "Shrawani_09"
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "churn_db"

# Create engine and database
engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}", echo=False)

with engine.connect() as conn:
    conn.execute(text(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}"))
    print(f"Database '{DB_NAME}' ready.")

# Reconnect to the new database
engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}", echo=False)

# Load CSV
df = pd.read_csv("data/Churn_Modelling.csv")

# Clean column names (lowercase, no spaces)
df.columns = df.columns.str.lower().str.replace(" ", "_")

# Load into MySQL
df.to_sql("customers", con=engine, if_exists="replace", index=False)

print(f"Successfully loaded {len(df)} rows into '{DB_NAME}.customers'")