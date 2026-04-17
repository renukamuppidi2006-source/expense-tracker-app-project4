import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page config
st.set_page_config(page_title="Expense Tracker", layout="wide")

st.title("💰 Expense Tracker Dashboard")

# Load data
df = pd.read_csv("data/expenses.csv")
df['Date'] = pd.to_datetime(df['Date'])

# Add extra columns
df['Month'] = df['Date'].dt.month_name()
df['Weekday'] = df['Date'].dt.day_name()

# Sidebar filters
st.sidebar.header("🔍 Filters")

category = st.sidebar.multiselect(
    "Select Category",
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

type_filter = st.sidebar.selectbox(
    "Transaction Type",
    ["All", "Expense", "Income"]
)

# Apply filters
filtered_df = df[df['Category'].isin(category)]

if type_filter != "All":
    filtered_df = filtered_df[filtered_df['Type'] == type_filter]

# Show data
st.subheader("📊 Filtered Data")
st.dataframe(filtered_df)

# ---------------------------
# KPI Metrics
# ---------------------------
total = filtered_df['Amount'].sum()
avg = filtered_df['Amount'].mean()
count = filtered_df.shape[0]

col1, col2, col3 = st.columns(3)

col1.metric("💸 Total Amount", f"₹{total}")
col2.metric("📈 Average", f"₹{round(avg,2)}")
col3.metric("🧾 Transactions", count)

# ---------------------------
# Charts
# ---------------------------

st.subheader("📊 Category-wise Spending")

category_sum = filtered_df.groupby('Category')['Amount'].sum()

fig1, ax1 = plt.subplots()
category_sum.plot(kind='bar', ax=ax1)
st.pyplot(fig1)

# Pie Chart
st.subheader("🥧 Expense Distribution")

fig2, ax2 = plt.subplots()
category_sum.plot(kind='pie', autopct='%1.1f%%', ax=ax2)
st.pyplot(fig2)

# Monthly trend
st.subheader("📅 Monthly Trend")

monthly = filtered_df.groupby('Month')['Amount'].sum()

fig3, ax3 = plt.subplots()
monthly.plot(marker='o', ax=ax3)
st.pyplot(fig3)

# ---------------------------
# Insights
# ---------------------------
st.subheader("🧠 Insights")

if not category_sum.empty:
    st.success(f"Highest spending category: {category_sum.idxmax()}")
    st.info(f"Total spending: ₹{category_sum.sum()}")
else:
    st.warning("No data available")