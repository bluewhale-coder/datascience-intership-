import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# 1. Load Dataset
# -------------------------------
df = pd.read_csv("customer_purchases.csv")

# Convert date column
df['purchase_date'] = pd.to_datetime(df['purchase_date'])

print("Dataset Loaded Successfully")
print(df.head())

# -------------------------------
# 2. Customer Purchase Frequency
# -------------------------------
purchase_freq = df['customer_id'].value_counts()

plt.figure()
purchase_freq.head(10).plot(kind='bar')
plt.title("Top 10 Customers by Purchase Frequency")
plt.xlabel("Customer ID")
plt.ylabel("Number of Purchases")
plt.show()

# -------------------------------
# 3. Monthly Purchase Trend
# -------------------------------
df['month'] = df['purchase_date'].dt.month
monthly_purchases = df.groupby('month').size()

plt.figure()
plt.plot(monthly_purchases.index, monthly_purchases.values, marker='o')
plt.title("Monthly Purchase Trend")
plt.xlabel("Month")
plt.ylabel("Number of Purchases")
plt.show()

# -------------------------------
# 4. Top Customers by Total Spending
# -------------------------------
top_spenders = (
    df.groupby('customer_id')['amount']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure()
top_spenders.plot(kind='bar')
plt.title("Top 10 Customers by Total Spending")
plt.xlabel("Customer ID")
plt.ylabel("Total Amount Spent")
plt.show()

# -------------------------------
# 5. Monthly Revenue Trend
# -------------------------------
monthly_revenue = df.groupby('month')['amount'].sum()

plt.figure()
plt.plot(monthly_revenue.index, monthly_revenue.values, marker='o')
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue")
plt.show()

# -------------------------------
# 6. Average Spend per Purchase
# -------------------------------
avg_spend = df['amount'].mean()
print("Average spend per purchase:", round(avg_spend, 2))

# -------------------------------
# 7. Customer Spending Segmentation
# -------------------------------
df['spend_category'] = pd.cut(
    df['amount'],
    bins=[0, 500, 2000, 5000],
    labels=['Low', 'Medium', 'High']
)

spend_dist = df['spend_category'].value_counts()

plt.figure()
spend_dist.plot(kind='pie', autopct='%1.1f%%')
plt.title("Customer Spending Distribution")
plt.ylabel("")
plt.show()

print("Project Analysis Completed Successfully")