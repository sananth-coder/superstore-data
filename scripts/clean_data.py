import os
import pandas as pd

# ----------------------------
# 1️⃣ Paths
# ----------------------------
# Project root
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
raw_file = os.path.join(base_dir, "data", "raw", "SampleSuperstore.csv")
processed_dir = os.path.join(base_dir, "data", "processed")
processed_file = os.path.join(processed_dir, "clean_superstore.csv")

# Make sure processed folder exists
os.makedirs(processed_dir, exist_ok=True)

# ----------------------------
# 2️⃣ Load CSV
# ----------------------------
df = pd.read_csv(raw_file, encoding='ISO-8859-1')

# ----------------------------
# 3️⃣ Initial Cleaning
# ----------------------------
# Remove duplicate rows
df = df.drop_duplicates()

# Strip extra spaces in column names
df.columns = df.columns.str.strip()

# ----------------------------
# 4️⃣ Handle missing values
# ----------------------------
# Drop rows where essential columns are missing
essential_cols = ['Order ID', 'Order Date', 'Sales', 'Profit', 'Category', 'Region']
df = df.dropna(subset=essential_cols)

# Optional: Fill missing numerical columns with 0
num_cols = ['Sales', 'Profit', 'Quantity', 'Discount']
for col in num_cols:
    if col in df.columns:
        df[col] = df[col].fillna(0)

# ----------------------------
# 5️⃣ Convert data types
# ----------------------------
# Convert dates
df['Order Date'] = pd.to_datetime(df['Order Date'], errors='coerce')
df['Ship Date'] = pd.to_datetime(df['Ship Date'], errors='coerce')

# Convert numeric columns
df['Sales'] = pd.to_numeric(df['Sales'], errors='coerce')
df['Profit'] = pd.to_numeric(df['Profit'], errors='coerce')
df['Quantity'] = pd.to_numeric(df['Quantity'], errors='coerce')
df['Discount'] = pd.to_numeric(df['Discount'], errors='coerce')

# ----------------------------
# 6️⃣ Feature Engineering
# ----------------------------
# Profit Margin = Profit / Sales
df['Profit Margin'] = df['Profit'] / df['Sales']

# ----------------------------
# 7️⃣ Save cleaned CSV
# ----------------------------
df.to_csv(processed_file, index=False, encoding='ISO-8859-1')
print(f"✅ Cleaned and enriched data saved to: {processed_file}")
