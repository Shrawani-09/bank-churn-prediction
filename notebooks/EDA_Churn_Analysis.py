
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine

# Why these libraries?
# pandas → data manipulation (our main tool)
# numpy → numerical calculations
# matplotlib → base plotting library
# seaborn → beautiful statistical charts built on matplotlib
# sqlalchemy → connects Python to MySQL

# Connect to MySQL and load data
DB_USER = "root"
DB_PASS = Shrawani_09  # change this
DB_HOST = "localhost"
DB_PORT = "3306"
DB_NAME = "churn_db"

engine = create_engine(f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}")

df = pd.read_sql("SELECT * FROM customers", engine)

print("✅ Data loaded successfully!")
print(f"Shape: {df.shape}")  # rows x columns
print(f"\nColumns: {list(df.columns)}")