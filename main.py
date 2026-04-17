import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------
# STEP 1: CREATE SYNTHETIC DATA
# -------------------------------
np.random.seed(42)

categories = ['Food', 'Travel', 'Bills', 'Shopping', 'Entertainment']
types = ['Expense', 'Income']

data = {
    "Date": pd.date_range(start="2024-01-01", periods=100),
    "Category": np.random.choice(categories, 100),
    "Amount": np.random.randint(100, 5000, 100),
    "Type": np.random.choice(types, 100, p=[0.8, 0.2])
}

df = pd.DataFrame(data)

# Save raw data
df.to_csv("data/expenses.csv", index=False)

print("✅ Synthetic Data Created")

# -------------------------------
# STEP 2: CLEANING
# -------------------------------
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.month_name()
df['Weekday'] = df['Date'].dt.day_name()

# -------------------------------
# STEP 3: ANALYSIS
# -------------------------------
category_sum = df.groupby('Category')['Amount'].sum()
monthly_expense = df[df['Type'] == 'Expense'].groupby('Month')['Amount'].sum()

# -------------------------------
# STEP 4: VISUALIZATION
# -------------------------------

# Bar chart
plt.figure(figsize=(8,5))
category_sum.plot(kind='bar')
plt.title("Category-wise Spending")
plt.savefig("outputs/category.png")
plt.show()

# Pie chart
plt.figure(figsize=(6,6))
category_sum.plot(kind='pie', autopct='%1.1f%%')
plt.title("Spending Distribution")
plt.savefig("outputs/pie.png")
plt.show()

# Line chart
monthly_expense.plot(marker='o')
plt.title("Monthly Expense Trend")
plt.savefig("outputs/monthly.png")
plt.show()

# -------------------------------
# STEP 5: INSIGHTS
# -------------------------------
print("\n📊 Insights:")
print("Top Category:", category_sum.idxmax())
print("Total Spending:", category_sum.sum())