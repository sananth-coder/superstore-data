import os
import pandas as pd
from sqlalchemy import create_engine

# ----------------------------
# Paths
# ----------------------------
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
processed_file = os.path.join(base_dir, "data", "processed", "clean_superstore.csv")

# ----------------------------
# Load CSV with encoding
# ----------------------------
df = pd.read_csv(processed_file, encoding='ISO-8859-1')  # Use same encoding as in clean_data.py

# ----------------------------
# PostgreSQL connection
# ----------------------------
# Replace with your credentials
engine = create_engine("postgresql+psycopg2://postgres:1234@localhost:5432/superstore")

# Load data into table (replace existing)
df.to_sql("superstore_sales", engine, if_exists="replace", index=False)

print(f"✅ Data loaded into PostgreSQL from {processed_file} successfully!")
