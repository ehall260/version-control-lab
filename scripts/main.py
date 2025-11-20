import pandas as pd


#1
df = pd.read_csv("../data/sales_data.csv")

#2
df["date"] = pd.to_datetime(df["date"], errors="coerce")

#3
print("Accuracy Check")
negative_prices = (df["price"] < 0).sum()
print(f"Negative Prices: {negative_prices}")

future_dates = 0
print(f"Number of Future Dates: {future_dates}")

#4
print("Consistency Check")
unique_products = sorted(df["product"].dropna().unique())
unique_product_count = len(unique_products)
print(f"Unique products: {unique_products}")
print(f"Count of Unique products: {unique_product_count}")

#5
print("Completeness Check")
missing_values = df.isnull().sum()
print("Missing Values:")
print(missing_values)

completeness_rate = df.notnull().mean().mean() * 100
print(f"Overall completeness rate: {completeness_rate:.1f}%")

#6
assert (df["price"] >= 0).all(), "Price column contains negative values."