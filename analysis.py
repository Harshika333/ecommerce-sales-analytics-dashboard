import pandas as pd

df = pd.read_csv("data/data.csv", encoding="latin1")

print(df.head())
print(df.info())
print(df.describe())

#clean of data

df.dropna(inplace=True)
df.drop_duplicates(inplace=True)
print(df.shape)

#Create a revenue column

df["Revenue"] = df["Quantity"] * df["UnitPrice"]
print(df.head())

#Find Top Selling Products

top_products = df.groupby("Description")["Quantity"].sum()
top_products = top_products.sort_values(ascending=False)
print(top_products.head(10))

#Revenue by Country
country_sales = df.groupby("Country")["Revenue"].sum()
country_sales = country_sales.sort_values(ascending=False)
print(country_sales.head())

#Monthly Sales
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])
df["Month"] = df["InvoiceDate"].dt.month
monthly_sales = df.groupby("Month")["Revenue"].sum()
print(monthly_sales)

#Chart Creation
import matplotlib.pyplot as plt
monthly_sales.plot()
plt.title("Monthly Revenue")
plt.show()

top_products.head(10).plot(kind="bar")
plt.show()
country_sales.head(10).plot(kind="bar")
plt.show()

#Export clean data
df.to_csv("cleaned_data.csv", index=False)

