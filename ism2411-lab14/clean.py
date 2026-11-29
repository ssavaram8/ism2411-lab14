# Self Assessment Questions:
# 1. Flagging is the most ambigious to me because trying to find the individual value errors
# can be difficult. Collecting more data about where revenue is being earned by the company would aid me better.
# 2. I think when an individual is reading over this dataset, they will be able to understand why each cleaning decision was made.
# It details it well to someone who would unfamiliar with this. 
# 3. The most important thing I noticed was the unusually high quantity sold of 9999. I did not expect a data entry error
# to impact on the overall sales. 

import pandas as pd 

print("Exercise 1: Inspect") #!!!

df = pd.read_csv("data/messy_sales.csv")
df.info()

print(df.isnull().sum)

# Data Quality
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

# Explanations:
# 1. Filling in missing values for quantity_sold can help with sale records etc.
# 2. We need drop rows to help fill out information about tracking information and identifications. 
# 3. Having missing or inaccurate data through customer_id helps avoid unnescessary mistakes from guessing.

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

print("Exercise 6: Describe") #!!!

print(df.describe())
df = df[df["quantity_sold"] != 9999]

print("shape after removing errors:", df.shape)

# Suspicious Stats
# 1. Max quantity sold is 9999 and because its such a large number it prints out as an entry error.
# 2. Returns an refunds are represented by negative values.

print("Exercise 7: Save") #!!!

df.to_csv("data/clean_sales.csv", index = False)
clean_df = pd.read_csv("data/clean_sales.csv")
clean_df.info()
clean_df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
clean_df.info()
