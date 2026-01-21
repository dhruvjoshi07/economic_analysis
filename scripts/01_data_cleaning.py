import pandas as pd
import os

print("🚀 Script started")

# Check working directory
print("📂 Current working directory:", os.getcwd())

# Paths
RAW_PATH = "data/raw/online_retail.csv"
CLEANED_DIR = "data/cleaned"
CLEANED_PATH = "data/cleaned/cleaned_retail.csv"

# Ensure cleaned directory exists
os.makedirs(CLEANED_DIR, exist_ok=True)
print("📁 Cleaned directory ensured")

# Load data
df = pd.read_csv(RAW_PATH, encoding="latin1")
print("📊 Raw data loaded. Shape:", df.shape)

# Cleaning steps
df = df[~df['InvoiceNo'].astype(str).str.startswith('C')]
df = df.dropna(subset=['CustomerID'])
df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]

df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
df['TotalAmount'] = df['Quantity'] * df['UnitPrice']

print("🧹 Cleaning done. Shape after cleaning:", df.shape)

# Save cleaned data
df.to_csv(CLEANED_PATH, index=False)
print("✅ Cleaned file saved at:", CLEANED_PATH)
