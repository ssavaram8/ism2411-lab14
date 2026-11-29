# Self Assessment Questions:
# 1. 
# 2. 
# 3. 

import pandas as pd 

print("Exercise 1: Inspect") #!!!

df = pd.read_csv("data/messy_sales.csv")
df.info()

print(df.isnull().sum)

# 1. Column Order ID has 31 missing values
# 2. Column Customer ID has 7.54% missing
# 3. Column Quantity Sold has 94 missing values. 

print("Exercise 2: Standardize column names") #!!!

df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

print("Exercise 3: Handle missing columns") #!!!

print("shape before:", df.shape)
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())
df = df.dropna(subset=["order_id", "order_date"])

print("shape after:", df.shape)
print(df.isnull().sum())

print("Exercise 4: Fix Types") #!!!

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Dates that became NaT:", df["order_date"].isna().sum())

df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex = False)
    .str.replace(",", "", regex = False)
    .astype(float)
)

df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

print("Exercise 5: Check duplicates")

print("duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()

print("shape after removing duplicates:", df.shape)

